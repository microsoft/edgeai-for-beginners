# EdgeAI dla początkujących — warsztaty

> **Praktyczna ścieżka nauki tworzenia gotowych do wdrożenia aplikacji Edge AI**
>
> Opanuj lokalne wdrażanie AI za pomocą Microsoft Foundry Local — od pierwszego uzupełnienia czatu po orkiestrację wielu agentów w ramach 6 kolejnych sesji.

---

## 🎯 Wprowadzenie

Witamy na warsztatach **EdgeAI dla początkujących** — praktycznym przewodniku, który pozwoli Ci samodzielnie tworzyć inteligentne aplikacje działające w całości na lokalnym sprzęcie. Dzięki stopniowo coraz trudniejszym ćwiczeniom z użyciem Microsoft Foundry Local i małych modeli językowych (SLM-ów).

### Dlaczego te warsztaty?

**Rewolucja Edge AI już trwa**

Organizacje na całym świecie przechodzą od AI zależnej od chmury na przetwarzanie brzegowe z trzech kluczowych powodów:

1. **Prywatność i zgodność z przepisami** — przetwarzaj wrażliwe dane lokalnie, bez przesyłania ich do chmury (HIPAA, RODO, regulacje finansowe)
2. **Wydajność** — wyeliminuj opóźnienia sieciowe (50–500 ms lokalnie wobec 500–2000 ms przy komunikacji z chmurą)
3. **Kontrola kosztów** — wyeliminuj opłaty za tokeny API i skaluj rozwiązanie bez kosztów chmury

**Ale Edge AI działa inaczej**

Uruchamianie AI lokalnie wymaga nowych umiejętności:
- doboru i optymalizacji modeli pod kątem ograniczonych zasobów
- zarządzania usługami lokalnymi i akceleracją sprzętową
- projektowania promptów dla mniejszych modeli
- wzorców wdrażania produkcyjnego na urządzeniach brzegowych

**Te warsztaty pozwolą Ci zdobyć te umiejętności**

Podczas sześciu tematycznych sesji przejdziesz od podstawowego przykładu lokalnego czatu do porównywania modeli, wyszukiwania informacji i wzorców wieloagentowych. Wybierz ćwiczenia opcjonalne, uwzględniając swoją konfigurację i dostępny czas.

---

## 📚 Cele nauki

Po ukończeniu tych warsztatów będziesz potrafić:

### Kluczowe kompetencje
1. **Wdrażać lokalne usługi AI i zarządzać nimi**
   - Instalować i konfigurować Microsoft Foundry Local
   - Dobierać odpowiednie modele do wdrożeń brzegowych
   - Zarządzać cyklem życia modelu (pobieranie, ładowanie, buforowanie)
   - Monitorować wykorzystanie zasobów i optymalizować wydajność

2. **Tworzyć aplikacje oparte na AI**
   - Lokalnie implementować uzupełnianie czatu zgodne z OpenAI
   - Projektować skuteczne prompty dla małych modeli językowych
   - Obsługiwać odpowiedzi przesyłane strumieniowo, aby poprawić komfort użytkowania
   - Integrować modele lokalne z istniejącymi aplikacjami

3. **Tworzyć systemy RAG (generowania wspomaganego wyszukiwaniem) —**
   - Tworzyć wyszukiwanie semantyczne z użyciem embeddingów
   - Opierać odpowiedzi LLM na wiedzy specyficznej dla danej dziedziny
   - Oceniać jakość RAG za pomocą standardowych w branży metryk
   - Skalować rozwiązania od prototypu do produkcji

4. **Optymalizować wydajność modeli**
   - Testować wydajność wielu modeli pod kątem konkretnych zastosowań
   - Mierzyć opóźnienie, przepustowość i czas do pierwszego tokenu
   - Dobierać optymalne modele pod kątem szybkości/i jakości
   - Porównywać kompromisy związane z użyciem SLM i LLM w rzeczywistych scenariuszach

5. **Orkiestracja systemów wieloagentowych**
   - Projektować wyspecjalizowanych agentów do różnych zadań
   - Implementować pamięć agentów i zarządzanie kontekstem
   - Koordynować agentów w złożonych przepływach pracy
   - Inteligentnie kierować żądania do różnych modeli

6. **Wdrażać rozwiązania gotowe do produkcji**
   - Implementować obsługę błędów i mechanizmy ponawiania prób
   - Monitorować wykorzystanie tokenów i zasobów systemowych
   - Tworzyć skalowalne architektury oparte na wzorcach modeli jako narzędzi
   - Planować ścieżki migracji z przetwarzania brzegowego do hybrydowego (przetwarzanie brzegowe + chmura)

---

## 🎓 Efekty nauki

### Co zbudujesz

Po zakończeniu tych warsztatów będziesz mieć utworzone:

| Sesja | Rezultat | Prezentowane umiejętności |
|---------|-------------|---------------------|
| **1** | Aplikację czatu z przesyłaniem strumieniowym | Konfiguracja usługi, podstawowe uzupełnianie, obsługa strumieniowa |
| **2** | System RAG z ewaluacją | Embeddingi, wyszukiwanie semantyczne, metryki jakości |
| **3** | Zestaw testów porównawczych wielu modeli | Pomiar wydajności, porównywanie modeli |
| **4** | Porównywarkę SLM i LLM | Analiza kompromisów, strategie optymalizacji |
| **5** | Orkiestrator wielu agentów | Projektowanie agentów, zarządzanie pamięcią, koordynacja |
| **6** | Inteligentny system routingu | Wykrywanie intencji, dobór modeli, skalowalność |

### Macierz kompetencji

| Poziom umiejętności | Sesje 1–2 | Sesje 3–4 | Sesje 5–6 |
|-------------|-------------|-------------|-------------|
| **Początkujący** | ✅ Konfiguracja i podstawy | ⚠️ Wymagające | ❌ Zbyt zaawansowane |
| **Średnio zaawansowany** | ✅ Szybkie przypomnienie | ✅ Kluczowe zagadnienia | ⚠️ Dodatkowe wyzwania |
| **Zaawansowany** | ✅ Przejdź sprawnie | ✅ Doskonalenie | ✅ Wzorce produkcyjne |

### Umiejętności przydatne zawodowo

**Po tych warsztatach będziesz przygotowany do:**

✅ **Tworzenia aplikacji stawiających prywatność na pierwszym miejscu**
- aplikacji medycznych przetwarzających chronione informacje o stanie zdrowia/dane osobowe lokalnie
- usług finansowych spełniających wymogi zgodności
- systemów administracji publicznej wymagających suwerenności danych

✅ **Optymalizacji pod kątem środowisk brzegowych**
- urządzeń IoT o ograniczonych zasobach
- aplikacji mobilnych działających przede wszystkim offline
- systemów czasu rzeczywistego o niskich opóźnieniach

✅ **Projektowania inteligentnych architektur**
- systemów wieloagentowych do złożonych przepływów pracy
- hybrydowych wdrożeń brzegowych i chmurowych
- infrastruktury AI zoptymalizowanej pod kątem kosztów

✅ **Prowadzenia inicjatyw Edge AI**
- oceny przydatności Edge AI w projektach
- doboru odpowiednich modeli i platform
- projektowania skalowalnych lokalnych rozwiązań AI

---

## 🗺️ Struktura warsztatów

### Przegląd sesji (6 sesji × 30 minut = 3 godziny)

| Sesja | Temat | Zakres | Czas trwania |
|---------|-------|-------|----------|
| **1** | Pierwsze kroki z Foundry Local | Instalacja, weryfikacja, pierwsze uzupełnienia | 30 min |
| **2** | Tworzenie rozwiązań AI z użyciem RAG | Inżynieria promptów, embeddingi, ewaluacja | 30 min |
| **3** | Modele open source | Odkrywanie, testowanie i dobór modeli | 30 min |
| **4** | Najnowocześniejsze modele | SLM i LLM, optymalizacja, platformy | 30 min |
| **5** | Agenci oparte na AI | Projektowanie agentów, orkiestracja, pamięć | 30 min |
| **6** | Modele jako narzędzia | Routing, łańcuchy, strategie skalowania | 30 min |

---

## 🚀 Szybki start

### Wymagania wstępne

**Wymagania systemowe:**
- **System operacyjny**: Windows 10/11, macOS 11+ lub Linux (Ubuntu 20.04+)
- **Pamięć RAM**: Minimum 8 GB, zalecane 16 GB lub więcej
- **Miejsce na dysku**: Co najmniej 10 GB wolnego miejsca na modele
- **Procesor**: Nowoczesny procesor obsługujący AVX2
- **GPU** (opcjonalnie): zgodna z CUDA karta graficzna lub NPU firmy Qualcomm do akceleracji

**Wymagania dotyczące oprogramowania:**
- **Python 3.11+** ([Pobierz](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Przewodnik instalacji](#1-install-foundry-local))
- **Git** ([Pobierz](https://git-scm.com/downloads))
- **Visual Studio Code** (zalecane) ([Pobierz](https://code.visualstudio.com/))

### Konfiguracja w 3 krokach

#### 1. Zainstaluj Foundry Local

**Windows:**
```powershell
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
foundry server status
```

**Uruchom Foundry Local na potrzeby tego przykładu, jawnie określając port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Sprawdź, czy działa:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Wyszukiwanie dostępnych modeli**
Aby sprawdzić, które modele są dostępne w instancji Foundry Local, możesz wysłać zapytanie do punktu końcowego modeli:

```bash
# cmd/bash/powershell
foundry model list
```

Korzystanie z punktu końcowego WWW 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Sklonuj repozytorium i zainstaluj zależności

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Uruchom pierwszy przykład

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Gotowe!** Powinna pojawić się odpowiedź strumieniowa dotycząca Edge AI.

---

## 📦 Materiały warsztatowe

### Przykłady w Pythonie

Stopniowo rozbudowywane praktyczne przykłady ilustrujące poszczególne zagadnienia:

| Sesja | Przykład | Opis | Czas wykonania |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Podstawowy czat i przesyłanie strumieniowe | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG z embeddingami | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Ocena jakości RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Testy porównawcze wielu modeli | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Porównanie SLM i LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | System wieloagentowy | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Routing oparty na intencji | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Przepływ wieloetapowy | ~60 s |

### Notatniki Jupyter

Interaktywne poznawanie zagadnień z objaśnieniami i wizualizacjami:

| Sesja | Notatnik | Opis | Poziom trudności |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Podstawy czatu i przesyłanie strumieniowe | ⭐ Początkujący |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Tworzenie systemu RAG | ⭐⭐ Średnio zaawansowany |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Ocena jakości RAG | ⭐⭐ Średnio zaawansowany |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Testy porównawcze modeli | ⭐⭐ Średnio zaawansowany |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Porównywanie modeli | ⭐⭐ Średnio zaawansowany |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orkiestracja agentów | ⭐⭐⭐ Zaawansowany |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Routing według intencji | ⭐⭐⭐ Zaawansowany |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orkiestracja przepływu | ⭐⭐⭐ Zaawansowany |

### Dokumentacja

Szczegółowe przewodniki i materiały referencyjne:

| Dokument | Opis | Kiedy używać |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Przewodnik szybkiej konfiguracji | Rozpoczynasz od zera |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Ściągawka z poleceniami i API | Potrzebujesz szybkich odpowiedzi |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Wzorce i przykłady SDK | Piszesz kod |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Przewodnik po zmiennych środowiskowych | Konfigurujesz przykłady |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Typowe problemy i rozwiązania | Rozwiązywanie problemów |

---

## 🎓 Zalecane ścieżki nauki

### Dla początkujących (3–4 godziny)
1. ✅ Sesja 1: Pierwsze kroki (skup się na konfiguracji i podstawowym czacie)
2. ✅ Sesja 2: Podstawy RAG (na początku pomiń ewaluację)
3. ✅ Sesja 3: Proste testy porównawcze (tylko 2 modele)
4. ⏭️ Na razie pomiń sesje 4–6
5. 🔄 Wróć do sesji 4–6 po utworzeniu pierwszej aplikacji

### Dla programistów na średnim poziomie zaawansowania (3 godziny)
1. ⚡ Sesja 1: Szybka weryfikacja konfiguracji
2. ✅ Sesja 2: Pełny potok RAG z ewaluacją
3. ✅ Sesja 3: Pełny zestaw testów porównawczych
4. ✅ Sesja 4: Optymalizacja modeli
5. ✅ Sesje 5–6: Skup się na wzorcach architektonicznych

### Dla zaawansowanych praktyków (2–3 godziny)
1. ⚡ Sesje 1–3: Szybkie przypomnienie i weryfikacja
2. ✅ Sesja 4: Szczegółowa optymalizacja
3. ✅ Sesja 5: Architektura wieloagentowa
4. ✅ Sesja 6: Wzorce produkcyjne i skalowanie
5. 🚀 Rozszerzenie: utwórz własną logikę routingu i wdrożenia hybrydowe

---

## Pakiet sesji warsztatowych (Skoncentrowane, 30-minutowe laboratoria)

Jeśli realizujesz skondensowany format warsztatów obejmujący 6 sesji, skorzystaj z tych dedykowanych przewodników (każdy odpowiada szerszej dokumentacji modułów powyżej i ją uzupełnia):

| Sesja warsztatowa | Przewodnik | Główny zakres |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Instalacja, weryfikacja, uruchamianie phi i GPT-OSS-20B, akceleracja |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Inżynieria promptów, wzorce RAG, ugruntowanie w danych CSV i dokumentach, migracja |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integracja z Hugging Face, testy porównawcze, dobór modeli |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM i LLM, WebGPU, RAG z Chainlit, akceleracja ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Role agentów, pamięć, narzędzia, orkiestracja |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Routing, łańcuchy, ścieżka skalowania do Azure |

Każdy plik sesji zawiera: abstrakt, cele edukacyjne, 30-minutowy przebieg demonstracji, projekt początkowy, listę kontrolną walidacji, rozwiązywanie problemów oraz odnośniki do oficjalnego pakietu SDK Foundry Local dla języka Python.

### Przykładowe skrypty

Zainstaluj zależności warsztatowe (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Jeśli usługa Foundry Local działa na innym (Windows) komputerze lub maszynie wirtualnej niż macOS, wyeksportuj punkt końcowy:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sesja | Skrypt(y) | Opis |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Uruchomienie usługi i czat strumieniowy |
| 2 | `samples/session02/rag_pipeline.py` | Minimalne RAG (osadzenia w pamięci) |
|   | `samples/session02/rag_eval_ragas.py` | Ocena RAG z użyciem metryk ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Testy porównawcze opóźnień i przepustowości wielu modeli |
| 4 | `samples/session04/model_compare.py` | Porównanie SLM i LLM (opóźnienie i przykładowe dane wyjściowe) |
| 5 | `samples/session05/agents_orchestrator.py` | Potok badawczy z dwoma agentami → redakcyjny |
| 6 | `samples/session06/models_router.py` | Demonstracja routingu opartego na intencji |
|   | `samples/session06/models_pipeline.py` | Wielostopniowy plan/wykonanie/łańcuch udoskonalania |

### Zmienne środowiskowe (Wspólne dla przykładów)

| Zmienna | Zastosowanie | Przykład |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Domyślny alias pojedynczego modelu dla podstawowych przykładów | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Jawny wybór SLM lub większego modelu do porównania | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Lista aliasów rozdzielonych przecinkami do testów porównawczych | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Liczba powtórzeń testu porównawczego dla każdego modelu | `3` |
| `BENCH_PROMPT` | Prompt używany w testach porównawczych | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Model osadzania sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Zastąpienie zapytania testowego dla potoku RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Zastąpienie zapytania dla potoku agentów | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias modelu dla agenta badawczego | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias modelu dla agenta redakcyjnego (może się różnić) | `gpt-oss-20b` |
| `SHOW_USAGE` | Gdy `1`, wyświetla użycie tokenów dla każdego ukończonego żądania | `1` |
| `RETRY_ON_FAIL` | Gdy `1`, ponawia próbę raz w przypadku przejściowych błędów czatu | `1` |
| `RETRY_BACKOFF` | Liczba sekund oczekiwania przed ponowieniem próby | `1.0` |

Jeśli zmienna nie jest ustawiona, skrypty używają rozsądnych wartości domyślnych. W demonstracjach z jednym modelem zwykle wystarczy `FOUNDRY_LOCAL_ALIAS`.

### Moduł narzędziowy

Wszystkie przykłady korzystają teraz ze wspólnego pomocnika `samples/workshop_utils.py` zapewniającego:

* Buforowane `FoundryLocalManager` + tworzenie klienta OpenAI
* `chat_once()` pomocnik z opcjonalnym ponawianiem prób i wyświetlaniem użycia
* Proste raportowanie użycia tokenów (włącz za pomocą `SHOW_USAGE=1`)

Ogranicza to powielanie kodu i podkreśla najlepsze praktyki wydajnej orkiestracji modeli lokalnych.

## Opcjonalne ulepszenia (W różnych sesjach)

| Motyw | Ulepszenie | Sesje | Zmienna środowiskowa / Przełącznik |
|-------|-------------|----------|--------------|
| Deterministyczność | Stała temperatura i stabilne zestawy promptów | 1–6 | Ustaw `temperature=0`, `top_p=1` |
| Widoczność użycia tokenów | Spójne nauczanie o kosztach/i wydajności | 1–6 | `SHOW_USAGE=1` |
| Najpierw pierwszy token ze strumienia | Metryka postrzeganego opóźnienia | 1,3,4,6 | `BENCH_STREAM=1` (benchmark) |
| Odporność na ponawianie prób | Obsługa przejściowego zimnego startu | Wszystkie | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenci wielomodelowi | Specjalizacja ról z użyciem różnych modeli | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Routing adaptacyjny | Heurystyki oparte na intencji i koszcie | 6 | Rozszerz router o logikę eskalacji |
| Pamięć wektorowa | Długoterminowe przypominanie semantyczne | 2,5,6 | Zintegruj FAISS/indeks osadzeń Chroma |
| Eksport śladów | Audyt i ocena | 2,5,6 | Dołączaj wiersze JSON dla każdego kroku |
| Kryteria oceny jakości | Śledzenie jakościowe | 3–6 | Dodatkowe prompty oceniające |
| Testy dymne | Szybka walidacja przed warsztatem | Wszystkie | `python Workshop/tests/smoke.py` |

### Deterministyczne szybkie rozpoczęcie

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Przy identycznych danych wejściowych należy oczekiwać stabilnej liczby tokenów przy kolejnych powtórzeniach.

### Ocena RAG (Sesja 2)

Użyj `rag_eval_ragas.py` do obliczenia trafności odpowiedzi, wierności i precyzji kontekstu na niewielkim syntetycznym zbiorze danych:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Rozszerz przykład, dostarczając większy plik JSONL z pytaniami, kontekstami i wzorcowymi odpowiedziami, a następnie przekształcając go w zbiór danych Hugging Face `Dataset`.

## Dodatek: poprawność poleceń CLI

Warsztat celowo korzysta wyłącznie z obecnie udokumentowanych / stabilnych poleceń CLI Foundry Local.

### Używane stabilne polecenia

| Kategoria | Polecenie | Zastosowanie |
|----------|---------|---------|
| Podstawowe | `foundry --version` | Wyświetl zainstalowaną wersję |
| Usługa | `foundry server start` | Uruchom usługę lokalną (jeśli nie uruchamia się automatycznie) |
| Usługa | `foundry server status` | Wyświetl stan usługi |
| Modele | `foundry model list` | Wyświetl katalog / dostępnych modeli |
| Modele | `foundry model download <alias>` | Pobierz wagi modelu do pamięci podręcznej |
| Modele | `foundry run <alias>` | Uruchom model; w razie potrzeby CLI pobierze go |
| Modele | `foundry model unload <alias>` | Usuń model z pamięci |
| Modele | `foundry complete <model> "<prompt>"` | Wyślij jednorazowy prompt |
| Usługa | `foundry server stop` | Zatrzymaj serwer Foundry Local |
| Pamięć podręczna | `foundry cache remove <alias>` | Usuń model z pamięci podręcznej |
| Pamięć podręczna | `foundry cache list` | Wyświetl listę pobranych (i zapisanych w pamięci podręcznej) modeli |

### Schemat jednorazowego promptu

Zamiast przestarzałego `model chat` podpolecenia użyj:

```powershell
foundry complete <alias> "Your question here"
```

Uruchamia to pojedynczy cykl/odpowiedzi na prompt, a następnie kończy działanie.

### Usunięte / Unikane schematy

| Przestarzałe / Nieudokumentowane | Zamiennik / Wskazówki |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Użyj zwykłego `foundry model list` |
| `foundry model list --cached` | Użyj `foundry cache list` |
| `foundry model stats <model>` | Użyj skryptu porównawczego w Pythonie i narzędzi systemu operacyjnego (Menedżer zadań / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Testy porównawcze i telemetria

- Opóźnienie, p95, tokeny/s: `samples/session03/benchmark_oss_models.py`
- Opóźnienie do pierwszego tokenu (strumieniowania): ustaw `BENCH_STREAM=1`
- Zużycie zasobów: monitory systemowe (Menedżer zadań, Monitor aktywności, `nvidia-smi`).

Gdy nowe polecenia telemetrii CLI ustabilizują się w projekcie nadrzędnym, będzie można je dodać, wprowadzając minimalne zmiany w plikach Markdown sesji.

### Automatyczna kontrola lintowania

Automatyczny linter zapobiega ponownemu wprowadzaniu przestarzałych schematów CLI w blokach kodu w plikach Markdown:

Skrypt: `Workshop/scripts/lint_markdown_cli.py`

Przestarzałe schematy są blokowane w blokach kodu.

Zalecane zamienniki:
| Przestarzałe | Zamiennik |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Skrypt porównawczy + narzędzia systemowe |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Uruchom lokalnie:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Akcja GitHub: `.github/workflows/markdown-cli-lint.yml` uruchamia się przy każdym wypchnięciu zmian i każdym PR.

Opcjonalny hak pre-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabela szybkiej migracji z CLI do SDK

| Zadanie | Jednowierszowe polecenie CLI | Odpowiednik w SDK (Python) Uwagi | Uwagi |
|------|---------------|-------------------------|-------|
| Uruchom model raz (prompt) | `foundry complete qwen3-0.6b "Hello"` | Zainicjuj `FoundryLocalManager` za pomocą `Configuration`, użyj `manager.catalog.get_model("qwen3-0.6b")`, pobierz/model, wywołaj `manager.start_web_service()`, a następnie użyj `manager.urls[0] + "/v1"` | Singleton SDK 2.5.0 i opcjonalny wzorzec usługi sieciowej |
| Pobierz (do pamięci podręcznej) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Wyszukaj model w katalogu SDK |
| Wyświetl katalog | `foundry model list` | `# use manager for each alias or maintain known list` | CLI agreguje wyniki; SDK obecnie tworzy instancję dla każdego aliasu |
| Wyświetl modele w pamięci podręcznej | `foundry cache list` | Użyj CLI Foundry Local, aby sprawdzić pobrane modele | SDK 2.5.0 zarządza modelami za pośrednictwem katalogu |
| Pobierz adres URL punktu końcowego | (niejawny) | `manager.urls[0] + "/v1"` | Wymaga skonfigurowania opcjonalnej usługi sieciowej |
| Rozgrzej model | `foundry run <alias>` następnie pierwszy prompt | `chat_once(alias, messages=[...])` (narzędzie) | Narzędzia obsługują rozgrzewanie modelu w celu ograniczenia początkowego opóźnienia zimnego startu |
| Zmierz opóźnienie | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (lub nowy skrypt eksportujący) | Wybierz skrypt, aby uzyskać spójne metryki |
| Zatrzymaj / wyładuj model | `foundry model unload <alias>` | (Nie jest dostępne — uruchom ponownie usługę / proces) | Zwykle nie jest to potrzebne w ramach warsztatu |
| Pobierz użycie tokenów | (wyświetl dane wyjściowe) | `resp.usage.total_tokens` | Dostępne, jeśli zaplecze zwraca obiekt użycia |

## Eksport do Markdown z testu porównawczego

Użyj skryptu `Workshop/scripts/export_benchmark_markdown.py` aby przeprowadzić nowy test porównawczy (ta sama logika co w `samples/session03/benchmark_oss_models.py`) i wygenerować tabelę Markdown przyjazną dla GitHub oraz surowy plik JSON.

### Przykład

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Wygenerowane pliki:
| Plik | Zawartość |
|------|----------|
| `benchmark_report.md` | Tabela Markdown + wskazówki interpretacyjne |
| `benchmark_report.json` | Tablica surowych metryk (do porównywania zmian / śledzenie trendów) |

Ustaw `BENCH_STREAM=1` w środowisku, aby uwzględnić opóźnienie do pierwszego tokenu, jeśli jest obsługiwane.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->