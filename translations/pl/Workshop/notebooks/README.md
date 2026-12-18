# Notatniki warsztatowe

> **Interaktywne notatniki Jupyter do praktycznej nauki Edge AI**
>
> Stopniowe, realizowane we własnym tempie samouczki, które prowadzą od podstawowych uzupełnień czatu do zaawansowanych systemów wieloagentowych z użyciem Microsoft Foundry Local i małych modeli językowych.

---

## 📖 Wprowadzenie

Witamy w kolekcji **notatników warsztatowych EdgeAI dla początkujących** . Te interaktywne notatniki Jupyter zapewniają praktyczną naukę: piszesz, uruchamiasz i testujesz kod Edge AI w czasie rzeczywistym.

### Dlaczego notatniki Jupyter?

W przeciwieństwie do tradycyjnych samouczków te notatniki oferują:

- **Interaktywną naukę**: Uruchamiaj komórki kodu i od razu oglądaj wyniki
- **Eksperymentowanie**: Modyfikuj parametry i obserwuj zmiany w czasie rzeczywistym
- **Dokumentację**: Objaśnienia i komórki Markdown w tekście przeprowadzą Cię przez poszczególne zagadnienia
- **Powtarzalność**: Kompletne, działające przykłady, do których możesz wracać i z których możesz ponownie korzystać
- **Wizualizację**: Wyświetlaj w tekście metryki wydajności, osadzenia i wyniki

### Co wyróżnia te notatniki?

Każdy notatnik opracowano zgodnie z **najlepszymi praktykami gotowymi do zastosowania w produkcji**:

✅ **Kompleksowa obsługa błędów** — łagodne ograniczanie funkcjonalności i czytelne komunikaty o błędach  
✅ **Wskazówki typów i dokumentacja** — czytelne sygnatury funkcji i ciągi dokumentacyjne  
✅ **Monitorowanie wydajności** — śledzenie użycia tokenów i pomiary opóźnień  
✅ **Modułowa konstrukcja** — wzorce wielokrotnego użytku, które możesz dostosować do swoich projektów  
✅ **Stopniowo rosnąca złożoność** — systematyczne rozwijanie zagadnień z poprzednich sesji

---

## 🎯 Cele nauki

### Kluczowe umiejętności, które rozwiniesz

Pracując z tymi notatnikami, opanujesz:

1. **Zarządzanie lokalną usługą AI**
   - Konfigurowanie i zarządzanie usługami Microsoft Foundry Local
   - Wybieranie i ładowanie modeli odpowiednich dla danego sprzętu
   - Monitorowanie wykorzystania zasobów i optymalizowanie wydajności
   - Wykrywanie usług i sprawdzanie ich stanu

2. **Tworzenie aplikacji AI**
   - Lokalne wdrażanie uzupełnień czatu zgodnych z OpenAI
   - Tworzenie interfejsów strumieniowych zapewniających lepsze wrażenia użytkownika
   - Projektowanie skutecznych promptów dla małych modeli językowych
   - Integracja modeli lokalnych z aplikacjami

3. **Generowanie wspomagane wyszukiwaniem (RAG)**
   - Tworzenie wyszukiwania semantycznego z użyciem osadzeń wektorowych
   - Opieranie odpowiedzi LLM na dokumentach z określonej dziedziny
   - Ocena jakości RAG za pomocą metryk RAGAS
   - Skalowanie od prototypu do rozwiązania produkcyjnego

4. **Optymalizacja wydajności**
   - Systematyczne testowanie porównawcze wielu modeli
   - Pomiar opóźnienia, przepustowości i czasu do pierwszego tokenu
   - Porównywanie małych modeli językowych z dużymi modelami językowymi
   - Wybieranie optymalnych modeli na podstawie wydajności/i jakości

5. **Orkiestracja wielu agentów**
   - Projektowanie wyspecjalizowanych agentów do różnych zadań
   - Implementowanie pamięci agentów i zarządzania kontekstem
   - Koordynowanie wielu agentów w złożonych przepływach pracy
   - Tworzenie wzorców koordynatora na potrzeby współpracy agentów

6. **Inteligentne kierowanie do modeli**
   - Implementowanie wykrywania intencji i dopasowywania wzorców
   - Automatyczne kierowanie zapytań do odpowiednich modeli
   - Tworzenie wieloetapowych potoków (planowanie → wykonanie → udoskonalanie)
   - Projektowanie skalowalnych architektur, w których modele są narzędziami

---

## 🎓 Efekty nauki

### Co zbudujesz

| Notatnik | Rezultat | Prezentowane umiejętności | Poziom trudności |
|----------|-------------|---------------------|------------|
| **Sesja 01** | Aplikacja czatu ze strumieniowaniem | Konfiguracja usługi, podstawowe uzupełnienia, strumieniowy interfejs użytkownika | ⭐ Początkujący |
| **Sesja 02 (RAG)** | Potok RAG z ewaluacją | Osadzenia, wyszukiwanie semantyczne, metryki jakości | ⭐⭐ Średnio zaawansowany |
| **Sesja 02 (Ewaluacja)** | Ewaluator jakości RAG | Metryki RAGAS, systematyczna ewaluacja | ⭐⭐ Średnio zaawansowany |
| **Sesja 03** | Test porównawczy wielu modeli | Pomiar wydajności, porównywanie modeli | ⭐⭐ Średnio zaawansowany |
| **Sesja 04** | Porównywarka SLM i LLM | Analiza kompromisów, strategie optymalizacji | ⭐⭐⭐ Zaawansowany |
| **Sesja 05** | Orkiestrator wieloagentowy | Projektowanie agentów, pamięć, koordynacja | ⭐⭐⭐ Zaawansowany |
| **Sesja 06 (Router)** | Inteligentny system kierowania | Wykrywanie intencji, wybór modelu | ⭐⭐⭐ Zaawansowany |
| **Sesja 06 (Potok)** | Potok wieloetapowy | Planowanie/wykonanie/udoskonalanie przepływów pracy | ⭐⭐⭐ Zaawansowany |

### Rozwój kompetencji

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Harmonogram warsztatów

### 🚀 Warsztaty półdniowe (3,5 godziny)

**Idealne dla: szkoleń zespołowych, hackatonów, warsztatów konferencyjnych**

| Godzina | Czas trwania | Sesja | Tematy | Aktywności |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Konfiguracja i wprowadzenie | Konfiguracja środowiska, instalacja Foundry Local | Instalacja zależności, weryfikacja konfiguracji |
| **0:30** | 30 min | Sesja 01 | Podstawowe uzupełnienia czatu, strumieniowanie | Uruchom notatnik, zmodyfikuj prompty |
| **1:00** | 45 min | Sesja 02 | Potok RAG, osadzenia, ewaluacja | Zbuduj system RAG, przetestuj zapytania |
| **1:45** | 15 min | Przerwa | ☕ Kawa i pytania | — |
| **2:00** | 30 min | Sesja 03 | Testy porównawcze wielu modeli | Porównaj co najmniej 3 modele |
| **2:30** | 30 min | Sesja 04 | Kompromisy między SLM a LLM | Analiza wydajności/jakość |
| **3:00** | 30 min | Sesje 05–06 | Systemy wieloagentowe i kierowanie | Poznaj zaawansowane wzorce |

**Rezultat**: Uczestnicy zakończą warsztaty z 6 działającymi aplikacjami Edge AI i wzorcami kodu gotowymi do zastosowania w produkcji.

---

### 🎓 Warsztaty całodniowe (6 godzin)

**Idealne dla: szkoleń pogłębionych, intensywnych kursów, zajęć uniwersyteckich**

| Godzina | Czas trwania | Sesja | Tematy | Aktywności |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Konfiguracja i teoria | Konfiguracja środowiska, podstawy Edge AI | Instalacja, weryfikacja, omówienie przypadków użycia |
| **0:45** | 45 min | Sesja 01 | Szczegółowe omówienie uzupełnień czatu | Implementacja podstawowego czatu i czatu strumieniowego |
| **1:30** | 30 min | Przerwa | ☕ Kawa i networking | — |
| **2:00** | 60 min | Sesja 02 (obie) | Potok RAG + ewaluacja RAGAS | Zbuduj kompletny system RAG |
| **3:00** | 30 min | Laboratorium praktyczne 1 | Dostosuj RAG do swojej dziedziny | Zastosuj go do własnych dokumentów |
| **3:30** | 30 min | Lunch | 🍽️ | — |
| **4:00** | 45 min | Sesja 03 | Metodyka testów porównawczych | Systematyczne porównanie modeli |
| **4:45** | 45 min | Sesja 04 | Strategie optymalizacji | Analiza SLM i LLM |
| **5:30** | 60 min | Sesje 05–06 | Zaawansowana orkiestracja | Systemy wieloagentowe, kierowanie |
| **6:30** | 30 min | Laboratorium praktyczne 2 | Zbuduj własny system agentów | Zaprojektuj własny orkiestrator |

**Rezultat**: Dogłębne zrozumienie wzorców Edge AI oraz 2 własne projekty.

---

### 📚 Nauka we własnym tempie (2 tygodnie)

**Idealne dla: osób uczących się indywidualnie, kursów online, samodzielnej nauki**

#### Tydzień 1: Podstawy (6 godzin)

| Dzień | Zakres | Czas trwania | Notatniki | Praca domowa |
|-----|-------|----------|-----------|----------|
| **Pon.** | Konfiguracja i podstawy | 1,5 godz. | Sesja 01 | Zmodyfikuj prompty, przetestuj strumieniowanie |
| **Śr.** | Podstawy RAG | 2 godz. | Sesja 02 (obie) | Dodaj własne dokumenty |
| **Pt.** | Testy porównawcze | 1,5 godz. | Sesja 03 | Porównaj dodatkowe modele |
| **Sob.** | Powtórka i ćwiczenia | 1 godz. | Cały tydzień 1 | Wykonaj ćwiczenia, debuguj |

#### Tydzień 2: Zaawansowane zagadnienia (5 godzin)

| Dzień | Zakres | Czas trwania | Notatniki | Praca domowa |
|-----|-------|----------|-----------|----------|
| **Pon.** | Optymalizacja | 1,5 godz. | Sesja 04 | Opisz kompromisy |
| **Śr.** | Systemy wieloagentowe | 2 godz. | Sesja 05 | Zaprojektuj własnych agentów |
| **Pt.** | Inteligentne kierowanie | 1,5 godz. | Sesja 06 (obie) | Zbuduj logikę kierowania |
| **Sob.** | Projekt końcowy | 2 godz. | Integracja | Połącz wiele wzorców |

**Rezultat**: Opanowanie wzorców Edge AI oraz projekt do portfolio.

---

## 📔 Opisy notatników

### 📘 Sesja 01: Uruchomienie czatu
**Plik**: `session01_chat_bootstrap.ipynb`  
**Czas trwania**: 20–30 minut  
**Wymagania wstępne**: Brak  
**Poziom trudności**: ⭐ Początkujący

**Czego się nauczysz**:
- Instalować i konfigurować pakiet Foundry Local Python SDK
- Używać `FoundryLocalManager` do automatycznego wykrywania usług
- Implementować podstawowe uzupełnienia czatu za pomocą interfejsu API zgodnego z OpenAI
- Tworzyć strumieniowe odpowiedzi, aby zapewnić lepsze wrażenia użytkownika
- Sprawnie obsługiwać błędy i niedostępność usługi

**Kluczowe pojęcia**: Zarządzanie usługami, uzupełnienia czatu, strumieniowanie, obsługa błędów

**Co zbudujesz**: Interaktywną aplikację czatu z obsługą strumieniowania

---

### 📗 Sesja 02: Potok RAG
**Plik**: `session02_rag_pipeline.ipynb`  
**Czas trwania**: 30–45 minut  
**Wymagania wstępne**: Sesja 01  
**Poziom trudności**: ⭐⭐ Średnio zaawansowany

**Czego się nauczysz**:
- Implementować generowanie wspomagane wyszukiwaniem (RAG) wzorzec
- Tworzyć osadzenia wektorowe za pomocą sentence-transformers
- Budować wyszukiwanie semantyczne z podobieństwem cosinusowym
- Opierać odpowiedzi LLM na dokumentach dotyczących danej dziedziny
- Obsługiwać opcjonalne zależności za pomocą warunków importu

**Kluczowe pojęcia**: Architektura RAG, osadzenia, wyszukiwanie semantyczne, podobieństwo wektorowe

**Co zbudujesz**: System odpowiadania na pytania w oparciu o dokumenty

---

### 📗 Sesja 02: Ewaluacja RAG za pomocą RAGAS
**Plik**: `session02_rag_eval_ragas.ipynb`  
**Czas trwania**: 30–45 minut  
**Wymagania wstępne**: Sesja 02: potok RAG  
**Poziom trudności**: ⭐⭐ Średnio zaawansowany

**Czego się nauczysz**:
- Oceniać jakość RAG za pomocą standardowych w branży metryk
- Mierzyć trafność kontekstu, trafność odpowiedzi i wierność
- Korzystać z frameworka RAGAS do systematycznej ewaluacji
- Rozpoznawać i naprawiać problemy z jakością RAG
- Tworzyć zbiory danych ewaluacyjnych dla swojej dziedziny

**Kluczowe pojęcia**: Ewaluacja RAG, metryki RAGAS, pomiar jakości, testowanie systematyczne

**Co zbudujesz**: Framework do ewaluacji jakości RAG

---

### 📙 Sesja 03: Testy porównawcze modeli OSS
**Plik**: `session03_benchmark_oss_models.ipynb`  
**Czas trwania**: 30–45 minut  
**Wymagania wstępne**: Sesja 01  
**Poziom trudności**: ⭐⭐ Średnio zaawansowany

**Czego się nauczysz**:
- Systematycznie testować porównawczo wiele modeli
- Mierzyć opóźnienie, przepustowość i czas do pierwszego tokenu
- Wdrażać łagodne ograniczanie funkcjonalności w przypadku awarii modeli
- Porównywać wydajność różnych rodzin modeli
- Wizualizować i analizować wyniki testów porównawczych

**Kluczowe pojęcia**: Testy porównawcze wydajności, pomiar opóźnienia, porównywanie modeli, analiza statystyczna

**Co zbudujesz**: Pakiet do testów porównawczych wielu modeli

---

### 📙 Sesja 04: Porównanie modeli (SLM a LLM)
**Plik**: `session04_model_compare.ipynb`  
**Czas trwania**: 30–45 minut  
**Wymagania wstępne**: Sesje 01, 03  
**Poziom trudności**: ⭐⭐⭐ Zaawansowany

**Czego się nauczysz**:
- Porównywać małe modele językowe z dużymi modelami językowymi
- Analizować kompromisy między wydajnością a jakością
- Mierzyć metryki przydatności na urządzeniach brzegowych
- Wybierać optymalne modele z uwzględnieniem ograniczeń wdrożeniowych
- Dokumentować kryteria wyboru modeli

**Kluczowe pojęcia**: Wybór modelu, analiza kompromisów, strategie optymalizacji, planowanie wdrożenia

**Co zbudujesz**: Framework do porównywania SLM i LLM

---

### 📕 Sesja 05: Orkiestrator wieloagentowy
**Plik**: `session05_agents_orchestrator.ipynb`  
**Czas trwania**: 45–60 minut  
**Wymagania wstępne**: Sesje 01–02  
**Poziom trudności**: ⭐⭐⭐ Zaawansowany

**Czego się nauczysz**:
- Projektować wyspecjalizowanych agentów do różnych zadań
- Implementować pamięć agentów i zarządzanie kontekstem
- Tworzyć wzorce koordynatora na potrzeby współpracy agentów
- Obsługiwać komunikację i przekazywanie zadań między agentami
- Monitorować wydajność systemu wieloagentowego

**Kluczowe pojęcia**: Architektura agentów, wzorce koordynatora, zarządzanie pamięcią, orkiestracja agentów

**Co zbudujesz**: System wieloagentowy z koordynatorem i wyspecjalizowanymi agentami

---

### 📕 Sesja 06: Router modeli
**Plik**: `session06_models_router.ipynb`  
**Czas trwania**: 30–45 minut  
**Wymagania wstępne**: Sesje 01, 03  
**Poziom trudności**: ⭐⭐⭐ Zaawansowany

**Czego się nauczysz**:
- Implementować wykrywanie intencji i dopasowywanie wzorców
- Tworzyć kierowanie do modeli na podstawie słów kluczowych
- Automatycznie kierować zapytania do odpowiednich modeli
- Konfigurować rejestry wielu modeli
- Monitorować decyzje dotyczące kierowania i wydajność

**Kluczowe pojęcia**: Wykrywanie intencji, kierowanie do modeli, dopasowywanie wzorców, inteligentny wybór

**Co zbudujesz**: Inteligentny system kierowania do modeli

---

### 📕 Sesja 06: Potok wieloetapowy
**Plik**: `session06_models_pipeline.ipynb`  
**Czas trwania**: 30–45 minut  
**Wymagania wstępne**: Sesje 01, 06: Router  
**Poziom trudności**: ⭐⭐⭐ Zaawansowany

**Czego się nauczysz**:
- Tworzyć wieloetapowe potoki AI (planowanie → wykonanie → udoskonalanie)
- Integrować router na potrzeby inteligentnego wyboru modelu
- Implementować obsługę błędów i odzyskiwanie działania potoku
- Monitorować wydajność i etapy potoku
- Projektować skalowalne architektury, w których modele są narzędziami

**Kluczowe pojęcia**: Architektura potoku, przetwarzanie wieloetapowe, odzyskiwanie po błędach, wzorce skalowalności

**Co zbudujesz**: Inteligentny potok wieloetapowy z kierowaniem

---

## 🚀 Rozpoczęcie pracy

### Wymagania wstępne

**Wymagania systemowe**:
- **System operacyjny**: Windows 10/11, macOS 11+ lub Linux (Ubuntu 20.04+)
- **Pamięć RAM**: minimum 8 GB, zalecane 16 GB lub więcej
- **Pamięć masowa**: co najmniej 10 GB wolnego miejsca na modele
- **Sprzęt**: procesor z AVX2; GPU (CUDA, Qualcomm NPU) opcjonalnie

**Wymagania dotyczące oprogramowania**:
- **Python 3.11+** z pip
- **Jupyter Notebook** lub **VS Code** z rozszerzeniem Jupyter
- **Microsoft Foundry Local** zainstalowane i skonfigurowane
- **Git** (do sklonowania repozytorium)

### Etapy instalacji

#### 1. Zainstaluj Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Weryfikacja instalacji**:
```bash
foundry --version
```

#### 2. Skonfiguruj środowisko Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Uruchom Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Uruchom Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Szybka weryfikacja

Uruchom to w komórce Pythona, aby zweryfikować konfigurację:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Oczekiwany wynik**: Powitanie wygenerowane przez model lokalny.

---

## 📝 Dobre praktyki warsztatowe

### Dla prowadzących

**Przed warsztatami**:
- ✅ Wyślij instrukcje instalacji z tygodniowym wyprzedzeniem
- ✅ Przetestuj wszystkie notesy na docelowym sprzęcie
- ✅ Przygotuj przewodnik rozwiązywania typowych problemów
- ✅ Przygotuj modele zapasowe (phi-3.5-mini, jeśli phi-4-mini nie działa)
- ✅ Utwórz wspólny kanał czatu na pytania

**Podczas warsztatów**:
- ✅ Zacznij od szybkiego sprawdzenia środowiska (5 minut)
- ✅ Od razu udostępnij zasoby dotyczące rozwiązywania problemów
- ✅ Zachęcaj do eksperymentowania i wprowadzania modyfikacji
- ✅ Planuj przerwy z głową (po każdych 2 sesjach)
- ✅ Zapewnij dostępność asystentów do indywidualnej pomocy

**Po warsztatach**:
- ✅ Udostępnij kompletne, działające notesy i rozwiązania
- ✅ Udostępnij linki do dodatkowych materiałów
- ✅ Przygotuj ankietę z opiniami, aby usprawnić warsztaty
- ✅ Zorganizuj dyżury konsultacyjne, by odpowiedzieć na dodatkowe pytania

### Dla uczestników

**Wykorzystaj naukę jak najlepiej**:
- ✅ Przygotuj środowisko przed rozpoczęciem warsztatów
- ✅ Samodzielnie uruchom każdą komórkę kodu (nie ograniczaj się do czytania)
- ✅ Eksperymentuj z parametrami i promptami
- ✅ Notuj spostrzeżenia i potencjalne problemy
- ✅ Zadawaj pytania, gdy napotkasz trudności (inni prawdopodobnie mają to samo pytanie)

**Typowe pułapki, których należy unikać**:
- ❌ Pomijanie kolejności uruchamiania komórek (uruchamiaj je po kolei)
- ❌ Niedokładne czytanie komunikatów o błędach
- ❌ Pośpiech i brak zrozumienia
- ❌ Ignorowanie objaśnień w Markdown
- ❌ Niezapisywanie zmodyfikowanych notesów

**Wskazówki dotyczące debugowania**:
1. **Usługa nie działa**: Sprawdź `foundry server status`
2. **Błędy importu**: Sprawdź, czy środowisko wirtualne jest aktywne
3. **Nie znaleziono modelu**: Uruchom `foundry model list` aby wyświetlić listę załadowanych modeli
4. **Niska wydajność**: Sprawdź użycie pamięci RAM i zamknij inne aplikacje
5. **Nieoczekiwane wyniki**: Uruchom ponownie jądro i wykonaj wszystkie komórki od początku

---

## 🔗 Dodatkowe zasoby

### Materiały warsztatowe

- **[Główny przewodnik warsztatowy](../Readme.md)** - Przegląd, cele nauczania, efekty zawodowe
- **[Przykłady w Pythonie](../../../../Workshop/samples)** - Odpowiednie skrypty Pythona do każdej sesji
- **[Przewodniki po sesjach](../../../../Workshop)** - Szczegółowe przewodniki w formacie Markdown (Session01-06)
- **[Skrypty](../../../../Workshop/scripts)** - Narzędzia do walidacji i testowania
- **[Rozwiązywanie problemów](./TROUBLESHOOTING.md)** - Typowe problemy i rozwiązania
- **[Szybki start](./quickstart.md)** - Skrócony przewodnik dla początkujących

### Dokumentacja

- **[Dokumentacja Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Oficjalna dokumentacja Microsoft
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Dokumentacja referencyjna OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentacja modeli osadzających
- **[Framework RAGAS](https://docs.ragas.io/)** - Metryki oceny RAG

### Społeczność

- **[Dyskusje na GitHubie](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Zadawaj pytania, dziel się projektami
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Bieżące wsparcie społeczności
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Pytania i odpowiedzi techniczne

---

## 🎯 Zalecane ścieżki nauki

### Ścieżka dla początkujących (Zacznij tutaj)

1. **Sesja 01** - Uruchomienie czatu
2. **Sesja 02** - Potok RAG
3. **Sesja 03** - Testy porównawcze modeli

**Czas**: ~2 godziny | **Zakres**: Podstawowe wzorce

---

### Ścieżka średnio zaawansowana

1. Ukończ ścieżkę dla początkujących
2. **Sesja 02** - Ocena RAG
3. **Sesja 04** - Porównanie modeli

**Czas**: ~4 godziny | **Zakres**: Jakość i optymalizacja

---

### Ścieżka zaawansowana (Całe warsztaty)

1. Ukończ ścieżkę średnio zaawansowaną
2. **Sesja 05** - Orkiestrator wieloagentowy
3. **Sesja 06** - Router modeli
4. **Sesja 06** - Potok wieloetapowy

**Czas**: ~6 godzin | **Zakres**: Wzorce dla środowisk produkcyjnych

---

### Ścieżka projektu własnego

1. Ukończ ścieżkę dla początkujących (Sesje 01–03)
2. Wybierz JEDNĄ zaawansowaną sesję zależnie od celu:
   - **Tworzenie aplikacji RAG?** → Ocena w sesji 02
   - **Optymalizacja wydajności?** → Porównanie w sesji 04
   - **Złożone przepływy pracy?** → Orkiestrator w sesji 05
   - **Skalowalna architektura?** → Router + potok w sesji 06

**Czas**: ~3 godziny | **Zakres**: Umiejętności związane z konkretnym projektem

---

## 📊 Miary sukcesu

Śledź postępy, korzystając z tych kamieni milowych:

- [ ] **Konfiguracja gotowa** - Foundry Local działa, wszystkie zależności są zainstalowane
- [ ] **Pierwszy czat** - Ukończono sesję 01, czat strumieniowy działa
- [ ] **Utworzono RAG** - Ukończono sesję 02, system pytań i odpowiedzi na podstawie dokumentów działa
- [ ] **Przetestowano modele** - Ukończono sesję 03, zebrano dane o wydajności
- [ ] **Przeanalizowano kompromisy** - Ukończono sesję 04, udokumentowano kryteria wyboru modelu
- [ ] **Skoordynowano agentów** - Ukończono sesję 05, system wieloagentowy działa
- [ ] **Wdrożono routing** - Ukończono sesję 06, inteligentny wybór modelu działa
- [ ] **Projekt własny** - Zastosowano wzorce z warsztatów we własnym przypadku użycia

---

## 🤝 Współtworzenie

Znalazłeś problem lub masz sugestię? Zachęcamy do współtworzenia!

- **Zgłoś problem**: [Zgłoszenia w GitHubie](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Zaproponuj ulepszenia**: [Dyskusje na GitHubie](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Prześlij PR-y**: Zapoznaj się z [Wytycznymi dotyczącymi współtworzenia](../../AGENTS.md)

---

## 📄 Licencja

Te warsztaty są częścią repozytorium [EdgeAI dla początkujących](https://github.com/microsoft/edgeai-for-beginners) i są udostępniane na licencji [MIT](../../../../LICENSE).

---

**Gotowy, by tworzyć gotowe do wdrożenia aplikacje Edge AI?**  
**Zacznij od [Sesja 01: Uruchomienie czatu](./session01_chat_bootstrap.ipynb) →**

---

*Ostatnia aktualizacja: 8 października 2025 | Wersja warsztatów: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->