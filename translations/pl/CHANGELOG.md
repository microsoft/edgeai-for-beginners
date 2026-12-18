# Dziennik zmian

Wszystkie istotne zmiany w EdgeAI for Beginners są dokumentowane tutaj. W projekcie stosuje się wpisy z datami i format Keep a Changelog (Dodano, Zmieniono, Naprawiono, Usunięto, Dokumentacja, Przeniesiono).

## 2026-12-13

### Zmieniono
- Przeniesiono przykłady chmury Azure ze starego `2024-08-01-preview` punktu końcowego do ogólnie dostępnego interfejsu API Microsoft Foundry Models v1 `/openai/v1/`.
- Zaktualizowano minimalną wymaganą wersję pakietu Python OpenAI SDK do 3.68.0 w wymaganiach kursu i przykładach instalacji.
- Udokumentowano, że Foundry Local jest produktem ogólnie dostępnym, a jego bieżący pakiet Python SDK pozostaje w fazie Alpha w PyPI, zaś interfejs CLI — w fazie Preview; kurs nadal przypina najnowszą wersję pakietu Python, ponieważ nie potwierdzono wydania Python SDK w wersji GA.
- Zaktualizowano przypięte wersje zależności Workshop do najnowszych wydań obsługujących minimalną wymaganą w kursie wersję Python 3.11: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 i Rich 15.0.0. NumPy 2.5 i scikit-learn 1.10 wymagają Python 3.12.
- Zaktualizowano `requests` przypiętą wersję Module08 do 2.34.2.
- Przeniesiono przykładowy kod RAGAS i notebook z Workshop Session 2 z wycofanych `ragas.metrics` instancji i `evaluate()` wywołania na `ragas.metrics.collections` z `llm_factory`.
- Zaktualizowano przykłady LangChain i Semantic Kernel w próbce 10 Module08, aby używały LangChain 1.x `create_agent` oraz `async_client` i argumentów słów kluczowych Semantic Kernel `kernel.invoke` , a także podniesiono odpowiadające im minimalne wymagane wersje.

### Usunięto
- Usunięto wycofany backport `asyncio` z PyPI z próbek 09 i 10 Module08; `asyncio` jest dostarczany z Pythonem.
- Usunięto nieużywaną zależność `langchain-community` z próbki 10 Module08.

## 2026-12-12

### Zmieniono
- Zaktualizowano przykłady Foundry Local CLI, aby używały aktualnych poleceń `foundry run`, `foundry server`i/pamięci podręcznej modeli.
- Wyjaśniono, że Foundry Local przypisuje dynamiczny port, a w próbkach należy używać punktu końcowego wyświetlanego przez `foundry server status`.
- Usunięto niepoparte twierdzenia o łącznym czasie trwania kursu i wydajności Phi Silica.
- Zaktualizowano zalecenia dotyczące Gemma i Qwen, aby rozróżniały dostępne wagi modeli od warunków licencji oraz odwoływały się do aktualnych kart modeli.

### Naprawiono
- Poprawiono dopasowywanie importów w skrypcie walidacyjnym Workshop oraz błąd składni Python.
- Zaktualizowano narzędzie smoke testów Workshop, aby uruchamiało próbki jako moduły i używało aktualnych poleceń stanu Foundry Local.
- Poprawiono linter Markdown CLI, aby dopuszczał obsługiwane polecenia `foundry model info`, `download`i `unload` ; przywrócono ich angielskie przykłady i dodano testy regresyjne.
- Zaktualizowano zależność Chainlit w próbce czatu Module08 do aktualnej, poprawionej wersji.

## 2025-10-30

### Dodano — kompleksowe rozszerzenie AI Agents w Module06
- **Integracja z Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Kompleksowa sekcja dotycząca Microsoft Agent Framework do tworzenia agentów gotowych do wdrożeń produkcyjnych
  - Szczegółowe wzorce integracji z Foundry Local na potrzeby wdrożeń brzegowych
  - Przykłady orkiestracji wielu agentów z wyspecjalizowanymi modelami SLM
  - Wzorce wdrożeń korporacyjnych obejmujące zarządzanie zasobami i monitorowanie
  - Funkcje bezpieczeństwa i zgodności dla brzegowych systemów agentowych
  - Przykłady wdrożeń w rzeczywistych warunkach (handel detaliczny, opieka zdrowotna, obsługa klienta)

- **Strategie wdrażania produkcyjnego agentów SLM**:
  - **Foundry Local**: Kompletna dokumentacja środowiska uruchomieniowego brzegowej AI klasy korporacyjnej, obejmująca instalację, konfigurację i wzorce produkcyjne
  - **Ollama**: Rozszerzone wdrożenie zorientowane na społeczność, obejmujące kompleksowe monitorowanie i zarządzanie modelami
  - **VLLM**: Wysokowydajny silnik wnioskowania z zaawansowanymi technikami optymalizacji i funkcjami klasy korporacyjnej
  - Listy kontrolne wdrożeń produkcyjnych i tabele porównawcze dla wszystkich trzech platform

- **Rozszerzenie struktur SLM zoptymalizowanych pod kątem urządzeń brzegowych**:
  - **ONNX Runtime**: Nowa, kompleksowa sekcja dotycząca wieloplatformowego wdrażania agentów SLM
  - Uniwersalne wzorce wdrażania w systemach Windows, Linux, macOS, iOS i Android
  - Opcje akceleracji sprzętowej (CPU, GPU, NPU) z automatycznym wykrywaniem
  - Funkcje gotowe do wdrożeń produkcyjnych i optymalizacje specyficzne dla agentów
  - Kompletne przykłady implementacji z integracją Microsoft Agent Framework

- **Materiały źródłowe i dalsza lektura**:
  - Kompleksowa biblioteka zasobów z ponad 100 wiarygodnymi źródłami
  - Najważniejsze artykuły naukowe dotyczące agentów AI i małych modeli językowych
  - Oficjalna dokumentacja wszystkich głównych struktur i narzędzi
  - Raporty branżowe, analizy rynku i techniczne testy porównawcze
  - Materiały edukacyjne, konferencje i fora społeczności
  - Standardy, specyfikacje i struktury zgodności

### Zmieniono — unowocześnienie treści Module06
- **Ulepszone cele nauczania**: Dodano kompetencje w zakresie Microsoft Agent Framework i wdrażania brzegowego
- **Nacisk na produkcję**: Przesunięto akcent z zagadnień koncepcyjnych na wskazówki gotowe do implementacji, wraz z przykładami produkcyjnymi
- **Przykłady kodu**: Zaktualizowano wszystkie przykłady, aby korzystały z nowoczesnych wzorców SDK i najlepszych praktyk
- **Wzorce architektury**: Dodano hierarchiczne architektury agentów oraz koordynację między urządzeniami brzegowymi a chmurą
- **Optymalizacja wydajności**: Rozszerzono o zalecenia dotyczące zarządzania zasobami i automatycznego skalowania

### Dokumentacja — ulepszenie struktury Module06
- **Kompleksowe omówienie Agent Framework**: Od podstawowych pojęć po wdrożenia korporacyjne
- **Strategie wdrażania produkcyjnego**: Kompletne przewodniki dotyczące Foundry Local, Ollama i VLLM
- **Optymalizacja wieloplatformowa**: Dodano ONNX Runtime do wdrażania uniwersalnego
- **Biblioteka zasobów**: Obszerne materiały źródłowe ułatwiające dalszą naukę i implementację

### Dodano — aktualizacja dokumentacji Model Context Protocol w Module06 (MCP) Aktualizacja dokumentacji
- **Unowocześnienie wprowadzenia do MCP** (`Module06/03.IntroduceMCP.md`):
  - Zaktualizowano zgodnie z najnowszymi specyfikacjami MCP z modelcontextprotocol.io (wersja z 2025-06-18)
  - Dodano oficjalną analogię USB-C, ilustrującą standaryzowane połączenia aplikacji AI
  - Zaktualizowano sekcję architektury, dodając oficjalny projekt dwuwarstwowy (Warstwa danych + warstwa transportowa)
  - Rozszerzono dokumentację podstawowych elementów o elementy serwera (Narzędzia, zasoby, prompty) oraz elementy klienta (Próbkowanie, elicytacja, rejestrowanie)

- **Kompleksowe materiały i źródła dotyczące MCP**:
  - Dodano **MCP dla początkujących** odnośnik (https://aka.ms/mcp-for-beginners) 
  - Oficjalna dokumentacja i specyfikacje MCP (modelcontextprotocol.io)
  - Zasoby dla deweloperów, w tym MCP Inspector i implementacje referencyjne
  - Standardy techniczne (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Dodano — integracja Qualcomm QNN w Module04
- **Nowa sekcja 7: pakiet optymalizacyjny Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Kompleksowy przewodnik liczący ponad 400 wierszy, obejmujący ujednoliconą strukturę wnioskowania AI Qualcomm
  - Szczegółowe omówienie heterogenicznego przetwarzania (NPU Hexagon, GPU Adreno, CPU Kryo)
  - Optymalizacja uwzględniająca sprzęt dla platform Snapdragon, z inteligentnym rozdzielaniem obciążenia
  - Zaawansowane techniki kwantyzacji (INT8, INT16, precyzja mieszana) na potrzeby wdrożeń mobilnych
  - Optymalizacja wnioskowania pod kątem niskiego zużycia energii, dla urządzeń zasilanych baterią i aplikacji działających w czasie rzeczywistym
  - Kompletny przewodnik instalacji z konfiguracją QNN SDK i środowiska
  - Praktyczne przykłady: konwersja PyTorch do QNN, optymalizacja wielu backendów, generowanie plików binarnych kontekstu
  - Zaawansowane wzorce użycia: konfiguracja niestandardowego backendu, dynamiczna kwantyzacja, profilowanie wydajności
  - Kompleksowa sekcja rozwiązywania problemów i zasoby społeczności

- **Ulepszona struktura Module04**:
  - Zaktualizowano README.md, dodając 7 kolejnych sekcji (wcześniej 6)
  - Dodano Qualcomm QNN do tabeli testów porównawczych wydajności (5–15 razy większa szybkość, 50–80% mniejsze zużycie pamięci)
  - Kompleksowe efekty nauczania dotyczące wdrażania AI na urządzeniach mobilnych i optymalizacji zużycia energii

### Zmieniono — aktualizacje dokumentacji Module04
- **Ulepszenie dokumentacji Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Dodano obszerną sekcję „Repozytorium przepisów Olive” obejmującą ponad 100 gotowych przepisów optymalizacyjnych
  - Szczegółowe omówienie obsługiwanych rodzin modeli (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Praktyczne przykłady dostosowywania przepisów i udziału społeczności
  - Rozszerzono o testy porównawcze wydajności i wskazówki dotyczące integracji

- **Zmiana kolejności sekcji w Module04**:
  - Apple MLX przeniesiono do sekcji 5 (wcześniej sekcja 6)
  - Syntezę przepływu pracy przeniesiono do sekcji 6 (wcześniej sekcja 7)  
  - Qualcomm QNN umieszczono w sekcji 7 (wyspecjalizowane urządzenia mobilne/i nacisk na urządzenia brzegowe)
  - Odpowiednio zaktualizowano wszystkie odwołania do plików i linki nawigacyjne

### Naprawiono — walidacja próbek Workshop
- **chat_bootstrapwalidacja i naprawa .py**:
  - Naprawiono uszkodzoną instrukcję importu (`util.util.workshop_utils` → `util.workshop_utils`)
  - Utworzono brakujący plik `__init__.py` w pakiecie util, aby zapewnić prawidłowe rozpoznawanie modułów Python
  - Zainstalowano wymagane zależności (openai, foundry-local-sdk) w środowisku conda
  - Pomyślnie zweryfikowano uruchamianie próbek z domyślnymi i niestandardowymi promptami
  - Potwierdzono integrację z usługą Foundry Local i ładowanie modeli (phi-4-mini z optymalizacją CUDA)

### Dokumentacja — kompleksowe aktualizacje przewodnika
- **Całkowicie przebudowano plik README.md Module04**:
  - Dodano Qualcomm QNN jako główną strukturę optymalizacyjną obok OpenVINO, Olive i MLX
  - Zaktualizowano efekty nauczania w rozdziale, uwzględniając wdrażanie AI na urządzeniach mobilnych i optymalizację zużycia energii
  - Ulepszono tabelę porównania wydajności o wskaźniki QNN i zastosowania mobilne/zastosowania brzegowe
  - Zachowano logiczny przebieg od rozwiązań korporacyjnych do optymalizacji specyficznych dla platform

- **Odnośniki i nawigacja**:
  - Zaktualizowano wszystkie linki wewnętrzne i odwołania do plików, uwzględniając nową numerację sekcji
  - Rozszerzono opis syntezy przepływu pracy o środowiska mobilne, komputerowe i chmurowe
  - Dodano kompleksowe linki do zasobów ekosystemu deweloperskiego Qualcomm

## 2025-10-08

### Dodano — kompleksowa aktualizacja Workshop
- **Całkowicie przepisano plik README.md Workshop**:
  - Dodano kompleksowe wprowadzenie wyjaśniające wartość Edge AI (prywatność, wydajność, koszty)
  - Utworzono 6 głównych celów nauczania wraz ze szczegółowymi kompetencjami
  - Dodano tabelę efektów nauczania z rezultatami i macierzą kompetencji
  - Dodano sekcję umiejętności przydatnych w karierze, podkreślającą znaczenie dla branży
  - Dodano przewodnik szybkiego startu z wymaganiami wstępnymi i konfiguracją w 3 krokach
  - Utworzono tabele zasobów dla przykładów Python (8 plików z czasami uruchomienia)
  - Dodano tabelę notebooków Jupyter (8 notebooków z ocenami poziomu trudności)
  - Utworzono tabelę dokumentacji (7 kluczowych dokumentów ze wskazówkami „Kiedy używać”)
  - Dodano zalecenia dotyczące ścieżek nauki dla różnych poziomów zaawansowania

- **Infrastruktura walidacji i testowania Workshop**:
  - Utworzono `scripts/validate_samples.py` — kompleksowe narzędzie do walidacji składni, importów i najlepszych praktyk
  - Utworzono `scripts/test_samples.py` — narzędzie do smoke testów wszystkich próbek Python
  - Dodano dokumentację walidacji do `scripts/README.md`

- **Kompleksowa dokumentacja**:
  - Utworzono `SAMPLES_UPDATE_SUMMARY.md` — szczegółowy przewodnik liczący ponad 400 wierszy, omawiający wszystkie ulepszenia
  - Utworzono `UPDATE_COMPLETE.md` — podsumowanie dla kierownictwa dotyczące zakończenia aktualizacji
  - Utworzono `QUICK_REFERENCE.md` — skróconą ściągawkę do Workshop

### Zmieniono — unowocześnienie próbek Python w Workshop
- **Zaktualizowano wszystkie 8 próbek Python zgodnie z najlepszymi praktykami**:
  - Ulepszono obsługę błędów, dodając bloki try-except wokół wszystkich operacji wejścia/i wyjścia
  - Dodano wskazówki typów i kompleksowe docstringi
  - Wdrożono spójny wzorzec [INFO]/[ERROR]/[RESULT] rejestrowania
  - Zabezpieczono opcjonalne importy, dodając wskazówki instalacyjne
  - Ulepszono informacje zwrotne dla użytkownika we wszystkich próbkach

- **session01/chat_bootstrap.py**:
  - Ulepszono inicjalizację klienta, dodając kompleksowe komunikaty o błędach
  - Ulepszono obsługę błędów strumieniowania, dodając walidację fragmentów
  - Ulepszono obsługę wyjątków w przypadku niedostępności usługi

- **session02/rag_pipeline.py**:
  - Dodano zabezpieczenia importów sentence-transformers wraz ze wskazówkami instalacyjnymi
  - Ulepszono obsługę błędów operacji osadzania i generowania
  - Ulepszono formatowanie danych wyjściowych, stosując uporządkowane wyniki

- **session02/rag_eval_ragas.py**:
  - Zabezpieczono opcjonalne importy (ragas, datasets) za pomocą przyjaznych dla użytkownika komunikatów o błędach
  - Dodano obsługę błędów dotyczących metryk ewaluacji
  - Ulepszono formatowanie wyników ewaluacji

- **session03/benchmark_oss_models.py**:
  - Zaimplementowano łagodne ograniczanie funkcjonalności (kontynuacja działania w przypadku awarii modeli)
  - Dodano szczegółowe raportowanie postępu i obsługę błędów dla poszczególnych modeli
  - Ulepszono obliczanie statystyk, zapewniając kompleksowe odzyskiwanie po błędach

- **session04/model_compare.py**:
  - Dodano wskazówki typów (typy zwracane Tuple)
  - Ulepszono formatowanie danych wyjściowych, stosując uporządkowane wyniki JSON
  - Zaimplementowano obsługę błędów dla poszczególnych modeli wraz z odzyskiwaniem po błędach

- **session05/agents_orchestrator.py**:
  - Ulepszono Agent.act() o kompleksowe docstringi
  - Dodano obsługę błędów w potoku wraz z rejestrowaniem każdego etapu
  - Ulepszono zarządzanie pamięcią i śledzenie stanu

- **session06/models_router.py**:
  - Ulepszono dokumentację funkcji wszystkich komponentów routingu
  - Dodano szczegółowe rejestrowanie w funkcji route() funkcja
  - Ulepszono wyniki testów, stosując uporządkowane rezultaty

- **session06/models_pipeline.py**:
  - Dodano obsługę błędów do funkcji chat() pomocniczej
  - Ulepszono potok() o rejestrowanie etapów i raportowanie postępu
  - Ulepszono funkcję main() o kompleksowe odzyskiwanie po błędach

### Dokumentacja — ulepszenie dokumentacji Workshop
- Zaktualizowano główny plik README.md, dodając sekcję Workshop, która przedstawia praktyczną ścieżkę nauki
- Ulepszono STUDY_GUIDE.md, dodając kompleksową sekcję Workshop, obejmującą:
  - Cele nauczania i obszary tematyczne
  - Pytania do samooceny
  - Ćwiczenia praktyczne z szacowanym czasem
  - Podział czasu na naukę intensywną i w niepełnym wymiarze godzin
  - Dodano Workshop do szablonu śledzenia postępów
- Zaktualizowano przewodnik podziału czasu: z 20 do 30 godzin (z uwzględnieniem Workshop)
- Dodano opisy próbek Workshop i efekty nauczania do pliku README

### Naprawiono
- Ujednolicono niespójne wzorce obsługi błędów w próbkach Workshop
- Naprawiono błędy importu opcjonalnych zależności, dodając odpowiednie zabezpieczenia
- Uzupełniono brakujące wskazówki typów w kluczowych funkcjach
- Zaradzono niewystarczającym informacjom zwrotnym dla użytkownika w sytuacjach błędów
- Naprawiono problemy walidacyjne dzięki kompleksowej infrastrukturze testowej

---

## 2025-09-23

### Zmieniono — kompleksowa modernizacja Module 08
- **Kompleksowe dostosowanie do wzorców repozytorium Microsoft Foundry-Local**
  - Zaktualizowano wszystkie przykłady kodu, aby korzystały z nowoczesnego `FoundryLocalManager` i integracji z OpenAI SDK
  - Zastąpiono przestarzałe ręczne `requests` wywołania prawidłowym użyciem SDK
  - Dostosowano wzorce implementacji do oficjalnej dokumentacji i przykładów Microsoft

- **Modernizacja 05.AIPoweredAgents.md**:
  - Zaktualizowano orkiestrację wielu agentów, stosując nowoczesne wzorce SDK
  - Udoskonalono implementację koordynatora, dodając zaawansowane funkcje (pętle informacji zwrotnej, monitorowanie wydajności)
  - Dodano kompleksową obsługę błędów i sprawdzanie stanu usług
  - Dodano prawidłowe odwołania do lokalnych przykładów (`samples/05/multi_agent_orchestration.ipynb`)
  - Zaktualizowano przykłady wywoływania funkcji, aby używały nowoczesnego `tools` parametru zamiast przestarzałego `functions`
  - Dodano gotowe do użycia w produkcji wzorce monitorowania i śledzenia statystyk

- **Całkowicie przepisano 06.ModelsAsTools.md**:
  - Zastąpiono podstawowy rejestr narzędzi inteligentnym routerem modeli
  - Dodano oparty na słowach kluczowych wybór modeli dla różnych typów zadań (ogólne, rozumowanie, kod, kreatywne)
  - Zintegrowano konfigurację opartą na środowisku z elastycznym przypisywaniem modeli
  - Udoskonalono rozwiązanie, dodając kompleksowe monitorowanie stanu usług i obsługę błędów
  - Dodano wzorce wdrażania produkcyjnego z monitorowaniem żądań i śledzeniem wydajności
  - Dostosowano do lokalnej implementacji w `samples/06/router.py` i `samples/06/model_router.ipynb`

- **Udoskonalenia struktury dokumentacji**:
  - Dodano sekcje przeglądowe podkreślające modernizację i dostosowanie do SDK
  - Ulepszono czytelność za pomocą emoji i lepszego formatowania
  - Dodano w dokumentacji prawidłowe odwołania do lokalnych plików z przykładami
  - Uwzględniono wskazówki dotyczące implementacji gotowych do produkcji i sprawdzone praktyki

### Dodano
- Kompleksowe sekcje przeglądowe w plikach Module 08, podkreślające integrację z nowoczesnym SDK
- Najważniejsze elementy architektury prezentujące zaawansowane funkcje (systemy wieloagentowe, inteligentne kierowanie)
- Bezpośrednie odwołania do lokalnych implementacji przykładowych, umożliwiające praktyczne zapoznanie się z nimi
- Wskazówki dotyczące wdrażania produkcyjnego, w tym wzorce monitorowania i obsługi błędów
- Interaktywne przykłady w notatnikach Jupyter z zaawansowanymi funkcjami i testami porównawczymi

### Naprawiono
- Rozbieżności między dokumentacją a faktycznymi implementacjami przykładów
- Nieaktualne wzorce użycia SDK w całym Module 08
- Brak odwołań do obszernej biblioteki lokalnych przykładów
- Niespójne podejścia do implementacji w różnych sekcjach

---

## 2025-09-18

### Dodano
- Module 08: Microsoft Foundry Local — kompletny zestaw narzędzi dla programistów
  - Sześć sesji: konfiguracja, integracja z Azure AI Foundry, modele open source, najnowocześniejsze prezentacje, agenci i modele jako narzędzia
  - Przykłady do uruchomienia w `Module08/samples/01`–`06` z instrukcjami dla Windows cmd
    - `01` Szybki czat REST (`chat_quickstart.py`)
    - `02` Szybki start SDK z OpenAI/Obsługa Foundry Local i Azure OpenAI (`sdk_quickstart.py`)
    - `03` Wyświetlanie listy i testy porównawcze CLI (`list_and_bench.cmd`)
    - `04` Prezentacja Chainlit (`app.py`)
    - `05` Orkiestracja wielu agentów (`python -m samples.05.agents.coordinator`)
    - `06` Router modeli jako narzędzi (`router.py`)
- Obsługa Azure OpenAI w przykładzie SDK z Sesji 2, z konfiguracją zmiennych środowiskowych
- `.vscode/settings.json` aby wskazywał na `Module08/.venv` i usprawnić rozpoznawanie modułów przez analizator Pythona
- `.env` z `PYTHONPATH` wskazówką dla VS Code/uwzględniającą Pylance

### Zmieniono
- Domyślny model zmieniono na `phi-4-mini` w dokumentacji i przykładach Module 08; usunięto pozostałe wzmianki o `phi-3.5` w Module 08
- Router (`Module08/samples/06/router.py`) ulepszenia:
  - Wykrywanie punktu końcowego za pomocą `foundry service status` z analizowaniem wyrażeń regularnych
  - `/v1/models` sprawdzanie stanu przy uruchamianiu
  - Rejestr modeli konfigurowany za pomocą zmiennych środowiskowych (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Zaktualizowano wymagania: `Module08/requirements.txt` teraz zawiera `openai` (obok `requests`, `chainlit`)
- Doprecyzowano wskazówki dotyczące przykładu Chainlit i dodano rozwiązywanie problemów; importy są rozpoznawane za pomocą ustawień obszaru roboczego

### Naprawiono
- Rozwiązano problemy z importowaniem:
  - Router nie zależy już od nieistniejącego modułu `utils` ; funkcje umieszczono bezpośrednio w pliku
  - Koordynator korzysta z importu względnego (`from .specialists import ...`) i jest uruchamiany za pomocą ścieżki modułu
  - VS Code/Konfiguracja Pylance umożliwiająca rozpoznawanie `chainlit` i importów pakietów
- Poprawiono drobną literówkę w `STUDY_GUIDE.md` i dodano obsługę Module 08

### Usunięto
- Usunięto nieużywany `Module08/infra/obs.py` i usunięto pusty katalog `infra/` ; wzorce obserwowalności pozostawiono w dokumentacji jako opcjonalne

### Przeniesiono
- Skonsolidowano prezentacje Module 08 w `Module08/samples` w folderach oznaczonych numerami sesji
  - Przeniesiono aplikację Chainlit do `samples/04`
  - Przeniesiono agentów do `samples/05` i dodano pliki `__init__.py` umożliwiające rozpoznawanie pakietów

### Dokumentacja
- Dokumentację sesji Module 08 i wszystkie pliki README przykładów wzbogacono o odwołania do Microsoft Learn i zaufanych dostawców
- `Module08/README.md` zaktualizowano, dodając przegląd przykładów, konfigurację routera i wskazówki dotyczące weryfikacji
- `Module07/README.md` Sekcję Foundry Local dla Windows zweryfikowano na podstawie dokumentacji Learn
- `STUDY_GUIDE.md` zaktualizowano:
  - Dodano Module 08 do przeglądu, harmonogramów i narzędzia do śledzenia postępów
  - Dodano kompleksową sekcję z odnośnikami (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historyczne (podsumowanie)
- Ustanowiono architekturę kursu i moduły (Moduły 01–07)
- Iteracyjna modernizacja treści, standaryzacja formatowania i dodanie studiów przypadków
- Rozszerzono zakres omawianych platform optymalizacyjnych (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Nieopublikowane / Zaległe (propozycje)
- Opcjonalne testy kontrolne poszczególnych przykładów, sprawdzające dostępność Foundry Local
- Przejrzyj tłumaczenia, aby ujednolicić odniesienia do modeli (np. `phi-4-mini`) tam, gdzie to stosowne
- Dodaj minimalną konfigurację pyright, jeśli zespoły wolą ścisłe kontrole w całym obszarze roboczym

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->