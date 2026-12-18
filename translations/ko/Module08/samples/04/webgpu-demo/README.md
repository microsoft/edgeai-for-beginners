# WebGPU + ONNX Runtime 데모

이 데모에서는 하드웨어 가속을 위해 WebGPU를 사용하여 브라우저에서 직접 AI 모델을 실행하는 방법을 보여줍니다. ONNX Runtime Web을 사용합니다.

## 이 데모에서 확인할 수 있는 기능

- **브라우저 기반 AI**: 브라우저에서 완전히 모델 실행
- **WebGPU 가속**: 사용 가능한 경우 하드웨어 가속 추론
- **개인정보 보호 우선**: 기기 밖으로 데이터가 전송되지 않음
- **설치 불필요**: 호환되는 모든 브라우저에서 작동
- **원활한 대체 실행**: WebGPU를 사용할 수 없으면 CPU로 전환

## 요구 사항

**브라우저 호환성:**
- Chrome/WebGPU가 활성화된 Edge 113 이상
- WebGPU 상태 확인: `chrome://gpu`
- WebGPU 활성화: `chrome://flags/#enable-unsafe-webgpu`

## 데모 실행

### 옵션 1: 로컬 서버 (권장)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### 옵션 2: VS Code Live Server

1. VS Code에 "Live Server" 확장 프로그램 설치
2. 마우스 오른쪽 버튼 클릭 `index.html` → "Open with Live Server"
3. 브라우저에서 데모가 자동으로 열립니다

## 표시되는 내용

1. **WebGPU 감지**: 브라우저 호환성 확인
2. **모델 로드**: MNIST 분류기 다운로드 및 초기화
3. **추론 실행**: 샘플 데이터로 예측 실행
4. **성능 지표**: 로드 시간 및 추론 속도 표시
5. **결과 표시**: 예측 신뢰도 및 원시 출력

## 예상 성능

| 실행 공급자 | 모델 로드 | 추론 | 참고 사항 |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2~5초 | ~10~50ms | 하드웨어 가속 |
| **CPU (WASM)** | ~2~5초 | ~50~200ms | 소프트웨어 대체 실행 |

## 문제 해결

**WebGPU를 사용할 수 없음:**
- Chrome 업데이트/Edge 113 이상
- 다음에서 WebGPU 활성화 `chrome://flags`
- GPU 드라이버가 최신인지 확인
- 데모가 자동으로 CPU로 전환됩니다

**로드 오류:**
- HTTP를 통해 제공하고 있는지 확인 (file:이 아닌지 확인//)
- 모델 다운로드를 위한 네트워크 연결 확인
- CORS가 ONNX 모델을 차단하지 않는지 확인

**성능 문제:**
- WebGPU는 CPU보다 훨씬 빠릅니다
- 모델 다운로드로 인해 첫 실행은 느릴 수 있습니다
- 이후 실행에서는 브라우저 캐시를 사용합니다

## Foundry Local과의 통합

이 WebGPU 데모는 다음 기능을 보여 주며 Foundry Local을 보완합니다:

- **클라이언트 측 추론** 최상의 개인정보 보호를 위해
- **오프라인 기능** 인터넷을 사용할 수 없을 때  
- **엣지 배포** 리소스가 제한된 환경을 위해
- **하이브리드 아키텍처** 로컬 추론과 서버 추론 결합

프로덕션 애플리케이션에서는 다음을 고려하세요:
- 서버 측 추론에 Foundry Local 사용
- 클라이언트 측 전처리에 WebGPU 사용/후처리
- 로컬 추론과 원격 추론 사이에 지능형 라우팅 구현/원격 추론

## 기술 세부 정보

**사용 모델:**
- MNIST 숫자 분류기 (ONNX 형식)
- 입력: 28x28 그레이스케일 이미지
- 출력: 10개 클래스 확률 분포
- 크기: ~500KB (빠른 다운로드)

**ONNX Runtime Web:**
- GPU 가속을 위한 WebGPU 실행 공급자
- CPU 대체 실행을 위한 WASM 실행 공급자
- 자동 최적화 및 그래프 최적화

**브라우저 API:**
- 하드웨어 액세스를 위한 WebGPU
- 백그라운드 처리를 위한 Web Workers (향후 개선 사항)
- 효율적인 계산을 위한 WebAssembly

## 다음 단계

- 사용자 지정 ONNX 모델로 시도
- 실제 이미지 업로드 및 분류 구현
- 대규모 모델을 위한 스트리밍 추론 추가
- 카메라와 통합/마이크 입력

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->