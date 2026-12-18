# Open WebUI + Foundry Local 통합 가이드

이 가이드에서는 로컬 AI 모델을 기반으로 하는 전문적인 ChatGPT 유사 인터페이스를 위해 Open WebUI를 Microsoft Foundry Local에 연결하는 방법을 설명합니다.

## 개요

Open WebUI는 OpenAI 호환 API에 연결할 수 있는 현대적이고 사용하기 쉬운 채팅 인터페이스를 제공합니다. Foundry Local에 연결하면 다음과 같은 기능을 사용할 수 있습니다.

- **전문적인 UI**: 현대적인 디자인의 ChatGPT 유사 인터페이스
- **로컬 개인정보 보호**: 모든 처리는 사용자의 장치에서 이루어집니다
- **모델 전환**: 여러 로컬 모델 간에 간편하게 전환
- **대화 기록**: 대화 기록 및 컨텍스트를 지속적으로 저장
- **파일 업로드**: 문서 분석 및 파일 처리 기능
- **사용자 지정 페르소나**: 시스템 프롬프트 및 역할 사용자 지정

## 사전 요구 사항

### 필수 소프트웨어

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### 모델 로드

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## 빠른 설정 (권장)

### 1단계: Docker로 Open WebUI 실행

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### 2단계: 초기 설정

1. **브라우저 열기**: 다음 주소로 이동 `http://localhost:3000`
2. **계정 만들기**: 관리자 사용자 설정 (첫 번째 사용자가 관리자가 됩니다)
3. **연결 확인**: 모델이 드롭다운에 자동으로 표시되어야 합니다

### 3단계: 연결 테스트

1. 드롭다운에서 모델 선택 (예: "qwen3-0.6b")
2. 테스트 메시지 입력: "안녕하세요! 자기소개를 해 주시겠어요?"
3. 로컬 모델에서 스트리밍 응답이 표시됩니다

## 고급 구성

### 환경 변수

| 변수 | 용도 | 기본값 | 예시 |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local 엔드포인트 | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API 키 (필수이지만 로컬에서는 사용되지 않음) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | 세션 암호화 키 | 자동 생성 | `your-secret-key` |
| `ENABLE_SIGNUP` | 새 사용자 등록 허용 | `True` | `False` |

### 수동 구성 (대안)

환경 변수가 작동하지 않으면 다음과 같이 수동으로 구성합니다.

1. **설정 열기**: 설정을 클릭합니다 (톱니바퀴 아이콘)
2. **연결로 이동**: 설정 → 연결 → OpenAI
3. **API 세부 정보 설정**:
   - API 기본 URL: `http://host.docker.internal:<port>/v1`
   - API 키: `foundry-local-key` (아무 값이나 사용할 수 있습니다)
4. **저장 및 테스트**: "저장"을 클릭한 다음 모델로 테스트합니다

### 영구 데이터 저장소

대화 및 설정을 저장하려면 다음과 같이 합니다.

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## 문제 해결

### 연결 문제

<strong>문제</strong>: "연결이 거부됨" 또는 모델이 로드되지 않음

**해결 방법**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### 모델이 표시되지 않음

<strong>문제</strong>: Open WebUI의 드롭다운에 모델이 표시되지 않음

**디버깅 단계**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**해결 방법**: 모델이 올바르게 로드되었는지 확인합니다.
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker 네트워크 문제

<strong>문제</strong>: `host.docker.internal` 이름 확인이 되지 않음

**Windows 해결 방법**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

<strong>대안</strong>: 컴퓨터의 IP 주소를 찾습니다.
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### 성능 문제

**응답이 느림**:
1. 모델이 GPU 가속을 사용하는지 확인합니다. `foundry model ls`
2. 시스템 리소스가 충분한지 확인합니다 (RAM/GPU 메모리)
3. 테스트할 때는 더 작은 모델을 사용해 보세요

**메모리 문제**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## 사용 안내

### 기본 채팅

1. **모델 선택**: 드롭다운에서 선택 (Foundry Local 모델이 표시됩니다)
2. **메시지 입력**: 아래쪽 텍스트 입력란을 사용합니다
3. <strong>보내기</strong>: Enter 키를 누르거나 보내기 버튼을 클릭합니다
4. **응답 보기**: 실시간 스트리밍 응답 확인

### 고급 기능

**파일 업로드**:
1. 클립 아이콘을 클릭합니다
2. 문서 업로드 (PDF, TXT 등)
3. 콘텐츠에 대해 질문합니다
4. 모델이 문서를 분석하고 내용을 바탕으로 응답합니다

**사용자 지정 시스템 프롬프트**:
1. 설정 → 개인 설정
2. 사용자 지정 시스템 프롬프트 설정
3. 일관된 AI 성격을 형성합니다/동작

**대화 관리**:
- **새 채팅**: 새 대화를 시작하려면 "+"를 클릭합니다
- **채팅 기록**: 사이드바에서 이전 대화에 액세스합니다
- <strong>내보내기</strong>: 채팅 기록을 텍스트로 다운로드합니다/JSON

**모델 비교**:
1. 같은 Open WebUI를 여러 브라우저 탭에서 엽니다
2. 각 탭에서 서로 다른 모델을 선택합니다
3. 같은 프롬프트에 대한 응답을 비교합니다

### 통합 패턴

**개발 워크플로**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## 프로덕션 배포

### 보안 설정

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### 다중 사용자 설정

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### 모니터링 및 로깅

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## 정리

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## 다음 단계

### 개선 아이디어

1. **사용자 지정 모델**: Foundry Local에 직접 미세 조정한 모델 추가
2. **API 통합**: Open WebUI 함수로 외부 API에 연결
3. **문서 처리**: 고급 RAG 파이프라인 설정
4. <strong>멀티모달</strong>: 이미지 분석을 위한 비전 모델 구성

### 확장 시 고려 사항

- **로드 밸런싱**: 리버스 프록시 뒤에 여러 Foundry Local 인스턴스 배치
- **모델 라우팅**: 사용 사례별로 서로 다른 모델 사용
- **리소스 관리**: 동시 사용자 지원을 위한 GPU 메모리 최적화
- **백업 전략**: 대화 데이터 및 구성의 정기 백업

## 참고 자료

- [Open WebUI 문서](https://docs.openwebui.com/)
- [Open WebUI GitHub 리포지토리](https://github.com/open-webui/open-webui)
- [Foundry Local 문서](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker 설치 가이드](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->