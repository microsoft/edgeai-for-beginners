# Sesja 6: Foundry Local – modele jako narzędzia

## Streszczenie

Traktuj modele jako komponowalne narzędzia w ramach lokalnej warstwy operacyjnej AI. Ta sesja pokazuje, jak łączyć wiele wyspecjalizowanych modeli SLM/i wywołań LLM, selektywnie kierować zadania i udostępniać aplikacjom ujednolicony interfejs SDK. Zbudujesz lekki router modeli + planer zadań, zintegrujesz go ze skryptem aplikacji i nakreślisz ścieżkę skalowania do Azure AI Foundry na potrzeby obciążeń produkcyjnych.

## Cele nauki

- **Konceptualizuj** modele jako atomowe narzędzia z zadeklarowanymi możliwościami
- **Kieruj** żądania na podstawie intencji / heurystycznego oceniania
- **Łącz** wyniki w wieloetapowych zadaniach (dekomponuj → rozwiązuj → udoskonalaj)
- **Integruj** ujednolicone API klienta dla aplikacji korzystających z niego
- **Skaluj** projekt do chmury (ten sam kontrakt zgodny z OpenAI)

## Wymagania wstępne

- Ukończone sesje 1–5
- W pamięci podręcznej znajduje się wiele modeli lokalnych (np. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Fragment środowiska wieloplatformowego

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Zdalny/dostęp z macOS do usługi VM:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Przebieg demonstracji (30 min)

### 1. Deklarowanie możliwości narzędzi (5 min)

Utwórz `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. Wykrywanie intencji i kierowanie (8 min)

Utwórz `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. Łączenie zadań wieloetapowych (7 min)

Utwórz `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. Projekt początkowy: dostosuj `06-models-as-tools` (5 min)

Ulepszenia:
- Dodaj obsługę strumieniowego przesyłania tokenów (progresywna aktualizacja interfejsu użytkownika)
- Dodaj ocenę pewności: nakładanie leksykalne lub rubryka promptu
- Eksportuj ślad w formacie JSON (intencja → model → opóźnienie → użycie tokenów)
- Zaimplementuj ponowne użycie pamięci podręcznej dla powtarzających się podzadań

### 5. Ścieżka skalowania do Azure (5 min)

| Warstwa | Lokalnie (Foundry) | Chmura (Azure AI Foundry) | Strategia przejścia |
|-------|-----------------|--------------------------|---------------------|
| Kierowanie | Heurystyka w Pythonie | Trwała mikrousługa | Konteneryzacja i wdrożenie API |
| Modele | Buforowane modele SLM | Zarządzane wdrożenia | Mapuj lokalne nazwy na identyfikatory wdrożeń |
| Obserwowalność | Statystyki CLI/ręczne | Centralne rejestrowanie i metryki | Dodaj ustrukturyzowane zdarzenia śledzenia |
| Zabezpieczenia | Tylko lokalny host | uwierzytelnianie Azure / sieć | Wprowadź magazyn kluczy na potrzeby wpisów tajnych |
| Koszt | Zasoby urządzenia | Rozliczanie według zużycia | Dodaj limity budżetowe |

## Lista kontrolna weryfikacji

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Oczekuj wyboru modelu na podstawie intencji oraz końcowego, udoskonalonego wyniku.

## Rozwiązywanie problemów

| Problem | Przyczyna | Rozwiązanie |
|---------|-------|-----|
| Wszystkie zadania kierowane do tego samego modelu | Słabe reguły | Rozbuduj INTENT_RULES zestaw wyrażeń regex |
| Potok zatrzymuje się w połowie kroku | Nie załadowano modelu | Uruchom `foundry run <model>` |
| Niska spójność wyników | Brak etapu udoskonalania | Dodaj podsumowanie/etap walidacji |

## Materiały referencyjne

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentacja Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Wzorce jakości promptów: zob. sesja 2

---

**Czas trwania sesji**: 30 min  
**Poziom trudności**: Ekspert

## Przykładowy scenariusz i odwzorowanie warsztatów

| Skrypty warsztatowe / Notatniki | Scenariusz | Cel | Zestaw danych / Źródło katalogu |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Asystent programistyczny obsługujący prompty o mieszanych intencjach (refaktoryzacja, podsumowanie, klasyfikacja) | Heurystyczne kierowanie intencji → alias modelu z użyciem tokenów | Wbudowane `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planowanie wieloetapowe i udoskonalanie na potrzeby złożonego zadania pomocy w programowaniu | Dekompozycja → wykonanie przez model wyspecjalizowany → etap udoskonalania przez podsumowanie | To samo `CATALOG`; kroki wyznaczone na podstawie wyniku planowania |

### Opis scenariusza
Narzędzie zwiększające produktywność zespołu inżynieryjnego otrzymuje różnorodne zadania: refaktoryzację kodu, podsumowywanie notatek architektonicznych i klasyfikowanie opinii. Aby zminimalizować opóźnienia i zużycie zasobów, mały model ogólnego przeznaczenia planuje i tworzy podsumowania, model wyspecjalizowany w kodzie obsługuje refaktoryzację, a lekki model zdolny do klasyfikacji etykietuje opinie. Skrypt potoku demonstruje łączenie kroków i udoskonalanie; skrypt routera oddziela adaptacyjne kierowanie pojedynczych promptów.

### Migawka katalogu
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Przykładowe prompty testowe
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Rozszerzenie śledzenia (Opcjonalne)
Dodaj wiersze JSON śladu dla każdego kroku dla `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heurystyka eskalacji (Pomysł)
Jeśli plan zawiera słowa kluczowe, takie jak „optimize”, „security”, lub długość kroku > 280 znaków → eskaluj do większego modelu (np. `gpt-oss-20b`) tylko dla tego kroku.

### Opcjonalne ulepszenia

| Obszar | Ulepszenie | Korzyść | Wskazówka |
|------|-------------|-------|------|
| Buforowanie | Ponownie używaj obiektów menedżera i klienta | Mniejsze opóźnienia, mniej narzutu | Użyj `workshop_utils.get_client` |
| Metryki użycia | Rejestruj liczbę tokenów i opóźnienie poszczególnych kroków | Profilowanie i optymalizacja | Mierz czas każdego kierowanego wywołania; przechowuj go na liście śladu |
| Adaptacyjne kierowanie | Pewność / uwzględniające koszt | Lepszy kompromis między jakością a kosztem | Dodaj ocenianie: jeśli prompt > ma N znaków lub pasuje do wyrażenia regex z danej dziedziny → eskaluj do większego modelu |
| Dynamiczny rejestr możliwości | Odświeżaj katalog na gorąco | Bez ponownego uruchamiania i wdrażania | Wczytuj `catalog.json` w czasie działania; obserwuj znacznik czasu pliku |
| Strategia awaryjna | Odporność na awarie | Większa dostępność | Spróbuj modelu głównego → w razie wyjątku użyj aliasu zapasowego |
| Potok strumieniowy | Wczesna informacja zwrotna | Lepsze wrażenia użytkownika | Przesyłaj strumieniowo każdy krok i buforuj dane wejściowe do końcowego udoskonalenia |
| Osadzenia wektorowe intencji | Bardziej subtelne kierowanie | Większa trafność rozpoznawania intencji | Utwórz osadzenie promptu, pogrupuj i przypisz centroid → możliwości |
| Eksport śladu | Możliwy do audytu łańcuch | Zgodność/raportowanie | Emituj wiersze JSON: krok, intencja, model, latency_ms, tokeny |
| Symulacja kosztów | Szacowanie przed wdrożeniem w chmurze | Planowanie budżetu | Przypisz umowny koszt/token dla każdego modelu i zsumuj dla zadania |
| Tryb deterministyczny | Powtarzalność wyników | Stabilne testy porównawcze | Środowisko: `temperature=0`, stała liczba kroków |

#### Przykład struktury śladu

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Szkic adaptacyjnej eskalacji

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Ponowne wczytywanie katalogu modeli na gorąco

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->