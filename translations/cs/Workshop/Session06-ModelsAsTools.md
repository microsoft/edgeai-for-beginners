# Lekce 6: Foundry Local – modely jako nástroje

## Shrnutí

Modely SLM/a volání LLM můžete používat jako kombinovatelné nástroje v lokální vrstvě AI. Tato lekce ukazuje, jak řetězit volání několika specializovaných modelů SLM/LLM, selektivně směrovat úlohy a zpřístupnit aplikacím jednotné rozhraní SDK. Vytvoříte odlehčený směrovač modelů a plánovač úloh, začleníte je do skriptu aplikace a nastíníte cestu ke škálování na Azure AI Foundry pro produkční úlohy.

## Cíle výuky

- **Pochopit** modely jako atomické nástroje s deklarovanými schopnostmi
- **Směrovat** požadavky podle záměru / pomocí heuristického skórování
- **Řetězit** výstupy v rámci vícekrokových úloh (rozložit → vyřešit → upřesnit)
- **Integrovat** jednotné klientské API pro navazující aplikace
- **Škálovat** návrh do cloudu (stejná smlouva kompatibilní s OpenAI)

## Předpoklady

- Dokončené lekce 1–5
- V mezipaměti uložených několik lokálních modelů (např. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Ukázka prostředí napříč platformami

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

Vzdálený/přístup ke službě VM z macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Průběh ukázky (30 min)

### 1. Deklarace schopností nástrojů (5 min)

Vytvořte `samples/06-tools/models_catalog.py`:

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

### 2. Detekce záměru a směrování (8 min)

Vytvořte `samples/06-tools/router.py`:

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

### 3. Řetězení vícekrokových úloh (7 min)

Vytvořte `samples/06-tools/pipeline.py`:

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

### 4. Úvodní projekt: upravte `06-models-as-tools` (5 min)

Vylepšení:
- Přidejte podporu streamování tokenů (průběžná aktualizace uživatelského rozhraní)
- Přidejte skórování spolehlivosti: lexikální překryv nebo hodnoticí kritéria promptu
- Exportujte JSON trasování (záměr → model → latence → využití tokenů)
- Implementujte opětovné použití mezipaměti pro opakované dílčí kroky

### 5. Cesta ke škálování na Azure (5 min)

| Vrstva | Lokální (Foundry) | Cloud (Azure AI Foundry) | Strategie přechodu |
|-------|-----------------|--------------------------|---------------------|
| Směrování | Heuristický Python | Trvalá mikroslužba | Zabalit do kontejneru a nasadit API |
| Modely | Modely SLM v mezipaměti | Spravovaná nasazení | Namapovat lokální názvy na ID nasazení |
| Pozorovatelnost | Statistiky CLI/ruční | Centralizované protokolování a metriky | Přidat strukturované události trasování |
| Zabezpečení | Pouze místní hostitel | Ověřování Azure / síťování | Zavést trezor klíčů pro tajné údaje |
| Náklady | Prostředky zařízení | Fakturace podle spotřeby | Přidat limity rozpočtu |

## Kontrolní seznam ověření

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Očekávejte výběr modelu na základě záměru a výsledný upřesněný výstup.

## Řešení problémů

| Problém | Příčina | Oprava |
|---------|-------|-----|
| Všechny úlohy se směrují na stejný model | Slabá pravidla | Rozšiřte INTENT_RULES sadu regulárních výrazů |
| Kanál selže uprostřed kroku | Model není načten | Spusťte `foundry run <model>` |
| Nízká soudržnost výstupu | Chybí fáze upřesnění | Přidat shrnutí/ověřovací průchod |

## Reference

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentace Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Vzory kvality promptů: viz lekce 2

---

**Délka lekce**: 30 min  
**Obtížnost**: Pokročilá

## Ukázkový scénář a přiřazení k workshopu

| Skripty workshopu / Notebooky | Scénář | Cíl | Datová sada / Zdroj katalogu |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Vývojářský asistent zpracovávající prompty se smíšeným záměrem (refaktorizace, shrnutí, klasifikace) | Heuristické směrování záměr → alias modelu s využitím tokenů | Vložené `CATALOG` + regulární výraz `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Vícekrokové plánování a upřesňování pro složitou úlohu programátorské asistence | Rozklad → specializované provedení → krok upřesnění shrnutím | Stejné `CATALOG`; kroky odvozené z výstupu plánu |

### Popis scénáře
Nástroj pro zvýšení produktivity vývojářů přijímá různorodé úlohy: refaktorizovat kód, shrnout architektonické poznámky a klasifikovat zpětnou vazbu. Aby se minimalizovala latence a využití prostředků, plánování a shrnutí zajišťuje malý univerzální model, refaktorizaci zpracovává model specializovaný na kód a zpětnou vazbu označuje odlehčený model schopný klasifikace. Skript kanálu ukazuje řetězení a upřesňování; skript směrovače odděluje adaptivní směrování jednotlivých promptů.

### Přehled katalogu
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Ukázkové testovací prompty
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Rozšíření trasování (Volitelné)
Přidat řádky JSON trasování pro jednotlivé kroky pro `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristika eskalace (Nápad)
Pokud plán obsahuje klíčová slova jako „optimalizovat“, „zabezpečení“ nebo délka kroku > 280 znaků → přejít na větší model (např. `gpt-oss-20b`) pouze pro daný krok.

### Volitelná vylepšení

| Oblast | Vylepšení | Přínos | Nápověda |
|------|-------------|-------|------|
| Ukládání do mezipaměti | Opětovné použití správce a klientských objektů | Nižší latence, menší režie | Použijte `workshop_utils.get_client` |
| Metriky využití | Zaznamenávat tokeny a latenci jednotlivých kroků | Profilování a optimalizace | Měřit čas každého směrovaného volání; ukládat do seznamu trasování |
| Adaptivní směrování | Spolehlivost / zohlednění nákladů | Lepší kompromis mezi kvalitou a náklady | Přidat skórování: pokud prompt obsahuje > N znaků nebo odpovídá doméně regulárním výrazem → přejít na větší model |
| Dynamický registr schopností | Opětovné načtení katalogu za běhu | Bez restartování a opětovného nasazení | Načíst `catalog.json` za běhu; sledovat časové razítko souboru |
| Strategie záložního řešení | Odolnost při selhání | Vyšší dostupnost | Zkusit primární model → při výjimce použít záložní alias |
| Streamovací kanál | Včasná zpětná vazba | Zlepšení UX | Streamovat každý krok a ukládat vstup pro závěrečné upřesnění do vyrovnávací paměti |
| Vektorová vložení záměru | Nuancovanější směrování | Vyšší přesnost určení záměru | Vytvořit vektorové vložení promptu, seskupit a namapovat centroid → schopnost |
| Export trasování | Řetězec kroků s možností auditu | Soulad s předpisy/vykazování | Emitovat řádky JSON: krok, záměr, model, latency_ms, tokeny |
| Simulace nákladů | Odhad před přechodem do cloudu | Plánování rozpočtu | Přiřadit orientační náklady/za token pro každý model a sečíst je za úlohu |
| Deterministický režim | Opakovatelnost reprodukování | Stabilní porovnávání výkonu | Proměnná prostředí: `temperature=0`, pevný počet kroků |

#### Příklad struktury trasování

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Náčrt adaptivní eskalace

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Opětovné načtení katalogu modelů za běhu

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
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->