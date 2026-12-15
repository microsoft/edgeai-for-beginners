# 6. seja: Foundry Local – modeli kot orodja

## Povzetek

Modele obravnavajte kot sestavljiva orodja znotraj lokalne operacijske plasti umetne inteligence. Ta seja prikazuje, kako povezati več specializiranih SLM/in LLM-klicev, selektivno usmerjati opravila ter aplikacijam ponuditi poenoteno površino SDK. Izdelali boste lahek usmerjevalnik modelov in načrtovalnik opravil, ju vključili v skript aplikacije ter predstavili pot za razširitev v Azure AI Foundry za produkcijske obremenitve.

## Učni cilji

- **Razumeti** modele kot atomska orodja z opredeljenimi zmogljivostmi
- **Usmerjati** zahteve glede na namen / hevristično točkovanje
- **Povezovati** izhode pri večstopenjskih opravilih (razčleniti → rešiti → izboljšati)
- **Vključiti** poenoten odjemalski API za nadaljnje aplikacije
- **Razširiti** zasnovo v oblak (ista pogodba, združljiva z OpenAI)

## Predpogoji

- Opravljene seje 1–5
- Več lokalnih modelov je shranjenih v predpomnilniku (npr. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Večplatformski izsek okolja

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

Oddaljeni/dostop do storitve VM iz macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Potek predstavitve (30 min)

### 1. Opredelitev zmogljivosti orodij (5 min)

Ustvarite `samples/06-tools/models_catalog.py`:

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

### 2. Zaznavanje namena in usmerjanje (8 min)

Ustvarite `samples/06-tools/router.py`:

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

### 3. Povezovanje večstopenjskih opravil (7 min)

Ustvarite `samples/06-tools/pipeline.py`:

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

### 4. Začetni projekt: prilagodite `06-models-as-tools` (5 min)

Izboljšave:
- Dodajte podporo za pretakanje žetonov (postopna posodobitev uporabniškega vmesnika)
- Dodajte točkovanje zaupanja: leksikalno prekrivanje ali ocenjevalna rubrika poziva
- Izvozite JSON-sled (namen → model → zakasnitev → poraba žetonov)
- Dodajte ponovno uporabo predpomnilnika za ponovljene podkorake

### 5. Pot do razširitve v Azure (5 min)

| Plast | Lokalno (Foundry) | Oblak (Azure AI Foundry) | Strategija prehoda |
|-------|-----------------|--------------------------|---------------------|
| Usmerjanje | hevristika v Pythonu | trajna mikrostoritev | Kontejnerizirajte in uvedite API |
| Modeli | predpomnjeni SLM-ji | upravljane uvedbe | Preslikajte lokalna imena v ID-je uvedb |
| Opazljivost | statistika CLI/ročno | centralno beleženje in metrike | Dodajte strukturirane dogodke sledi |
| Varnost | samo lokalni gostitelj | preverjanje pristnosti Azure / omrežje | Za skrivnosti uvedite trezor ključev |
| Stroški | viri naprave | obračun glede na porabo | Dodajte omejitve proračuna |

## Kontrolni seznam za preverjanje

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Pričakujte izbiro modela na podlagi namena in končni izboljšani izhod.

## Odpravljanje težav

| Težava | Vzrok | Rešitev |
|---------|-------|-----|
| Vsa opravila so usmerjena v isti model | Šibka pravila | Razširite INTENT_RULES nabor regexov |
| Cevovod odpove sredi koraka | Model ni naložen | Zaženite `foundry run <model>` |
| Slaba kohezija izhoda | Ni faze izboljšave | Dodajte povzemanje/korak preverjanja |

## Viri

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentacija za Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Vzorci kakovostnih pozivov: glejte sejo 2

---

**Trajanje seje**: 30 min  
**Zahtevnost**: Napredno

## Vzorčni scenarij in preslikava delavnice

| Skripti delavnice / Beležnice | Scenarij | Cilj | Nabor podatkov / Vir kataloga |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Pomočnik za razvijalce, ki obravnava pozive z mešanimi nameni (refaktoriranje, povzemanje, razvrščanje) | Hevristično usmerjanje namen → vzdevek modela s porabo žetonov | Vgrajeno `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Večstopenjsko načrtovanje in izboljšava za zapleteno opravilo pomoči pri programiranju | Razčlenitev → specializirana izvedba → korak povzemanja in izboljšave | Enako `CATALOG`; koraki so izpeljani iz izhoda načrta |

### Opis scenarija
Orodje za večjo produktivnost inženiringa prejema raznolika opravila: refaktoriranje kode, povzemanje arhitekturnih opomb in razvrščanje povratnih informacij. Za zmanjšanje zakasnitve in porabe virov majhen splošni model načrtuje in povzema, model, specializiran za kodo, obravnava refaktoriranje, lahek model z zmožnostjo razvrščanja pa označi povratne informacije. Skript cevovoda prikazuje povezovanje in izboljševanje; skript usmerjevalnika ločeno prikazuje prilagodljivo usmerjanje posameznih pozivov.

### Posnetek kataloga
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Primeri testnih pozivov
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Razširitev sledi (Izbirno)
Dodajte vrstice JSON-sledi za vsak korak za `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Hevristika za stopnjevanje (Zamisel)
Če načrt vsebuje ključne besede, kot so »optimize«, »security«, ali je dolžina koraka > 280 znakov → stopnjujte na večji model (npr. `gpt-oss-20b`) samo za ta korak.

### Izbirne izboljšave

| Področje | Izboljšava | Vrednost | Namig |
|------|-------------|-------|------|
| Predpomnjenje | Ponovno uporabite upravljalnik in objekte odjemalca | Manjša zakasnitev, manj režije | Uporabite `workshop_utils.get_client` |
| Meritve uporabe | Zajemite žetone in zakasnitev za posamezen korak | Profiliranje in optimizacija | Izmerite čas vsakega usmerjenega klica; shranite ga na seznam sledi |
| Prilagodljivo usmerjanje | Zaupanje / upoštevanje stroškov | Boljše razmerje med kakovostjo in stroški | Dodajte točkovanje: če poziv vsebuje > N znakov ali se ujema z regexom za domeno → stopnjujte na večji model |
| Dinamični register zmogljivosti | Ponovno naložite katalog brez prekinitve | Brez ponovnega zagona ali uvedbe | Naložite `catalog.json` med izvajanjem; spremljajte časovni žig datoteke |
| Nadomestna strategija | Odpornost ob napakah | Večja razpoložljivost | Poskusite primarni vzdevek → ob izjemi uporabite nadomestnega |
| Cevovod s pretakanjem | Zgodnje povratne informacije | Izboljšana uporabniška izkušnja | Pretakajte vsak korak in medpomnite končni vhod za izboljšavo |
| Vektorske vdelave namena | Izpopolnjeno usmerjanje | Večja natančnost zaznavanja namena | Vdelajte poziv, združite v gruče in središče preslikajte v zmogljivost |
| Izvoz sledi | Preverljiva veriga | Skladnost/poročanje | Oddajte vrstice JSON: korak, namen, model, latency_ms, žetoni |
| Simulacija stroškov | Ocena pred selitvijo v oblak | Načrtovanje proračuna | Določite namišljene stroške/na žeton za posamezen model in seštejte za vsako opravilo |
| Deterministični način | Ponovljivost rezultatov | Stabilno primerjalno testiranje | Okolje: `temperature=0`, določeno število korakov |

#### Primer strukture sledi

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Oris prilagodljivega stopnjevanja

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Vroče ponovno nalaganje kataloga modelov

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
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->