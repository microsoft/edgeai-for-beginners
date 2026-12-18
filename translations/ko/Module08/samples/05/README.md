# 세션 5 샘플: 멀티 에이전트 오케스트레이션

이 샘플에서는 Foundry Local의 OpenAI 호환 엔드포인트를 사용한 코디네이터 + 전문가 패턴을 보여 줍니다.

## 실행 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK가 기본 `qwen3-0.6b` 모델을 다운로드하고 로드한 다음 선택적 HTTP 서비스를 시작합니다.

## 문제 해결
- VS Code에서 `import specialists` 가 ...에서 해결되지 않은 것으로 표시되면 `coordinator.py`라면 모듈로 실행하고 인터프리터가 `Module08/.venv`:
	- 실행: `python -m samples.05.agents.coordinator`
	- 인터프리터 선택: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## 참조
- Foundry Local (자세히 알아보기): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI 에이전트 개요: https://learn.microsoft.com/azure/ai-services/agents/overview
- 함수 호출 샘플 (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->