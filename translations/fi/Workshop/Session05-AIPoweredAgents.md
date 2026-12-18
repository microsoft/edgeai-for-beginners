# Istunto 5: Rakenna tekoälyagentteja nopeasti Foundry Localilla

## Tiivistelmä

Suunnittele ja orkestroi usean roolin tekoälyagentteja hyödyntäen Foundry Localin vähäviiveistä ja yksityisyyttä suojaavaa suoritusympäristöä. Määrität agenttien roolit, muististrategiat, työkalujen kutsumismallit ja suorituskaaviot. Istunnossa esitellään runkomalleja, joita voit laajentaa Chainlitillä tai LangGraphilla. Aloitusprojekti laajentaa olemassa olevaa agenttiarkkitehtuurin esimerkkiä lisäämällä pysyvän muistin ja arviointikoukkuja.

## Oppimistavoitteet

- **Määritä roolit**: Järjestelmäkehotteet ja kyvykkyyksien rajat
- **Toteuta muisti**: Lyhytaikainen (keskustelu), pitkäaikainen (vektori / tiedosto)ja väliaikaiset luonnoslehtiöt
- **Rakenna työnkulkujen runko**: Agentin peräkkäiset, haarautuvat ja rinnakkaiset vaiheet
- **Integroi työkalut**: Kevyt funktiotyökalujen kutsumismalli
- **Arvioi**: Perustason jäljitys ja arviointiperusteisiin perustuva tulosten pisteytys

## Edellytykset

- Istunnot 1–4 suoritettu
- Python ja `foundry-local-sdk`, `openai`, valinnainen `chainlit`
- Paikalliset mallit käynnissä (vähintään `qwen3-0.6b`)

### Monialustainen ympäristökoodinpätkä

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Jos agentteja ajetaan macOS:stä etäpalvelimena toimivaa Windows-isäntäpalvelua vasten:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demon kulku (30 min)

### 1. Määritä agenttien roolit ja muisti (7 min)

Luo `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. CLI-runkomalli (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Lisää työkalujen kutsuminen (7 min)

Laajenna käyttämällä `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

Muokkaa `agents_core.py` sallimaan yksinkertainen työkalusyntaksi: käyttäjä kirjoittaa `#tool:get_time` ja agentti lisää työkalun tulosteen kontekstiin ennen generointia.

### 4. Orkestroitu työnkulku (6 min)

Luo `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. Aloitusprojekti: Laajenna `05-agent-architecture` (7 min)

Lisää:
1. Pysyvä muistikerros (esim. keskustelujen lisääminen JSON Lines -muodossa)
2. Yksinkertaiset arviointiperusteet: faktapohjaisuus / selkeys / tyylipaikkamerkit
3. Valinnainen Chainlit-käyttöliittymä (kaksi välilehteä: keskustelu ja jäljet)
4. Valinnainen LangGraph-tyylinen tilakone (jos lisäät riippuvuuden) haarautumispäätöksiä varten

## Validoinnin tarkistuslista

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Odotettu tulos: jäsennelty suoritusputken tuloste, jossa mainitaan työkalun lisääminen.

## Muististrategioiden yleiskatsaus

| Taso | Käyttötarkoitus | Esimerkki |
|-------|---------|---------|
| Lyhytaikainen | Dialogin jatkuvuus | Viimeiset N viestiä |
| Episodinen | Istunnon palauttaminen mieleen | JSON istuntoa kohden |
| Semanttinen | Pitkäaikainen haku | Yhteenvetojen vektoritietokanta |
| Luonnoslehtiö | Päättelyvaiheet | Ketjun ajatuskulku suoraan tekstissä (yksityinen) |

## Arviointikoukut (Käsitteellinen)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Vianmääritys

| Ongelma | Syy | Ratkaisu |
|-------|------|------------|
| Toistuvat vastaukset | Konteksti-ikkuna liian suuri/pieni | Säädä muisti-ikkunan parametria |
| Työkalua ei kutsuta | Väärä syntaksi | Käytä `#tool:tool_name` muotoa |
| Orkestrointi hidasta | Useita kylmiä malleja | Esilämmitä mallit kehotteilla ennen ajoa |

## Viitteet

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (valinnainen käsite): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Istunnon kesto**: 30 min  
**Vaikeustaso**: Edistynyt

## Esimerkkitilanne ja työpajan yhdistäminen

| Työpajan käsikirjoitus | Tilanne | Tavoite | Esimerkkikehote |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Tietoa etsivä botti, joka tuottaa johdolle sopivia yhteenvetoja | Kahden agentin suoritusputki (tutkimus → toimituksellinen viimeistely) valinnaisesti eri malleilla | Selitä, miksi reunalaskenta on tärkeää vaatimustenmukaisuuden kannalta. |
| (Laajennettu) `tools.py` käsite | Lisää ajan ja tokenien arviointityökalut | Esittele kevyt työkalujen kutsumismalli | #työkalu:get_time |

### Tilanteen kuvaus
Vaatimustenmukaisuuden dokumentointitiimi tarvitsee nopeasti sisäisiä tiivistelmiä paikallisista tietolähteistä lähettämättä luonnoksia pilvipalveluihin. Tutkija-agentti kokoaa ytimekkäät faktaluettelot, ja toimittaja-agentti muokkaa ne johdolle selkeään muotoon. Viiveen optimoimiseksi voidaan määrittää eri malli aliaksia (nopea SLM) verrattuna tyylilliseen viimeistelyyn (suurempi malli vain tarvittaessa).

### Esimerkki usean mallin ympäristöstä
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Jäljen rakenne (Valinnainen)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

Tallenna jokainen vaihe JSONL-tiedostoon myöhempää arviointiperusteisiin perustuvaa pisteytystä varten.

### Valinnaiset parannukset

| Teema | Parannus | Hyöty | Toteutuksen luonnos |
|-------|------------|---------|-----------------------|
| Usean mallin roolit | Eri mallit kullekin agentille (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Erikoistuminen ja nopeus | Valitse alias ympäristömuuttujista ja kutsu `chat_once` roolikohtaisella aliaksella |
| Jäsennellyt jäljet | Kunkin toiminnon JSON-jälki(työkalu, syöte, viive, tokenit) | Virheenkorjaus ja arviointi | Lisää sanakirja luetteloon; kirjoita `.jsonl` lopuksi |
| Muistin pysyvyys | Uudelleenladattava dialogikonteksti | Istunnon jatkuvuus | Vedosta `Agent.memory` muotoon `sessions/<ts>.json` |
| Työkalurekisteri | Dynaaminen työkalujen etsintä | Laajennettavuus | Ylläpidä `TOOLS` sanakirjaa ja tarkastele nimiä/kuvaus |
| Uudelleenyritys ja viive | Pitkien ketjujen luotettavuus | Tilapäisten virheiden vähentäminen | Kääri `act` try-lohkolla/except-lohkolla ja eksponentiaalisella viiveellä |
| Arviointiperusteiden pisteytys | Automaattiset laadulliset luokitukset | Seuraa parannuksia | Toissijainen vaihe, jossa mallia kehotetaan: ”Arvioi selkeys asteikolla 1–5” |
| Vektorimuisti | Semanttinen palauttaminen | Rikas pitkäaikainen konteksti | Upota yhteenvedot ja hae parhaat k tulosta järjestelmäviestiin |
| Vastausten suoratoisto | Vastaus koetaan nopeammaksi | Käyttökokemuksen parannus | Käytä suoratoistoa, kun se on saatavilla, ja tulosta osittaiset tokenit heti |
| Deterministiset testit | Regressioiden hallinta | Vakaa CI | Suorita käyttäen `temperature=0`, kiinteitä kehotteen siemeniä |
| Rinnakkainen haarautuminen | Nopeampi tutkiminen | Suorituskyky | Käytä `concurrent.futures` riippumattomiin agenttivaiheisiin |

#### Jälkitietueen esimerkki

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Yksinkertainen arviointikehote

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Tallenna (`answer`, `rating`) parit historiallisen laatukaavion muodostamista varten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->