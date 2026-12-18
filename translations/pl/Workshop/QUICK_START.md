# Skrócony przewodnik po warsztatach

## Wymagania wstępne

### 1. Zainstaluj Foundry Local

Postępuj zgodnie z oficjalnym przewodnikiem instalacji:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Zainstaluj zależności Pythona

W katalogu Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Uruchamianie przykładów z warsztatów

### Sesja 01: Podstawowy czat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Zmienne środowiskowe:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sesja 02: Potok RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Zmienne środowiskowe:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sesja 02: Ewaluacja RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Uwaga**: Wymaga zainstalowania dodatkowych zależności za pomocą `requirements.txt`

### Sesja 03: Testy porównawcze

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Zmienne środowiskowe:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Dane wyjściowe**: JSON z metrykami opóźnienia, przepustowości i czasu do pierwszego tokenu

### Sesja 04: Porównanie modeli

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Zmienne środowiskowe:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sesja 05: Orkiestracja wielu agentów

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Zmienne środowiskowe:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sesja 06: Router modeli

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testuje logikę routingu** z wieloma intencjami (kod, podsumowanie, klasyfikacja)

### Sesja 06: Potok

```bash
python -m session06.models_pipeline
```

**Złożony potok wieloetapowy** z planowaniem, realizacją i udoskonalaniem

## Skrypty

### Eksport raportu z testów porównawczych

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Dane wyjściowe**: Tabela Markdown + metryki JSON

### Wzorce CLI do lintowania Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Cel**: Wykrywanie przestarzałych wzorców CLI w dokumentacji

## Testowanie

### Testy dymne

```bash
cd Workshop
python -m tests.smoke
```

**Testuje**: Podstawowe działanie kluczowych przykładów

## Rozwiązywanie problemów

### Usługa nie działa

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Błędy importu modułów

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Błędy połączenia

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Nie znaleziono modelu

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Informacje o zmiennych środowiskowych

### Podstawowa konfiguracja
| Zmienna | Wartość domyślna | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Różni się | Alias modelu do użycia |
| `FOUNDRY_LOCAL_ENDPOINT` | (puste) | Połącz się z istniejącą usługą zgodną z OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Opcjonalny adres URL lokalnej usługi SDK |
| `SHOW_USAGE` | `0` | Pokazuj statystyki użycia tokenów |
| `RETRY_ON_FAIL` | `1` | Włącz mechanizm ponawiania prób |
| `RETRY_BACKOFF` | `1.0` | Początkowe opóźnienie przed ponowieniem próby (sekundy) |

### Ustawienia sesji
| Zmienna | Wartość domyślna | Opis |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model embeddingowy |
| `RAG_QUESTION` | Zobacz przykład | Pytanie testowe RAG |
| `BENCH_MODELS` | Różni się | Modele rozdzielone przecinkami |
| `BENCH_ROUNDS` | `3` | Liczba iteracji testu porównawczego |
| `BENCH_PROMPT` | Zobacz przykład | Polecenie testu porównawczego |
| `BENCH_STREAM` | `0` | Mierz opóźnienie do pierwszego tokenu |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model głównego agenta |
| `AGENT_MODEL_EDITOR` | Główny | Model agenta-redaktora |
| `SLM_ALIAS` | `qwen3-0.6b` | Mały model językowy |
| `LLM_ALIAS` | `qwen2.5-7b` | Duży model językowy |
| `COMPARE_PROMPT` | Zobacz przykład | Polecenie porównawcze |

## Zalecane modele

### Programowanie i testowanie
- **qwen3-0.6b** - Niewielki model na początek, działający na CPU
- **phi-4-mini** - Równowaga między jakością a szybkością
- **qwen2.5-0.5b** - Bardzo szybki w klasyfikacji
- **qwen3-1.7b** - Większy model z rodziny Qwen 3

### Zastosowania produkcyjne
- **phi-4-mini** - Do ogólnych zastosowań
- **qwen2.5-coder-0.5b** - Generowanie kodu
- **qwen2.5-7b** - Odpowiedzi wysokiej jakości

## Dokumentacja SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK Pythona**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Uzyskiwanie pomocy

1. Sprawdź stan usługi: `foundry server status`
2. Wyświetl dzienniki: sprawdź dzienniki usługi Foundry Local
3. Sprawdź dokumentację SDK: https://github.com/microsoft/Foundry-Local
4. Przejrzyj przykładowy kod: wszystkie przykłady zawierają szczegółowe docstringi

## Następne kroki

1. Ukończ kolejno wszystkie sesje warsztatów
2. Eksperymentuj z różnymi modelami
3. Dostosuj przykłady do swoich zastosowań

---

**Data ostatniej aktualizacji**: 2025-01-08  
**Wersja warsztatów**: Najnowsza  
**SDK**: SDK Foundry Local dla Pythona 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->