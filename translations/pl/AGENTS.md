# AGENTS.md

> **Przewodnik dla deweloperów współtworzących EdgeAI dla początkujących**
> 
> Ten dokument zawiera wyczerpujące informacje dla deweloperów, agentów AI i współtwórców pracujących z tym repozytorium. Obejmuje konfigurację, przepływy pracy związane z programowaniem, testowanie i najlepsze praktyki.
> 
> **Ostatnia aktualizacja**: 12 grudnia 2026 r. | **Wersja dokumentu**: 3.1

## Spis treści

- [Omówienie projektu](#project-overview)
- [Struktura repozytorium](#repository-structure)
- [Wymagania wstępne](#prerequisites)
- [Polecenia konfiguracji](#setup-commands)
- [Przepływ pracy podczas programowania](#development-workflow)
- [Instrukcje testowania](#testing-instructions)
- [Wytyczne dotyczące stylu kodu](#code-style-guidelines)
- [Wytyczne dotyczące pull requestów](#pull-request-guidelines)
- [System tłumaczeń](#translation-system)
- [Integracja z Foundry Local](#foundry-local-integration)
- [Kompilacja i wdrażanie](#build-and-deployment)
- [Typowe problemy i rozwiązywanie problemów](#common-issues-and-troubleshooting)
- [Dodatkowe zasoby](#additional-resources)
- [Uwagi dotyczące projektu](#project-specific-notes)
- [Uzyskiwanie pomocy](#getting-help)

## Omówienie projektu

EdgeAI dla początkujących to obszerne repozytorium edukacyjne, które uczy tworzenia rozwiązań Edge AI z wykorzystaniem małych modeli językowych (SLM). Kurs obejmuje podstawy EdgeAI, wdrażanie modeli, techniki optymalizacji i gotowe do produkcji implementacje z użyciem Microsoft Foundry Local oraz różnych platform AI.

**Kluczowe technologie:**
- Python 3.8+ do ogólnych przykładów; Python 3.11+ do przykładów z Foundry Local SDK
- .NET C# (AI/przykłady ML)
- JavaScript/Node.js z Electron (do aplikacji komputerowych)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Platformy AI: LangChain, Semantic Kernel, Chainlit
- Optymalizacja modeli: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Typ repozytorium:** Repozytorium z treściami edukacyjnymi obejmującymi 8 modułów i 10 obszernych przykładowych aplikacji

**Architektura:** Wieloetapowa ścieżka nauki z praktycznymi przykładami prezentującymi wzorce wdrażania Edge AI

## Struktura repozytorium

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Wymagania wstępne

### Wymagane narzędzia

- **Python 3.11+** - Wymagany do przykładów Foundry Local SDK 2.5.0; pozostałe przykłady mogą mieć własne wymagania
- **Node.js 16+** - Wymagany do przykładowej aplikacji Electron
- **Git** - Do kontroli wersji
- **Microsoft Foundry Local** - Do lokalnego uruchamiania modeli AI

### Zalecane narzędzia

- **Visual Studio Code** - Z rozszerzeniami Python, Jupyter i Pylance
- **Windows Terminal** - Zapewnia wygodniejszą obsługę wiersza poleceń (użytkownicy systemu Windows)
- **Docker** - Do programowania w kontenerach (opcjonalnie)

### Wymagania systemowe

- **Pamięć RAM**: Minimum 8 GB, zalecane 16 GB lub więcej w przypadku wielu modeli
- **Pamięć masowa**: Ponad 10 GB wolnego miejsca na modele i zależności
- **System operacyjny**: Windows 10/11, macOS 11+ lub Linux (Ubuntu 20.04+)
- **Sprzęt**: Procesor z obsługą AVX2; GPU (CUDA, Qualcomm NPU) opcjonalne, ale zalecane

### Wymagana wiedza

- Podstawowa znajomość programowania w Pythonie
- Znajomość interfejsów wiersza poleceń
- Znajomość koncepcji/AI/ML (przydatna przy tworzeniu przykładów)
- Przepływy pracy w Git i procesy związane z pull requestami

## Polecenia konfiguracji

### Konfiguracja repozytorium

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Konfiguracja przykładów w Pythonie (Przykłady z Module08 i warsztatów)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Konfiguracja przykładów Node.js (Przykład 08 — aplikacja czatu dla systemu Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Konfiguracja Foundry Local

Do uruchamiania przykładów wymagany jest Foundry Local. Pobierz go i zainstaluj z oficjalnego repozytorium:

**Instalacja:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Ręcznie**: Pobierz ze [strony wydań](https://github.com/microsoft/Foundry-Local/releases)

**Szybki start:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Uwaga**: Foundry Local automatycznie wybiera wariant modelu najlepiej dopasowany do sprzętu (GPU CUDA, Qualcomm NPU lub CPU).

### Status GA i wskazówki dotyczące API

- Firma Microsoft ogłosiła ogólną dostępność Foundry Local, ale nie zakładaj, że każdy zestaw SDK lub każde narzędzie ma taki sam cykl życia. Na dzień 2026-12-13 najnowszy pakiet Python, `foundry-local-sdk` 2.5.0, jest sklasyfikowany w PyPI jako Alpha; wcześniejszy pakiet 1.2.4 również jest sklasyfikowany jako Alpha. W tych przykładach używaj przypiętego pakietu 2.5.0, ale traktuj jego API dla Pythona jako wersję Alpha do czasu, gdy oficjalne metadane pakietu wskażą wydanie GA.
- Interfejs CLI Foundry Local ma w Microsoft Learn status Preview. Najnowsze wydanie CLI to `cli-preview-0.14.0`; instrukcje dotyczące CLI określaj jako Preview, a nie GA.
- Przykłady kursu dotyczące chmury Azure korzystają z ogólnie dostępnego interfejsu API Microsoft Foundry Models v1 zgodnego z OpenAI. Ustaw podstawowy adres URL na `<resource-endpoint>/openai/v1/`; nie dodawaj parametru `api-version` . Kurs obecnie z niego nie korzysta `azure-ai-projects`, więc nie dodawaj go jako nieużywanej zależności.
- Minimalna wersja klienta OpenAI dla Pythona w środowiskach kursu to `3.68.0`. Zadbaj o zgodność tej minimalnej wersji we wszystkich plikach requirements i komórkach instalacyjnych notesów.

Oficjalne źródła informacji o statusie:

- [Ogłoszenie o GA Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK w PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Dokumentacja CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Cykl życia interfejsu API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK w PyPI](https://pypi.org/project/openai/)

## Przepływ pracy podczas programowania

### Tworzenie treści

To repozytorium zawiera przede wszystkim **edukacyjne treści Markdown**. Wprowadzając zmiany:

1. Edytuj `.md` pliki w odpowiednich katalogach modułów
2. Stosuj istniejące wzorce formatowania
3. Upewnij się, że przykłady kodu są poprawne i przetestowane
4. W razie potrzeby zaktualizuj odpowiadającą im przetłumaczoną treść (lub pozostaw to automatyzacji)

### Tworzenie przykładowych aplikacji

W przypadku przykładów w Pythonie z Module08 (przykłady 01–07 i 09–10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

W przypadku przykładów w Pythonie z warsztatów:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

W przypadku przykładu Electron (przykład 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testowanie przykładowych aplikacji

Przykłady w Pythonie nie mają testów automatycznych, ale można je zweryfikować, uruchamiając je:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Przykład Electron ma infrastrukturę testową:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Instrukcje testowania

### Walidacja treści

Repozytorium korzysta z automatycznych przepływów pracy tłumaczeniowej. Tłumaczenia nie wymagają ręcznego testowania.

**Ręczna walidacja zmian w treści:**
1. Sprawdź renderowanie Markdown, wyświetlając podgląd `.md` plików
2. Sprawdź, czy wszystkie odnośniki prowadzą do prawidłowych miejsc docelowych
3. Przetestuj fragmenty kodu zamieszczone w dokumentacji
4. Sprawdź, czy obrazy ładują się poprawnie

### Testowanie przykładowych aplikacji

**Przykłady/Module08/08 (aplikacja Electron) ma rozbudowany zestaw testów:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Przykłady w Pythonie należy przetestować ręcznie:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Wytyczne dotyczące stylu kodu

### Treści Markdown

- Stosuj spójną hierarchię nagłówków (# dla tytułu, ## dla sekcji głównych, ### dla podsekcji)
- Umieszczaj bloki kodu z oznaczeniem języka: ```python, ```bash, ```javascript
- Stosuj istniejące formatowanie tabel, list i wyróżnień
- Zadbaj o czytelność wierszy (dąż do długości ~80–100 znaków, ale nie traktuj tego jako sztywnej reguły)
- Do odnośników wewnętrznych używaj ścieżek względnych

### Styl kodu Python

- Stosuj konwencje PEP 8
- W miarę potrzeby używaj adnotacji typów
- Dodawaj docstringi do funkcji i klas
- Używaj znaczących nazw zmiennych
- Pisz funkcje o jasno określonym celu i zwięzłej formie

### JavaScript/Styl kodu Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Najważniejsze konwencje:**
- Konfiguracja ESLint dostępna w przykładzie 08
- Prettier do formatowania kodu
- Używaj nowoczesnej składni ES6+
- Stosuj wzorce używane w istniejącym kodzie

## Wytyczne dotyczące pull requestów

### Przepływ pracy przy współtworzeniu

1. **Utwórz fork repozytorium** i utwórz nową gałąź na podstawie `main`
2. **Wprowadź zmiany** zgodnie z wytycznymi dotyczącymi stylu kodu
3. **Dokładnie je przetestuj** zgodnie z powyższymi instrukcjami testowania
4. **Zatwierdź zmiany, używając jasnych komunikatów** zgodnych z formatem conventional commits
5. **Wypchnij zmiany do swojego forka** i utwórz pull request
6. **Odpowiedz na uwagi** opiekunów repozytorium zgłoszone podczas przeglądu

### Konwencja nazewnictwa gałęzi

- `feature/<module>-<description>` - Nowe funkcje lub treści
- `fix/<module>-<description>` - Poprawki błędów
- `docs/<description>` - Ulepszenia dokumentacji
- `refactor/<description>` - Refaktoryzacja kodu

### Format komunikatów commitów

Stosuj [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Przykłady:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Format tytułu
```
[ModuleXX] Brief description of change
```
lub
```
[Module08/samples/XX] Description for sample changes
```

### Kodeks postępowania

Wszyscy współtwórcy muszą przestrzegać [Kodeksu postępowania Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/). Zapoznaj się z plikiem [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) przed rozpoczęciem współtworzenia.

### Przed wysłaniem

**W przypadku zmian w treści:**
- Wyświetl podgląd wszystkich zmodyfikowanych plików Markdown
- Sprawdź, czy odnośniki i obrazy działają
- Sprawdź literówki i błędy gramatyczne

**W przypadku zmian w przykładowym kodzie (Przykłady/Module08/08):**
```bash
npm run lint
npm test
```

**W przypadku zmian w przykładach w Pythonie:**
- Sprawdź, czy przykład uruchamia się poprawnie
- Zweryfikuj obsługę błędów
- Sprawdź zgodność z Foundry Local

### Proces przeglądu

- Zmiany w treściach edukacyjnych są sprawdzane pod kątem poprawności i przejrzystości
- Przykłady kodu są testowane pod kątem działania
- Aktualizacje tłumaczeń są obsługiwane automatycznie przez GitHub Actions

## System tłumaczeń

**WAŻNE:** To repozytorium korzysta z automatycznego tłumaczenia za pośrednictwem GitHub Actions.

- Tłumaczenia znajdują się w katalogu `/translations/` directory (ponad 50 języków)
- Automatycznie za pośrednictwem przepływu pracy `co-op-translator.yml` workflow
- **NIE edytuj ręcznie plików tłumaczeń** — zostaną nadpisane
- Edytuj wyłącznie angielskie pliki źródłowe w katalogu głównym i katalogach modułów
- Tłumaczenia są generowane automatycznie po wypchnięciu zmian do gałęzi `main` branch

## Integracja z Foundry Local

Większość przykładów z Module08 wymaga uruchomionego Microsoft Foundry Local.

### Instalacja i konfiguracja

**Zainstaluj Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Zainstaluj Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Uruchamianie Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Korzystanie z SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Weryfikowanie działania Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Zmienne środowiskowe dla przykładów

Większość przykładów korzysta z tych zmiennych środowiskowych:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Uwaga**: Foundry Local SDK 2.5.0 domyślnie przeprowadza wnioskowanie w tym samym procesie. Przykłady korzystające z interfejsu HTTP zgodnego z OpenAI muszą jawnie uruchomić opcjonalną usługę internetową i użyć podanego przez nią adresu URL. Aliasy katalogu i dostępne warianty zależą od sprzętu i mogą się zmieniać. Pakiet Python ma klasyfikację Alpha; interfejs CLI ma status Preview.

## Kompilacja i wdrażanie

### Wdrażanie treści

To repozytorium zawiera przede wszystkim dokumentację — treści nie wymagają procesu kompilacji.

### Kompilowanie przykładowych aplikacji

**Aplikacja Electron (Przykłady/Module08/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Przykłady w Pythonie:**
Brak procesu kompilacji — przykłady uruchamia się bezpośrednio za pomocą interpretera Python.

## Typowe problemy i rozwiązywanie problemów

> **Wskazówka**: Sprawdź [zgłoszenia w serwisie GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) w poszukiwaniu znanych problemów i rozwiązań.

### Problemy krytyczne (Blokujące)

#### Foundry Local nie jest uruchomiony
**Problem:** Przykłady kończą się błędami połączenia

**Rozwiązanie:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Typowe problemy (Umiarkowane)

#### Problemy ze środowiskiem wirtualnym Pythona
**Problem:** Błędy importowania modułów

**Rozwiązanie:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problemy z kompilacją Electron
**Problem:** Błędy npm install lub kompilacji

**Rozwiązanie:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problemy z przepływem pracy (Niewielkie)

#### Konflikty w przepływie pracy tłumaczeniowej
**Problem:** Konflikt pull requestu tłumaczeniowego z wprowadzonymi zmianami

**Rozwiązanie:**
- Edytuj wyłącznie angielskie pliki źródłowe
- Pozostaw tłumaczenia automatycznemu przepływowi pracy
- W przypadku konfliktów scal `main` ze swoją gałęzią po scaleniu tłumaczeń

#### Błędy pobierania modeli
**Problem:** Foundry Local nie może pobrać modeli

**Rozwiązanie:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Dodatkowe zasoby

### Ścieżki nauki
- **Ścieżka dla początkujących:** Moduły 01–02 (7–9 godzin)
- **Ścieżka dla średnio zaawansowanych:** Moduły 03–04 (9–11 godzin)
- **Ścieżka zaawansowana:** Moduły 05–07 (12–15 godzin)
- **Ścieżka ekspercka:** Moduł 08 (8–10 godzin)
- **Warsztaty praktyczne:** Materiały warsztatowe (6–8 godzin)

### Najważniejsze treści modułów
- **Module01:** Podstawy EdgeAI i rzeczywiste przykłady zastosowań
- **Module02:** Małe modele językowe (SLM) — rodziny i architektury
- **Module03:** Strategie wdrażania lokalnego i w chmurze
- **Module04:** Optymalizacja modeli z użyciem wielu frameworków (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps — operacje produkcyjne
- **Module06:** Agenci AI i wywoływanie funkcji
- **Module07:** Implementacje specyficzne dla platform
- **Module08:** Zestaw narzędzi Foundry Local z 10 kompleksowymi przykładami

### Zewnętrzne zależności
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Lokalne środowisko uruchomieniowe modeli AI z API zgodnym z OpenAI
  - [Dokumentacja](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework optymalizacji
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Zestaw narzędzi do optymalizacji modeli
- [OpenVINO](https://docs.openvino.ai/) - Zestaw narzędzi optymalizacyjnych firmy Intel

## Uwagi dotyczące projektu

### Przykładowe aplikacje Module08

Repozytorium zawiera 10 kompleksowych przykładowych aplikacji:

1. **01-Szybki start z czatem REST** - Podstawowa integracja z SDK OpenAI
2. **02-Integracja z SDK OpenAI** - Zaawansowane funkcje SDK
3. **03-Wykrywanie i testowanie porównawcze modeli** - Narzędzia do porównywania modeli
4. **04-Aplikacja RAG Chainlit** - Generowanie wspomagane wyszukiwaniem
5. **05-Orkiestracja wielu agentów** - Podstawowa koordynacja agentów
6. **06-Router modeli jako narzędzi** - Inteligentne kierowanie modeli
7. **07-Bezpośredni klient API** - Integracja z API niskiego poziomu
8. **08-Aplikacja czatu dla systemu Windows 11** - Natywna aplikacja desktopowa Electron
9. **09-Zaawansowany system wielu agentów** - Złożona orkiestracja agentów
10. **10-Framework Foundry Tools** - LangChain/Integracja z Semantic Kernel

### Przykładowe aplikacje warsztatowe

Warsztaty obejmują 6 kolejnych sesji z praktycznymi implementacjami:

1. **Sesja 01** - Uruchomienie czatu z integracją Foundry Local
2. **Sesja 02** - Potok RAG i ewaluacja z użyciem RAGAS
3. **Sesja 03** - Testowanie porównawcze modeli open source
4. **Sesja 04** - Porównywanie i wybór modeli
5. **Sesja 05** - Systemy orkiestracji wielu agentów
6. **Sesja 06** - Kierowanie modelami i zarządzanie potokami

Każdy przykład prezentuje różne aspekty tworzenia rozwiązań Edge AI z użyciem Foundry Local.

### Kwestie wydajności

- Małe modele językowe są zoptymalizowane pod kątem wdrożeń brzegowych (2–16 GB pamięci RAM)
- Lokalne wnioskowanie zapewnia czas odpowiedzi wynoszący 50–500 ms
- Techniki kwantyzacji pozwalają zmniejszyć rozmiar o 75% przy zachowaniu 85% wydajności
- Możliwość prowadzenia rozmów w czasie rzeczywistym z użyciem modeli lokalnych

### Bezpieczeństwo i prywatność

- Całe przetwarzanie odbywa się lokalnie — żadne dane nie są wysyłane do chmury
- Odpowiednie do zastosowań wymagających ochrony prywatności (opieka zdrowotna, finanse)
- Spełnia wymogi dotyczące suwerenności danych
- Foundry Local działa całkowicie na lokalnym sprzęcie

## Uzyskiwanie pomocy

### Dokumentacja

- **Główny plik README**: [README.md](README.md) - Przegląd repozytorium i ścieżki nauki
- **Przewodnik do nauki**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Materiały do nauki i harmonogram
- **Pomoc techniczna**: [SUPPORT.md](SUPPORT.md) - Jak uzyskać pomoc
- **Bezpieczeństwo**: [SECURITY.md](SECURITY.md) - Zgłaszanie problemów z bezpieczeństwem

### Wsparcie społeczności

- **Zgłoszenia GitHub**: [Zgłaszaj błędy lub proś o nowe funkcje](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Dyskusje GitHub**: [Zadawaj pytania i dziel się pomysłami](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Zgłoszenia dotyczące Foundry Local**: [Problemy techniczne z Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Kontakt

- **Opiekunowie projektu**: Zobacz [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Problemy z bezpieczeństwem**: Postępuj zgodnie z zasadami odpowiedzialnego ujawniania opisanymi w [SECURITY.md](SECURITY.md)
- **Pomoc techniczna firmy Microsoft**: Aby uzyskać pomoc techniczną dla przedsiębiorstw, skontaktuj się z działem obsługi klienta firmy Microsoft

### Dodatkowe zasoby

- **Microsoft Learn**: [Ścieżki nauki dotyczące AI i uczenia maszynowego](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Dokumentacja Foundry Local**: [Oficjalna dokumentacja](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Przykłady społeczności**: Sprawdź [Dyskusje GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) aby znaleźć wkład społeczności

---

**To repozytorium edukacyjne koncentruje się na nauczaniu tworzenia rozwiązań Edge AI. Głównym sposobem wnoszenia wkładu jest ulepszanie treści edukacyjnych i dodawanie/usprawnień do przykładowych aplikacji demonstrujących koncepcje Edge AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->