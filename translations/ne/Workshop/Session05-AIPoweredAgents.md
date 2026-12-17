# सत्र ५: Foundry Local सँग AI-सञ्चालित एजेन्टहरू छिटो बनाउनुहोस्

## सारांश

Foundry Local को कम-विलम्बता र गोपनीयता-सुरक्षित रनटाइम प्रयोग गरी बहु-भूमिका भएका AI एजेन्टहरू डिजाइन र संयोजन गर्नुहोस्। तपाईंले एजेन्टका भूमिका, मेमोरी रणनीतिहरू, उपकरण आह्वानका ढाँचाहरू र कार्यान्वयन ग्राफहरू परिभाषित गर्नुहुनेछ। यस सत्रमा Chainlit वा LangGraph मार्फत विस्तार गर्न सकिने आधार संरचना ढाँचाहरू प्रस्तुत गरिन्छ। सुरुआती परियोजनाले विद्यमान एजेन्ट आर्किटेक्चर नमुनालाई विस्तार गरी मेमोरी स्थायित्व र मूल्याङ्कन हुकहरू थप्छ।

## सिकाइका उद्देश्यहरू

- **भूमिकाहरू परिभाषित गर्नुहोस्**: सिस्टम प्रम्प्ट र क्षमता सीमाहरू
- **मेमोरी लागू गर्नुहोस्**: अल्पकालीन (संवाद)र दीर्घकालीन (भेक्टर / फाइल)र अस्थायी कार्यक्षेत्रहरू
- **कार्यप्रवाहहरूको आधार संरचना बनाउनुहोस्**: क्रमिक, शाखायुक्त र समानान्तर एजेन्ट चरणहरू
- **उपकरणहरू एकीकृत गर्नुहोस्**: हल्का फङ्सन उपकरण आह्वान ढाँचा
- **मूल्याङ्कन गर्नुहोस्**: आधारभूत ट्रेस र रूब्रिक-आधारित नतिजा अङ्कन

## पूर्वापेक्षाहरू

- सत्र १–४ पूरा गरेको
- Python सहित `foundry-local-sdk`, `openai`वैकल्पिक `chainlit`
- स्थानीय मोडेलहरू चलिरहेको (कम्तीमा `qwen3-0.6b`)

### बहु-प्लेटफर्म वातावरणको स्निपेट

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

macOS बाट चलाइएका एजेन्टहरूलाई रिमोट Windows होस्ट सेवाविरुद्ध प्रयोग गर्दा:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## डेमो प्रवाह (३० मिनेट)

### १. एजेन्टका भूमिका र मेमोरी परिभाषित गर्नुहोस् (७ मिनेट)

बनाउनुहोस् `samples/05-agents/agents_core.py`:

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

### २. CLI आधार संरचना ढाँचा (३ मिनेट)

```powershell
python samples/05-agents/agents_core.py
```

### ३. उपकरण आह्वान थप्नुहोस् (७ मिनेट)

विस्तार गर्नुहोस् `samples/05-agents/tools.py`:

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

परिमार्जन गर्नुहोस् `agents_core.py` सरल उपकरण सिन्ट्याक्स प्रयोग गर्न मिल्ने गरी: प्रयोगकर्ताले लेख्छ `#tool:get_time` र एजेन्टले उत्पादन गर्नुअघि उपकरणको नतिजालाई सन्दर्भमा समावेश गर्छ।

### ४. संयोजित कार्यप्रवाह (६ मिनेट)

बनाउनुहोस् `samples/05-agents/orchestrator.py`:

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

### ५. सुरुआती परियोजना: विस्तार गर्नुहोस् `05-agent-architecture` (७ मिनेट)

थप्नुहोस्:
1. स्थायी मेमोरी तह (जस्तै, संवादहरूलाई JSON lines मा थप्दै जानु)
2. सरल मूल्याङ्कन रूब्रिक: तथ्यपरकता / स्पष्टता / शैलीका प्लेसहोल्डरहरू
3. वैकल्पिक Chainlit फ्रन्ट-एन्ड (दुई ट्याब: संवाद र ट्रेसहरू)
4. वैकल्पिक LangGraph शैलीको स्टेट मेसिन (यदि निर्भरता थप्दै हुनुहुन्छ भने) शाखा निर्णयहरूका लागि

## मान्यीकरण जाँचसूची

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

उपकरण समावेश भएको टिप्पणीसहित संरचित पाइपलाइन नतिजा आउने अपेक्षा गर्नुहोस्।

## मेमोरी रणनीतिहरूको अवलोकन

| तह | उद्देश्य | उदाहरण |
|-------|---------|---------|
| अल्पकालीन | संवादको निरन्तरता | पछिल्ला N सन्देशहरू |
| प्रासङ्गिक | सत्रको पुनःस्मरण | प्रति सत्र JSON |
| अर्थगत | दीर्घकालीन पुनःप्राप्ति | सारांशहरूको भेक्टर स्टोर |
| कार्यस्थान | तर्कका चरणहरू | इनलाइन विचार-श्रृङ्खला (निजी) |

## मूल्याङ्कन हुकहरू (अवधारणात्मक)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## समस्या निवारण

| समस्या | कारण | समाधान |
|-------|------|------------|
| दोहोरिने जवाफहरू | सन्दर्भ विन्डो अति ठूलो/सानो | मेमोरी विन्डो प्यारामिटर समायोजन गर्नुहोस् |
| उपकरण आह्वान भएन | गलत सिन्ट्याक्स | प्रयोग गर्नुहोस् `#tool:tool_name` ढाँचा |
| संयोजन ढिलो | धेरै निष्क्रिय मोडेलहरू | पहिले नै न्यानो बनाउने प्रम्प्टहरू चलाउनुहोस् |

## सन्दर्भहरू

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (वैकल्पिक अवधारणा): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**सत्रको अवधि**: ३० मिनेट  
**कठिनाइ**: उन्नत

## नमुना परिदृश्य र कार्यशाला म्यापिङ

| कार्यशाला स्क्रिप्ट | परिदृश्य | उद्देश्य | प्रम्प्टको उदाहरण |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | कार्यकारीहरूका लागि सहज सारांश तयार गर्ने ज्ञान-अनुसन्धान बोट | दुई-एजेन्ट पाइपलाइन (अनुसन्धान → सम्पादकीय परिष्कार) वैकल्पिक रूपमा फरक मोडेलहरू प्रयोग गरी | अनुपालनका लागि एज इन्फरेन्स किन महत्त्वपूर्ण छ भनेर व्याख्या गर्नुहोस्। |
| (विस्तारित) `tools.py` अवधारणा | समय र टोकन अनुमान गर्ने उपकरणहरू थप्नुहोस् | हल्का उपकरण आह्वान ढाँचा प्रदर्शन गर्नुहोस् | #उपकरण:get_time |

### परिदृश्यको वर्णन
अनुपालन कागजात टोलीलाई क्लाउड सेवाहरूमा मस्यौदा नपठाई स्थानीय ज्ञानबाट छिटो आन्तरिक संक्षिप्त विवरणहरू चाहिन्छ। अनुसन्धानकर्ता एजेन्टले संक्षिप्त तथ्यपरक बुँदाहरू सङ्कलन गर्छ; सम्पादक एजेन्टले तिनलाई कार्यकारीहरूका लागि स्पष्ट बनाउँदै पुनर्लेखन गर्छ। विलम्बता अनुकूलन गर्न फरक मोडेल उपनामहरू तोक्न सकिन्छ (छिटो SLM) शैलीगत परिष्कारको तुलनामा (आवश्यक पर्दा मात्र ठूलो मोडेल).

### बहु-मोडेल वातावरणको उदाहरण
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### ट्रेस संरचना (वैकल्पिक)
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

पछि रूब्रिकद्वारा अङ्कन गर्न प्रत्येक चरणलाई JSONL फाइलमा स्थायी रूपमा सुरक्षित गर्नुहोस्।

### वैकल्पिक सुधारहरू

| विषय | सुधार | लाभ | कार्यान्वयनको रूपरेखा |
|-------|------------|---------|-----------------------|
| बहु-मोडेल भूमिकाहरू | प्रत्येक एजेन्टका लागि फरक मोडेलहरू (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | विशेषज्ञता र गति | पर्यावरणीय चरका उपनामहरू छान्नुहोस्, र `chat_once` प्रति-भूमिका उपनामसहित |
| संरचित ट्रेसहरू | प्रत्येक कार्यको JSON ट्रेस(उपकरण, इनपुट, विलम्बता, टोकनहरू) | डिबग र मूल्याङ्कन | डिक्शनरीलाई सूचीमा थप्नुहोस्; लेख्नुहोस् `.jsonl` अन्त्यमा |
| मेमोरी स्थायित्व | पुनःलोड गर्न मिल्ने संवाद सन्दर्भ | सत्रको निरन्तरता | डम्प गर्नुहोस् `Agent.memory` मा `sessions/<ts>.json` |
| उपकरण रजिस्ट्री | गतिशील उपकरण खोज | विस्तारयोग्यता | सम्भार गर्नुहोस् `TOOLS` डिक्शनरी र नामहरूको आत्मनिरीक्षण/विवरण |
| पुनःप्रयास र ब्याकअफ | लामा शृङ्खलाहरूको विश्वसनीयता | क्षणिक विफलताहरू घटाउनुहोस् | बेर्नुहोस् `act` सँग try/except र घाताङ्कीय ब्याकअफ |
| रूब्रिक अङ्कन | स्वचालित गुणात्मक लेबलहरू | सुधारहरू ट्र्याक गर्नुहोस् | दोस्रो चरणमा मोडेललाई यस्तो प्रम्प्ट गर्नुहोस्: "स्पष्टतालाई १–५ मा अङ्क दिनुहोस्" |
| भेक्टर मेमोरी | अर्थगत पुनःस्मरण | समृद्ध दीर्घकालीन सन्दर्भ | सारांशहरू एम्बेड गर्नुहोस्, र शीर्ष-k लाई सिस्टम सन्देशमा पुनःप्राप्त गर्नुहोस् |
| स्ट्रिमिङ जवाफहरू | अनुभूत प्रतिक्रिया अझ छिटो | UX सुधार | उपलब्ध भएपछि स्ट्रिमिङ प्रयोग गर्नुहोस् र आंशिक टोकनहरू फ्लस गर्नुहोस् |
| निश्चिततावादी परीक्षणहरू | रिग्रेसन नियन्त्रण | स्थिर CI | चलाउनुहोस् `temperature=0`निश्चित प्रम्प्ट बीजहरूसहित |
| समानान्तर शाखाकरण | अन्वेषण अझ छिटो | थ्रुपुट | प्रयोग गर्नुहोस् `concurrent.futures` स्वतन्त्र एजेन्ट चरणहरूका लागि |

#### ट्रेस रेकर्डको उदाहरण

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### सरल मूल्याङ्कन प्रम्प्ट

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

स्थायी रूपमा सुरक्षित गर्नुहोस् (`answer`, `rating`) ऐतिहासिक गुणस्तर ग्राफ बनाउन जोडीहरू

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->