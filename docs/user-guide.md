# Assist Google TV User Guide

[한국어 가이드](user-guide.ko.md) · [Installation](../README.md#install) · [Release notes](../CHANGELOG.md)

Configure the connection that fits what you want to do, then enable the corresponding Assist provider or run a Home Assistant action.

## Choose your TV connection

| Task | Home Assistant connection |
| --- | --- |
| Cast YouTube videos or playlists directly | Google Cast `media_player` |
| Open YouTube or SmartTube on the TV with Cast fallback | Android TV Remote `remote` and a Google Cast `media_player` for the same TV |
| Play a Netflix film or episode | Android TV Remote `remote` |
| Open configured apps or go to the TV home screen | Android TV Remote `remote` or Android Debug Bridge `media_player` |
| Close a configured app, switch inputs, put the TV in standby, or shut it down completely | Android Debug Bridge (ADB) `media_player` only |

A single TV can have several Home Assistant entities. Choose the entity created by the integration in the table, even when another entity has the same display name. [Google Cast](https://www.home-assistant.io/integrations/cast/) · [Android TV Remote](https://www.home-assistant.io/integrations/androidtv_remote/) · [Android Debug Bridge](https://www.home-assistant.io/integrations/androidtv/)

## Set up Assist Google TV

1. Install the integration, restart Home Assistant, and add **Assist Google TV** under **Settings → Devices & services**. [Installation](../README.md#install)
2. Enter your YouTube Data API v3 key in the setup form. The Netflix playback action can run without a YouTube key. When editing the integration options, leave the key field blank to keep the saved key.
3. Choose **Android TV Remote** or **Android TV ADB** and select its TV entity. This setting controls app launch, home navigation, and the ADB TV tools. YouTube and Netflix actions take their own playback target.
4. Select the apps you want to launch through Assist. Remote setup suggests YouTube and Netflix app links and lists apps configured in Android TV Remote. ADB setup looks for launchable apps and checks the TV entity's source list. For missing apps, enter a JSON array. Remote uses an activity or deep link for `launch`, and ADB uses an app package ID.

   ```json
   [{"name":"YouTube","launch":"https://www.youtube.com"}]
   ```

5. Choose the YouTube playback mode. **SmartTube → Cast fallback** is the default. **Official YouTube app → Cast fallback** opens the official app first. **Google Cast only** sends playback directly to the Cast player.
6. Choose the **Netflix search region**. The default is South Korea. When ADB detects inputs, you can also set **Input for live TV (ADB)** to the tuner or the HDMI port used by your set-top box.

To change these choices, open **Assist Google TV** in **Settings → Devices & services** and open its options.

## Use voice or text with Assist

Expose the entities from the connection table to Assist. Open the settings for a conversation agent that supports tool calls, then enable the providers you want. Depending on the agent, look for **Tool providers** or **LLM API**. [Expose entities to Assist](https://www.home-assistant.io/voice_control/voice_remote_expose_devices/)

| Provider | Try saying |
| --- | --- |
| **Assist Google TV (YouTube)** | “Play an IU concert on YouTube.” |
| **Assist Google TV (Netflix)** | “Play the latest episode of Frieren on Netflix.” |
| **Assist Google TV (App Launch)** | “Open Netflix” or “Go to the TV home screen.” |

Use the app name selected during setup. With ADB, you can also say “Close the Netflix app” to stop that configured app while leaving the TV on.

ADB app launch uses the configured package ID even when the TV's source list contains display names or omits apps that are not running.

The playback tool IDs are `assist_google_tv__youtube_search_play` and `assist_google_tv__netflix_play`. App navigation uses `assist_google_tv__open_app` and `assist_google_tv__go_home`. The ADB app stop tool is `assist_google_tv__stop_app`.

## Switch inputs or turn off the TV

**Input switching, wake, standby, and full shutdown are ADB only.** Select **Android TV ADB** for the TV and enable **Assist Google TV (App Launch)**. Wake requests require an available ADB connection and may not work after a full shutdown disconnects ADB. The integration discovers the TV's inputs while the ADB connection is available. For switching, the requested input must be visible and selectable in the TV's input menu.

| Try saying | What happens |
| --- | --- |
| “Switch the TV to HDMI 2.” | Selects HDMI 2 and verifies that the TV reports it as active. |
| “Watch live TV.” | Selects the configured broadcast input. The built-in tuner is the default when available. |
| “Turn on the TV.” | Requests that the connected TV wake from standby. |
| “Turn off the TV.” | Puts the TV in standby. |
| “Shut down the TV completely.” | Opens Android's power-off dialog and confirms it when the focused button is recognized. ADB disconnects when the TV shuts down. |

## Use Home Assistant actions

Use these actions in Home Assistant scripts or automations. Replace the example entity IDs with the entities for your TV.

### Play YouTube

Give either `query` for a search or `video` for a video URL, 11-character video ID, or playlist URL. A playlist URL starts playback from its first video. Use the Android TV Remote entity to open an app and supply `cast_entity_id` for fallback. Use a Cast entity as `entity_id` to cast directly in any playback mode.

```yaml
action: assist_google_tv.youtube_search_play
data:
  query: "IU concert"
  entity_id: remote.living_room_tv
  cast_entity_id: media_player.living_room_cast
```

To play a URL directly through Cast, use the following action.

```yaml
action: assist_google_tv.youtube_search_play
data:
  video: "https://youtu.be/dQw4w9WgXcQ"
  entity_id: media_player.living_room_cast
```

### Play Netflix

Use the Android TV Remote entity and the title Netflix uses in your configured region. A title alone starts a film or opens a series page. Give `season` and `episode` together for an episode within a season, or `episode` alone for the cumulative episode number across the series. For the latest listed episode, set `latest: true` and leave both number fields blank.

```yaml
action: assist_google_tv.netflix_play
data:
  query: "Frieren: Beyond Journey's End"
  season: 2
  episode: 8
  entity_id: remote.living_room_tv
```

### Save and play local YouTube playlists

Saved playlists belong to Home Assistant and persist across restarts. Saving to an existing playlist adds the supplied videos. These playlist management actions run from Home Assistant.

Use English letters and digits with optional single underscores between words, as in `my_music`. Both `My Music` and `my-music` are stored as `my_music`. IDs with leading, trailing, or repeated underscores are rejected.

On startup, the integration repairs older IDs by trimming outer underscores and collapsing repeated underscores. It uses `recovered` for empty names and adds suffixes such as `_2` or `_3` to keep playlists separate when names collide. If a repair warning appears, run `assist_google_tv.youtube_playlist_list` without arguments to find the new IDs and update any affected automations.

```yaml
action: assist_google_tv.youtube_playlist_save
data:
  playlist_id: my_music
  video_ids:
    - dQw4w9WgXcQ
    - jNQXAC9IVRw
```

`video_ids` accepts a YAML list, a comma-separated string, or a JSON array string.

Provide a playlist ID to see the video titles, channels, and order. Leave `playlist_id` out to get a summary of all saved playlists.

```yaml
action: assist_google_tv.youtube_playlist_list
data:
  playlist_id: my_music
response_variable: playlist
```

To play in the saved order, use a Cast entity directly or supply both the Remote entity and the Cast player for the same TV. The first video starts playback and the Cast player queues the remaining videos.

```yaml
action: assist_google_tv.youtube_playlist_play
data:
  playlist_id: my_music
  entity_id: media_player.living_room_cast
```

Delete a saved playlist using its `id`.

```yaml
action: assist_google_tv.youtube_playlist_delete
data:
  id: my_music
```

## Troubleshooting

- **Assist cannot find the TV or tool.** Check that the relevant entity is exposed to Assist and that the conversation agent has the matching provider enabled.
- **YouTube opens the wrong target.** Check the integration that created `entity_id`. For app playback, select the Android TV Remote entity. For direct casting or fallback, use the Cast player for the intended TV.
- **Netflix cannot find the title or episode.** Check the configured region and use the title shown there. Include both season and episode for numbering within a season.
- **The input option is missing.** Check that the TV is online in the ADB integration, reopen the options, and confirm the desired input appears in the TV's own input menu.
- **The TV disappeared after full shutdown.** Turn it on with the physical remote and wait for ADB to reconnect.

When the TV reports a foreground screensaver, the integration attempts to dismiss it before playback or app launch. For direct Cast playback, it only dismisses the screensaver if Home Assistant links the Cast player and the configured Remote or ADB entity to the same device. Playback still proceeds if the link cannot be verified.

A successful playback request means Home Assistant handed off playback to the selected device. Check the TV to confirm picture and sound.
