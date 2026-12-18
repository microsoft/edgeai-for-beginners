# Moduł 08: Praktyczne zastosowanie Microsoft Foundry Local — kompletny zestaw narzędzi dla deweloperów

## Omówienie

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) to kolejna generacja rozwiązań do tworzenia aplikacji AI na urządzeniach brzegowych. Zapewnia deweloperom zaawansowane narzędzia do lokalnego tworzenia, wdrażania i skalowania aplikacji AI, a jednocześnie umożliwia ich płynną integrację z Azure AI Foundry. Moduł obejmuje Foundry Local w szerokim zakresie — od instalacji po zaawansowane tworzenie agentów.

**Kluczowe technologie:**
- Interfejs CLI i SDK Microsoft Foundry Local
- Integracja z Azure AI Foundry
- Wnioskowanie modeli na urządzeniu
- Lokalne buforowanie i optymalizacja modeli
- Architektury oparte na agentach

## Cele edukacyjne

Po ukończeniu tego modułu będziesz potrafić:

- **Opanować Foundry Local**: Zainstalować, skonfigurować i zoptymalizować środowisko programistyczne Windows 11
- **Wdrażać różnorodne modele**: Uruchamiać lokalnie modele phi, qwen, deepseek i GPT za pomocą poleceń CLI
- **Tworzyć rozwiązania produkcyjne**: Tworzyć aplikacje AI z zaawansowaną inżynierią promptów i integracją danych
- **Wykorzystywać ekosystem open source**: Integrować modele Hugging Face i rozwiązania społeczności
- **Tworzyć agentów AI**: Budować inteligentnych agentów z funkcjami ugruntowania i orkiestracji
- **Wdrażać wzorce korporacyjne**: Tworzyć modułowe, skalowalne rozwiązania AI gotowe do wdrożenia produkcyjnego

## Struktura sesji

### [1: Rozpoczęcie pracy z Foundry Local](./01.FoundryLocalSetup.md)
**Zakres**: Instalacja, konfiguracja CLI, wdrażanie modeli i optymalizacja sprzętowa

**Kluczowe zagadnienia**: Pełna instalacja • Polecenia CLI • Buforowanie modeli • Akceleracja sprzętowa • Wdrażanie wielu modeli

**Przykład**: [Szybki start z czatem REST](./samples/01/README.md) • [Integracja z OpenAI SDK](./samples/02/README.md) • [Wykrywanie i analiza porównawcza modeli](./samples/03/README.md)

**Czas trwania**: 2–3 godziny | **Poziom**: Początkujący

---

### [2: Tworzenie rozwiązań AI za pomocą Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Zakres**: Zaawansowana inżynieria promptów, integracja danych i łączność z chmurą

**Kluczowe zagadnienia**: Inżynieria promptów • Integracja danych • Przepływy pracy Azure • Optymalizacja wydajności • Monitorowanie

**Przykład**: [Aplikacja RAG w Chainlit](./samples/04/README.md)

**Czas trwania**: 2–3 godziny | **Poziom**: Średnio zaawansowany

---

### [3: Modele open source w Foundry Local](./03.OpenSourceModels.md)
**Zakres**: Integracja z Hugging Face, strategie BYOM i modele społeczności

**Kluczowe zagadnienia**: Integracja z HuggingFace • Używanie własnego modelu • Wnioski z Model Mondays • Wkład społeczności • Wybór modelu

**Przykład**: [Orkiestracja wielu agentów](./samples/05/README.md)

**Czas trwania**: 2–3 godziny | **Poziom**: Średnio zaawansowany

---

### [4: Poznaj najnowocześniejsze modele](./04.CuttingEdgeModels.md)
**Zakres**: LLM a SLM, implementacja EdgeAI i zaawansowane demonstracje

**Kluczowe zagadnienia**: Porównanie modeli • Wnioskowanie brzegowe i w chmurze • Phi + ONNX Runtime • Aplikacja RAG w Chainlit • Optymalizacja WebGPU

**Przykład**: [Router modeli jako narzędzi](./samples/06/README.md)

**Czas trwania**: 3–4 godziny | **Poziom**: Zaawansowany

---

### [5: Szybkie tworzenie agentów opartych na AI](./05.AIPoweredAgents.md)
**Zakres**: Architektury agentów, prompty systemowe, ugruntowanie i orkiestracja

**Kluczowe zagadnienia**: Wzorce projektowe agentów • Inżynieria promptów systemowych • Techniki ugruntowania • Systemy wieloagentowe • Wdrażanie produkcyjne

**Przykład**: [Orkiestracja wielu agentów](./samples/05/README.md) • [Zaawansowany system wieloagentowy](./samples/09/README.md)

**Czas trwania**: 3–4 godziny | **Poziom**: Zaawansowany

---

### [6: Foundry Local — modele jako narzędzia](./06.ModelsAsTools.md)
**Zakres**: Modułowe rozwiązania AI, skalowanie w przedsiębiorstwie i wzorce produkcyjne

**Kluczowe zagadnienia**: Modele jako narzędzia • Wdrażanie na urządzeniu • SDK/Integracja API • Architektury korporacyjne • Strategie skalowania

**Przykład**: [Router modeli jako narzędzi](./samples/06/README.md) • [Struktura narzędzi Foundry](./samples/10/README.md)

**Czas trwania**: 3–4 godziny | **Poziom**: Ekspert

---

### [7: Wzorce bezpośredniej integracji API](./samples/07/README.md)
**Zakres**: Bezpośrednia integracja z interfejsem REST API bez zależności od SDK, zapewniająca maksymalną kontrolę

**Kluczowe zagadnienia**: Implementacja klienta HTTP • Niestandardowe uwierzytelnianie • Monitorowanie kondycji modelu • Odpowiedzi strumieniowe • Obsługa błędów w środowisku produkcyjnym

**Przykład**: [Bezpośredni klient API](./samples/07/README.md)

**Czas trwania**: 2–3 godziny | **Poziom**: Średnio zaawansowany

---

### [8: Natywna aplikacja czatu dla Windows 11](./samples/08/README.md)
**Zakres**: Tworzenie nowoczesnych natywnych aplikacji czatu z integracją Foundry Local

**Kluczowe zagadnienia**: Programowanie w Electron • Fluent Design System • Natywna integracja z Windows • Strumieniowanie w czasie rzeczywistym • Projektowanie interfejsu czatu

**Przykład**: [Aplikacja czatu dla Windows 11](./samples/08/README.md)

**Czas trwania**: 3–4 godziny | **Poziom**: Zaawansowany

---

### [9: Zaawansowana orkiestracja wielu agentów](./samples/09/README.md)
**Zakres**: Zaawansowana koordynacja agentów, delegowanie wyspecjalizowanych zadań i współpracujące przepływy pracy AI

**Kluczowe zagadnienia**: Inteligentna koordynacja agentów • Wzorce wywoływania funkcji • Komunikacja między agentami • Orkiestracja przepływów pracy • Mechanizmy zapewniania jakości

**Przykład**: [Zaawansowany system wieloagentowy](./samples/09/README.md)

**Czas trwania**: 4–5 godzin | **Poziom**: Ekspert

---

### [10: Foundry Local jako struktura narzędzi](./samples/10/README.md)
**Zakres**: Architektura oparta na narzędziach, służąca do integrowania Foundry Local z istniejącymi aplikacjami i strukturami

**Kluczowe zagadnienia**: Integracja z LangChain • Funkcje Semantic Kernel • Struktury REST API • Narzędzia CLI • Integracja z Jupyter • Wzorce wdrażania produkcyjnego

**Przykład**: [Struktura narzędzi Foundry](./samples/10/README.md)

**Czas trwania**: 4–5 godzin | **Poziom**: Ekspert

## Wymagania wstępne

Foundry Local domyślnie przydziela dynamiczny port. Przykłady w języku Python korzystające z wersji v2
SDK uruchamiają opcjonalną usługę HTTP i odczytują jej adres URL z `manager.urls`; klienci zewnętrzni
mogą potrzebować numeru portu wyświetlanego przez `foundry server status`.

### Wymagania systemowe
- **System operacyjny**: Windows 11 (wersja 22H2 lub nowsza)
- **Pamięć**: 16 GB RAM (32 GB zalecane w przypadku większych modeli)
- **Pamięć masowa**: 50 GB wolnego miejsca na buforowanie modeli
- **Sprzęt**: Zalecane urządzenie z układem NPU (Copilot+ PC), opcjonalnie GPU
- **Sieć**: Szybkie połączenie internetowe do początkowego pobierania modeli

### Środowisko programistyczne
- Visual Studio Code z rozszerzeniem AI Toolkit
- Python 3.11–3.13 i pip (zgodne ze wspólnymi wymaganiami Module08)
- Git do kontroli wersji
- PowerShell lub Wiersz polecenia
- Azure CLI (opcjonalnie do integracji z chmurą)

### Wymagana wiedza
- Podstawowa znajomość AI/i uczenia maszynowego
- Podstawowa znajomość wiersza polecenia
- Podstawy programowania w Pythonie
- Podstawowe pojęcia dotyczące REST API
- Podstawowa wiedza o promptach i wnioskowaniu modeli

## Harmonogram modułu

**Łączny szacowany czas sekcji**: 28–38 godzin w przypadku zsumowania szacunków dla wszystkich dziesięciu sekcji. W kilku sekcjach wykorzystywane są te same przykłady, dlatego suma ta nie odzwierciedla czasu potrzebnego na jednokrotne ukończenie każdego unikatowego przykładu.

| Sesja | Obszar tematyczny | Przykłady | Czas | Poziom trudności |
|---------|------------|---------|------|------------|
|  1 | Konfiguracja i podstawy | 01, 02, 03 | 2–3 godziny | Początkujący |
|  2 | Rozwiązania AI | 04 | 2–3 godziny | Średnio zaawansowany |
|  3 | Open source | 05 | 2–3 godziny | Średnio zaawansowany |
|  4 | Zaawansowane modele | 06 | 3–4 godziny | Zaawansowany |
|  5 | Agenci AI | 05, 09 | 3–4 godziny | Zaawansowany |
|  6 | Narzędzia dla przedsiębiorstw | 06, 10 | 3–4 godziny | Ekspert |
|  7 | Bezpośrednia integracja API | 07 | 2–3 godziny | Średnio zaawansowany |
|  8 | Aplikacja czatu dla Windows 11 | 08 | 3–4 godziny | Zaawansowany |
|  9 | Zaawansowane rozwiązania wieloagentowe | 09 | 4–5 godzin | Ekspert |
| 10 | Struktura narzędzi | 10 | 4–5 godzin | Ekspert |

## Kluczowe zasoby

**Oficjalna dokumentacja:**
- [GitHub Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) — kod źródłowy i oficjalne przykłady
- [Dokumentacja Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) — kompletny przewodnik konfiguracji i użytkowania
- [Seria Model Mondays](https://aka.ms/model-mondays) — cotygodniowe omówienia modeli i samouczki

**Społeczność i pomoc techniczna:**
- [Dyskusje o Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) — pytania i odpowiedzi społeczności oraz propozycje funkcji
- [Społeczność deweloperów Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) — najnowsze wiadomości i sprawdzone praktyki

## Efekty nauki

Po ukończeniu tego modułu będziesz potrafić:

### Biegłość techniczna
- **Wdrażać i zarządzać**: instalacjami Foundry Local w środowiskach programistycznych i produkcyjnych
- **Integrować modele**: Płynnie pracować z różnymi rodzinami modeli Microsoft, Hugging Face i społeczności open source
- **Tworzyć aplikacje**: Tworzyć gotowe do wdrożenia produkcyjnego aplikacje AI z zaawansowanymi funkcjami i optymalizacjami
- **Tworzyć agentów**: Wdrażać zaawansowanych agentów AI z ugruntowaniem, rozumowaniem i integracją narzędzi

### Zrozumienie strategiczne
- **Decyzje dotyczące architektury**: Podejmować świadome decyzje o wdrażaniu lokalnym lub w chmurze
- **Optymalizacja wydajności**: Optymalizować wydajność wnioskowania w różnych konfiguracjach sprzętowych
- **Skalowanie w przedsiębiorstwie**: Projektować aplikacje, które można skalować od lokalnych prototypów po wdrożenia korporacyjne
- **Prywatność i bezpieczeństwo**: Wdrażać rozwiązania AI chroniące prywatność dzięki lokalnemu wnioskowaniu

### Możliwości innowacji
- **Szybkie prototypowanie**: Szybko tworzyć i testować koncepcje aplikacji AI w ramach wszystkich 10 przykładowych wzorców
- **Integracja ze społecznością**: Wykorzystywać modele open source i współtworzyć ekosystem
- **Zaawansowane wzorce**: Wdrażać najnowocześniejsze wzorce AI, w tym RAG, agentów i integrację narzędzi
- **Biegłość w strukturach programistycznych**: Zaawansowana integracja z LangChain, Semantic Kernel, Chainlit i Electron
- **Wdrażanie produkcyjne**: Wdrażać skalowalne rozwiązania AI — od lokalnych prototypów po systemy korporacyjne
- **Tworzenie z myślą o przyszłości**: Tworzyć aplikacje przygotowane na nowe technologie i wzorce AI

## Rozpoczęcie pracy

1. **Konfiguracja środowiska**: Upewnij się, że używasz systemu Windows 11 z zalecanym sprzętem (zobacz sekcję Wymagania wstępne)
2. **Zainstaluj Foundry Local**: Wykonaj instrukcje z sesji 1, aby przeprowadzić pełną instalację i konfigurację
3. **Uruchom przykład 01**: Rozpocznij od podstawowej integracji z REST API, aby sprawdzić konfigurację
4. **Przejdź przez przykłady**: Ukończ przykłady 01–10, aby kompleksowo opanować materiał

## Mierniki sukcesu

Śledź swoje postępy podczas pracy ze wszystkimi 10 kompleksowymi przykładami:

### Poziom podstawowy (Przykłady 01–03)
- [ ] Pomyślnie zainstaluj i skonfiguruj Foundry Local
- [ ] Ukończ integrację z REST API (Przykład 01)
- [ ] Zaimplementuj zgodność z OpenAI SDK (Przykład 02)
- [ ] Przeprowadź wykrywanie i analizę porównawczą modeli (Przykład 03)

### Poziom aplikacji (Przykłady 04–06)
- [ ] Wdróż i uruchom co najmniej 4 różne rodziny modeli
- [ ] Zbuduj działającą aplikację czatu RAG (Przykład 04)
- [ ] Utwórz system orkiestracji wielu agentów (Przykład 05)
- [ ] Zaimplementuj inteligentne kierowanie zapytań do modeli (Przykład 06)

### Poziom zaawansowanej integracji (Przykłady 07–10)
- [ ] Zbuduj gotowego do wdrożenia produkcyjnego klienta API (Przykład 07)
- [ ] Opracuj natywną aplikację czatu dla Windows 11 (Przykład 08)
- [ ] Zaimplementuj zaawansowany system wieloagentowy (Przykład 09)
- [ ] Utwórz kompleksową strukturę narzędzi (Przykład 10)

### Wskaźniki biegłości
- [ ] Pomyślnie uruchom wszystkie 10 przykładów bez błędów
- [ ] Dostosuj co najmniej 3 przykłady do konkretnych zastosowań
- [ ] Wdróż co najmniej 2 przykłady w środowiskach zbliżonych do produkcyjnych
- [ ] Wnieś ulepszenia lub rozszerzenia do kodu przykładów
- [ ] Zintegruj wzorce Foundry Local z własnymi/projektami zawodowymi

## Przewodnik szybkiego startu — wszystkie 10 przykładów

### Konfiguracja środowiska (Wymagane dla wszystkich przykładów)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Podstawowe przykłady (01-06)

**Przykład 01: Szybki start z czatem REST**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Przykład 02: Integracja z OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Przykład 03: Wykrywanie i analiza porównawcza modeli**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Przykład 04: Aplikacja RAG w Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Przykład 05: Orkiestracja wielu agentów**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Przykład 06: Router modeli jako narzędzi**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Przykłady zaawansowanej integracji (07-10)

**Przykład 07: Bezpośredni klient API**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Przykład 08: Aplikacja czatu dla Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Przykład 09: Zaawansowany system wieloagentowy**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Przykład 10: Framework Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Rozwiązywanie typowych problemów

**Błędy połączenia z Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemy z ładowaniem modeli**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problemy z zależnościami**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Podsumowanie

Ten moduł stanowi awangardę rozwoju sztucznej inteligencji brzegowej, łącząc narzędzia Microsoft klasy korporacyjnej z elastycznością i innowacyjnością ekosystemu open source. Dzięki opanowaniu Foundry Local w ramach wszystkich 10 kompleksowych przykładów znajdziesz się w czołówce twórców aplikacji AI.

**Kompletna ścieżka nauki:**
- **Podstawy** (Przykłady 01–03): integracja API i zarządzanie modelami
- **Aplikacje** (Przykłady 04–06): RAG, agenci i inteligentne przekierowywanie 
- **Zaawansowane** (Przykłady 07–10): frameworki produkcyjne i integracja korporacyjna

Informacje na temat integracji z Azure OpenAI (Sesja 2), wymagane zmienne środowiskowe i ustawienia wersji API znajdziesz w plikach README poszczególnych przykładów.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->