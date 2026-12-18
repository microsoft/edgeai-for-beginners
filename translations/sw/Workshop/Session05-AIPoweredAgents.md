# Kipindi cha 5: Jenga Mawakala Wanaotumia AI Haraka kwa Foundry Local

## Muhtasari

Buni na uratibu mawakala wa AI wenye majukumu tofauti kwa kutumia mazingira ya Foundry Local yenye ucheleweshaji mdogo na yanayolinda faragha. Utafafanua majukumu ya mawakala, mikakati ya kumbukumbu, mifumo ya kuita zana na grafu za utekelezaji. Kipindi hiki kinatambulisha mifumo ya kuanzishia miradi unayoweza kupanua kwa Chainlit au LangGraph. Mradi wa kuanzia unapanua sampuli iliyopo ya usanifu wa mawakala ili kuongeza uhifadhi wa kumbukumbu na vihaki vya tathmini.

## Malengo ya Kujifunza

- **Fafanua Majukumu**: Vidokezo vya mfumo na mipaka ya uwezo
- **Tekeleza Kumbukumbu**: Ya muda mfupi (ya mazungumzo), ya muda mrefu (ya vekta / ya faili), madokezo ya muda mfupi
- **Anzisha Mitiririko ya Kazi**: Hatua za mawakala zinazofuatana, zenye matawi na zinazotekelezwa sambamba
- **Unganisha Zana**: Mfumo rahisi wa kuita zana za vitendaji
- **Tathmini**: Ufuatiliaji wa msingi pamoja na upimaji wa matokeo kwa kutumia rubriki

## Masharti ya Awali

- Vipindi 1–4 vimekamilika
- Python na `foundry-local-sdk`, `openai`, kwa hiari `chainlit`
- Miundo ya ndani inaendeshwa (angalau `qwen3-0.6b`)

### Kipande cha Mazingira cha Majukwaa Mbalimbali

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

Ikiwa unaendesha mawakala kutoka macOS dhidi ya huduma ya mbali ya mwenyeji wa Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Mtiririko wa Onyesho (dakika 30)

### 1. Fafanua Majukumu ya Mawakala na Kumbukumbu (dakika 7)

Unda `samples/05-agents/agents_core.py`:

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

### 2. Mfumo wa Kuanzisha Mradi kwa CLI (dakika 3)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Ongeza Utekelezaji wa Miito ya Zana (dakika 7)

Panua kwa `samples/05-agents/tools.py`:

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

Rekebisha `agents_core.py` ili kuruhusu sintaksia rahisi ya zana: mtumiaji anaandika `#tool:get_time` na wakala huongeza matokeo ya zana kwenye muktadha kabla ya kuzalisha matokeo.

### 4. Mtiririko wa Kazi Ulioratibiwa (dakika 6)

Unda `samples/05-agents/orchestrator.py`:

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

### 5. Mradi wa Kuanzia: Panua `05-agent-architecture` (dakika 7)

Ongeza:
1. Tabaka la kumbukumbu endelevu (k.m., kuongeza mazungumzo mwishoni mwa faili ya JSON lines)
2. Rubriki rahisi ya tathmini: usahihi wa ukweli / uwazi / nafasi za kujaza za mtindo
3. Kiolesura cha mbele cha Chainlit kwa hiari (vichupo viwili: mazungumzo na ufuatiliaji)
4. Mashine ya hali ya mtindo wa LangGraph kwa hiari (ikiwa unaongeza utegemezi) kwa maamuzi ya matawi

## Orodha Hakiki ya Uthibitishaji

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Tarajia matokeo ya mchakato yaliyopangwa, yakiwa na dokezo la uwekaji wa zana.

## Muhtasari wa Mikakati ya Kumbukumbu

| Tabaka | Madhumuni | Mfano |
|-------|---------|---------|
| Ya muda mfupi | Mwendelezo wa mazungumzo | Ujumbe N wa mwisho |
| Ya matukio | Kukumbuka vipindi | JSON kwa kila kipindi |
| Ya kisemantiki | Urejeshaji wa muda mrefu | Hifadhi ya vekta ya muhtasari |
| Kumbukumbu ya muda mfupi | Hatua za hoja | Mlolongo wa mawazo uliojumuishwa (ya faragha) |

## Vihaki vya Tathmini (Dhana)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Utatuzi wa Matatizo

| Tatizo | Sababu | Suluhisho |
|-------|------|------------|
| Majibu yanayojirudia | Dirisha la muktadha ni kubwa mno/dogo | Rekebisha kigezo cha dirisha la kumbukumbu |
| Zana haikutumika | Sintaksia isiyo sahihi | Tumia `#tool:tool_name` umbizo |
| Uratibu wa polepole | Miundo mingi ambayo haijapashwa joto | Endesha vidokezo vya kupasha joto kabla |

## Marejeo

- SDK ya Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (dhana ya hiari): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Muda wa Kipindi**: dakika 30  
**Ugumu**: Juu

## Mfano wa Hali na Ulinganifu wa Warsha

| Hati ya Warsha | Hali | Lengo | Mfano wa Kidokezo |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Boti ya utafiti wa maarifa inayotoa muhtasari unaofaa kwa viongozi | Mchakato wa mawakala wawili (utafiti → uboreshaji wa uhariri) kwa miundo tofauti ya hiari | Eleza kwa nini ukokotoaji wa pembeni ni muhimu kwa uzingatiaji wa kanuni. |
| (Iliyopanuliwa) `tools.py` dhana | Ongeza zana za kukadiria muda na tokeni | Onyesha mfumo rahisi wa kuita zana | #zana:get_time |

### Simulizi la Hali
Timu ya nyaraka za uzingatiaji wa kanuni inahitaji muhtasari mfupi wa ndani unaotokana na maarifa ya ndani, bila kutuma rasimu kwenye huduma za wingu. Wakala mtafiti hukusanya hoja fupi za ukweli; wakala mhariri huzibandika upya ili ziwe wazi kwa viongozi. Majina tofauti ya utambulisho wa miundo yanaweza kupewa ili kuboresha ucheleweshaji (SLM ya haraka) dhidi ya uboreshaji wa mtindo (muundo mkubwa zaidi pale tu unapohitajika).

### Mfano wa Mazingira ya Miundo Mingi
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Muundo wa Ufuatiliaji (Kwa hiari)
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

Hifadhi kila hatua kwenye faili ya JSONL ili ipimwe baadaye kwa rubriki.

### Maboresho ya Hiari

| Mandhari | Uboreshaji | Faida | Muhtasari wa Utekelezaji |
|-------|------------|---------|-----------------------|
| Majukumu ya Miundo Mingi | Miundo tofauti kwa kila wakala (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Utaalamu na kasi | Chagua vigezo vya mazingira vya majina ya utambulisho, kisha uite `chat_once` kwa jina la utambulisho la kila jukumu |
| Ufuatiliaji Uliopangwa | Ufuatiliaji wa JSON wa kila kitendo(zana,ingizo,ucheleweshaji,tokeni) | Utatuzi na tathmini | Ongeza kamusi kwenye orodha; iandike `.jsonl` mwishoni |
| Uhifadhi wa Kumbukumbu | Muktadha wa mazungumzo unaoweza kupakiwa upya | Mwendelezo wa kipindi | Tupa `Agent.memory` kwenye `sessions/<ts>.json` |
| Sajili ya Zana | Ugunduzi wa zana unaobadilika | Uwezo wa kupanuka | Dumisha `TOOLS` kamusi na kagua majina/maelezo |
| Jaribio Tena na Kusubiri | Minyororo mirefu inayotegemeka | Punguza hitilafu za muda mfupi | Funga `act` kwa kutumia try/except na kusubiri kwa muda unaoongezeka kwa kigawe |
| Upimaji kwa Rubriki | Lebo za ubora zinazotolewa kiotomatiki | Fuatilia maboresho | Hatua ya pili ya kuuliza modeli: "Pima uwazi kwa alama 1–5" |
| Kumbukumbu ya Vekta | Ukumbusho wa kisemantiki | Muktadha mpana wa muda mrefu | Pachika muhtasari, kisha urejeshe vipengee vya juu-k na uviweke kwenye ujumbe wa mfumo |
| Majibu Yanayotiririka | Mwitikio unaoonekana kuwa wa haraka zaidi | Uboreshaji wa UX | Tumia utiririshaji unapopatikana na utoe tokeni kwa awamu |
| Majaribio Yenye Matokeo Yasiyobadilika | Udhibiti wa urejeshaji wa hitilafu | CI thabiti | Endesha kwa kutumia `temperature=0`, mbegu zisizobadilika za vidokezo |
| Matawi Sambamba | Uchunguzi wa haraka zaidi | Uwezo wa kushughulikia maombi | Tumia `concurrent.futures` kwa hatua huru za mawakala |

#### Mfano wa Rekodi ya Ufuatiliaji

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Kidokezo Rahisi cha Tathmini

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Hifadhi (`answer`, `rating`) jozi ili kujenga grafu ya kihistoria ya ubora.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->