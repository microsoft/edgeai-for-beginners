# सत्र 5: Foundry Local सह AI-चालित एजंट जलद तयार करा

## सारांश

Foundry Local च्या कमी-विलंबता आणि गोपनीयता जपणाऱ्या रनटाइमचा वापर करून अनेक भूमिका असलेल्या AI एजंटची रचना करा आणि त्यांचे संयोजन करा. तुम्ही एजंटच्या भूमिका, मेमरी धोरणे, टूल वापरण्याच्या पद्धती आणि अंमलबजावणी आलेख परिभाषित कराल. या सत्रात Chainlit किंवा LangGraph सह विस्तारता येणाऱ्या स्कॅफोल्डिंग पद्धतींची ओळख करून दिली जाते. सुरुवातीचा प्रकल्प विद्यमान एजंट आर्किटेक्चर नमुन्याचा विस्तार करून मेमरीची सातत्यपूर्ण साठवण आणि मूल्यमापन हुक जोडतो.

## अध्ययनाची उद्दिष्टे

- **भूमिका परिभाषित करा**: सिस्टम प्रॉम्प्ट आणि क्षमतेच्या मर्यादा
- **मेमरी लागू करा**: अल्पकालीन (संभाषण), दीर्घकालीन (व्हेक्टर / फाइल), तात्पुरते स्क्रॅचपॅड
- **वर्कफ्लोचे स्कॅफोल्ड तयार करा**: अनुक्रमिक, शाखायुक्त आणि समांतर एजंट पायऱ्या
- **टूल्स एकत्रित करा**: हलकी फंक्शन टूल कॉलिंग पद्धत
- **मूल्यमापन करा**: मूलभूत ट्रेस आणि निकषाधारित परिणाम गुणांकन

## पूर्वअटी

- सत्रे 1–4 पूर्ण केलेली असावीत
- Python सह `foundry-local-sdk`, `openai`, ऐच्छिक `chainlit`
- स्थानिक मॉडेल्स चालू असावीत (किमान `qwen3-0.6b`)

### क्रॉस-प्लॅटफॉर्म पर्यावरण स्निपेट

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

macOS वरील एजंट दूरस्थ Windows होस्ट सेवेशी जोडून चालवत असल्यास:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## डेमोचा प्रवाह (30 मिनिटे)

### 1. एजंटच्या भूमिका आणि मेमरी परिभाषित करा (7 मिनिटे)

तयार करा `samples/05-agents/agents_core.py`:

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

### 2. CLI स्कॅफोल्डिंग पद्धत (3 मिनिटे)

```powershell
python samples/05-agents/agents_core.py
```

### 3. टूल इनव्होकेशन जोडा (7 मिनिटे)

याचा वापर करून विस्तार करा `samples/05-agents/tools.py`:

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

बदला `agents_core.py` सोपे टूल सिंटॅक्स स्वीकारण्यासाठी `#tool:get_time` आणि एजंटने निर्मितीपूर्वी टूलचा आउटपुट संदर्भात समाविष्ट करावा.

### 4. संयोजित वर्कफ्लो (6 मिनिटे)

तयार करा `samples/05-agents/orchestrator.py`:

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

### 5. सुरुवातीचा प्रकल्प: विस्तार करा `05-agent-architecture` (7 मिनिटे)

जोडा:
1. सतत टिकणारा मेमरी स्तर (उदा., संभाषणांची JSON lines पद्धतीने भर घालणे)
2. साधे मूल्यमापन निकष: तथ्यात्मकता / स्पष्टता / शैलीसाठी प्लेसहोल्डर
3. ऐच्छिक Chainlit फ्रंट-एंड (दोन टॅब: संभाषण आणि ट्रेसेस)
4. ऐच्छिक LangGraph शैलीतील स्टेट मशीन (अवलंबित्व जोडत असल्यास) शाखा निवडींसाठी

## प्रमाणीकरण तपासणीसूची

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

टूल इन्सर्शनची नोंद असलेला संरचित पाइपलाइन आउटपुट अपेक्षित आहे.

## मेमरी धोरणांचा आढावा

| स्तर | उद्देश | उदाहरण |
|-------|---------|---------|
| अल्पकालीन | संवादातील सातत्य | शेवटचे N संदेश |
| प्रासंगिक | सत्राचे स्मरण | प्रति सत्र JSON |
| अर्थाधारित | दीर्घकालीन पुनर्प्राप्ती | सारांशांचा व्हेक्टर स्टोअर |
| स्क्रॅचपॅड | विचारप्रक्रियेच्या पायऱ्या | इनलाइन विचारसाखळी (खाजगी) |

## मूल्यमापन हुक (संकल्पनात्मक)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## समस्यानिवारण

| समस्या | कारण | निराकरण |
|-------|------|------------|
| पुनरावृत्ती होणारी उत्तरे | संदर्भ विंडो खूप मोठी आहे/लहान | मेमरी विंडो पॅरामीटर समायोजित करा |
| टूल इनव्होक झाले नाही | चुकीचे सिंटॅक्स | वापरा `#tool:tool_name` फॉरमॅट |
| ऑर्केस्ट्रेशन मंद आहे | अनेक मॉडेल्स थंड स्थितीत आहेत | आधीच वॉर्मअप प्रॉम्प्ट चालवा |

## संदर्भ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (ऐच्छिक संकल्पना): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**सत्राचा कालावधी**: 30 मिनिटे  
**कठीणता**: प्रगत

## नमुना प्रसंग आणि कार्यशाळेशी मॅपिंग

| कार्यशाळेची स्क्रिप्ट | प्रसंग | उद्दिष्ट | प्रॉम्प्टचे उदाहरण |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | कार्यकारी अधिकाऱ्यांना अनुकूल सारांश तयार करणारा ज्ञान-संशोधन बॉट | दोन एजंटची पाइपलाइन (संशोधन → संपादकीय परिष्करण) ऐच्छिकपणे वेगवेगळी मॉडेल्स वापरून | अनुपालनासाठी एज इन्फरन्स का महत्त्वाचे आहे ते स्पष्ट करा. |
| (विस्तारित) `tools.py` संकल्पना | वेळ आणि टोकन अंदाजाची टूल्स जोडा | हलकी टूल इनव्होकेशन पद्धत दाखवा | #tool:get_time |

### प्रसंगाचे कथन
अनुपालन दस्तऐवजीकरण पथकाला क्लाउड सेवांवर मसुदे न पाठवता स्थानिक ज्ञानावर आधारित अंतर्गत संक्षिप्त माहिती त्वरित हवी आहे. संशोधक एजंट थोडक्यात तथ्यात्मक मुद्दे गोळा करतो; संपादक एजंट ते कार्यकारी अधिकाऱ्यांना स्पष्टपणे समजतील अशा स्वरूपात पुन्हा लिहितो. विलंबता अनुकूल करण्यासाठी वेगवेगळी मॉडेल उपनावे देता येतात (जलद SLM) शैलीगत परिष्करणाच्या तुलनेत (गरज असेल तेव्हाच मोठे मॉडेल).

### बहु-मॉडेल पर्यावरणाचे उदाहरण
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### ट्रेसची रचना (ऐच्छिक)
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

नंतर निकषांनुसार गुणांकन करण्यासाठी प्रत्येक पायरी JSONL फाइलमध्ये साठवा.

### ऐच्छिक सुधारणा

| थीम | सुधारणा | लाभ | अंमलबजावणीचा आराखडा |
|-------|------------|---------|-----------------------|
| बहु-मॉडेल भूमिका | प्रत्येक एजंटसाठी वेगवेगळी मॉडेल्स (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | विशेषीकरण आणि वेग | पर्यावरण चलांमधून उपनाव निवडा, कॉल करा `chat_once` प्रत्येक भूमिकेसाठीच्या उपनावासह |
| संरचित ट्रेसेस | प्रत्येक कृतीचा JSON ट्रेस(tool,input,latency,tokens) | डीबगिंग आणि मूल्यमापन | यादीत डिक्शनरी जोडा; शेवटी लिहा `.jsonl` शेवटी |
| मेमरीची सातत्यपूर्ण साठवण | पुन्हा लोड करता येणारा संवाद संदर्भ | सत्रातील सातत्य | डंप करा `Agent.memory` मध्ये `sessions/<ts>.json` |
| टूल रजिस्ट्री | डायनॅमिक टूल शोध | विस्तारक्षमता | देखभाल करा `TOOLS` डिक्शनरी आणि नावांचे निरीक्षण करा/वर्णन |
| पुन्हा प्रयत्न आणि बॅकऑफ | लांब साखळ्यांची विश्वसनीयता | तात्पुरत्या अपयशांत घट | रॅप करा `act` सह try/except आणि घातांकीय बॅकऑफ |
| निकषांनुसार गुणांकन | स्वयंचलित गुणात्मक लेबले | सुधारणांचा मागोवा घ्या | दुय्यम टप्प्यात मॉडेलला प्रॉम्प्ट करा: "स्पष्टतेला 1-5 गुण द्या" |
| व्हेक्टर मेमरी | अर्थाधारित स्मरण | समृद्ध दीर्घकालीन संदर्भ | सारांश एम्बेड करा, आणि system message मध्ये top-k पुनर्प्राप्त करा |
| स्ट्रीमिंग उत्तरे | प्रत्यक्ष जाणवणारा प्रतिसाद अधिक जलद | UX मध्ये सुधारणा | उपलब्ध झाल्यावर स्ट्रीमिंग वापरा आणि मिळालेले टोकन लगेच पाठवा |
| डिटरमिनिस्टिक चाचण्या | रिग्रेशन नियंत्रण | स्थिर CI | यासह चालवा `temperature=0`, निश्चित प्रॉम्प्ट सीड्स |
| समांतर शाखाकरण | जलद अन्वेषण | थ्रूपुट | वापरा `concurrent.futures` स्वतंत्र एजंट पायऱ्यांसाठी |

#### ट्रेस रेकॉर्डचे उदाहरण

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### सोपे मूल्यमापन प्रॉम्प्ट

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

साठवा (`answer`, `rating`) ऐतिहासिक गुणवत्ता आलेख तयार करण्यासाठी जोड्या

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->