# Sesja 1: Pierwsze kroki z Foundry Local

## Streszczenie

Dowiedz się, jak instalować, konfigurować i uruchamiać pierwsze modele AI za pomocą Microsoft Foundry Local. Ta praktyczna sesja zawiera instrukcje krok po kroku dotyczące wnioskowania lokalnego — od instalacji po tworzenie pierwszej aplikacji czatu z wykorzystaniem modeli takich jak Phi-4, Qwen i DeepSeek.

**Stan wydania:** Foundry Local to produkt ogólnie dostępny (GA), ale bieżący pakiet Python SDK
jest sklasyfikowany w PyPI jako Alpha, a CLI ma status Preview. Ten warsztat
korzysta w przykładach z bieżącego pakietu SDK; sprawdź [stan pakietu](https://pypi.org/project/foundry-local-sdk/)
oraz [cykl życia CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
przed użyciem tych interfejsów w środowisku produkcyjnym.

## Cele nauki

Po zakończeniu tej sesji będziesz umieć:

- **Instalacja i konfiguracja**: Skonfigurować Foundry Local i prawidłowo zweryfikować instalację
- **Opanowanie obsługi CLI**: Korzystać z interfejsu CLI Foundry Local do zarządzania modelami i ich wdrażania
- **Uruchomienie pierwszego modelu**: Pomyślnie wdrożyć lokalny model AI i nawiązać z nim interakcję
- **Tworzenie aplikacji czatu**: Utworzyć podstawową aplikację czatu za pomocą Python SDK Foundry Local
- **Zrozumienie lokalnej AI**: Poznać podstawy wnioskowania lokalnego i zarządzania modelami

## Wymagania wstępne

### Wymagania systemowe

- **Windows**: Windows 11 (22H2 lub nowszy) LUB **macOS**: macOS 11+ (ograniczona obsługa)
- **Pamięć RAM**: Minimum 8 GB, zalecane 16 GB lub więcej
- **Pamięć masowa**: Ponad 10 GB wolnego miejsca na modele
- **Python**: Zainstalowana wersja 3.11 lub nowsza
- **Uprawnienia administratora**: Uprawnienia administratora wymagane do instalacji

### Środowisko programistyczne

- Visual Studio Code z rozszerzeniem Python (zalecane)
- Dostęp do wiersza poleceń (PowerShell w systemie Windows, Terminal w systemie macOS)
- Git do klonowania repozytoriów (opcjonalnie)

## Przebieg warsztatu (30 minut)

### Krok 1: Instalacja Foundry Local (5 minut)

#### Instalacja w systemie Windows

Zainstaluj Foundry Local za pomocą menedżera pakietów systemu Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatywnie: pobierz bezpośrednio z [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalacja w systemie macOS (Ograniczona obsługa)

> [!NOTE]
> Obsługa systemu macOS jest obecnie w wersji Preview. Najnowsze informacje o dostępności znajdziesz w oficjalnej dokumentacji.

Jeśli jest dostępna, zainstaluj za pomocą Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternatywa dla użytkowników macOS:**
- Użyj maszyny wirtualnej z systemem Windows 11 (Parallels/UTM) i wykonaj kroki dotyczące systemu Windows
- Uruchom w kontenerze, jeśli jest dostępny, i skonfiguruj go `FOUNDRY_LOCAL_ENDPOINT`

### Krok 2: Weryfikacja instalacji (3 minuty)

Po instalacji uruchom ponownie terminal i sprawdź, czy Foundry Local działa:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Oczekiwany wynik powinien zawierać informacje o wersji i dostępnych poleceniach.

### Krok 3: Konfiguracja środowiska Python (5 minut)

Utwórz dedykowane środowisko Python na potrzeby tego warsztatu:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Krok 4: Uruchomienie pierwszego modelu (7 minut)

Uruchommy teraz lokalnie nasz pierwszy model AI!

#### Zacznij od Phi-4 Mini (Pierwszy zalecany model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> To polecenie pobiera model (przy pierwszym użyciu) i automatycznie uruchamia usługę Foundry Local.

#### Sprawdź, co jest uruchomione

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Wypróbuj inne modele

Gdy phi-4-mini będzie działać, poeksperymentuj z innymi modelami:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Krok 5: Tworzenie pierwszej aplikacji czatu (10 minut)

Utwórzmy teraz aplikację Python korzystającą z uruchomionych przed chwilą modeli.

#### Utwórz skrypt czatu

Utwórz nowy plik o nazwie `my_first_chat.py` (lub użyj udostępnionego przykładu):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Powiązane przykłady**: Więcej zaawansowanych zastosowań opisano w:
>
> - **Przykład Python**: `Workshop/samples/session01/chat_bootstrap.py` - Zawiera odpowiedzi strumieniowe i obsługę błędów
> - **Notatnik Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktywna wersja ze szczegółowymi objaśnieniami

#### Przetestuj aplikację czatu

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatywnie: użyj bezpośrednio udostępnionych przykładów

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Możesz też zapoznać się z interaktywnym notatnikiem
Otwórz notatniki/notebooks/session01_chat_bootstrap.ipynb w VS Code

Wypróbuj te przykładowe rozmowy:

- „Czym jest Microsoft Foundry Local?”
- „Wymień 3 korzyści z lokalnego uruchamiania modeli AI”
- „Pomóż mi zrozumieć AI na urządzeniach brzegowych”

## Co udało Ci się osiągnąć

Gratulacje! Udało Ci się:

1. ✅ **Zainstalować Foundry Local** i sprawdzić, czy działa
2. ✅ **Uruchomić pierwszy model AI** (qwen3-0.6b) lokalnie
3. ✅ **Przetestować różne modele** za pomocą wiersza poleceń
4. ✅ **Utworzyć aplikację czatu** łączącą się z lokalną AI
5. ✅ **Poznać wnioskowanie lokalne AI** bez zależności od chmury

## Jak to działało

### Wnioskowanie lokalne AI

- Modele AI działają w całości na Twoim komputerze
- Żadne dane nie są wysyłane do chmury
- Odpowiedzi są generowane lokalnie przy użyciu procesora/GPU
- Prywatność i bezpieczeństwo są zachowane

### Zarządzanie modelami

- `foundry run` pobiera i uruchamia modele
- **Foundry Local SDK 2.5.0** inicjuje menedżera, opcjonalną usługę internetową oraz model z katalogu
- Modele są buforowane lokalnie do przyszłego użycia
- Można pobrać wiele modeli, ale zazwyczaj tylko jeden działa w danym momencie
- Usługa automatycznie zarządza cyklem życia modelu

### Podejście SDK a CLI

- **Podejście CLI**: Ręczne zarządzanie modelami za pomocą `foundry run <model>`
- **Podejście SDK**: Zainicjuj `FoundryLocalManager` za pomocą `Configuration`, a następnie pobierz/i załaduj model z katalogu
- **Zalecenie**: Do tworzenia aplikacji używaj SDK, a do testowania i eksploracji — CLI

## Podręczna ściągawka poleceń

### Podstawowe polecenia CLI

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Zalecane modele

- **qwen3-0.6b**: Mały model startowy działający na CPU
- **phi-4-mini**: Większy model ogólnego przeznaczenia
- **qwen2.5-0.5b**: Najszybsze wnioskowanie i minimalne zużycie pamięci
- **gpt-oss-20b**: Odpowiedzi wyższej jakości, wymaga więcej zasobów
- **qwen2.5-coder-0.5b**: Zoptymalizowany pod kątem programowania i zadań związanych z kodem

## Rozwiązywanie problemów

### „Nie znaleziono polecenia Foundry”

**Rozwiązanie:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Nie udało się załadować modelu”

**Rozwiązanie:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Odmowa połączenia z localhost”

**Rozwiązanie:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Następne kroki

### Bezpośrednie kolejne działania

1. **Poeksperymentuj** z różnymi modelami i promptami
2. **Zmodyfikuj** aplikację czatu, aby wypróbować różne modele
3. **Utwórz** własne prompty i przetestuj odpowiedzi
4. **Przejdź do** Sesji 2: Tworzenie aplikacji RAG

### Zaawansowana ścieżka nauki

1. **Sesja 2**: Tworzenie rozwiązań AI z użyciem RAG (generowanie wspomagane wyszukiwaniem)
2. **Sesja 3**: Porównywanie różnych modeli open source
3. **Sesja 4**: Praca z najnowocześniejszymi modelami
4. **Sesja 5**: Tworzenie systemów AI z wieloma agentami

## Zmienne środowiskowe (Opcjonalne)

W bardziej zaawansowanych zastosowaniach możesz ustawić następujące zmienne środowiskowe:

| Zmienna | Przeznaczenie | Przykład |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Domyślny model do użycia | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Zastępczy adres URL punktu końcowego | `http://localhost:<port>/v1` |

Utwórz plik `.env` w katalogu projektu:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Zastąp `<port>` portem wyświetlonym przez `foundry server status`.

## Dodatkowe materiały

### Dokumentacja

- [Dokumentacja Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Przewodnik instalacji Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalog modeli](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Przykładowy kod

- **Przykład Python z sesji 01**: `Workshop/samples/session01/chat_bootstrap.py` - Kompletna aplikacja czatu z odpowiedziami strumieniowymi
- **Notatnik z sesji 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktywny samouczek
- [Przykład 01 z modułu 08](../Module08/samples/01/README.md) - Szybki start: czat REST
- [Przykład 02 z modułu 08](../Module08/samples/02/README.md) - Integracja z OpenAI SDK
- [Przykład 03 z modułu 08](../Module08/samples/03/README.md) - Wyszukiwanie modeli i testy wydajności

### Społeczność

- [Dyskusje na GitHubie dotyczące Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Społeczność Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Czas trwania sesji**: 30 minut zajęć praktycznych + 15 minut pytań i odpowiedzi
**Poziom trudności**: Początkujący
**Wymagania wstępne**: Windows 11/macOS 11+, Python 3.11+, uprawnienia administratora

## Przykładowy scenariusz warsztatu

### Kontekst z życia wzięty

**Scenariusz**: Zespół IT w firmie musi ocenić wnioskowanie AI na urządzeniu w celu przetwarzania poufnych opinii pracowników bez wysyłania danych do usług zewnętrznych.

**Twój cel**: Pokaż, że lokalne modele AI mogą zapewniać wysokiej jakości odpowiedzi z opóźnieniem poniżej sekundy, przy zachowaniu pełnej prywatności danych.

### Prompty testowe

Użyj tych promptów, aby zweryfikować konfigurację:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Kryteria powodzenia

- ✅ Odpowiedzi na wszystkie prompty są generowane w mniej niż 2 sekundy
- ✅ Żadne dane nie opuszczają Twojego komputera
- ✅ Odpowiedzi są trafne i pomocne
- ✅ Aplikacja czatu działa płynnie

Ta weryfikacja gwarantuje, że konfiguracja Foundry Local jest gotowa do zaawansowanych warsztatów w sesjach 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->