# 워크숍 스크립트

이 디렉터리에는 워크숍 자료 전반의 품질과 일관성을 유지하는 데 사용하는 자동화 및 지원 스크립트가 있습니다.

## 목차

| 파일 | 용도 |
|------|---------|
| `lint_markdown_cli.py` | 더 이상 사용되지 않는 Foundry Local CLI 명령 패턴을 차단하도록 Markdown 코드 펜스를 검사합니다. |
| `export_benchmark_markdown.py` | 여러 모델의 지연 시간을 벤치마크하고 Markdown 및 JSON 보고서를 생성합니다. |

## 1. Markdown CLI 패턴 린터

`lint_markdown_cli.py` 모든 번역 외 `.md` 파일에서 허용되지 않는 Foundry Local CLI 패턴을 검사합니다 **펜스로 둘러싸인 코드 블록 안에 있는** (``` ... ```)정보 제공 목적의 설명문에서는 과거 맥락을 위해 더 이상 사용되지 않는 명령을 언급할 수 있습니다.

### 더 이상 사용되지 않는 패턴 (코드 펜스 안에서 차단)

린터는 더 이상 사용되지 않는 CLI 패턴을 차단합니다. 대신 최신 대안을 사용하세요.

### 필수 대체 항목
| 더 이상 사용되지 않음 | 대신 사용 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | 벤치마크 스크립트 및 시스템 도구 (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### 종료 코드
| 코드 | 의미 |
|------|---------|
| 0 | 위반 사항이 감지되지 않음 |
| 1 | 더 이상 사용되지 않는 패턴이 하나 이상 발견됨 |

### 로컬에서 실행
저장소 루트에서 (권장):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-Commit 훅 (선택 사항)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
이 설정은 더 이상 사용되지 않는 패턴이 포함된 커밋을 차단합니다.

### CI 통합
GitHub Actions 워크플로가 (`.github/workflows/markdown-cli-lint.yml`) 모든 푸시와 풀 리퀘스트에서 린터를 실행합니다 `main` 및 `Reactor` 브랜치. 병합 전에 실패한 작업을 수정해야 합니다.

### 더 이상 사용되지 않는 패턴 추가
1. 열기 `lint_markdown_cli.py`.
2. 튜플을 추가합니다 `(regex, suggestion)` 에 `DEPRECATED` 목록. 원시 문자열을 사용하고 적절한 경우 `\b` 단어 경계를 포함하세요.
3. 감지 여부를 확인하려면 린터를 로컬에서 실행합니다.
4. 커밋하고 푸시하면 CI에서 새 규칙을 적용합니다.

추가 예시:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### 설명 목적의 언급 허용
펜스로 둘러싸인 코드 블록만 검사하므로, 설명문에서 더 이상 사용되지 않는 명령을 안전하게 서술할 수 있습니다. 대비를 위해 펜스 안에 명령을 <em>반드시</em> 표시해야 한다면, 펜스 블록을 추가하되 **삼중 백틱은 사용하지 마세요** 예를 들어 (들여쓰기하거나 인용하세요) 또는 의사 코드 형식으로 바꾸세요.

### 특정 파일 건너뛰기 (고급)
필요한 경우 레거시 예제를 저장소 외부의 별도 파일에 넣거나, 작성 중에는 확장자를 다르게 지정하세요. 번역된 사본을 의도적으로 건너뛰는 처리는 자동으로 적용됩니다 (다음 문자열이 포함된 경로에 `translations`).

### 문제 해결
| 문제 | 원인 | 해결 방법 |
|-------|-------|-----------|
| 수정한 줄에 린터가 플래그를 표시함 | 정규식의 범위가 너무 넓음 | 단어 경계를 추가해 패턴의 범위를 좁히세요 (`\b`) 또는 앵커를 사용하세요 |
| CI는 실패하지만 로컬에서는 통과함 | Python 버전이 다르거나 변경 사항이 커밋되지 않음 | 로컬에서 다시 실행하고, 작업 트리가 깨끗한지 확인한 다음, 워크플로의 Python 버전을 확인하세요 (3.11) |
| 일시적으로 우회해야 함 | 긴급 핫픽스 | 즉시 수정 사항을 적용하세요. 임시 브랜치를 사용하고 후속 PR을 만드는 것도 고려하세요 (우회 스위치를 추가하지 마세요) |

### 근거
문서를 다음 항목과 일치하게 유지하면 <em>현재</em> 안정된 CLI 인터페이스를 유지하여 워크숍 진행의 마찰과 학습자의 혼란을 줄이고, 변경되는 CLI 하위 명령 대신 관리되는 Python 스크립트를 통해 성능 측정을 통합할 수 있습니다.

---
워크숍 품질 도구 체인의 일부로 관리됩니다. 개선 사항을 제안하려면 (예: 자동 수정 제안 또는 HTML 보고서 생성), 이슈를 열거나 PR을 제출하세요.

## 2. 샘플 유효성 검사 스크립트

`validate_samples.py` 모든 Python 샘플 파일의 구문, 가져오기 및 모범 사례 준수 여부를 검사합니다.

### 사용법
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### 검사 항목
- ✅ Python 구문 유효성
- ✅ 필수 가져오기 항목 존재 여부
- ✅ 오류 처리 구현 (상세 모드)
- ✅ 타입 힌트 사용 (상세 모드)
- ✅ 함수 독스트링 (상세 모드)
- ✅ SDK 참조 링크 (상세 모드)

### 환경 변수
- `SKIP_IMPORT_CHECK=1` - 가져오기 검사 건너뛰기
- `SKIP_SYNTAX_CHECK=1` - 구문 검사 건너뛰기

### 종료 코드
- `0` - 모든 샘플이 유효성 검사를 통과함
- `1` - 하나 이상의 샘플이 실패함

## 3. 샘플 테스트 실행기

`test_samples.py` 모든 샘플에서 스모크 테스트를 실행해 오류 없이 작동하는지 확인합니다.

### 사용법
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### 사전 요구 사항
- Foundry Local 서비스 실행 중: `foundry server start`
- 모델 로드됨: `foundry run phi-4-mini`
- 종속성 설치됨: `pip install -r requirements.txt`

### 테스트 항목
- ✅ 샘플이 런타임 오류 없이 실행됨
- ✅ 필수 출력이 생성됨
- ✅ 실패 시 적절한 오류 처리
- ✅ 성능 (실행 시간)

### 환경 변수
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - 테스트에 사용할 모델
- `TEST_TIMEOUT=30` - 샘플별 제한 시간(초)

### 예상되는 실패
일부 테스트는 선택적 종속성이 설치되지 않은 경우 실패할 수 있습니다 (예: `ragas`, `sentence-transformers`). 다음 명령으로 설치하세요:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### 종료 코드
- `0` - 모든 테스트 통과
- `1` - 하나 이상의 테스트 실패

## 4. 벤치마크 Markdown 내보내기 도구

스크립트: `export_benchmark_markdown.py`

모델 집합에 대한 재현 가능한 성능 표를 생성합니다.

### 사용법
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### 출력
| 파일 | 설명 |
|------|-------------|
| `benchmark_report.md` | Markdown 표 (평균, p95, 토큰/초, 선택적으로 첫 토큰까지의 시간) |
| `benchmark_report.json` | 비교 및 기록용 원시 메트릭 배열 |

### 옵션
| 플래그 | 설명 | 기본값 |
|------|-------------|---------|
| `--models` | 쉼표로 구분된 모델 별칭 | (필수) |
| `--prompt` | 각 라운드에서 사용하는 프롬프트 | (필수) |
| `--rounds` | 모델별 라운드 수 | 3 |
| `--output` | Markdown 출력 파일 | `benchmark_report.md` |
| `--json` | JSON 출력 파일 | `benchmark_report.json` |
| `--fail-on-empty` | 모든 벤치마크가 실패하면 0이 아닌 종료 코드 | 끔 |

환경 변수 `BENCH_STREAM=1` 첫 토큰 지연 시간 측정을 추가합니다.

### 참고
- 다음을 재사용합니다 `workshop_utils` 일관된 모델 초기화 및 캐싱을 위해.
- 다른 작업 디렉터리에서 실행하면 스크립트는 다음 항목을 찾기 위해 대체 경로를 시도합니다 `workshop_utils`.
- GPU 비교를 위해 한 번 실행한 다음, CLI 설정에서 가속을 활성화하고 다시 실행한 뒤 JSON을 비교하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->