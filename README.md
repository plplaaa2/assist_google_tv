# Assist Google TV

Control Google TV with Home Assistant Assist. Play YouTube and Netflix, manage saved YouTube playlists, launch TV apps, and control TV inputs and power over ADB.

YouTube and Netflix are the only streaming services currently supported. Support for other streaming services will be added once subscriptions to those services are available for development and testing.

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=for-the-badge)](https://github.com/hacs/integration)
![Version](https://img.shields.io/badge/version-v1.1.0-blue.svg?style=for-the-badge)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20Me-F16061?style=for-the-badge&logo=ko-fi)](https://ko-fi.com/plplaaa2)

[User guide](docs/user-guide.md) · [한국어 README](README.ko.md) · [Release notes](CHANGELOG.md)

## Features

- **YouTube.** Play videos by search, URL, or ID. Open playlist URLs, save playlists in Home Assistant, and play them in order.
- **Netflix.** Search in a selected region and open a movie, series, or episode.
- **App control.** Open configured apps and return to the home screen through Android TV Remote or ADB.
- **TV input and power.** Input switching, standby, and full shutdown require Android Debug Bridge (ADB).

## Install

### HACS

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=plplaaa2&repository=assist_google_tv&category=integration)

Install the integration, restart Home Assistant, then add **Assist Google TV** from **Settings → Devices & services → Add integration**.

To add the repository manually in HACS, open **Custom repositories**, add `https://github.com/plplaaa2/assist_google_tv`, and choose **Integration**. [HACS custom repositories](https://www.hacs.xyz/docs/faq/custom_repositories/)

### Manual

Copy `custom_components/assist_google_tv` to `/config/custom_components/assist_google_tv`, restart Home Assistant, and add **Assist Google TV**.

## Configure

Connect the TV with Google Cast, Android TV Remote, or Android Debug Bridge, depending on the features you use. During setup, enter the YouTube API key, select the TV and apps, and choose your playback options. [Connection and setup guide](docs/user-guide.md#choose-your-tv-connection)

For voice control, expose the relevant TV entities to Assist and enable the providers for the tasks you want. The guide includes voice commands and Home Assistant YAML examples. [Assist commands](docs/user-guide.md#use-voice-or-text-with-assist) · [Home Assistant actions](docs/user-guide.md#use-home-assistant-actions)

### TV input and power with ADB

Choose **Android TV ADB** and enable **Assist Google TV (App Launch)** to switch inputs, select a source for live TV, put the TV in standby, or shut it down completely. [ADB TV commands](docs/user-guide.md#switch-inputs-or-turn-off-the-tv)

## Development

Run the test suite and syntax check.

```powershell
python -B -m unittest discover -s tests -v
python -B validate_syntax.py
```

## Credits and license

Maintained by [plplaaa2](https://github.com/plplaaa2). Developed with assistance from [OpenAI Codex](https://openai.com/codex/).

The DuckDuckGo HTML request format, result parsing approach, and browser-fingerprint fallback in the Netflix title lookup are adapted from or inspired by [Nick Clyde's `duckduckgo-mcp-server`](https://github.com/nickclyde/duckduckgo-mcp-server), available under the MIT License. Its MCP runtime is not included. The required copyright and permission notice is preserved in [`THIRD_PARTY_NOTICES.md`](custom_components/assist_google_tv/THIRD_PARTY_NOTICES.md). The remaining project code is licensed under this repository's [MIT License](LICENSE).
