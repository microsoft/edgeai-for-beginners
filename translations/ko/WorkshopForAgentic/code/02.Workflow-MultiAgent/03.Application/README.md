# 팟캐스트 애플리케이션

AI 에이전트를 사용하여 팟캐스트 스크립트를 생성하는 콘솔 애플리케이션입니다.

## 사용법

```bash
python podcast_app.py
```

## 워크플로우

1. <strong>환영</strong> - 애플리케이션이 사용자에게 인사합니다
2. **주제 입력** - 사용자가 팟캐스트 주제를 제공합니다
3. **검색 에이전트** - 관련 정보를 검색합니다
4. **대본 생성 에이전트** - 팟캐스트 대본을 작성합니다
5. <strong>검토</strong> - 사용자가 검토하고 승인/대본을 거부
6. <strong>저장</strong> - 승인된 대본이 저장됩니다 `podcast.txt`

## 요구 사항

- Python 3.11+ 및 다음 파일에 명시된 패키지 `code/Installations/requirements.txt`
- 워크숍 README에 설명된 Ollama 모델 및 환경 구성

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->