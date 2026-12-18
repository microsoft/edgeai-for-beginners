# Kikao cha 6: Foundry Local – Miundo kama Zana

## Muhtasari

Chukulia miundo kama zana zinazoweza kuunganishwa ndani ya tabaka la uendeshaji la AI la ndani. Kikao hiki kinaonyesha jinsi ya kuunganisha SLM nyingi maalumu/na miito ya LLM, kuelekeza kazi kwa kuchagua, na kuweka uso wa SDK uliounganishwa wazi kwa programu. Utaunda kipanga njia chepesi cha modeli + mpangaji wa kazi, kukiunganisha kwenye hati ya programu, na kueleza njia ya kuongeza hadi Azure AI Foundry kwa mizigo ya kazi ya uzalishaji.

## Malengo ya Kujifunza

- **Dhana** miundo kama zana za msingi zenye uwezo uliotangazwa
- **Elekeza** maombi kulingana na nia / ukadiriaji wa kihisia
- **Unganisha** matokeo katika kazi za hatua nyingi (gawanya → tekeleza → boresha)
- **Unganisha** API ya mteja iliyounganishwa kwa programu zinazotumia huduma hizi
- **Panua** muundo hadi kwenye wingu (mkataba uleule unaoendana na OpenAI)

## Mahitaji ya Awali

- Vikao vya 1–5 vimekamilika
- Miundo mingi ya ndani imehifadhiwa kwenye akiba (kwa mfano, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Kipande cha Mazingira cha Majukwaa Mbalimbali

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

ya mbali/ufikiaji wa huduma ya VM kutoka macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Mtiririko wa Onyesho (dakika 30)

### 1. Kutangaza Uwezo wa Zana (dakika 5)

Unda `samples/06-tools/models_catalog.py`:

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

### 2. Utambuzi wa Nia na Uelekezaji (dakika 8)

Unda `samples/06-tools/router.py`:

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

### 3. Kuunganisha Kazi za Hatua Nyingi (dakika 7)

Unda `samples/06-tools/pipeline.py`:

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

### 4. Mradi wa Kuanzia: Rekebisha `06-models-as-tools` (dakika 5)

Maboresho:
- Ongeza uwezo wa kutiririsha tokeni (sasisho la UI hatua kwa hatua)
- Ongeza ukadiriaji wa uaminifu: ulinganifu wa maneno au vigezo vya prompt
- Hamisha JSON ya ufuatiliaji (nia → modeli → muda wa kusubiri → matumizi ya tokeni)
- Tekeleza matumizi tena ya akiba kwa hatua ndogo zinazojirudia

### 5. Njia ya Kupanua hadi Azure (dakika 5)

| Tabaka | Ya ndani (Foundry) | Wingu (Azure AI Foundry) | Mkakati wa Uhamishaji |
|-------|-----------------|--------------------------|---------------------|
| Uelekezaji | Python ya kihisia | Huduma ndogo endelevu | Weka API kwenye kontena na uitumie |
| Miundo | SLM zilizohifadhiwa kwenye akiba | Matumizi yaliyosimamiwa | Linganisha majina ya ndani na vitambulisho vya matumizi |
| Uwezo wa Kuangalia | Takwimu za CLI/ya mkono | Uwekaji wa kumbukumbu na vipimo vya kati | Ongeza matukio ya ufuatiliaji yenye muundo |
| Usalama | Mwenyeji wa ndani pekee | Uthibitishaji wa Azure / mitandao | Tumia hifadhi ya funguo kwa siri |
| Gharama | Rasilimali za kifaa | Malipo kulingana na matumizi | Ongeza vidhibiti vya bajeti |

## Orodha ya Ukaguzi wa Uthibitishaji

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Tarajia uteuzi wa modeli unaotegemea nia na matokeo ya mwisho yaliyoboreshwa.

## Utatuzi wa Matatizo

| Tatizo | Sababu | Suluhisho |
|---------|-------|-----|
| Kazi zote zimeelekezwa kwa modeli ileile | Kanuni dhaifu | Boresha INTENT_RULES seti ya regex |
| Mchakato unashindwa katikati ya hatua | Modeli haijapakiwa | Tekeleza `foundry run <model>` |
| Mshikamano hafifu wa matokeo | Hakuna awamu ya uboreshaji | Ongeza ufupishaji/hatua ya uthibitishaji |

## Marejeleo

- SDK ya Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Nyaraka za Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Miundo ya Ubora wa Prompt: Tazama Kikao cha 2

---

**Muda wa Kikao**: dakika 30  
**Ugumu**: Mtaalamu

## Mfano wa Hali na Ulinganifu wa Warsha

| Hati za Warsha / Daftari za Msimbo | Mfano wa Hali | Lengo | Seti ya Data / Chanzo cha Katalogi |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Msaidizi wa msanidi anayeshughulikia prompt zenye nia mchanganyiko (rekebisha msimbo, fupisha, ainisha) | Uelekezaji wa nia ya kihisia → lakabu ya modeli kwa kutumia tokeni | Ndani ya mstari `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Upangaji na uboreshaji wa hatua nyingi kwa kazi changamano ya usaidizi wa uandishi wa msimbo | Gawanya → utekelezaji maalumu → hatua ya uboreshaji kwa ufupishaji | Sawa `CATALOG`; hatua zinazotokana na matokeo ya mpango |

### Simulizi la Mfano wa Hali
Zana ya kuongeza tija ya uhandisi hupokea kazi za aina mbalimbali: kurekebisha msimbo, kufupisha maelezo ya usanifu, na kuainisha maoni. Ili kupunguza muda wa kusubiri na matumizi ya rasilimali, modeli ndogo ya jumla hupanga na kufupisha, modeli iliyobobea kwenye msimbo hushughulikia urekebishaji, na modeli nyepesi yenye uwezo wa kuainisha huweka lebo kwenye maoni. Hati ya mchakato inaonyesha kuunganisha hatua pamoja na uboreshaji; hati ya kipanga njia hutenga uelekezaji unaobadilika wa prompt moja.

### Muhtasari wa Katalogi
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Prompt za Jaribio za Mfano
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Upanuzi wa Ufuatiliaji (Hiari)
Ongeza mistari ya JSON ya ufuatiliaji kwa kila hatua kwa ajili ya `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristiki ya Kupandisha Kiwango (Wazo)
Ikiwa mpango una maneno muhimu kama "optimize", "security", au urefu wa hatua > herufi 280 → elekeza kwa modeli kubwa zaidi (kwa mfano, `gpt-oss-20b`) kwa hatua hiyo pekee.

### Maboresho ya Hiari

| Eneo | Uboreshaji | Thamani | Dokezo |
|------|-------------|-------|------|
| Kuweka Akiba | Tumia tena objekti za kidhibiti + mteja | Muda mfupi wa kusubiri, gharama ndogo za ziada | Tumia `workshop_utils.get_client` |
| Vipimo vya Matumizi | Nasa tokeni na muda wa kusubiri kwa kila hatua | Uchambuzi wa utendaji na uboreshaji | Pima muda wa kila mwito ulioelekezwa; hifadhi kwenye orodha ya ufuatiliaji |
| Uelekezaji Unaobadilika | Uaminifu / unaotambua gharama | Usawazisho bora wa ubora na gharama | Ongeza ukadiriaji: ikiwa prompt ina > N herufi au regex inalingana na kikoa → elekeza kwa modeli kubwa zaidi |
| Sajili ya Uwezo Inayobadilika | Pakia upya katalogi bila kusimamisha huduma | Hakuna kuwasha upya wala kusambaza tena | Pakia `catalog.json` wakati wa utekelezaji; fuatilia muhuri wa muda wa faili |
| Mkakati wa Akiba | Ustahimilivu wakati wa hitilafu | Upatikanaji wa juu zaidi | Jaribu ya msingi → hitilafu ikitokea, tumia lakabu ya akiba |
| Mchakato wa Utiririshaji | Maoni ya mapema | Uboreshaji wa UX | Tiririsha kila hatua na uhifadhi ingizo la mwisho la uboreshaji |
| Mifano ya Vekta za Nia | Uelekezaji wa kina zaidi | Usahihi wa juu zaidi wa nia | Pachika prompt, kusanya katika vikundi na ulinganishe kitovu → uwezo |
| Uhamishaji wa Ufuatiliaji | Mnyororo unaoweza kukaguliwa | Uzingatiaji/utoaji wa ripoti | Toa mistari ya JSON: hatua, nia, modeli, latency_ms, tokeni |
| Uigaji wa Gharama | Makadirio kabla ya kuhamia wingu | Upangaji wa bajeti | Weka gharama ya kukadiria/kwa tokeni kwa kila modeli na jumla kwa kila kazi |
| Hali ya Utekelezaji Usio na Mabadiliko | Uzalishikaji unaoweza kurudiwa | Ulinganishaji thabiti | Mazingira: `temperature=0`, idadi ya hatua isiyobadilika |

#### Mfano wa Muundo wa Ufuatiliaji

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Mchoro wa Kupandisha Kiwango Unaobadilika

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Kupakia Upya Katalogi ya Miundo Bila Kusimamisha Huduma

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
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->