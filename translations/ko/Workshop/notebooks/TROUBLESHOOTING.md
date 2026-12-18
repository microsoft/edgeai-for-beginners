# 워크숍 노트북 - 문제 해결 가이드

## 목차

- [일반적인 문제 및 해결 방법](#common-issues-and-solutions)
- [세션 04 관련 문제](#session-04-specific-issues)
- [세션 05 관련 문제](#session-05-specific-issues)
- [세션 06 관련 문제](#session-06-specific-issues)
- [하드웨어별 문제](#hardware-specific-issues)
- [진단 명령](#diagnostic-commands)
- [도움 받기](#getting-help)

---

## 일반적인 문제 및 해결 방법

### 🔴 CUDA 메모리 부족

**오류 메시지:**
```
CUDA failure 2: out of memory
```

**근본 원인:** 모델을 로드하기에 GPU VRAM이 부족합니다.

**해결 방법:**

#### 옵션 1: CPU 변형 사용 (권장)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### 옵션 2: GPU에서 더 작은 모델 사용
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### 옵션 3: GPU 메모리 비우기
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### 옵션 4: GPU 메모리 늘리기 (가능한 경우)
- 브라우저 탭, 동영상 편집기 또는 기타 GPU 앱을 닫으세요
- Windows 시각 효과를 줄이세요
- 내장 GPU와 전용 GPU가 모두 있다면 전용 GPU를 사용하세요

---

### 🔴 APIConnectionError: 연결 오류

**오류 메시지:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**근본 원인:** Foundry Local 서비스가 실행 중이 아니거나 액세스할 수 없습니다.

**해결 방법:**

#### 1단계: 서비스 상태 확인
```bash
foundry server status
```

#### 2단계: 중지된 경우 서비스 시작
```bash
foundry server start
```

#### 3단계: 엔드포인트 확인
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 4단계: 필요한 모델 로드
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 5단계: 노트북 커널 다시 시작
서비스를 시작하고 모델을 로드한 후 노트북 커널을 다시 시작하고 모든 셀을 다시 실행하세요.

---

### 🔴 카탈로그에서 모델을 찾을 수 없음

**오류 메시지:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**근본 원인:** Foundry Local에서 모델을 다운로드하거나 로드하지 않았습니다.

**해결 방법:**

#### 옵션 1: 모델 다운로드 및 로드
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 옵션 2: 자동 선택 모드 사용
CATALOG를 기본 모델 이름으로 업데이트하세요 (접미사 `-cpu` 없이):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK가 가장 적합한 변형을 자동으로 선택합니다 (CPU, GPU 또는 NPU) 하드웨어에 맞는 변형을 선택합니다.

---

### 🔴 HttpResponseError: 500 - 모델 로드 실패

**오류 메시지:**
```
HttpResponseError: 500 - Failed loading model
```

**근본 원인:** 모델 파일이 손상되었거나 하드웨어와 호환되지 않습니다.

**해결 방법:**

#### 모델 다시 다운로드
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### 다른 변형 사용
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: 모듈을 찾을 수 없음

**오류 메시지:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**근본 원인:** foundry-local-sdk 패키지가 설치되지 않았습니다.

**해결 방법:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 첫 요청이 느림

**증상:** 첫 번째 완료에는 30초 이상 걸리고, 이후 요청은 빠릅니다.

**근본 원인:** 정상적인 동작입니다. 첫 요청에서 서비스가 모델을 메모리에 로드합니다.

**해결 방법:**

#### 모델 미리 로드
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### 서비스를 계속 실행 상태로 유지
```bash
# Start service manually and leave it running
foundry server start
```

---

## 세션 04 관련 문제

### 잘못된 포트 설정

**문제:** 노트북에서 오래되었거나 잘못된 엔드포인트를 사용하고 있습니다.

**해결 방법:**

1. Foundry Local에서 사용하는 엔드포인트를 확인하세요:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. 노트북의 셀 10을 업데이트하세요:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. 커널을 다시 시작하고 셀 6, 8, 10, 12, 16, 20, 22를 다시 실행하세요

---

### 잘못된 모델 선택

**문제:** 노트북에 qwen2.5-1.5b 대신 gpt-oss-20b 또는 qwen2.5-7b가 표시됩니다

**해결 방법:**

1. 노트북 커널 다시 시작 (이전 변수 상태가 지워집니다)
2. 셀 10 다시 실행 (모델 별칭 설정)
3. 셀 12 다시 실행 (설정 표시)
4. **확인:** 셀 12에 다음이 표시되어야 합니다 `LLM Model: qwen2.5-1.5b`

---

### 진단 셀 실행 실패

**문제:** 셀 16에 "❌ Foundry Local 서비스를 찾을 수 없음"이 표시됩니다!"

**해결 방법:**

1. 서비스가 실행 중인지 확인하세요:
```bash
foundry server status
```

2. 엔드포인트를 직접 테스트하세요:
```bash
curl http://localhost:<port>/v1/models
```

3. curl은 작동하지만 노트북은 작동하지 않는 경우:
   - 노트북 커널 다시 시작
   - 셀을 순서대로 다시 실행하세요: 6, 8, 10, 12, 14, 16

4. curl이 실패하는 경우:
   - 서비스 시작: `foundry server start`
   - 모델 로드: `foundry run phi-4-mini` 및 `foundry run qwen2.5-1.5b`

---

### 사전 점검 실패

**문제:** 진단을 통과했는데도 셀 20에 연결 오류가 표시됩니다

**해결 방법:**

1. 모델이 로드되었는지 확인하세요:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. 모델이 없는 경우:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. 모델을 로드한 후 셀 20을 다시 실행하세요

---

### 비교 결과가 None 값으로 표시됨

**문제:** 셀 22가 완료되지만 지연 시간이 None으로 표시됩니다

**해결 방법:**

1. 먼저 사전 점검을 통과했는지 확인하세요 (셀 20)
2. 셀 22를 다시 실행하세요. 첫 요청에서 모델을 예열해야 할 수 있습니다
3. 두 모델이 모두 로드되었는지 확인하세요: `foundry model list`

---

## 세션 05 관련 문제

### 에이전트가 잘못된 모델을 사용함

**문제:** 에이전트가 예상한 모델을 사용하지 않습니다

**해결 방법:**

설정을 확인하세요:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

모델이 올바르지 않으면 커널을 다시 시작하세요.

---

### 메모리 컨텍스트 오버플로

**문제:** 시간이 지날수록 에이전트 응답의 품질이 저하됩니다

**해결 방법:** 이미 자동으로 처리됩니다. 에이전트는 메모리에 최근 메시지 6개만 유지합니다.

---

## 세션 06 관련 문제

### CPU와 GPU 모델 혼동

**문제:** 기본 설정을 사용할 때 CUDA 오류가 발생합니다

**해결 방법:** 이제 기본 설정은 CPU 모델을 사용합니다. CUDA 오류가 표시되는 경우:

1. 기본 CPU 카탈로그를 사용하는지 확인하세요:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. 커널을 다시 시작하고 모든 셀을 다시 실행하세요

---

### 의도 감지가 작동하지 않음

**문제:** 프롬프트가 잘못된 모델로 라우팅됩니다

**해결 방법:**

의도 감지를 테스트하세요:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

패턴을 조정해야 한다면 RULES를 업데이트하세요.

---

## 하드웨어별 문제

### NVIDIA GPU

**GPU 상태 확인:**
```bash
nvidia-smi
```

**일반적인 문제:**
- **드라이버가 오래됨**: NVIDIA 드라이버 업데이트
- **CUDA 버전 불일치**: Foundry Local 재설치
- **GPU 메모리 조각화**: 시스템 다시 시작

### Qualcomm NPU

**NPU 상태 확인:**
```bash
foundry device info
```

**일반적인 문제:**
- **NPU 드라이버가 설치되지 않음**: Qualcomm NPU 드라이버 설치
- **NPU 변형을 사용할 수 없음**: CPU 변형 사용
- **Windows 버전이 너무 오래됨**: 최신 Windows 11로 업데이트

### CPU 전용 시스템

**권장 모델:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**성능 팁:**
- 가장 작은 모델 사용
- 줄이기 max_tokens
- 첫 요청에는 더 여유를 두세요

---

## 진단 명령

### 전체 상태 확인
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Python에서
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## 도움 받기

### 1. 로그 확인
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub 이슈
- 기존 이슈 검색: https://github.com/microsoft/Foundry-Local/issues
- 다음 정보를 포함해 새 이슈를 작성하세요:
  - 오류 메시지 (전체 텍스트)
  - 출력 `foundry server status`
  - 출력 `foundry --version`
  - GPU/NPU 정보 (nvidia-smi 등)
  - 재현 단계

### 3. 문서
- **메인 저장소**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI 참조**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **문제 해결**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## 빠른 해결 방법 체크리스트

문제가 발생하면 다음 순서대로 시도하세요:

- [ ] 서비스가 실행 중인지 확인: `foundry server status`
- [ ] 서비스 다시 시작: `foundry server stop && foundry server start`
- [ ] 모델이 있는지 확인: `foundry model list | grep phi-4-mini`
- [ ] 필요한 모델 로드: `foundry run phi-4-mini`
- [ ] GPU 메모리 확인: `nvidia-smi` (NVIDIA인 경우)
- [ ] CPU를 지원하는 기본 별칭(예: `qwen3-0.6b`을 사용하고 카탈로그가 변형을 선택하도록 합니다
- [ ] 노트북 커널 다시 시작
- [ ] 노트북 출력을 지우고 모든 셀 다시 실행
- [ ] SDK 재설치: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] 시스템 재부팅 (최후의 수단)

---

## 예방 팁

### 모범 사례

1. **항상 서비스를 먼저 확인하세요:**
   ```bash
   foundry server status
   ```

2. **기본적으로 CPU 변형을 사용하세요:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **노트북을 실행하기 전에 모델을 미리 로드하세요:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **서비스를 계속 실행 상태로 유지하세요:**
   - 서비스를 중지하거나/불필요하게 시작하지 마세요
   - 세션 사이에도 백그라운드에서 실행되도록 두세요

5. **리소스 모니터링:**
   - 실행 전에 GPU 메모리를 확인하세요
   - 불필요한 GPU 애플리케이션을 닫으세요
   - 작업 관리자 사용 / nvidia-smi

6. **정기적으로 업데이트:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**마지막 업데이트:** 2025년 10월 8일

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->