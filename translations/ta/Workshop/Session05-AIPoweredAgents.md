# அமர்வு 5: Foundry Local மூலம் AI-இயங்கும் முகவரிகளை விரைவாக உருவாக்குதல்

## சுருக்கம்

Foundry Local-இன் குறைந்த தாமதம் கொண்ட, தனியுரிமையைப் பாதுகாக்கும் இயக்கநேரத்தைப் பயன்படுத்தி, பல்வேறு பங்குகளைக் கொண்ட AI முகவரிகளை வடிவமைத்து ஒருங்கிணைக்கவும். முகவர் பங்குகள், நினைவக உத்திகள், கருவி அழைப்பு முறைகள் மற்றும் செயலாக்க வரைபடங்களை வரையறுப்பீர்கள். Chainlit அல்லது LangGraph மூலம் விரிவாக்கக்கூடிய கட்டமைப்பு முறைகளை இந்த அமர்வு அறிமுகப்படுத்துகிறது. தொடக்கத் திட்டம், நினைவகப் பதிவு மற்றும் மதிப்பீட்டு இணைப்புகளைச் சேர்க்கும் வகையில், ஏற்கெனவே உள்ள முகவர் கட்டமைப்பு மாதிரியை விரிவாக்குகிறது.

## கற்றல் நோக்கங்கள்

- **பங்குகளை வரையறுத்தல்**: கணினி அறிவுறுத்தல்கள் மற்றும் திறன் எல்லைகள்
- **நினைவகத்தைச் செயல்படுத்துதல்**: குறுகியகால (உரையாடல்), நீண்டகால (வெக்டர் / கோப்பு), தற்காலிக நினைவுக் குறிப்பேடுகள்
- **பணிப்பாய்வுகளை அமைத்தல்**: தொடர்ச்சியான, கிளைபிரியும் மற்றும் இணையான முகவர் படிகள்
- **கருவிகளை ஒருங்கிணைத்தல்**: எளிய செயல்பாட்டுக் கருவி அழைப்பு முறை
- **மதிப்பீடு**: அடிப்படைத் தடமறிதல் மற்றும் மதிப்பீட்டு அளவுகோல் சார்ந்த முடிவு மதிப்பீடு

## முன்தேவைகள்

- அமர்வுகள் 1–4 முடிக்கப்பட்டிருக்க வேண்டும்
- Python உடன் `foundry-local-sdk`, `openai`விருப்பமாக `chainlit`
- இயக்கத்தில் உள்ள உள்ளூர் மாதிரிகள் (குறைந்தது `qwen3-0.6b`)

### குறுக்கு-தளச் சூழல் குறியீட்டுத் துணுக்கு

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

macOS-இலிருந்து தொலைநிலை Windows வழங்குநர் சேவைக்கு எதிராக முகவரிகளை இயக்கினால்:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## செயல்விளக்கப் படிகள் (30 நிமிடம்)

### 1. முகவர் பங்குகள் மற்றும் நினைவகத்தை வரையறுத்தல் (7 நிமிடம்)

உருவாக்கு `samples/05-agents/agents_core.py`:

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

### 2. CLI கட்டமைப்பு முறை (3 நிமிடம்)

```powershell
python samples/05-agents/agents_core.py
```

### 3. கருவி அழைப்பைச் சேர்த்தல் (7 நிமிடம்)

இதன் மூலம் விரிவாக்கு `samples/05-agents/tools.py`:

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

மாற்று `agents_core.py` எளிய கருவி தொடரியலை அனுமதிக்க: பயனர் எழுதுவது `#tool:get_time` பின்னர் முகவர், உருவாக்கத்திற்கு முன் கருவி வெளியீட்டைச் சூழலுடன் இணைக்கிறது.

### 4. ஒருங்கிணைக்கப்பட்ட பணிப்பாய்வு (6 நிமிடம்)

உருவாக்கு `samples/05-agents/orchestrator.py`:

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

### 5. தொடக்கத் திட்டம்: விரிவாக்கு `05-agent-architecture` (7 நிமிடம்)

சேர்க்கவும்:
1. நிலையான நினைவக அடுக்கு (எ.கா., உரையாடல்களை JSON வரிகளாகச் சேர்த்தல்)
2. எளிய மதிப்பீட்டு அளவுகோல்: உண்மைத்தன்மை / தெளிவு / பாணிக்கான இடம்காட்டிகள்
3. விருப்பமான Chainlit முன்பக்கம் (இரண்டு தாவல்கள்: உரையாடல் மற்றும் தடமறிதல்)
4. விருப்பமான LangGraph பாணி நிலை இயந்திரம் (சார்புநிலையைச் சேர்த்தால்) கிளைபிரியும் முடிவுகளுக்காக

## சரிபார்ப்புப் பட்டியல்

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

கருவி உட்செலுத்தல் குறிப்பு கொண்ட கட்டமைக்கப்பட்ட செயல்முறை வெளியீட்டை எதிர்பார்க்கவும்.

## நினைவக உத்திகளின் மேலோட்டம்

| அடுக்கு | நோக்கம் | எடுத்துக்காட்டு |
|-------|---------|---------|
| குறுகியகால | உரையாடல் தொடர்ச்சி | கடைசி N செய்திகள் |
| நிகழ்வு சார்ந்த | அமர்வு நினைவுகூரல் | ஒவ்வொரு அமர்வுக்கும் JSON |
| சொற்பொருள் சார்ந்த | நீண்டகால மீட்டெடுப்பு | சுருக்கங்களின் வெக்டர் சேமிப்பகம் |
| நினைவுக் குறிப்பேடு | பகுத்தறியும் படிகள் | உள்ளடக்கப்பட்ட சிந்தனைத் தொடர் (தனிப்பட்டது) |

## மதிப்பீட்டு இணைப்புகள் (கருத்தியல்)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## சிக்கல் தீர்த்தல்

| சிக்கல் | காரணம் | தீர்வு |
|-------|------|------------|
| மீண்டும் மீண்டும் வரும் பதில்கள் | சூழல் சாளரம் மிகப் பெரியது/சிறியது | நினைவகச் சாளர அளவுருவைச் சரிசெய்யவும் |
| கருவி அழைக்கப்படவில்லை | தவறான தொடரியல் | பயன்படுத்து `#tool:tool_name` வடிவம் |
| ஒருங்கிணைப்பு மெதுவாக உள்ளது | பல குளிர்நிலை மாதிரிகள் | முன்கூட்டியே வெப்பமூட்டும் அறிவுறுத்தல்களை இயக்கவும் |

## மேற்கோள்கள்

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (விருப்பக் கருத்து): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**அமர்வு கால அளவு**: 30 நிமிடம்  
**சிரமநிலை**: மேம்பட்டது

## மாதிரி சூழலும் பயிலரங்க இணைப்பும்

| பயிலரங்க உரையாடல் | சூழல் | நோக்கம் | எடுத்துக்காட்டு அறிவுறுத்தல் |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | நிர்வாகிகளுக்கு ஏற்ற சுருக்கங்களை உருவாக்கும் அறிவு ஆய்வு பாட் | இரண்டு முகவர் செயல்முறை (ஆய்வு → தொகுப்பாசிரியர் செம்மைப்படுத்தல்) விருப்பமாக வேறுபட்ட மாதிரிகளுடன் | இணக்க விதிகளுக்காக விளிம்புக் கணிப்பு ஏன் முக்கியம் என்பதை விளக்கவும். |
| (விரிவாக்கப்பட்ட) `tools.py` கருத்து | நேரம் மற்றும் டோக்கன் மதிப்பீட்டுக் கருவிகளைச் சேர்க்கவும் | எளிய கருவி அழைப்பு முறையைச் செயல்விளக்கமாகக் காட்டவும் | #கருவி:get_time |

### சூழல் விளக்கம்
இணக்க ஆவணக் குழுவுக்குக் கிளவுட் சேவைகளுக்கு வரைவுகளை அனுப்பாமல், உள்ளூர் அறிவிலிருந்து பெறப்பட்ட விரைவான உள்குறிப்புகள் தேவைப்படுகின்றன. ஆய்வாளர் முகவர் சுருக்கமான உண்மைத் தகவல் குறிப்புகளைச் சேகரிக்கிறார்; தொகுப்பாசிரியர் முகவர் அவற்றை நிர்வாகிகளுக்குத் தெளிவாக இருக்குமாறு மறுஎழுதுகிறார். தாமதத்தைக் குறைக்கத் தனித்துவமான மாதிரிப் பெயர்மாற்றுகளை ஒதுக்கலாம் (வேகமான SLM) பாணி மேம்பாட்டுடன் ஒப்பிடுகையில் (தேவைப்படும்போது மட்டுமே பெரிய மாதிரி).

### பல மாதிரிகளுக்கான சூழல் எடுத்துக்காட்டு
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### தடமறிதல் கட்டமைப்பு (விருப்பமானது)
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

பின்னர் மதிப்பீட்டு அளவுகோலின்படி மதிப்பிடுவதற்காக, ஒவ்வொரு படியையும் JSONL கோப்பில் சேமிக்கவும்.

### விருப்ப மேம்பாடுகள்

| தீம் | மேம்பாடு | நன்மை | செயலாக்க வரைவு |
|-------|------------|---------|-----------------------|
| பல மாதிரிப் பங்குகள் | ஒவ்வொரு முகவருக்கும் தனித்தனி மாதிரிகள் (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | சிறப்புத்திறனும் வேகமும் | சூழல் மாறிகளில் பெயர்மாற்றைத் தேர்ந்தெடுத்து, அழைக்கவும் `chat_once` ஒவ்வொரு பங்குக்கும் உரிய பெயர்மாற்றுடன் |
| கட்டமைக்கப்பட்ட தடமறிதல்கள் | ஒவ்வொரு செயலின் JSON தடமறிதல்(கருவி, உள்ளீடு, தாமதம், டோக்கன்கள்) | பிழைத்திருத்தமும் மதிப்பீடும் | அகராதியைப் பட்டியலில் சேர்த்து, எழுதவும் `.jsonl` முடிவில் |
| நினைவகப் பதிவு | மீண்டும் ஏற்றக்கூடிய உரையாடல் சூழல் | அமர்வு தொடர்ச்சி | வெளியேற்று `Agent.memory` க்கு `sessions/<ts>.json` |
| கருவிப் பதிவகம் | மாறும் கருவி கண்டறிதல் | விரிவாக்கத்தன்மை | பராமரி `TOOLS` அகராதி; பெயர்களை ஆராய்ந்து கண்டறி/விளக்கம் |
| மீள்முயற்சியும் பின்னடைவு இடைவெளியும் | நீண்ட சங்கிலிகளின் நம்பகத்தன்மை | தற்காலிகத் தோல்விகளைக் குறைத்தல் | சுற்றி அமை `act` உடன் முயற்சிக்கவும்/மேலும் அதிவேகப் பின்னடைவு இடைவெளி |
| மதிப்பீட்டு அளவுகோல் மதிப்பீடு | தானியக்கத் தரநிலைச் சுட்டுகள் | மேம்பாடுகளைக் கண்காணிக்கவும் | இரண்டாம் கட்டத்தில் மாதிரிக்கு அறிவுறுத்தல்: "தெளிவுக்கு 1–5 மதிப்பிடு" |
| வெக்டர் நினைவகம் | சொற்பொருள் சார்ந்த நினைவுகூரல் | விரிவான நீண்டகாலச் சூழல் | சுருக்கங்களை வெக்டராகப் பதித்து, சிறந்த-k முடிவுகளை கணினி அறிவுறுத்தலில் மீட்டெடுக்கவும் |
| தொடர்ச்சியான பதில்கள் | பதில் வேகமாக வருகிறது என்ற உணர்வு | பயனர் அனுபவ மேம்பாடு | கிடைக்கும்போது தொடரோட்டத்தைப் பயன்படுத்தி, கிடைக்கும் பகுதி டோக்கன்களை வெளியிடவும் |
| நிலையான சோதனைகள் | பின்னடைவு கட்டுப்பாடு | நிலையான CI | இதனுடன் இயக்கவும் `temperature=0`, நிலையான அறிவுறுத்தல் விதைகளுடன் |
| இணையான கிளைப்பிரிதல் | விரைவான ஆய்வு | செயல்திறன் அளவு | பயன்படுத்து `concurrent.futures` சார்பற்ற முகவர் படிகளுக்கு |

#### தடமறிதல் பதிவேட்டு எடுத்துக்காட்டு

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### எளிய மதிப்பீட்டு அறிவுறுத்தல்

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

சேமிக்கவும் (`answer`, `rating`) வரலாற்றுத் தர வரைபடத்தை உருவாக்குவதற்கான ஜோடிகள்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->