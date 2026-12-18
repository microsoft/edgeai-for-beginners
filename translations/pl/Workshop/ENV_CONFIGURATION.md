# Przewodnik po konfiguracji środowiska

## Omówienie

Przykłady Workshop korzystają ze zmiennych środowiskowych do konfiguracji, które są zebrane w pliku `.env` znajdującym się w katalogu głównym repozytorium. Umożliwia to łatwe dostosowywanie bez modyfikowania kodu.

## Szybki start

### 1. Sprawdź wymagania wstępne

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Skonfiguruj środowisko

Plik `.env` jest już skonfigurowany z rozsądnymi wartościami domyślnymi. Większość użytkowników nie musi niczego zmieniać.

**Opcjonalnie**: przejrzyj ustawienia i dostosuj je:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Zastosuj konfigurację

**W przypadku skryptów w Pythonie:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**W przypadku notebooków:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Informacje o zmiennych środowiskowych

### Podstawowa konfiguracja

| Zmienna | Wartość domyślna | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Domyślny model dla przykładów |
| `FOUNDRY_LOCAL_ENDPOINT` | (puste) | Połącz się z istniejącą usługą zgodną z OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Opcjonalny adres URL powiązania lokalnej usługi internetowej SDK |
| `PYTHONPATH` | Ścieżki Workshop | Ścieżka wyszukiwania modułów Pythona |

**Kiedy ustawić FOUNDRY_LOCAL_ENDPOINT:**
- Zdalne wystąpienie Foundry Local
- W przypadku hostów innych niż loopback używaj protokołu HTTPS; HTTP jest dozwolony tylko dla localhost lub adresu IP loopback.

**Przykład:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Zmienne dotyczące poszczególnych sesji

#### Sesja 02: potok RAG
| Zmienna | Wartość domyślna | Przeznaczenie |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model osadzania |
| `RAG_QUESTION` | Wstępnie skonfigurowane | Pytanie testowe |

#### Sesja 03: testy porównawcze
| Zmienna | Wartość domyślna | Przeznaczenie |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modele do porównania |
| `BENCH_ROUNDS` | `3` | Liczba iteracji na model |
| `BENCH_PROMPT` | Wstępnie skonfigurowane | Prompt testowy |
| `BENCH_STREAM` | `0` | Mierz opóźnienie do wygenerowania pierwszego tokenu |

#### Sesja 04: porównanie modeli
| Zmienna | Wartość domyślna | Przeznaczenie |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Mały model językowy |
| `LLM_ALIAS` | `qwen2.5-7b` | Duży model językowy |
| `COMPARE_PROMPT` | Wstępnie skonfigurowane | Prompt porównawczy |
| `COMPARE_RETRIES` | `2` | Liczba ponownych prób |

#### Sesja 05: orkiestracja wielu agentów
| Zmienna | Wartość domyślna | Przeznaczenie |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model agenta badawczego |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model agenta-redaktora |
| `AGENT_QUESTION` | Wstępnie skonfigurowane | Pytanie testowe |

### Konfiguracja niezawodności

| Zmienna | Wartość domyślna | Przeznaczenie |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Wyświetlaj zużycie tokenów |
| `RETRY_ON_FAIL` | `1` | Włącz logikę ponawiania prób |
| `RETRY_BACKOFF` | `1.0` | Opóźnienie między ponownymi próbami (sekundy) |

## Typowe konfiguracje

### Konfiguracja deweloperska (Szybkie iteracje)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Konfiguracja produkcyjna (Nacisk na jakość)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Konfiguracja testów porównawczych
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Specjalizacja wielu agentów
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Zdalne środowisko deweloperskie
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Polecane modele

### Według zastosowania

**Zastosowanie ogólne:**
- `phi-4-mini` - Zrównoważona jakość i szybkość

**Szybkie odpowiedzi:**
- `qwen2.5-0.5b` - Bardzo szybki, dobrze sprawdza się w klasyfikacji
- `phi-4-mini` - Szybki i zapewniający dobrą jakość

**Wysoka jakość:**
- `qwen2.5-7b` - Najlepsza jakość, większe zużycie zasobów
- `phi-4-mini` - Dobra jakość przy mniejszym zużyciu zasobów

**Generowanie kodu:**
- `qwen2.5-coder-0.5b` - Wyspecjalizowany w generowaniu kodu
- `phi-4-mini` - Model ogólnego przeznaczenia do programowania

### Według dostępnych zasobów

**Niewielkie zasoby (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Średnie zasoby (8–16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Duże zasoby (16 GB lub więcej RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Konfiguracja zaawansowana

### Niestandardowe punkty końcowe

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperatura i próbkowanie (Zastąp w kodzie)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Hybrydowa konfiguracja Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Przykłady dotyczące chmury Azure korzystają z ogólnie dostępnego interfejsu API Foundry Models v1 pod adresem
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nie jest wymagane ustawienie `api-version` .
Zobacz [cykl życia interfejsu API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Rozwiązywanie problemów

### Zmienne środowiskowe nie zostały wczytane

**Objawy:**
- Skrypty używają niewłaściwych modeli
- Błędy połączenia
- Zmienne nie są rozpoznawane

**Rozwiązania:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Problemy z połączeniem z usługą

**Objawy:**
- Błędy „Odmowa połączenia”
- „Usługa jest niedostępna”
- Błędy przekroczenia limitu czasu

**Rozwiązania:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Nie znaleziono modelu

**Objawy:**
- Błędy „Nie znaleziono modelu”
- „Alias nie jest rozpoznawany”

**Rozwiązania:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Błędy importu

**Objawy:**
- Błędy „Nie znaleziono modułu”

**Rozwiązania:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Testowanie konfiguracji

### Sprawdź wczytywanie środowiska

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Przetestuj połączenie z Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Najlepsze praktyki w zakresie bezpieczeństwa

### 1. Nigdy nie zatwierdzaj sekretów w repozytorium

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Używaj oddzielnych plików .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Regularnie zmieniaj klucze API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Używaj konfiguracji dostosowanej do środowiska

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Dokumentacja SDK

- **Główne repozytorium**: https://github.com/microsoft/Foundry-Local
- **SDK Pythona**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentacja API**: Sprawdź repozytorium SDK, aby uzyskać najnowsze informacje

## Dodatkowe materiały

- `QUICK_START.md` - Przewodnik dla początkujących
- `Workshop/samples/*/README.md` - Przewodniki dotyczące poszczególnych przykładów

---

**Ostatnia aktualizacja**: 2025-01-08  
**Wersja**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->