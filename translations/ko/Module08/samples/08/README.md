# Windows 11 채팅 샘플 - Foundry Local

이 Electron 샘플은 다음을 실행하는 모델을 위한 간단한 데스크톱 채팅 인터페이스를 제공합니다.
사용자의 컴퓨터에서 실행됩니다. Electron은 웹 인터페이스와 데스크톱 애플리케이션을 결합합니다.
모델 로딩, 채팅 요청, 제한된 브리지
인터페이스와 메인 애플리케이션 프로세스 간의 동작을 살펴보려면 여기서 시작하세요.

이 샘플은 Foundry Local JavaScript SDK를 사용합니다. **2.5.0**. SDK의 선택적
로컬 HTTP 서비스를 시작하고, OpenAI 호환 요청을 다음을 사용해 전송합니다. **확인된 모델
ID**, 카탈로그 별칭이 아닙니다. 클라우드 모델을 사용하지 않으며 클라우드 키도 필요하지 않습니다.

## 사전 요구 사항

최소 8 GB RAM과 10 GB의 여유 공간이 있는 x64 또는 ARM64 하드웨어에서 Windows 11을 사용하세요.
저장 공간. 대형 모델에는 더 많은 메모리가 필요합니다. 종속 항목을 설치하고
모델을 다운로드하려면 인터넷에 연결해야 하며, 응답은 로컬에서 생성됩니다.

다음을 설치하세요: [Node.js 26 LTS](https://nodejs.org/en/download) 및 npm **11.21.3 이상**,
그리고 Git. 아래 점검에는 Node.js 26.15.0과 npm 11.21.3을 사용했습니다. 패키지는
Node.js 22.12 이상을 지원하지만, 지원이 종료된 릴리스가 아닌 지원되는 LTS 릴리스를 사용하세요.
Electron은 프로젝트 종속 항목이므로 전역으로 Electron을 설치할
필요는 없습니다.

선택적으로 명령줄에서 카탈로그를 확인하려면 Foundry Local을 다음을 통해 설치하세요. **2.5.0**
의 안내에 따라 [Foundry Local](https://foundrylocal.ai).
애플리케이션은 자체 SDK 관리자를 사용합니다. 별도의 CLI 서버를 시작해도
애플리케이션의 엔드포인트는 설정되지 않습니다.

## 설정 및 실행

복제한 저장소에서 PowerShell을 연 다음 샘플 디렉터리로 이동하세요.
이후 명령은 샘플의 매니페스트를 사용하도록 이 디렉터리에서 실행하세요.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` 에 지정된 정확한 종속 항목 버전을 설치합니다. `package-lock.json`에 해당합니다. 이
매니페스트에는 최신 npm 릴리스에 대해 검토된 Foundry Local 네이티브 설치 스크립트 승인도 기록되어 있습니다.
이 샘플은 NSIS 설치 프로그램과 포터블 실행 파일을 빌드하므로
electron-builder의 Squirrel 설치 프로그램 패키지는 필요하지 않습니다.
샘플의 `.npmrc` 설정은 `legacy-peer-deps=true`이므로 npm이 사용하지 않는 피어 패키지를 자동으로 설치하지 않습니다.
이 디렉터리에서 npm 명령을 실행하여
npm이 해당 설정을 사용하도록 하세요.

처음 실행할 때는 다음을 다운로드하고 로드합니다. `qwen3-0.6b` 그런 다음 창을 엽니다.
이 과정은 몇 분 정도 걸릴 수 있습니다. 카탈로그에서 사용할 수 있는 모델은 하드웨어에 따라
다르며 변경될 수 있습니다. 로컬 모델 목록에 있더라도 클라우드의 수명 주기나
지원 중단 정책이 보장되는 것은 아닙니다.

모델을 변경하려면 **로컬 모델** 및 **모델 로드** 를 선택하세요. 질문을 입력하고
다음을 선택하세요: **메시지 보내기**. 생성이 완료되면 응답이 표시됩니다 (이 인터페이스는
토큰을 스트리밍하지 않습니다). **새 대화** 를 선택하면 현재 채팅 컨텍스트가 지워집니다.
모델을 변경해도 새 대화가 시작됩니다.

### 종속 항목 버전

잠금 파일에는 아래 테스트된 버전이 기록되어 있습니다. (2026년 12월 13일에 확인됨).
Electron과 OpenAI는 매니페스트에서 캐럿 범위를 사용하므로, 잠금 파일을 의도적으로 업데이트할 때
동일한 메이저 버전 내에서 업데이트할 수 있습니다. `npm ci`
테스트된 버전을 계속 사용합니다.

| 패키지 | 테스트된 버전 | 확인한 최신 GA 릴리스 |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

최신 GA 릴리스인 Electron 45.7.0과 OpenAI 7.74.0은 아직
이 샘플에서 검증되지 않았습니다. 프리뷰 패키지는 필요하지 않습니다. 앱은
Node.js 내장 `crypto.randomUUID()` 기능을 사용하므로 별도의 UUID 종속 항목이 필요하지 않습니다.

## 샘플의 구성 방식

렌더러는 Electron 내부에 표시되는 웹 페이지입니다. 렌더러는 Node.js나
모델에 직접 접근할 수 없습니다. 프리로드 스크립트는 제한된 프로세스 간
통신 (IPC) 메서드를 노출하여 페이지가 모델 로드와 채팅을 요청할 수 있게 합니다.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

SDK는 카탈로그 별칭을 확인하고, 선택한 모델을 다운로드 및 로드한 다음
내장 웹 서비스를 시작합니다. 메인 프로세스는 이를 OpenAI `model.id` 클라이언트에 전달합니다.
모델 핸들은 메인 프로세스에 유지되며, 직렬화할 수 있는 모델
정보만 IPC 브리지를 통과합니다.

OpenAI SDK는 여전히 `chat.completions.create()`를 지원하며, 이는 Foundry
Local의 `/v1/chat/completions` 엔드포인트와 일치합니다. 클라이언트를 업데이트해도 이 샘플을
클라우드 API로 전환할 필요는 없습니다. `electron-store` 이제 ES 모듈
기본 내보내기를 제공하며, CommonJS 메인 프로세스에서는 다음과 같이 접근합니다. `.default` 합니다.

## 개발 및 패키징

개발 모드를 사용하면 Electron 개발자 도구가 열립니다. 단위 테스트는 Node.js의
내장 테스트 러너를 사용하며 별도의 테스트 프레임워크가 필요하지 않습니다.

```powershell
npm run dev
npm test
npm run test:smoke
```

스모크 테스트는 임시 설정 프로필로 실제 애플리케이션을 열고,
네이티브 SDK를 로드하며, 카탈로그와 프리로드 브리지를 확인한 뒤 종료합니다. 이 테스트는
모델을 다운로드하거나 응답을 생성하지 않으며 저장된 채팅도 변경하지 않습니다.
단위 테스트도 실제 OpenAI SDK 요청을 로컬 테스트
서버로 전송합니다. 이 검사는 모델 추론 테스트가 아닙니다. 설정된
JavaScript 린트 명령은 없습니다.

Windows용 대상은 Windows에서 빌드하고, 종속 항목을 설치한
컴퓨터와 동일한 아키텍처를 사용하세요. (x64 컴퓨터에서는 x64, ARM64 컴퓨터에서는 ARM64)입니다. SDK의
설치 단계는 해당 컴퓨터에 맞는 네이티브 라이브러리를 준비하므로, 이
`node_modules` 디렉터리를 다른 아키텍처에서 재사용하지 마세요. 기본 Electron 아이콘을 사용하므로
사용자 지정 아이콘이나 설치 프로그램 에셋은 필요하지 않습니다. 이 샘플에서는 Electron의 애플리케이션 아카이브인
(ASAR를) 비활성화하여 SDK의 네이티브 라이브러리 경로가 디스크의
실제 파일을 가리키도록 합니다.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

설치 프로그램 출력물에는 서명이 없으며, 이 교육용 샘플에는 업데이트
게시 서비스나 자동 업데이트 종속 항목이 없습니다. 따라서
프로덕션용으로 바로 사용할 수 있는 애플리케이션이 아닙니다.

Windows 11 x64에서 새로 설치한 뒤 단위 테스트 10개,/API 테스트, Electron 스모크
테스트, 네이티브 HTTP `/v1/models` 엔드포인트, 압축 해제 빌드, NSIS
및 포터블 패키징이 모두 통과했습니다. 아래에 설명된
빌드 도구 종속 항목 업데이트 후에도 새로 설치, 단위/API 테스트, 스모크 테스트, 압축 해제
빌드, NSIS 및 포터블 패키징이 모두 다시 통과했습니다. 압축 해제 빌드에는
업데이트 전과 동일한 파일이 포함되었습니다. 모델 다운로드 및 채팅
추론, 생성된 실행 파일 설치, ARM64 작동은
검증되지 않았습니다.

### 빌드 도구 종속 항목 재정의

최신 안정 릴리스인 electron-builder 26.18.1은 다음 버전에 종속됩니다.
`tar`, `glob` 및 `minimatch` 권고 사항이 알려진 패키지입니다. 이 패키지들은 실행 중인 애플리케이션이 아니라
빌드 도구에서만 사용됩니다. 다음 `overrides` 필드는
에서 `package.json` electron-builder의 다음 메이저 버전이 이미 사용하는 최신 버전으로 빌더를
업데이트합니다.

| 재정의 | 효과 |
| --- | --- |
| `@electron/asar` `^4.3.4` | 를 대체합니다. `glob` 7을 `glob` 14.0.6 이상으로 |
| `@electron/universal` `^3.0.6` | ASAR 4를 사용합니다. macOS 범용 빌드에만 필요합니다. |
| `minimatch` `^11.0.8` 의 `app-builder-lib` | 빌더가 사용하는 `minimatch` 10 |
| `tar` `^8.0.2` 를 대체합니다. `app-builder-lib` | 빌더는 다운로드한 빌드 도구를 다음을 사용해 압축 해제합니다. `tar` |

의 `node-gyp` 항목은 `node-gyp` 을 `tar` 7로 유지합니다. node-gyp 12.4.0은
`@electron/rebuild` 4.2.1에서 사용하는 버전으로, `tar` 8.
Node.js 헤더를 다운로드할 수 없습니다. node-gyp 13.2.0은 `tar` 8 지원을 추가합니다. 해당 버전을 사용할 수 있게 되면
`node-gyp` `^13.2.0` 재정의 항목을 추가하고 `tar` 7 항목을 제거한 뒤
`engines.node` 범위를 node-gyp 13에 맞게 상향하세요. (`^22.22.2 || ^24.15.0 || >=26.0.0`).
이 샘플은 미리 빌드된 네이티브 라이브러리를 사용하므로 패키징 과정에서 node-gyp를 실행하지 않습니다.

다음을 실행하여 `npm audit` 종속 항목 권고 사항을 확인하세요. 2026년 12월 13일 전체
감사 결과 다음이 보고되었습니다. **높음 심각도** 문제: `tar` 7.5.24이며, 다음에서만 사용됩니다. `node-gyp`
를 통해 `@electron/rebuild`. `npm audit --omit=dev` 다음이 보고되었습니다. <strong>건</strong>. 다음을
무작정 실행하지 마세요. `npm audit fix --force` 테스트된 도구 체인을 변경할 수 있습니다.

## 문제 해결 및 데이터 저장

시작에 실패하면 애플리케이션에 오류 대화 상자가 표시됩니다. 메시지,
사용 가능한 디스크 공간, 최초 다운로드를 위한 네트워크 연결, 모델
카탈로그를 확인하세요. 다음을 사용해 사용 가능한 별칭을 살펴볼 수 있습니다. `foundry model list` 선택 사항인
CLI가 설치되어 있다면 가능합니다. 기본 별칭을 사용할 수 없는 경우,
`model` 의 기본값을 `electron.js` 첫 실행 전에 변경하세요.

설정과 대화 기록은 다음에 의해 저장됩니다. `electron-store` Electron의
사용자별 애플리케이션 데이터 디렉터리에 저장됩니다. 이 데이터는 **암호화되지 않습니다**. 애플리케이션을 닫으면
현재 모델이 언로드되고 SDK 관리자가 정리됩니다.
이 교육용 샘플에는 민감한 정보를 입력하지 마세요.

이전 버전을 이미 실행한 경우, 소스의 기본값을 변경해도 저장된 모델 선택은
바뀌지 않습니다. 애플리케이션을 닫은 상태에서 다음 항목을 백업하고 삭제하면
설정을 초기화할 수 있습니다. `config.json` 다음 위치의 `Foundry Local Chat` 또는
`foundry-local-chat-windows11` 폴더 아래에 있습니다. `%APPDATA%` 설정
과 기록을 초기화합니다. 정확한 폴더 이름은 Electron을 실행한 방식에 따라 다릅니다.

클라우드 전환, 대화 내보내기, Mica 효과, 자동 업데이트 및
엔드투엔드 테스트는 이 샘플에서 구현되거나 설정되어 있지 않습니다. 샘플의
콘텐츠 보안 정책은 렌더러의 네트워크 연결을 차단합니다. 모델 요청은
메인 프로세스에서만 전송됩니다.

## 계속 알아보기

살펴보기: [샘플 09](../09/README.md) 에서 멀티 에이전트 오케스트레이션을 확인하거나,
[샘플 10](../10/README.md) 에서 도구 통합을 확인하세요. SDK API는 다음 문서를 참조하세요.
[Foundry Local JavaScript SDK v2 문서](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->