# 세션 6 샘플: 도구로서의 모델

이 샘플은 사용자 프롬프트를 기반으로 모델을 선택하고 Foundry Local의 OpenAI 호환 엔드포인트를 호출하는 최소한의 라우터와 도구 레지스트리를 구현합니다.

## 파일
- `router.py`: 간단한 레지스트리와 휴리스틱 라우팅, 엔드포인트 검색 및 상태 확인.

## 실행 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## 참고 사항
- 라우터는 구성된 각 카탈로그 모델을 로드하고, 해당 변형 ID를 확인하고, 선택적 SDK 웹 서비스를 시작한 다음, 이 ID를 사용해 요청을 라우팅합니다.
- 환경 변수를 통해 구성합니다:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## 참조
- Foundry Local (학습): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- 추론 SDK와 통합: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->