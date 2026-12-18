# 샘플 04: Chainlit을 사용한 프로덕션 채팅 애플리케이션

Microsoft Foundry Local을 사용하여 프로덕션 환경에 적합한 채팅 애플리케이션을 구축하는 다양한 방법을 보여 주는 종합 샘플입니다. 최신 웹 인터페이스, 스트리밍 응답, 최첨단 브라우저 기술을 활용합니다.

## 포함된 항목

- **🚀 Chainlit 채팅 앱** (`app.py`): 스트리밍을 지원하는 프로덕션용 채팅 애플리케이션
- **🌐 WebGPU 데모** (`webgpu-demo/`): 하드웨어 가속을 사용하는 브라우저 기반 AI 추론
- **🎨 Open WebUI 통합** (`open-webui-guide.md`): ChatGPT와 유사한 전문 인터페이스
- **📚 교육용 노트북** (`chainlit_app.ipynb`): 대화형 학습 자료

## 빠른 시작

### 1. Chainlit 채팅 애플리케이션

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

다음 주소에서 열립니다: `http://localhost:8080`

### 2. WebGPU 브라우저 데모

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

다음 주소에서 열립니다: `http://localhost:5173`

### 3. Open WebUI 설정

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

다음 주소에서 열립니다: `http://localhost:3000`

## 아키텍처 패턴

### 로컬과 클라우드 선택 매트릭스

| 시나리오 | 권장 사항 | 이유 |
|----------|----------------|--------|
| **개인 정보에 민감한 데이터** | 🏠 로컬 (Foundry) | 데이터가 기기 밖으로 나가지 않음 |
| **복잡한 추론** | ☁️ 클라우드 (Azure OpenAI) | 더 큰 모델에 액세스 가능 |
| **실시간 채팅** | 🏠 로컬 (Foundry) | 지연 시간이 짧고 응답이 빠름 |
| **문서 분석** | 🔄 하이브리드 | 추출은 로컬에서, 분석은 클라우드에서 수행 |
| **코드 생성** | 🏠 로컬 (Foundry) | 개인 정보 보호 + 특화 모델 |
| **조사 작업** | ☁️ 클라우드 (Azure OpenAI) | 광범위한 지식 기반 필요 |

### 기술 비교

| 기술 | 사용 사례 | 장점 | 단점 |
|------------|----------|------|------|
| **Chainlit** | Python 개발자, 신속한 프로토타이핑 | 간편한 설정, 스트리밍 지원 | Python만 지원 |
| **WebGPU** | 최대 개인 정보 보호, 오프라인 시나리오 | 브라우저에 내장되어 서버가 필요 없음 | 모델 크기 제한 |
| **Open WebUI** | 프로덕션 배포, 팀 | 전문적인 UI, 사용자 관리 | Docker 필요 |

## 사전 요구 사항

- **Foundry Local**: 설치 및 실행 중 ([다운로드](https://aka.ms/foundry-local-installer))
- **Python**: 가상 환경에서 3.11~3.13
- **Chainlit**: 2.12.0, 다음에서 설치 `Module08/requirements.txt`
- <strong>모델</strong>: 다음과 같은 호환되는 로컬 모델 `qwen3-0.6b`
- <strong>브라우저</strong>: Chrome/데모용 WebGPU를 지원하는 Edge
- **Docker**: Open WebUI용 (선택 사항)

## 설치 및 설정

### 1. Python 환경 설정

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local 설정

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## 샘플 애플리케이션

### Chainlit 채팅 애플리케이션

**기능:**
- 🚀 **실시간 스트리밍**: 토큰이 생성되는 대로 표시됩니다
- 🛡️ **강력한 오류 처리**: 원활한 성능 저하 및 복구
- 🎨 **최신 UI**: 즉시 사용할 수 있는 전문적인 채팅 인터페이스
- 🔧 **유연한 구성**: 환경 변수 및 자동 검색
- 📱 **반응형 디자인**: 데스크톱 및 모바일 기기에서 작동

**빠른 시작:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU 브라우저 데모

**기능:**
- 🌐 **브라우저 내장 AI**: 서버가 필요 없으며 브라우저에서 모두 실행
- ⚡ **WebGPU 가속**: 사용 가능한 경우 하드웨어 가속
- 🔒 **최대 개인 정보 보호**: 데이터가 기기 밖으로 나가지 않음
- 🎯 **설치 불필요**: 호환되는 모든 브라우저에서 작동
- 🔄 **원활한 대체 처리**: WebGPU를 사용할 수 없으면 CPU로 대체

**실행:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI 통합

**기능:**
- 🎨 **ChatGPT와 유사한 인터페이스**: 전문적이고 익숙한 UI
- 👥 **다중 사용자 지원**: 사용자 계정 및 대화 기록
- 📁 **파일 처리**: 문서 업로드 및 분석
- 🔄 **모델 전환**: 서로 다른 모델 간에 쉽게 전환
- 🐳 **Docker 배포**: 프로덕션에 적합한 컨테이너화 설정

**빠른 설정:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## 구성 참조

### 환경 변수

| 변수 | 설명 | 기본값 | 예시 |
|----------|-------------|---------|----------|
| `MODEL` | 사용할 모델 별칭 | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local 엔드포인트 | 자동 검색 | `http://localhost:<port>` |
| `API_KEY` | API 키 (로컬에서는 선택 사항) | `""` | `your-api-key` |

## 문제 해결

### 일반적인 문제

**Chainlit 애플리케이션:**

1. **서비스를 사용할 수 없음:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **포트 충돌:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python 환경 문제:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU 데모:**

1. **WebGPU가 지원되지 않음:**
   - Chrome으로 업데이트/Edge 113 이상
   - WebGPU 사용 설정: `chrome://flags/#enable-unsafe-webgpu`
   - GPU 상태 확인: `chrome://gpu`
   - 데모는 자동으로 CPU로 전환됩니다

2. **모델 로딩 오류:**
   - 모델을 다운로드하려면 인터넷 연결을 확인하세요
   - 브라우저 콘솔에서 CORS 오류를 확인하세요
   - HTTP를 통해 제공되는지 확인하세요 (file:이 아님//)

**Open WebUI:**

1. **연결 거부됨:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **모델이 표시되지 않음:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### 유효성 검사 체크리스트

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## 고급 사용법

### 성능 최적화

**Chainlit:**
- 체감 성능을 높이려면 스트리밍을 사용하세요
- 높은 동시 접속을 지원하도록 연결 풀링을 구현하세요
- 반복되는 쿼리에 대한 모델 응답을 캐시하세요
- 대화 기록이 길어질 때 메모리 사용량을 모니터링하세요

**WebGPU:**
- 개인 정보 보호와 속도를 극대화하려면 WebGPU를 사용하세요
- 더 작은 모델을 위해 모델 양자화를 구현하세요
- 백그라운드 처리를 위해 Web Worker를 사용하세요
- 컴파일된 모델을 브라우저 저장소에 캐시하세요

**Open WebUI:**
- 대화 기록을 저장할 영구 볼륨을 사용하세요
- Docker 컨테이너의 리소스 제한을 구성하세요
- 사용자 데이터 백업 전략을 구현하세요
- SSL 종료를 위한 리버스 프록시를 설정하세요

### 통합 패턴

**하이브리드 로컬/클라우드:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**멀티모달 파이프라인:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## 프로덕션 배포

### 보안 고려 사항

- **API 키**: 환경 변수를 사용하고 코드에 직접 입력하지 마세요
- <strong>네트워크</strong>: 프로덕션에서는 HTTPS를 사용하고 팀 액세스에는 VPN 사용을 고려하세요
- **액세스 제어**: Open WebUI에 인증을 구현하세요
- **데이터 개인 정보 보호**: 어떤 데이터가 로컬에 남고 어떤 데이터가 클라우드로 전송되는지 확인하세요
- <strong>업데이트</strong>: Foundry Local과 컨테이너를 최신 상태로 유지하세요

### 모니터링 및 유지 관리

- **상태 확인**: 엔드포인트 모니터링을 구현하세요
- <strong>로깅</strong>: 모든 구성 요소의 로그를 중앙 집중화하세요
- <strong>메트릭</strong>: 응답 시간, 오류율, 리소스 사용량을 추적하세요
- <strong>백업</strong>: 대화 데이터와 구성의 정기 백업

## 참고 자료 및 리소스

### 문서
- [Chainlit 문서](https://docs.chainlit.io/) - 프레임워크 전체 가이드
- [Foundry Local 문서](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft 공식 문서
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU 통합
- [Open WebUI 문서](https://docs.openwebui.com/) - 고급 구성

### 샘플 파일
- [`app.py`](../../../../../Module08/samples/04/app.py) - 프로덕션용 Chainlit 애플리케이션
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - 교육용 노트북
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - 브라우저 기반 AI 추론
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI 전체 설정

### 관련 샘플
- [세션 4 문서](../../04.CuttingEdgeModels.md) - 세션 전체 가이드
- [Foundry Local 샘플](https://github.com/microsoft/foundry-local/tree/main/samples) - 공식 샘플

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->