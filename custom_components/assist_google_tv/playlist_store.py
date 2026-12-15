"""Persist local playlists; related: __init__.py, services.py, services.yaml."""
import asyncio
from copy import deepcopy
import json
import logging
import re

from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.storage import Store

from .const import LEGACY_DOMAIN

_LOGGER = logging.getLogger(__name__)
STORAGE_KEY = f"{LEGACY_DOMAIN}.playlists"
DATA_PLAYLIST_STORE = "playlist_store"
PLAYLIST_ENTITY_PREFIX = f"{LEGACY_DOMAIN}.playlist_"
_ENTITY_PREFIX = PLAYLIST_ENTITY_PREFIX
_OLD_ENTITY_PREFIX = f"{LEGACY_DOMAIN}._playlist_"


# Keep the playlist_ prefix and the ID together valid for HA; related: services.py, tests/test_service_only.py.
def valid_playlist_id(name: str) -> bool:
    """Allow lowercase ASCII words and numbers separated by single underscores."""
    return isinstance(name, str) and re.fullmatch(r"[a-z0-9]+(?:_[a-z0-9]+)*", name) is not None


# Reserve all existing IDs before repairing legacy separators; related: __init__.py, services.py.
def _restore_playlists(entries):
    """Keep each validated video list intact, including colliding legacy names."""
    reserved = {name for name, _ in entries}
    restored = {}
    next_suffix = {}
    renamed = 0
    for name, videos in entries:
        if valid_playlist_id(name) and name not in restored:
            restored[name] = videos
            continue
        base = re.sub(r"_+", "_", name).strip("_") or "recovered"
        candidate = base
        suffix = next_suffix.get(base, 2)
        while candidate in reserved:
            candidate = f"{base}_{suffix}"
            suffix += 1
        next_suffix[base] = suffix
        reserved.add(candidate)
        restored[candidate] = videos
        renamed += 1
    return restored, renamed


class PlaylistStore:
    """Serialize durable mutations and expose playlists through existing HA states."""

    def __init__(self, hass):
        self.hass = hass
        self.store = Store(hass, 1, STORAGE_KEY, atomic_writes=True)
        self.lock = asyncio.Lock()
        self.playlists = {}
        self.closed = False

    @staticmethod
    def _validate(playlists):
        """Reject malformed data instead of overwriting a recoverable store."""
        if not isinstance(playlists, dict):
            raise HomeAssistantError("Invalid playlist storage; restore from backup")
        for name, videos in playlists.items():
            if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9_]+", name):
                raise HomeAssistantError("Invalid playlist storage; restore from backup")
            if not isinstance(videos, list) or any(
                not isinstance(video, dict)
                or not isinstance(video.get("videoId"), str)
                or not re.fullmatch(r"[A-Za-z0-9_-]{11}", video["videoId"])
                for video in videos
            ):
                raise HomeAssistantError("Invalid playlist storage; restore from backup")
        return deepcopy(playlists)

    # Validate all stored videos before repairing IDs or publishing states; related: __init__.py, tests/test_service_only.py.
    async def async_load(self):
        async with self.lock:
            data = await self.store.async_load()
            old_state_ids = []
            if data is not None:
                if not isinstance(data, dict) or "playlists" not in data:
                    raise HomeAssistantError("Invalid playlist storage; restore from backup")
                entries = list(self._validate(data["playlists"]).items())
            else:
                entries = []
                for state in self.hass.states.async_all():
                    if state.entity_id.startswith(_ENTITY_PREFIX):
                        prefix = _ENTITY_PREFIX
                    elif state.entity_id.startswith(_OLD_ENTITY_PREFIX):
                        prefix = _OLD_ENTITY_PREFIX
                    else:
                        continue
                    name = state.entity_id[len(prefix):]
                    try:
                        videos = state.attributes.get("data", "[]")
                        if isinstance(videos, str):
                            videos = json.loads(videos)
                        entries.extend(self._validate({name: videos}).items())
                        if prefix == _OLD_ENTITY_PREFIX or not valid_playlist_id(name):
                            old_state_ids.append(state.entity_id)
                    except (ValueError, HomeAssistantError):
                        _LOGGER.warning("Skipping an invalid legacy playlist state")
            playlists, renamed = _restore_playlists(entries)
            if playlists and (data is None or renamed):
                await self._async_save(playlists)
            if renamed:
                _LOGGER.warning("Repaired %d playlist IDs; use youtube_playlist_list to review the IDs", renamed)
            for entity_id in old_state_ids:
                self.hass.states.async_remove(entity_id)
            self.playlists = playlists
            for name, videos in playlists.items():
                self._publish(name, videos)
            _LOGGER.info("Restored %d local playlists", len(playlists))

    # Enforce ID validity on every write, including internal merges and migrations; related: services.py.
    async def _async_save(self, playlists):
        """Use atomic writes and verify data before publishing a mutation."""
        if not all(valid_playlist_id(name) for name in playlists):
            raise HomeAssistantError("Invalid playlist ID; storage was not updated")
        payload = {"playlists": playlists}
        try:
            await self.store.async_save(payload)
            # Store logs some write errors internally; a reload detects an unchanged file.
            if await self.store.async_load() != payload:
                raise HomeAssistantError("Playlist storage verification failed")
        except (OSError, HomeAssistantError):
            raise HomeAssistantError("Unable to save or verify playlist storage") from None

    async def async_snapshot(self):
        """Return a consistent read-only snapshot; related: playlist list/play actions."""
        async with self.lock:
            if self.closed:
                raise HomeAssistantError("Playlist storage is unavailable; try again after setup")
            return deepcopy(self.playlists)

    def _publish(self, name, videos):
        self.hass.states.async_set(
            f"{_ENTITY_PREFIX}{name}", "on", {"data": json.dumps(videos)},
        )

    # Commit before publishing state; the lock covers merge, disk write and state update.
    async def async_merge(self, name, videos):
        async with self.lock:
            if self.closed:
                raise HomeAssistantError("Playlist storage was unloaded; try again after setup")
            playlists = deepcopy(self.playlists)
            merged = {video["videoId"]: video for video in playlists.get(name, [])}
            merged.update({video["videoId"]: video for video in videos})
            playlists[name] = list(merged.values())
            await self._async_save(playlists)
            self.playlists = playlists
            self._publish(name, playlists[name])

    async def async_delete(self, name):
        async with self.lock:
            if self.closed:
                raise HomeAssistantError("Playlist storage was unloaded; try again after setup")
            playlists = deepcopy(self.playlists)
            playlists.pop(name, None)
            await self._async_save(playlists)
            self.playlists = playlists
            self.hass.states.async_remove(f"{_ENTITY_PREFIX}{name}")
            self.hass.states.async_remove(f"{_OLD_ENTITY_PREFIX}{name}")

    async def async_clear_states(self):
        """Drain mutations on unload and prevent stale writes after a reload."""
        async with self.lock:
            self.closed = True
            for name in self.playlists:
                self.hass.states.async_remove(f"{_ENTITY_PREFIX}{name}")
                self.hass.states.async_remove(f"{_OLD_ENTITY_PREFIX}{name}")
