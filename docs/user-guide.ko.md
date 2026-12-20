# Assist Google TV 사용자 가이드

[English guide](user-guide.md) · [설치](../README.ko.md#설치) · [변경 기록](../CHANGELOG.md)

사용할 기능에 맞는 TV 연결을 고른 뒤, 해당 Assist 공급자를 켜거나 Home Assistant 액션을 실행합니다.

## TV 연결 방식 선택

| 하려는 작업 | 필요한 Home Assistant 연결 |
| --- | --- |
| YouTube 영상이나 재생목록을 Cast로 바로 재생 | Google Cast의 `media_player` |
| TV에서 YouTube 또는 SmartTube를 열고 실패 시 Cast로 재생 | Android TV Remote의 `remote`와 같은 TV의 Google Cast `media_player` |
| Netflix 영화나 회차 재생 | Android TV Remote의 `remote` |
| 설정한 앱 실행 또는 TV 홈 화면 이동 | Android TV Remote의 `remote` 또는 Android Debug Bridge의 `media_player` |
| 설정한 앱 종료, TV 입력 전환, 대기 모드, 완전 종료 | Android Debug Bridge(ADB)의 `media_player` 전용 |

TV 한 대에 여러 엔티티가 있을 수 있습니다. 표시 이름이 같으면 위 표에 나온 통합이 만든 엔티티를 선택하세요. [Google Cast](https://www.home-assistant.io/integrations/cast/) · [Android TV Remote](https://www.home-assistant.io/integrations/androidtv_remote/) · [Android Debug Bridge](https://www.home-assistant.io/integrations/androidtv/)

## 통합 설정

1. 통합을 설치하고 Home Assistant를 재시작한 뒤 **설정 → 기기 및 서비스**에서 **Assist Google TV**를 추가합니다. [설치 방법](../README.ko.md#설치)
2. 설정 화면에 YouTube Data API v3 키를 입력합니다. Netflix 재생 액션 자체는 YouTube 키 없이 동작합니다. 옵션을 편집할 때 키 입력란을 비워 두면 기존 키를 유지합니다.
3. **Android TV Remote** 또는 **Android TV ADB**를 선택하고 해당 TV 엔티티를 지정합니다. 이 설정은 앱 실행, 홈 이동, ADB TV 제어에 사용합니다. YouTube와 Netflix 액션에는 재생 대상을 따로 지정합니다.
4. Assist로 실행할 앱을 선택합니다. Remote 설정에서는 YouTube와 Netflix 앱 링크와 Android TV Remote에 등록한 앱이 후보로 표시됩니다. ADB는 실행 가능한 앱과 TV 엔티티의 소스 목록을 조회합니다. 목록에 없는 앱은 JSON 배열에 추가합니다. `launch`에는 Remote의 경우 앱 액티비티나 딥 링크를, ADB의 경우 앱 패키지 ID를 입력합니다.

   ```json
   [{"name":"YouTube","launch":"https://www.youtube.com"}]
   ```

5. YouTube 재생 방식을 선택합니다. 기본값은 **SmartTube → Cast fallback**입니다. **공식 YouTube 앱 → Cast fallback**은 공식 앱을 먼저 열고, **Google Cast만 사용**은 Cast로 바로 재생합니다.
6. **Netflix 검색 지역**을 고릅니다. 기본값은 대한민국입니다. ADB에서 TV 입력이 감지되면 **생방송에 사용할 입력 (ADB)**도 선택할 수 있습니다. 내장 튜너나 셋톱박스가 연결된 HDMI 포트를 지정하세요.

설정을 바꾸려면 **설정 → 기기 및 서비스**의 **Assist Google TV**에서 옵션을 엽니다.

## Assist 음성 및 텍스트 명령

연결 방식에 맞는 엔티티를 Assist에 노출합니다. 도구 호출을 지원하는 대화 에이전트 설정에서 **도구 공급자** 또는 **LLM API**를 찾아 사용할 공급자를 켭니다. [Assist에 엔티티 노출하기](https://www.home-assistant.io/voice_control/voice_remote_expose_devices/)

| 공급자 | 명령 예시 |
| --- | --- |
| **Assist Google TV (YouTube)** | “유튜브에서 아이유 콘서트 틀어 줘.” |
| **Assist Google TV (Netflix)** | “넷플릭스에서 장송의 프리렌 최신화 틀어 줘.” |
| **Assist Google TV (App Launch)** | “넷플릭스 앱 열어 줘”, “TV 홈 화면으로 가 줘.” |

설정에서 선택한 앱 이름을 사용하세요. ADB 방식에서는 “넷플릭스 앱 종료해 줘”라고 말하면 TV가 켜진 상태에서 해당 앱을 종료할 수 있습니다.

ADB 앱 실행은 선택한 앱의 패키지 ID를 사용합니다. TV 소스 목록에 앱 표시 이름만 있거나 앱이 아직 실행 중이 아니어도 요청할 수 있습니다.

재생 도구 ID는 `assist_google_tv__youtube_search_play`와 `assist_google_tv__netflix_play`입니다. 앱 실행과 홈 이동은 `assist_google_tv__open_app`과 `assist_google_tv__go_home`을 사용합니다. ADB 앱 종료 도구는 `assist_google_tv__stop_app`입니다.

## TV 입력 전환과 종료

**입력 전환, 켜기, 일반 끄기(대기 모드), 완전 종료는 ADB 전용입니다.** TV 제어 방식을 **Android TV ADB**로 설정하고 **Assist Google TV (App Launch)** 공급자를 켜세요. 켜기는 ADB 연결이 가능한 대기 상태에서 깨우기를 요청하며, 완전 종료로 연결이 끊긴 경우에는 동작하지 않을 수 있습니다. 통합은 ADB 연결이 살아 있을 때 TV 입력 목록을 읽습니다. 입력을 바꾸려면 요청한 항목이 TV의 입력 메뉴에 표시되고 선택 가능해야 합니다.

| 명령 예시 | 동작 |
| --- | --- |
| “TV를 HDMI 2로 바꿔 줘.” | HDMI 2를 선택하고 TV가 해당 포트를 활성 입력으로 보고하는지 확인합니다. |
| “생방송 틀어 줘.” | 설정한 방송 입력을 선택합니다. 내장 튜너가 있으면 기본값은 `TV`입니다. |
| “TV 켜 줘.” | 연결된 TV에 깨우기를 요청합니다. |
| “TV 꺼 줘.” | TV를 대기 모드로 전환합니다. |
| “TV 완전히 꺼 줘.” | Android 종료 창을 열고 ‘확인’ 버튼에 포커스가 있을 때만 선택합니다. TV가 종료되면 ADB 연결이 끊깁니다. |

## Home Assistant 액션

아래 액션은 Home Assistant 스크립트나 자동화에서 사용할 수 있습니다. 예시의 엔티티 ID를 실제 TV의 엔티티 ID로 바꾸세요.

### YouTube 재생

검색어는 `query`에, 영상 URL·11자리 영상 ID·재생목록 URL은 `video`에 넣습니다. 두 필드 중 하나를 사용하세요. 재생목록 URL은 첫 영상부터 재생합니다. 앱을 열 때는 `entity_id`에 Android TV Remote를 지정하고, Cast fallback에는 `cast_entity_id`를 지정합니다. `entity_id`에 Google Cast를 지정하면 재생 방식 설정과 관계없이 바로 Cast로 재생합니다.

```yaml
action: assist_google_tv.youtube_search_play
data:
  query: "아이유 콘서트"
  entity_id: remote.living_room_tv
  cast_entity_id: media_player.living_room_cast
```

영상 URL을 Cast로 바로 재생하는 예시입니다.

```yaml
action: assist_google_tv.youtube_search_play
data:
  video: "https://youtu.be/dQw4w9WgXcQ"
  entity_id: media_player.living_room_cast
```

### Netflix 재생

Android TV Remote 엔티티와 설정한 지역에서 Netflix가 사용하는 작품명을 지정합니다. 작품명만 주면 영화는 바로 재생하고 시리즈는 작품 페이지를 엽니다. 시즌 내 회차는 `season`과 `episode`를 함께 지정합니다. `episode`만 주면 시리즈 전체의 누적 회차 번호로 찾습니다. 목록에 있는 최신 회차를 재생하려면 `latest: true`를 지정하고 시즌과 회차를 비워 두세요.

```yaml
action: assist_google_tv.netflix_play
data:
  query: "장송의 프리렌"
  season: 2
  episode: 8
  entity_id: remote.living_room_tv
```

### 로컬 YouTube 재생목록 저장 및 재생

재생목록은 Home Assistant에 저장되며 재시작 후에도 유지됩니다. 기존 재생목록 ID로 저장하면 지정한 영상이 추가됩니다. 재생목록 관리는 Home Assistant 액션을 사용합니다.

ID는 `my_music`처럼 영문자와 숫자를 사용하고 단어 사이에 밑줄을 하나씩 넣을 수 있습니다. `My Music`과 `my-music`은 모두 `my_music`으로 저장됩니다. 앞뒤에 밑줄이 있거나 밑줄이 연속되는 ID는 사용할 수 없습니다.

통합을 불러올 때 기존 ID의 앞뒤 밑줄을 제거하고 연속된 밑줄을 하나로 줄입니다. 이름이 비면 `recovered`를 사용하고, 이미 있는 이름과 겹치면 `_2`, `_3` 등을 붙여 목록을 따로 보존합니다. 복구 경고가 표시되면 `assist_google_tv.youtube_playlist_list`를 인수 없이 실행해 새 ID를 확인하고 관련 자동화에 반영하세요.

```yaml
action: assist_google_tv.youtube_playlist_save
data:
  playlist_id: my_music
  video_ids:
    - dQw4w9WgXcQ
    - jNQXAC9IVRw
```

`video_ids`에는 YAML 목록, 쉼표로 구분한 문자열 또는 JSON 배열 문자열을 사용할 수 있습니다.

영상 제목, 채널, 순서를 확인하려면 재생목록 ID를 지정합니다. `playlist_id`를 생략하면 저장된 전체 목록의 요약을 반환합니다.

```yaml
action: assist_google_tv.youtube_playlist_list
data:
  playlist_id: my_music
response_variable: playlist
```

저장된 순서대로 재생하려면 Cast 플레이어를 직접 지정하거나, 같은 TV의 Remote와 Cast 엔티티를 함께 지정합니다. 첫 영상이 재생되고 나머지는 Cast 플레이어의 대기열에 들어갑니다.

```yaml
action: assist_google_tv.youtube_playlist_play
data:
  playlist_id: my_music
  entity_id: media_player.living_room_cast
```

저장한 재생목록을 삭제하려면 `id`를 지정합니다.

```yaml
action: assist_google_tv.youtube_playlist_delete
data:
  id: my_music
```

## 문제 해결

- **Assist에서 TV나 도구를 찾지 못합니다.** 해당 엔티티가 Assist에 노출됐고 대화 에이전트에서 맞는 공급자를 켰는지 확인하세요.
- **YouTube가 다른 기기에서 열립니다.** `entity_id`를 만든 통합을 확인하세요. TV 앱을 열 때는 Android TV Remote를, 직접 Cast나 fallback에는 재생할 TV의 Google Cast를 선택합니다.
- **Netflix 작품이나 회차를 찾지 못합니다.** 검색 지역과 해당 지역의 작품명을 확인하세요. 시즌 내 회차를 찾을 때는 시즌과 회차를 함께 지정합니다.
- **입력 선택 항목이 보이지 않습니다.** ADB 통합에서 TV가 연결됐는지 확인하고 옵션을 다시 여세요. 원하는 항목이 TV의 입력 메뉴에 표시되는지도 확인합니다.
- **완전 종료 후 TV에 연결할 수 없습니다.** 실물 리모컨으로 TV를 다시 켠 뒤 ADB가 연결될 때까지 기다리세요.

TV가 현재 화면을 화면 보호기로 보고하면 재생이나 앱 실행 전에 화면 보호기를 닫으려 시도합니다. Cast로 직접 재생할 때는 Cast와 설정한 Remote 또는 ADB 엔티티가 Home Assistant에서 같은 기기에 등록된 경우에만 화면 보호기를 닫습니다. 기기 연결을 확인할 수 없어도 재생 요청은 전달합니다.

재생 성공 응답은 Home Assistant가 선택한 기기에 요청을 전달했다는 뜻입니다. 실제 영상과 소리는 TV에서 확인할 수 있습니다.
