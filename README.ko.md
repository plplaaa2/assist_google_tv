# Assist Google TV

Home Assistant Assist로 Google TV를 제어합니다. YouTube와 Netflix를 재생하고, YouTube 재생목록과 TV 앱을 관리하며, ADB로 입력과 전원을 제어할 수 있습니다.

현재 지원하는 스트리밍 서비스는 유튜브(YouTube)와 넷플릭스(Netflix)뿐입니다. 다른 OTT 서비스는 개발 및 테스트에 필요한 해당 서비스 구독을 확보하면 지원을 추가합니다.

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=for-the-badge)](https://github.com/hacs/integration)
![버전](https://img.shields.io/badge/version-v1.1.0-blue.svg?style=for-the-badge)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20Me-F16061?style=for-the-badge&logo=ko-fi)](https://ko-fi.com/plplaaa2)

[사용자 가이드](docs/user-guide.ko.md) · [English README](README.md) · [변경 기록](CHANGELOG.md)

## 주요 기능

- **YouTube.** 검색어, URL 또는 ID로 영상을 재생합니다. 재생목록 URL을 열거나 Home Assistant에 저장한 목록을 순서대로 재생할 수 있습니다.
- **Netflix.** 지정한 지역에서 영화, 시리즈 또는 회차를 찾고 재생합니다.
- **앱 제어.** Android TV Remote 또는 ADB로 설정한 앱을 열고 TV 홈 화면으로 이동합니다.
- **TV 입력과 전원.** 입력 전환, 일반 끄기(대기 모드), 완전 종료는 Android Debug Bridge(ADB) 전용입니다.

## 설치

### HACS

[![Home Assistant에서 저장소 열기](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=plplaaa2&repository=https%3A%2F%2Fgithub.com%2Fplplaaa2%2Fassist_google_tv&category=integration)

통합을 설치하고 Home Assistant를 재시작한 다음 **설정 → 기기 및 서비스 → 통합 추가**에서 **Assist Google TV**를 추가합니다.

HACS에서 직접 추가하려면 **사용자 지정 저장소**에서 `https://github.com/plplaaa2/assist_google_tv`를 입력하고 유형을 **Integration**으로 선택합니다. [HACS 사용자 지정 저장소 안내](https://www.hacs.xyz/docs/faq/custom_repositories/)

### 수동 설치

`custom_components/assist_google_tv` 폴더를 HA의 `/config/custom_components/assist_google_tv`에 복사하고, HA를 재시작한 뒤 **Assist Google TV**를 추가합니다.

## 설정

사용할 기능에 맞춰 Google Cast, Android TV Remote 또는 Android Debug Bridge를 연결합니다. 초기 설정에서 YouTube API 키를 입력하고 TV, 사용할 앱, 재생 방식을 선택하세요. [연결 및 설정 가이드](docs/user-guide.ko.md#tv-연결-방식-선택)

음성 제어를 사용하려면 필요한 TV 엔티티를 Assist에 노출하고 기능별 공급자를 켭니다. 가이드에서 음성 명령과 Home Assistant YAML 예시를 확인할 수 있습니다. [Assist 명령](docs/user-guide.ko.md#assist-음성-및-텍스트-명령) · [Home Assistant 액션](docs/user-guide.ko.md#home-assistant-액션)

### ADB TV 입력 및 전원 제어

**Android TV ADB**를 선택하고 **Assist Google TV (App Launch)** 공급자를 켜면 입력 전환, 생방송 입력 선택, 대기 모드, 완전 종료 명령을 쓸 수 있습니다. [ADB TV 명령](docs/user-guide.ko.md#tv-입력-전환과-종료)

## 개발 확인

```powershell
python -B -m unittest discover -s tests -v
python -B validate_syntax.py
```

## 기여 및 라이선스

[plplaaa2](https://github.com/plplaaa2)가 관리하며, [OpenAI Codex](https://openai.com/codex/)의 도움을 받아 개발했습니다.

Netflix 작품 검색의 DuckDuckGo HTML 요청 형식, 결과 파싱 방식, 브라우저 지문 fallback은 [Nick Clyde의 `duckduckgo-mcp-server`](https://github.com/nickclyde/duckduckgo-mcp-server)를 바탕으로 하거나 그 구현에서 영감을 받았습니다. 원본은 MIT 라이선스이며 MCP 실행 코드는 포함하지 않습니다. 필요한 저작권 및 허가 고지는 [`THIRD_PARTY_NOTICES.md`](custom_components/assist_google_tv/THIRD_PARTY_NOTICES.md)에 보존했습니다. 그 외 프로젝트 코드는 저장소의 [MIT 라이선스](LICENSE)를 따릅니다.
