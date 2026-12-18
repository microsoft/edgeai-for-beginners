# Przykłady warsztatowe — ściąga

**Ostatnia aktualizacja**: 8 października 2025

---

## 🚀 Szybki start

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Przegląd przykładów

| Sesja | Przykład | Cel | Czas |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Podstawowy czat + przesyłanie strumieniowe | ~30 s |
| 02 | `rag_pipeline.py` | RAG z embeddingami | ~45 s |
| 02 | `rag_eval_ragas.py` | Ocena RAG | ~60 s |
| 03 | `benchmark_oss_models.py` | Testy porównawcze modeli | ~2 min |
| 04 | `model_compare.py` | SLM a LLM | ~45 s |
| 05 | `agents_orchestrator.py` | System wieloagentowy | ~60 s |
| 06 | `models_router.py` | Przekierowywanie według intencji | ~45 s |
| 06 | `models_pipeline.py` | Wieloetapowy potok | ~60 s |

---

## 🛠️ Zmienne środowiskowe

### Niezbędne
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Dotyczące poszczególnych sesji
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Walidacja i testowanie

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Rozwiązywanie problemów

### Błąd połączenia
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Błąd importu
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Nie znaleziono modelu
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Niska wydajność
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Typowe wzorce

### Podstawowy czat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Pobieranie klienta
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Obsługa błędów
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Przesyłanie strumieniowe
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Wybór modelu

| Model | Rozmiar | Najlepsze zastosowanie | Szybkość |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Szybka klasyfikacja | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Szybkie generowanie kodu | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Pisanie kreatywne | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Kodowanie, refaktoryzacja | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Zastosowania ogólne, podsumowania | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Zastosowania ogólne, podsumowania | ⚡⚡ |
| `qwen2.5-7b` | 7B | Złożone rozumowanie | ⚡ |

---

## 🔗 Zasoby

- **Dokumentacja SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Szybka ściąga**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Wskazówki

1. **Buforuj klientów**: `workshop_utils` buforuje je za Ciebie
2. **Używaj mniejszych modeli**: Zacznij od `qwen3-0.6b` do testowania
3. **Włącz statystyki użycia**: Ustaw `SHOW_USAGE=1` aby śledzić liczbę tokenów
4. **Przetwarzanie wsadowe**: Przetwarzaj kolejno wiele promptów
5. **Obniż max_tokens**: Zmniejsza opóźnienie, zapewniając szybkie odpowiedzi

---

## 🎯 Przykładowe przepływy pracy

### Przetestuj wszystko
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Porównaj modele
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Potok RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### System wieloagentowy
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Szybka pomoc**: Uruchom dowolny przykład za pomocą `--help` z katalogu `samples` lub sprawdź docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Wszystkie przykłady zaktualizowano w październiku 2025 r. zgodnie z najlepszymi praktykami Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->