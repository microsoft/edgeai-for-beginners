# Notatniki warsztatowe — przewodnik szybkiego startu

## Spis treści

- [Wymagania wstępne](#prerequisites)
- [Konfiguracja początkowa](#initial-setup)
- [Sesja 04: porównanie modeli](#session-04-model-comparison)
- [Sesja 05: orkiestrator wieloagentowy](#session-05-multi-agent-orchestrator)
- [Sesja 06: routing modeli oparty na intencjach](#session-06-intent-based-model-routing)
- [Zmienne środowiskowe](#environment-variables)
- [Typowe polecenia](#common-commands)

---

## Wymagania wstępne

### 1. Zainstaluj Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Weryfikacja instalacji:**
```bash
foundry --version
```

### 2. Zainstaluj zależności Pythona

```bash
cd Workshop
pip install -r requirements.txt
```

Możesz też zainstalować je pojedynczo:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Konfiguracja początkowa

### Uruchom usługę Foundry Local

**Wymagane przed uruchomieniem dowolnego notatnika:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Oczekiwany wynik:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Pobierz i załaduj modele

Notatniki domyślnie korzystają z następujących modeli:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Weryfikacja konfiguracji

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sesja 04: porównanie modeli

### Cel
Porównanie wydajności między małymi modelami językowymi (SLM) a dużymi modelami językowymi (LLM).

### Szybka konfiguracja

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Uruchamianie notatnika

1. **Otwórz** `session04_model_compare.ipynb` w VS Code lub Jupyter
2. **Uruchom ponownie jądro** (Jądro → Uruchom ponownie jądro)
3. **Uruchom wszystkie komórki** po kolei

### Kluczowe ustawienia

**Modele domyślne:**
- **SLM:** `phi-4-mini` (~4 GB RAM, szybszy)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, zoptymalizowany pod kątem pamięci)

**Zmienne środowiskowe (opcjonalne):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Oczekiwany wynik

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Dostosowywanie

**Użyj innych modeli:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Niestandardowy prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Lista kontrolna weryfikacji

- [ ] Komórka 12 wyświetla prawidłowe modele (phi-4-mini, qwen2.5-1.5b)
- [ ] Komórka 12 wyświetla prawidłowy punkt końcowy (port <port>)
- [ ] Diagnostyka w komórce 16 kończy się powodzeniem (✅ Usługa działa)
- [ ] Kontrola przed uruchomieniem w komórce 20 kończy się powodzeniem (oba modele są OK)
- [ ] Porównanie w komórce 22 kończy się i wyświetla wartości opóźnień
- [ ] Weryfikacja w komórce 24 wyświetla 🎉 WSZYSTKIE KONTROLE ZAKOŃCZONE POMYŚLNIE!

### Szacowany czas
- **Pierwsze uruchomienie:** 5–10 minut (łącznie z pobieraniem modeli)
- **Kolejne uruchomienia:** 1–2 minuty

---

## Sesja 05: orkiestrator wieloagentowy

### Cel
Prezentacja współpracy wielu agentów z użyciem Foundry Local SDK — agenci współdziałają, aby tworzyć dopracowane wyniki.

### Szybka konfiguracja

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Uruchamianie notatnika

1. **Otwórz** `session05_agents_orchestrator.ipynb`
2. **Uruchom ponownie jądro**
3. **Uruchom wszystkie komórki** po kolei

### Kluczowe ustawienia

**Konfiguracja domyślna (Ten sam model dla obu agentów):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Konfiguracja zaawansowana (Różne modele):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architektura

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Oczekiwany wynik

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Rozszerzenia

**Dodaj więcej agentów:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Testowanie wsadowe:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Szacowany czas
- **Pierwsze uruchomienie:** 3–5 minut
- **Kolejne uruchomienia:** 1–2 minuty na pytanie

---

## Sesja 06: routing modeli oparty na intencjach

### Cel
Inteligentne kierowanie promptów do wyspecjalizowanych modeli na podstawie wykrytej intencji.

### Szybka konfiguracja

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Uwaga:** Sesja 06 domyślnie korzysta z modeli CPU, aby zapewnić maksymalną zgodność.

### Uruchamianie notatnika

1. **Otwórz** `session06_models_router.ipynb`
2. **Uruchom ponownie jądro**
3. **Uruchom wszystkie komórki** po kolei

### Kluczowe ustawienia

**Katalog domyślny (Modele CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatywa (Modele GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Wykrywanie intencji

Router wykorzystuje wzorce regex do wykrywania intencji:

| Intencja | Przykładowe wzorce | Kierowanie do |
|--------|-----------------|-----------|
| `code` | „refactor”, „implement function” | phi-3.5-mini |
| `classification` | „categorize”, „classify this” | qwen2.5-0.5b |
| `summarize` | „summarize”, „tl;dr” | qwen3-0.6b |
| `general` | Wszystko inne | qwen3-0.6b |

### Oczekiwany wynik

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Dostosowywanie

**Dodaj niestandardową intencję:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Włącz śledzenie tokenów:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Przełączanie na modele GPU

Jeśli masz co najmniej 8 GB pamięci VRAM:

1. W **komórce #6**, zakomentuj katalog CPU
2. Usuń komentarz z katalogu GPU
3. Załaduj modele GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Uruchom ponownie jądro i ponownie uruchom notatnik

### Szacowany czas
- **Pierwsze uruchomienie:** 5–10 minut (ładowanie modeli)
- **Kolejne uruchomienia:** 30–60 sekund na test

---

## Zmienne środowiskowe

### Konfiguracja globalna

Ustaw przed uruchomieniem Jupyter/VS Code:

**Windows (Wiersz polecenia):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Konfiguracja w notatniku

Ustaw na początku dowolnego notatnika:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Typowe polecenia

### Zarządzanie usługą

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Zarządzanie modelami

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Testowanie punktów końcowych

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Polecenia diagnostyczne

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Najlepsze praktyki

### Przed uruchomieniem dowolnego notatnika

1. **Sprawdź, czy usługa działa:**
   ```bash
   foundry server status
   ```

2. **Sprawdź, czy modele są załadowane:**
   ```bash
   foundry model list
   ```

3. **Uruchom ponownie jądro notatnika** jeśli uruchamiasz ponownie

4. **Wyczyść wszystkie wyniki** aby uzyskać czysty przebieg

### Zarządzanie zasobami

1. **Domyślnie używaj modeli CPU** dla zapewnienia zgodności
2. **Przełącz się na modele GPU** tylko jeśli masz co najmniej 8 GB pamięci VRAM
3. **Zamknij inne aplikacje korzystające z GPU** przed uruchomieniem
4. **Pozostaw usługę uruchomioną** między sesjami notatnika
5. **Monitoruj wykorzystanie zasobów** za pomocą Menedżera zadań / nvidia-smi

### Rozwiązywanie problemów

1. **Zawsze najpierw sprawdź usługę** przed debugowaniem kodu
2. **Uruchom ponownie jądro** jeśli widzisz nieaktualną konfigurację
3. **Ponownie uruchom komórki diagnostyczne** po każdej zmianie
4. **Sprawdź nazwy modeli** czy są zgodne z załadowanymi modelami
5. **Sprawdź port punktu końcowego** czy jest zgodny ze stanem usługi

---

## Szybki przegląd: aliasy modeli

### Popularne modele

| Alias | Rozmiar | Najlepsze zastosowanie | RAM/VRAM | Warianty |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Ogólny czat, streszczanie | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Generowanie i refaktoryzacja kodu | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Zadania ogólne, wydajność | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Szybki, niewielkie zużycie zasobów | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klasyfikacja, minimalne zużycie zasobów | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Nazewnictwo wariantów

- **Nazwa podstawowa** (np. `phi-4-mini`): automatycznie wybiera najlepszy wariant dla danego sprzętu
- **`-cpu`**: Zoptymalizowany pod CPU, działa wszędzie
- **`-cuda-gpu`**: Zoptymalizowany pod procesory graficzne NVIDIA, wymaga co najmniej 8 GB pamięci VRAM
- **`-npu`**: Zoptymalizowany pod NPU Qualcomm, wymaga sterowników NPU

**Zalecenie:** Używaj nazw podstawowych (bez sufiksu) i pozwól Foundry Local automatycznie wybrać najlepszy wariant.

---

## Oznaki powodzenia

Konfiguracja jest gotowa, gdy widzisz:

✅ `foundry server status` wyświetla stan „running”
✅ `foundry model list` wyświetla wymagane modele
✅ Usługa jest dostępna pod prawidłowym punktem końcowym
✅ Kontrola kondycji zwraca 200 OK
✅ Komórki diagnostyczne notatnika przechodzą pomyślnie
✅ Brak błędów połączenia w wynikach

---

## Uzyskiwanie pomocy

### Dokumentacja
- **Główne repozytorium**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentacja CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Rozwiązywanie problemów**: Zobacz `troubleshooting.md` w tym katalogu

### Zgłoszenia GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Ostatnia aktualizacja:** 8 października 2025
**Wersja:** Notatniki warsztatowe 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->