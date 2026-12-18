# Visual Studio Code용 AI Toolkit - 엣지 AI 개발 가이드

## 소개

엣지 AI 개발에서 Visual Studio Code용 AI Toolkit을 사용하는 종합 가이드에 오신 것을 환영합니다. 인공지능이 중앙 집중식 클라우드 컴퓨팅에서 분산형 엣지 디바이스로 이동함에 따라 개발자는 리소스 제약부터 오프라인 작동 요구 사항까지 엣지 배포의 고유한 과제를 처리할 수 있는 강력하고 통합된 도구가 필요합니다.

Visual Studio Code용 AI Toolkit은 엣지 디바이스에서 효율적으로 실행되는 AI 애플리케이션을 구축, 테스트 및 최적화하도록 특별히 설계된 완전한 개발 환경을 제공하여 이러한 격차를 해소합니다. IoT 센서, 모바일 디바이스, 임베디드 시스템 또는 엣지 서버용으로 개발하든, 익숙한 VS Code 환경에서 전체 개발 워크플로를 간소화할 수 있습니다.

이 가이드에서는 초기 모델 선택부터 프로덕션 배포까지 엣지 AI 프로젝트에서 AI Toolkit을 활용하기 위한 필수 개념, 도구 및 모범 사례를 안내합니다.

## 개요

Visual Studio Code용 AI Toolkit은 에이전트 개발과 AI 애플리케이션 제작을 간소화하는 강력한 확장입니다. 이 툴킷은 Microsoft Foundry Models, Anthropic, OpenAI, Google 등의 공급자가 제공하는 AI 모델을 탐색, 평가 및 배포하는 포괄적인 기능을 제공하며 ONNX와 Ollama를 사용한 로컬 모델 실행도 지원합니다.

AI Toolkit의 차별점은 전체 AI 개발 수명 주기를 포괄적으로 지원한다는 점입니다. 한 가지 측면에 집중하는 기존 AI 개발 도구와 달리, AI Toolkit은 모델 검색, 실험, 에이전트 개발, 평가 및 배포를 모두 익숙한 VS Code 환경에서 처리하는 통합 환경을 제공합니다.

이 플랫폼은 프롬프트 생성, 빠른 시작, 원활한 MCP (모델 컨텍스트 프로토콜) 도구 통합, 폭넓은 평가 기능 등을 통해 신속한 프로토타이핑과 프로덕션 배포를 지원하도록 특별히 설계되었습니다. 엣지 AI 개발에서는 전체 개발 워크플로를 VS Code에서 유지하면서 엣지 배포 시나리오에 맞는 AI 애플리케이션을 효율적으로 개발, 테스트 및 최적화할 수 있습니다.

## 학습 목표

이 가이드를 마치면 다음을 수행할 수 있습니다.

### 핵심 역량
- **설치 및 구성** 엣지 AI 개발 워크플로를 위한 Visual Studio Code용 AI Toolkit
- **탐색 및 활용** 모델 카탈로그, 플레이그라운드, 에이전트 빌더를 포함한 AI Toolkit 인터페이스
- **선택 및 평가** 성능과 리소스 제약을 기준으로 엣지 배포에 적합한 AI 모델
- **변환 및 최적화** 엣지 디바이스를 위한 ONNX 형식과 양자화 기법을 사용한 모델

### 엣지 AI 개발 기술
- **설계 및 구현** 통합 개발 환경을 사용한 엣지 AI 애플리케이션
- **모델 테스트 수행** 로컬 추론 및 리소스 모니터링을 사용해 엣지와 유사한 조건에서
- **생성 및 사용자 지정** 엣지 배포 시나리오에 최적화된 AI 에이전트
- **모델 성능 평가** 엣지 컴퓨팅과 관련된 지표 사용 (지연 시간, 메모리 사용량, 정확도)

### 최적화 및 배포
- **양자화 및 가지치기 적용** 허용 가능한 성능을 유지하면서 모델 크기를 줄이는 기법
- **모델 최적화** CPU, GPU, NPU 가속을 포함한 특정 엣지 하드웨어 플랫폼에 맞게
- **모범 사례 구현** 리소스 관리 및 대체 전략을 포함한 엣지 AI 개발 모범 사례
- **모델 및 애플리케이션 준비** 엣지 디바이스에 프로덕션 배포할 수 있도록

### 고급 엣지 AI 개념
- **엣지 AI 프레임워크와 통합** ONNX Runtime, Windows ML, TensorFlow Lite 포함
- **다중 모델 아키텍처 구현** 엣지 환경을 위한 연합 학습 시나리오
- **일반적인 엣지 AI 문제 해결** 메모리 제약, 추론 속도, 하드웨어 호환성 포함
- **모니터링 및 로깅 전략 설계** 프로덕션 환경의 엣지 AI 애플리케이션을 위한

### 실제 적용
- **엔드투엔드 엣지 AI 솔루션 구축** 모델 선택부터 배포까지
- **역량 입증** 엣지 특화 개발 워크플로 및 최적화 기법
- **학습한 개념 적용** IoT, 모바일, 임베디드 애플리케이션을 비롯한 실제 엣지 AI 사용 사례에
- **평가 및 비교** 다양한 엣지 AI 배포 전략과 그 장단점

## 엣지 AI 개발을 위한 주요 기능

### 1. 모델 카탈로그 및 검색
- **다중 공급자 지원**: Microsoft Foundry Models, Anthropic, OpenAI, Google 및 기타 공급자의 AI 모델을 찾아보고 이용
- **로컬 모델 통합**: 엣지 배포를 위한 ONNX 및 Ollama 모델을 쉽게 검색
- **Microsoft Foundry Models**: Foundry 프로젝트 엔드포인트와 API 키 또는 Microsoft Entra 인증을 사용해 배포된 모델에 연결
- **모델 비교**: 엣지 디바이스 제약에 가장 적합한 균형을 찾기 위해 모델을 나란히 비교

### 2. 대화형 플레이그라운드
- **대화형 테스트 환경**: 통제된 환경에서 모델 기능을 빠르게 실험
- **멀티모달 지원**: 엣지 시나리오에서 일반적인 이미지, 텍스트 및 기타 입력으로 테스트
- **실시간 실험**: 모델 응답 및 성능에 대한 즉각적인 피드백
- **매개 변수 최적화**: 엣지 배포 요구 사항에 맞게 모델 매개 변수 미세 조정

### 3. 프롬프트 (에이전트) 빌더
- **자연어 생성**: 자연어 설명을 사용해 시작 프롬프트 생성
- **반복적 개선**: 모델 응답 및 성능에 따라 프롬프트 개선
- **작업 분해**: 프롬프트 체이닝과 구조화된 출력으로 복잡한 작업 분할
- **변수 지원**: 동적인 에이전트 동작을 위해 프롬프트에서 변수 사용
- **프로덕션 코드 생성**: 신속한 앱 개발을 위한 프로덕션 준비 코드 생성

### 4. 대량 실행 및 평가
- **다중 모델 테스트**: 선택한 여러 모델에서 여러 프롬프트를 동시에 실행
- **대규모 효율적 테스트**: 다양한 입력 및 구성을 효율적으로 테스트
- **사용자 지정 테스트 사례**: 기능 검증을 위해 테스트 사례로 에이전트 실행
- **성능 비교**: 서로 다른 모델 및 구성의 결과 비교

### 데이터 세트를 사용한 모델 평가
- **표준 지표**: 기본 제공 평가기를 사용해 AI 모델 테스트 (F1 점수, 관련성, 유사성, 일관성)
- **사용자 지정 평가기**: 특정 사용 사례에 맞는 자체 평가 지표 생성
- **데이터 세트 통합**: 포괄적인 데이터 세트로 모델 테스트
- **성능 측정**: 엣지 배포 결정을 위한 모델 성능 정량화

### 6. 미세 조정 기능
- **모델 사용자 지정**: 특정 사용 사례 및 도메인에 맞게 모델 사용자 지정
- **특수 목적에 맞춘 조정**: 특수 도메인 및 요구 사항에 맞게 모델 조정
- **엣지 최적화**: 엣지 배포 제약에 맞춰 모델 미세 조정
- **도메인별 학습**: 특정 엣지 사용 사례에 맞춘 모델 생성

### 7. MCP 도구 통합
- **외부 도구 연결**: Model Context Protocol 서버를 통해 에이전트를 외부 도구에 연결
- **실제 작업**: 에이전트가 데이터베이스를 쿼리하고, API에 액세스하거나, 사용자 지정 논리를 실행하도록 지원
- **기존 MCP 서버**: 다음 프로토콜의 도구 사용 (stdio) 또는 HTTP (서버 전송 이벤트) 프로토콜
- **사용자 지정 MCP 개발**: 에이전트 빌더에서 테스트를 포함해 새 MCP 서버를 구축하고 스캐폴딩

### 8. 에이전트 개발 및 테스트
- **함수 호출 지원**: 에이전트가 외부 함수를 동적으로 호출하도록 지원
- **실시간 통합 테스트**: 실시간 실행 및 도구 사용으로 통합 테스트
- **에이전트 버전 관리**: 평가 결과 비교 기능을 갖춘 에이전트 버전 관리
- **디버깅 및 추적**: 에이전트 개발을 위한 로컬 추적 및 디버깅 기능

## 엣지 AI 개발 워크플로

### 1단계: 모델 검색 및 선택
1. **모델 카탈로그 탐색**: 모델 카탈로그에서 엣지 배포에 적합한 모델 찾기
2. **성능 비교**: 크기, 정확도, 추론 속도를 기준으로 모델 평가
3. **로컬 테스트**: 엣지에 배포하기 전에 Ollama 또는 ONNX 모델을 사용해 로컬 테스트
4. **리소스 요구 사항 평가**: 대상 엣지 디바이스에 필요한 메모리 및 연산 리소스 파악

### 2단계: 모델 최적화
1. **ONNX로 변환**: 엣지 호환성을 위해 선택한 모델을 ONNX 형식으로 변환
2. **양자화 적용**: INT8 또는 INT4 양자화를 통해 모델 크기 축소
3. **하드웨어 최적화**: 대상 엣지 하드웨어에 맞게 최적화 (ARM, x86, 특수 가속기)
4. **성능 검증**: 최적화된 모델이 허용 가능한 정확도를 유지하는지 검증

### 3단계: 애플리케이션 개발
1. **에이전트 설계**: 에이전트 빌더를 사용해 엣지에 최적화된 AI 에이전트 생성
2. **프롬프트 엔지니어링**: 더 작은 엣지 모델에서 효과적으로 작동하는 프롬프트 개발
3. **통합 테스트**: 시뮬레이션된 엣지 환경에서 에이전트 테스트
4. **코드 생성**: 엣지 배포에 최적화된 프로덕션 코드 생성

### 4단계: 평가 및 테스트
1. **일괄 평가**: 최적의 엣지 설정을 찾기 위해 여러 구성을 테스트
2. **성능 프로파일링**: 추론 속도, 메모리 사용량 및 정확도 분석
3. **엣지 시뮬레이션**: 대상 엣지 배포 환경과 유사한 조건에서 테스트
4. **부하 테스트**: 다양한 부하 조건에서 성능 평가

### 5단계: 배포 준비
1. **최종 최적화**: 테스트 결과를 바탕으로 최종 최적화 적용
2. **배포 패키징**: 엣지 배포를 위해 모델 및 코드 패키징
3. <strong>문서화</strong>: 배포 요구 사항 및 구성을 문서화
4. **모니터링 설정**: 엣지 배포를 위한 모니터링 및 로깅 준비

## 엣지 AI 개발 대상 사용자

### 엣지 AI 개발자
- AI 기반 엣지 디바이스 및 IoT 솔루션을 구축하는 애플리케이션 개발자
- 리소스가 제한된 디바이스에 AI 기능을 통합하는 임베디드 시스템 개발자
- 스마트폰과 태블릿용 온디바이스 AI 애플리케이션을 개발하는 모바일 개발자

### 엣지 AI 엔지니어
- 엣지 배포를 위해 모델을 최적화하고 추론 파이프라인을 관리하는 AI 엔지니어
- 분산형 엣지 인프라 전반에 AI 모델을 배포하고 관리하는 DevOps 엔지니어
- 엣지 하드웨어 제약에 맞게 AI 워크로드를 최적화하는 성능 엔지니어

### 연구자 및 교육자
- 엣지 컴퓨팅을 위한 효율적인 모델과 알고리즘을 개발하는 AI 연구자
- 엣지 AI 개념을 가르치고 최적화 기법을 시연하는 교육자
- 엣지 AI 배포의 과제와 해결책을 배우는 학생

## 엣지 AI 사용 사례

### 스마트 IoT 디바이스
- **실시간 이미지 인식**: IoT 카메라 및 센서에 컴퓨터 비전 모델 배포
- **음성 처리**: 스마트 스피커에서 음성 인식 및 자연어 처리 구현
- **예측 유지 관리**: 산업용 엣지 디바이스에서 이상 감지 모델 실행
- **환경 모니터링**: 환경 애플리케이션을 위한 센서 데이터 분석 모델 배포

### 모바일 및 임베디드 애플리케이션
- **온디바이스 번역**: 오프라인으로 작동하는 언어 번역 모델 구현
- **증강 현실**: AR 애플리케이션을 위한 실시간 객체 인식 및 추적 배포
- **건강 모니터링**: 웨어러블 디바이스 및 의료 장비에서 건강 분석 모델 실행
- **자율 시스템**: 드론, 로봇 및 차량을 위한 의사 결정 모델 구현

### 엣지 컴퓨팅 인프라
- **엣지 데이터 센터**: 저지연 애플리케이션을 위해 엣지 데이터 센터에 AI 모델 배포
- **CDN 통합**: 콘텐츠 전송 네트워크에 AI 처리 기능 통합
- **5G 엣지**: AI 기반 애플리케이션을 위해 5G 엣지 컴퓨팅 활용
- **포그 컴퓨팅**: 포그 컴퓨팅 환경에서 AI 처리 구현

## 설치 및 설정

### 확장 설치
Visual Studio Code Marketplace에서 AI Toolkit 확장을 직접 설치합니다.

**확장 ID**: `ms-windows-ai-studio.windows-ai-studio`

**설치 방법**:
1. **VS Code Marketplace**: 확장 보기에서 "AI Toolkit" 검색
2. <strong>명령줄</strong>: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **직접 설치**: 다음에서 다운로드 [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### 엣지 AI 개발 사전 요구 사항
- **Visual Studio Code**: 최신 버전 권장
- **Python 환경**: 필수 AI 라이브러리가 포함된 Python 3.8 이상
- **ONNX Runtime** (선택 사항): ONNX 모델 추론용
- **Ollama** (선택 사항): 로컬 모델 제공용
- **하드웨어 가속 도구**: CUDA, OpenVINO 또는 플랫폼별 가속기

### 초기 구성
1. **확장 활성화**: VS Code를 열고 활동 표시줄에 AI Toolkit이 표시되는지 확인
2. **모델 공급자 설정**: Microsoft Foundry Models, OpenAI, Anthropic 또는 다른 모델 공급자에 대한 액세스 구성
3. **로컬 환경**: Python 환경을 설정하고 필수 패키지 설치
4. **하드웨어 가속**: GPU 구성/사용 가능한 경우 NPU 가속
5. **MCP 통합**: 필요한 경우 Model Context Protocol 서버 설정

### 최초 설정 체크리스트
- [ ] AI Toolkit 확장이 설치되고 활성화됨
- [ ] 모델 카탈로그에 액세스할 수 있고 모델을 검색할 수 있음
- [ ] 모델 테스트를 위한 플레이그라운드가 작동함
- [ ] 프롬프트 개발을 위한 에이전트 빌더에 액세스할 수 있음
- [ ] 로컬 개발 환경이 구성됨
- [ ] 하드웨어 가속 (사용 가능한 경우) 올바르게 구성됨

## AI Toolkit 시작하기

### 빠른 시작 가이드

이 가이드에서는 Microsoft Foundry Models를 권장 클라우드 모델 경로로 사용합니다. GitHub Models는 2026년 7월 30일에 서비스가 종료되었으므로 플레이그라운드, 카탈로그 및 추론 API를 더 이상 사용할 수 없습니다. 대신 Foundry 프로젝트 엔드포인트와 API 키 또는 Microsoft Entra 인증을 사용하세요.

1. <strong>설치</strong>: 다음을 따르세요 [설치 가이드](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) 디바이스에 AI Toolkit을 설정하려면
2. **모델 검색**: 확장 트리 보기에서 선택합니다 **카탈로그 > 모델** 사용 가능한 모델을 살펴보려면
3. **Foundry에 연결**: 채팅 보기에서 선택합니다 **언어 모델 관리**, 선택 **모델 추가** > **Azure**, 마이그레이션 가이드에 설명된 대로 Foundry 프로젝트 엔드포인트와 API 키를 입력합니다.
4. **플레이그라운드 테스트**: 모델 카드에서 선택합니다 **플레이그라운드에서 사용해 보기** 모델 기능 실험을 시작하려면

Foundry 프로젝트 엔드포인트와 OpenAI 호환 리소스 엔드포인트는 서로 다른 URL입니다. 프로젝트 엔드포인트의 형식은 다음과 같습니다 `https://<resource>.services.ai.azure.com/api/projects/<project>` Foundry 프로젝트 SDK에서 사용됩니다. 반면 OpenAI SDK는 다음에 연결합니다 `https://<resource>.openai.azure.com/openai/v1/`.

예를 들어 Foundry 프로젝트 SDK는 Microsoft Entra 인증을 사용할 수 있습니다.

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

OpenAI SDK를 직접 사용하는 애플리케이션에서는 `model` 을 배포 이름으로 설정합니다. 다음을 설정합니다 `AZURE_INFERENCE_CREDENTIAL` 를 Foundry API 키로 설정하거나, 대신 Microsoft Entra 토큰 공급자를 사용합니다.

**배포 검토 정책:** 이 검토에서는 2026년 12월 12일부터 최소 8개월의 운영 자금이 확보되어야 합니다. 공식 수명 주기 정보에 따라 2027년 8월 12일 이전에 사용 중단되지 않는 것으로 확인된 정확한 GA Microsoft Foundry 모델/버전/제품/지역에만 배포하세요. 최신 [Microsoft Foundry 모델 사용 중단 일정](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 및 [지역별 가용성](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)을 확인하세요. 기준일 이후의 사용 중단 날짜만으로 더 늦은 사용 중단 날짜가 보장되는 것은 아닙니다. 자료를 통해 필요한 운영 기간을 입증할 수 없다면 배포를 자리 표시자로 남겨 두고 규정을 준수한다고 주장하지 마세요.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

이 방식은 익숙한 OpenAI SDK 워크플로를 유지합니다. 리소스 엔드포인트는 Foundry 리소스를 식별하고, 환경 변수는 키를 제공하며, `model` 은 배포 이름을 지정합니다. 마이그레이션에 대한 자세한 내용은 다음을 참조하세요. [GitHub Models에서 Microsoft Foundry Models로 마이그레이션](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Microsoft Foundry SDK 시작하기](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)및 [OpenAI SDK로 마이그레이션](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### 단계별 엣지 AI 개발

#### 1단계: 모델 탐색 및 선택
1. VS Code 활동 표시줄에서 AI Toolkit 보기를 엽니다
2. 모델 카탈로그에서 엣지 배포에 적합한 모델을 찾아봅니다
3. 공급자별로 필터링합니다 (Microsoft Foundry Models, ONNX, Ollama) 하고 엣지 요구 사항에 맞는 모델을 선택합니다
4. 을 사용하여 **플레이그라운드에서 사용해 보기** 모델 기능을 즉시 테스트합니다

#### 2단계: 에이전트 개발
1. 을 사용하여 **프롬프트 (에이전트) 빌더** 에서 엣지에 최적화된 AI 에이전트를 만듭니다
2. 자연어 설명을 사용해 시작 프롬프트를 생성합니다
3. 모델 응답을 바탕으로 프롬프트를 반복하고 개선합니다
4. MCP 도구를 통합하여 에이전트 기능을 향상합니다

#### 3단계: 테스트 및 평가
1. 을 사용하여 **대량 실행** 에서 선택한 여러 모델에 걸쳐 다수의 프롬프트를 테스트합니다
2. 테스트 사례로 에이전트를 실행해 기능을 검증합니다
3. 기본 제공 또는 사용자 지정 메트릭으로 정확도와 성능을 평가합니다
4. 서로 다른 모델과 구성을 비교합니다

#### 4단계: 미세 조정 및 최적화
1. 특정 엣지 사용 사례에 맞게 모델을 사용자 지정합니다
2. 도메인별 미세 조정을 적용합니다
3. 엣지 배포 제약에 맞게 최적화합니다
4. 서로 다른 에이전트 구성을 버전 관리하고 비교합니다

#### 5단계: 배포 준비
1. 에이전트 빌더를 사용해 프로덕션에 바로 사용할 수 있는 코드를 생성합니다
2. 프로덕션 사용을 위한 MCP 서버 연결을 설정합니다
3. 엣지 디바이스용 배포 패키지를 준비합니다
4. 모니터링 및 평가 메트릭을 구성합니다

## AI Toolkit 샘플 

샘플 사용해 보기
다음 [AI Toolkit 샘플](https://github.com/Azure-Samples/AI_Toolkit_Samples) 은 개발자와 연구자가 AI 솔루션을 효과적으로 탐색하고 구현할 수 있도록 설계되었습니다. 

샘플에는 다음이 포함됩니다.

샘플 코드: 모델 학습, 배포 또는 애플리케이션 통합 등 AI 기능을 보여 주는 사전 구축된 예제입니다.
문서: AI Toolkit 기능과 사용 방법을 이해하는 데 도움이 되는 가이드와 자습서입니다.
사전 요구 사항

- Visual Studio Code
- Visual Studio Code용 AI Toolkit
- Microsoft Foundry 프로젝트 엔드포인트
- Foundry API 키 또는 Microsoft Entra 인증
- Foundry Local

## 엣지 AI 개발 모범 사례

### 모델 선택
- **크기 제약**: 대상 디바이스의 메모리 한도에 맞는 모델을 선택합니다
- **추론 속도**: 실시간 애플리케이션에는 추론 속도가 빠른 모델을 우선적으로 선택합니다
- **정확도 절충**: 모델 정확도와 리소스 제약 사이에서 균형을 맞춥니다
- **형식 호환성**: 엣지 배포에는 ONNX 또는 하드웨어 최적화 형식을 우선적으로 사용합니다

### 최적화 기법
- <strong>양자화</strong>: INT8 또는 INT4 양자화를 사용해 모델 크기를 줄이고 속도를 높입니다
- <strong>가지치기</strong>: 불필요한 모델 매개변수를 제거해 계산 요구 사항을 줄입니다
- **지식 증류**: 더 큰 모델의 성능을 유지하면서 크기는 더 작은 모델을 만듭니다
- **하드웨어 가속**: 사용 가능한 경우 NPU, GPU 또는 특수 가속기를 활용합니다

### 개발 워크플로
- **반복 테스트**: 개발 중에 엣지와 유사한 조건에서 자주 테스트합니다
- **성능 모니터링**: 리소스 사용량과 추론 속도를 지속적으로 모니터링합니다
- **버전 관리**: 모델 버전과 최적화 설정을 추적합니다
- <strong>문서화</strong>: 모든 최적화 결정과 성능 절충 사항을 문서화합니다

### 배포 고려 사항
- **리소스 모니터링**: 프로덕션 환경에서 메모리, CPU 및 전력 사용량을 모니터링합니다
- **대체 전략**: 모델 오류에 대비한 대체 메커니즘을 구현합니다
- **업데이트 메커니즘**: 모델 업데이트와 버전 관리를 계획합니다
- <strong>보안</strong>: 엣지 AI 애플리케이션에 적절한 보안 조치를 구현합니다

## 엣지 AI 프레임워크와의 통합

### ONNX Runtime
- **크로스 플랫폼 배포**: 다양한 엣지 플랫폼에 ONNX 모델을 배포합니다
- **하드웨어 최적화**: ONNX Runtime의 하드웨어별 최적화를 활용합니다
- **모바일 지원**: 스마트폰 및 태블릿 애플리케이션에 ONNX Runtime Mobile을 사용합니다
- **IoT 통합**: ONNX Runtime의 경량 배포판을 사용해 IoT 디바이스에 배포합니다

### Windows ML
- **Windows 디바이스**: Windows 기반 엣지 디바이스와 PC에 맞게 최적화합니다
- **NPU 가속**: Windows 디바이스의 신경망 처리 장치를 활용합니다
- **DirectML**: Windows 플랫폼에서 GPU 가속을 위해 DirectML을 사용합니다
- **UWP 통합**: 유니버설 Windows 플랫폼 애플리케이션과 통합합니다

### TensorFlow Lite
- **모바일 최적화**: 모바일 및 임베디드 디바이스에 TensorFlow Lite 모델을 배포합니다
- **하드웨어 대리자**: 가속을 위해 특수 하드웨어 대리자를 사용합니다
- <strong>마이크로컨트롤러</strong>: TensorFlow Lite Micro를 사용해 마이크로컨트롤러에 배포합니다
- **크로스 플랫폼 지원**: Android, iOS 및 임베디드 Linux 시스템에 배포합니다

### Azure IoT Edge
- **클라우드-엣지 하이브리드**: 클라우드 학습과 엣지 추론을 결합합니다
- **모듈 배포**: AI 모델을 IoT Edge 모듈로 배포합니다
- **디바이스 관리**: 엣지 디바이스와 모델 업데이트를 원격으로 관리합니다
- **원격 분석**: 엣지 배포에서 성능 데이터와 모델 메트릭을 수집합니다

## 고급 엣지 AI 시나리오

### 다중 모델 배포
- **모델 앙상블**: 정확도 또는 중복성을 높이기 위해 여러 모델을 배포합니다
- **A/B 테스트**: 엣지 디바이스에서 여러 모델을 동시에 테스트합니다
- **동적 선택**: 현재 디바이스 상태에 따라 모델을 선택합니다
- **리소스 공유**: 배포된 여러 모델에서 리소스 사용을 최적화합니다

### 연합 학습
- **분산 학습**: 여러 엣지 디바이스에서 모델을 학습합니다
- **개인 정보 보호**: 학습 데이터는 로컬에 보관하면서 모델 개선 사항을 공유합니다
- **협업 학습**: 디바이스가 공동의 경험을 통해 학습하도록 합니다
- **엣지-클라우드 조정**: 엣지 디바이스와 클라우드 인프라 간의 학습을 조정합니다

### 실시간 처리
- **스트림 처리**: 엣지 디바이스에서 연속 데이터 스트림을 처리합니다
- **저지연 추론**: 추론 지연 시간을 최소화하도록 최적화합니다
- **일괄 처리**: 엣지 디바이스에서 데이터 일괄 처리를 효율적으로 수행합니다
- **적응형 처리**: 현재 디바이스 성능에 따라 처리를 조정합니다

## 엣지 AI 개발 문제 해결

### 일반적인 문제
- **메모리 제약**: 대상 디바이스의 메모리에 비해 모델이 너무 큽니다
- **추론 속도**: 실시간 요구 사항에 비해 모델 추론이 너무 느립니다
- **정확도 저하**: 최적화로 인해 모델 정확도가 허용할 수 없을 만큼 낮아집니다
- **하드웨어 호환성**: 모델이 대상 하드웨어와 호환되지 않습니다

### 디버깅 전략
- **성능 프로파일링**: AI Toolkit의 추적 기능을 사용해 병목 현상을 식별합니다
- **리소스 모니터링**: 개발 중 메모리와 CPU 사용량을 모니터링합니다
- **점진적 테스트**: 문제를 분리해 파악할 수 있도록 최적화를 단계별로 테스트합니다
- **하드웨어 시뮬레이션**: 개발 도구를 사용해 대상 하드웨어를 시뮬레이션합니다

### 최적화 솔루션
- **추가 양자화**: 더 공격적인 양자화 기법을 적용합니다
- **모델 아키텍처**: 엣지에 최적화된 다른 모델 아키텍처를 고려합니다
- **전처리 최적화**: 엣지 제약에 맞게 데이터 전처리를 최적화합니다
- **추론 최적화**: 하드웨어별 추론 최적화를 사용합니다

## 리소스 및 다음 단계

### 공식 문서
- [AI Toolkit 개발자 문서](https://aka.ms/AIToolkit/doc)
- [설치 및 설정 가이드](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [VS Code 지능형 앱 문서](https://code.visualstudio.com/docs/intelligentapps)
- [GitHub Models에서 Microsoft Foundry Models로 마이그레이션](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Microsoft Foundry Models 엔드포인트](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Microsoft Foundry 모델 사용 중단 일정](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Azure AI Inference SDK에서 OpenAI SDK로 마이그레이션](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Microsoft Foundry SDK 시작하기](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) 문서](https://modelcontextprotocol.io/)

### 커뮤니티 및 지원
- [AI Toolkit GitHub 리포지토리](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub 문제 및 기능 요청](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord 커뮤니티](https://aka.ms/azureaifoundry/discord)
- [VS Code 확장 마켓플레이스](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### 기술 리소스
- [ONNX Runtime 문서](https://onnxruntime.ai/)
- [Ollama 문서](https://ollama.ai/)
- [Windows ML 문서](https://docs.microsoft.com/en-us/windows/ai/)
- [Azure AI Foundry 문서](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### 학습 과정
- [엣지 AI 기초 과정](../Module01/README.md)
- [소형 언어 모델 가이드](../Module02/README.md)
- [엣지 배포 전략](../Module03/README.md)
- [Windows 엣지 AI 개발](./windowdeveloper.md)

### 추가 리소스
- **리포지토리 통계**: 별 1.8천 개 이상, 포크 150개 이상, 기여자 18명 이상
- <strong>라이선스</strong>: MIT 라이선스
- <strong>보안</strong>: Microsoft 보안 정책이 적용됩니다
- **원격 분석**: VS Code 원격 분석 설정을 따릅니다

## 결론

Visual Studio Code용 AI Toolkit은 현대적인 AI 개발을 위한 포괄적인 플랫폼으로, 특히 엣지 AI 애플리케이션에 유용한 간소화된 에이전트 개발 기능을 제공합니다. Microsoft Foundry Models, Anthropic, OpenAI, Google과 같은 공급자의 모델을 지원하는 모델 카탈로그와 ONNX 및 Ollama를 통한 로컬 실행 기능을 결합해, 다양한 엣지 배포 시나리오에 필요한 유연성을 제공합니다.

이 툴킷의 강점은 모델 검색과 플레이그라운드에서의 실험부터 Prompt Builder를 사용한 정교한 에이전트 개발, 포괄적인 평가 기능, 원활한 MCP 도구 통합에 이르기까지 모든 것을 통합한 접근 방식에 있습니다. 엣지 AI 개발자는 이를 통해 엣지에 배포하기 전에 AI 에이전트를 빠르게 프로토타이핑하고 테스트할 수 있으며, 리소스가 제한된 환경에 맞춰 신속하게 반복하고 최적화할 수 있습니다.

엣지 AI 개발의 주요 장점은 다음과 같습니다.
- **신속한 실험**: 엣지 배포를 결정하기 전에 모델과 에이전트를 빠르게 테스트합니다
- **다중 공급자 유연성**: 다양한 출처의 모델에 액세스해 최적의 엣지 솔루션을 찾습니다
- **로컬 개발**: 오프라인 및 개인정보 보호형 개발을 위해 ONNX와 Ollama로 테스트합니다
- **프로덕션 준비**: 프로덕션에 바로 사용할 수 있는 코드를 생성하고 MCP를 통해 외부 도구와 통합합니다
- **포괄적인 평가**: 기본 제공 및 사용자 지정 메트릭을 사용해 엣지 AI 성능을 검증합니다

AI가 엣지 배포 시나리오로 계속 이동함에 따라 AI Toolkit for VS Code는 리소스가 제한된 환경을 위한 지능형 애플리케이션을 구축하고 테스트하며 최적화하는 데 필요한 개발 환경과 워크플로를 제공합니다. IoT 솔루션, 모바일 AI 애플리케이션 또는 임베디드 지능형 시스템을 개발하는 경우에도 이 툴킷의 포괄적인 기능과 통합 워크플로를 통해 엣지 AI 개발 수명 주기 전체를 지원받을 수 있습니다.

지속적인 개발과 활발한 커뮤니티를 바탕으로 (GitHub 별 1.8천 개 이상)을 보유한 AI Toolkit은 AI 개발 도구의 최전선에서 계속 발전하며, 엣지 배포 시나리오를 위한 최신 AI 개발자의 요구 사항을 충족합니다.

[다음: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->