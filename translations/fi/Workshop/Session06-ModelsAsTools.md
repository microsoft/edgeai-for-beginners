# Istunto 6: Foundry Local – mallit työkaluina

## Yhteenveto

Käsittele malleja yhdisteltävinä työkaluina paikallisessa tekoälyn käyttökerroksessa. Tässä istunnossa näytetään, miten ketjutetaan useita erikoistuneita SLM-/LLM-kutsuja, reititetään tehtäviä valikoivasti ja tarjotaan sovelluksille yhtenäinen SDK-rajapinta. Rakennat kevyen mallireitittimen ja tehtäväsuunnittelijan, liität ne sovelluksen komentosarjaan ja hahmottelet skaalautumispolun Azure AI Foundryyn tuotantokuormia varten.

## Oppimistavoitteet

- **Hahmota** mallit atomisina työkaluina, joilla on ilmoitetut ominaisuudet
- **Reititä** pyynnöt tarkoituksen / heuristisen pisteytyksen
- **Ketjuta** tuloksia monivaiheisissa tehtävissä (jaa osiin → ratkaise → viimeistele)
- **Integroi** yhtenäinen asiakasrajapinta jatkosovelluksia varten
- **Skaalaa** suunnittelu pilveen (sama OpenAI-yhteensopiva sopimus)

## Edellytykset

- Istunnot 1–5 suoritettu
- Useita paikallisia malleja välimuistissa (esim. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Monialustainen ympäristökatkelma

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

Etäkäyttö/VM-palveluun macOS:stä:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demokulku (30 min)

### 1. Työkalujen ominaisuuksien määrittely (5 min)

Luo `samples/06-tools/models_catalog.py`:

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

### 2. Tarkoituksen tunnistus ja reititys (8 min)

Luo `samples/06-tools/router.py`:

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

### 3. Monivaiheisten tehtävien ketjutus (7 min)

Luo `samples/06-tools/pipeline.py`:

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

### 4. Aloitusprojektin mukautus `06-models-as-tools` (5 min)

Parannukset:
- Lisää suoratoistotuki tokeneille (käyttöliittymän asteittainen päivitys)
- Lisää luottamuspisteytys: sanojen päällekkäisyys tai kehotteen arviointirubriikki
- Vie jäljitys JSON-muodossa (tarkoitus → malli → viive → tokenien käyttö)
- Toteuta välimuistin uudelleenkäyttö toistuville alavaiheille

### 5. Skaalauspolku Azureen (5 min)

| Taso | Paikallinen (Foundry) | Pilvi (Azure AI Foundry) | Siirtymästrategia |
|-------|-----------------|--------------------------|---------------------|
| Reititys | Heuristinen Python | Vikasietoinen mikropalvelu | Pakkaa konttiin ja ota API käyttöön |
| Mallit | SLM-mallit välimuistissa | Hallinnoidut käyttöönotot | Yhdistä paikalliset nimet käyttöönottojen tunnuksiin |
| Havainnoitavuus | CLI-tilastot/manuaalinen | Keskitetty lokitus ja metriikat | Lisää rakenteiset jäljitystapahtumat |
| Tietoturva | Vain paikallinen isäntä | Azure-todennus / verkotus | Ota salaisuuksia varten käyttöön avainsäilö |
| Kustannukset | Laitteen resurssit | Kulutukseen perustuva laskutus | Lisää budjettirajoitukset |

## Validoinnin tarkistuslista

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Odotuksena on tarkoitukseen perustuva mallin valinta ja lopullinen viimeistelty tulos.

## Vianmääritys

| Ongelma | Syy | Korjaus |
|---------|-------|-----|
| Kaikki tehtävät reititetään samaan malliin | Heikot säännöt | Laajenna INTENT_RULES regex-joukkoa |
| Putki epäonnistuu kesken vaiheen | Mallia ei ole ladattu | Suorita `foundry run <model>` |
| Tulosteiden heikko yhtenäisyys | Viimeistelyvaihe puuttuu | Lisää tiivistys/validointivaihe |

## Lähteet

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundryn dokumentaatio: https://learn.microsoft.com/azure/ai-foundry
- Kehotteiden laatumallit: katso istunto 2

---

**Istunnon kesto**: 30 min  
**Vaikeustaso**: Asiantuntija

## Esimerkkiskenaario ja työpajakartoitus

| Työpajan komentosarjat / Muistikirjat | Skenaario | Tavoite | Tietojoukko / Luettelon lähde |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Kehittäjäavustaja, joka käsittelee monenlaisia pyyntöjä (uudelleenjärjestä, tiivistä, luokittele) | Heuristinen tarkoituksen mukainen reititys mallialiakseen, sisältäen tokenien käytön | Sisäinen `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Monivaiheinen suunnittelu ja viimeistely monimutkaista koodausavun tehtävää varten | Jaa osiin → suorita erikoistuneesti → tiivistä ja viimeistele | Sama `CATALOG`; vaiheet johdetaan suunnitelman tulosteesta |

### Skenaarion kuvaus
Ohjelmistokehityksen tuottavuustyökalu vastaanottaa erilaisia tehtäviä: koodin uudelleenjärjestelyä, arkkitehtuurimuistiinpanojen tiivistämistä ja palautteen luokittelua. Viiveen ja resurssien käytön minimoimiseksi pieni yleismalli suunnittelee ja tiivistää, koodiin erikoistunut malli hoitaa uudelleenjärjestelyn ja kevyt luokitteluun kykenevä malli merkitsee palautteen luokilla. Putken komentosarja havainnollistaa ketjutusta ja viimeistelyä; reitittimen komentosarja eristää mukautuvan yksittäisen kehotteen reitityksen.

### Luettelon tilannekuva
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Esimerkkitestikehotteet
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Jäljityksen laajennus (Valinnainen)
Lisää vaihekohtaiset jäljitystiedot JSON-riveinä `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Eskaloinnin heuristiikka (Idea)
Jos suunnitelma sisältää avainsanoja, kuten ”optimoi” tai ”tietoturva”, tai vaiheen pituus > 280 merkkiä → siirry suurempaan malliin (esim. `gpt-oss-20b`) vain kyseisessä vaiheessa.

### Valinnaiset parannukset

| Alue | Parannus | Hyöty | Vihje |
|------|-------------|-------|------|
| Välimuisti | Käytä hallinta- ja asiakasolioita uudelleen | Pienempi viive, vähemmän yleiskustannuksia | Käytä `workshop_utils.get_client` |
| Käyttömittarit | Kerää tokenimäärät ja vaihekohtainen viive | Profilointi ja optimointi | Mittaa kunkin reititetyn kutsun kesto; tallenna jäljityslistaan |
| Mukautuva reititys | Luottamus / kustannustietoinen | Parempi laadun ja kustannusten välinen tasapaino | Lisää pisteytys: jos kehote > N merkkiä tai regex vastaa toimialaa → siirry suurempaan malliin |
| Dynaaminen ominaisuusrekisteri | Lataa luettelo lennossa uudelleen | Ei uudelleenkäynnistystä tai uudelleenkäyttöönottoa | Lataa `catalog.json` ajon aikana; tarkkaile tiedoston aikaleimaa |
| Varastrategia | Vikasietoisuus | Parempi käytettävyys | Kokeile ensisijaista → poikkeustilanteessa varaliasta |
| Suoratoistoputki | Varhainen palaute | Käyttökokemuksen parannus | Suoratoista kukin vaihe ja puskuroi viimeistelyn syöte |
| Vektoripohjaiset tarkoitusupotukset | Hienojakoisempi reititys | Tarkempi tarkoituksen tunnistus | Upota kehote, ryhmittele ja yhdistä keskipiste → ominaisuus |
| Jäljityksen vienti | Tarkastettavissa oleva ketju | Vaatimustenmukaisuus/raportointi | Tulosta JSON-riveinä: vaihe, tarkoitus, malli, latency_ms, tokenit |
| Kustannusten simulointi | Pilveä edeltävä arvio | Budjetin suunnittelu | Määritä laskennallinen kustannus/tokenia kohden mallissa ja laske tehtäväkohtainen summa |
| Deterministinen tila | Toistettavuus | Vakaat vertailutestit | Ympäristömuuttuja: `temperature=0`, vaiheiden määrä kiinnitetty |

#### Jäljitysrakenteen esimerkki

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Mukautuvan eskaloinnin luonnos

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Malliluettelon lataaminen uudelleen lennossa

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
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->