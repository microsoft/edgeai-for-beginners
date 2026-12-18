# सत्र 5: Foundry Local के साथ AI-संचालित एजेंट तेज़ी से बनाएँ

## सारांश

Foundry Local के कम-विलंबता वाले, गोपनीयता-सुरक्षित रनटाइम का उपयोग करके कई भूमिकाओं वाले AI एजेंट डिज़ाइन और व्यवस्थित करें। आप एजेंट की भूमिकाएँ, मेमोरी रणनीतियाँ, टूल आह्वान के तरीके और निष्पादन ग्राफ़ परिभाषित करेंगे। इस सत्र में ऐसे स्कैफ़ोल्डिंग पैटर्न प्रस्तुत किए जाएँगे जिन्हें आप Chainlit या LangGraph के साथ विस्तारित कर सकते हैं। स्टार्टर प्रोजेक्ट मौजूदा एजेंट आर्किटेक्चर नमूने को विस्तारित करके मेमोरी स्थायित्व और मूल्यांकन हुक जोड़ता है।

## सीखने के उद्देश्य

- **भूमिकाएँ परिभाषित करें**: सिस्टम प्रॉम्प्ट और क्षमता-सीमाएँ
- **मेमोरी लागू करें**: अल्पकालिक (बातचीत), दीर्घकालिक (वेक्टर / फ़ाइल), अस्थायी स्क्रैचपैड
- **वर्कफ़्लो का स्कैफ़ोल्ड बनाएँ**: क्रमिक, शाखित और समानांतर एजेंट चरण
- **टूल एकीकृत करें**: हल्का फ़ंक्शन टूल कॉलिंग पैटर्न
- **मूल्यांकन करें**: बुनियादी ट्रेस और रूब्रिक-आधारित परिणाम स्कोरिंग

## पूर्वापेक्षाएँ

- सत्र 1–4 पूरे किए हों
- Python के साथ `foundry-local-sdk`, `openai`, वैकल्पिक रूप से `chainlit`
- स्थानीय मॉडल चल रहे हों (कम-से-कम `qwen3-0.6b`)

### क्रॉस-प्लेटफ़ॉर्म परिवेश स्निपेट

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

यदि एजेंट macOS से किसी रिमोट Windows होस्ट सेवा के विरुद्ध चला रहे हों:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## डेमो प्रवाह (30 मिनट)

### 1. एजेंट की भूमिकाएँ और मेमोरी परिभाषित करें (7 मिनट)

बनाएँ `samples/05-agents/agents_core.py`:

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

### 2. CLI स्कैफ़ोल्डिंग पैटर्न (3 मिनट)

```powershell
python samples/05-agents/agents_core.py
```

### 3. टूल आह्वान जोड़ें (7 मिनट)

इसे विस्तारित करें `samples/05-agents/tools.py`:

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

संशोधित करें `agents_core.py` ताकि सरल टूल सिंटैक्स की अनुमति हो: उपयोगकर्ता लिखता है `#tool:get_time` और एजेंट जनरेशन से पहले टूल के आउटपुट को संदर्भ में जोड़ता है।

### 4. व्यवस्थित वर्कफ़्लो (6 मिनट)

बनाएँ `samples/05-agents/orchestrator.py`:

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

### 5. स्टार्टर प्रोजेक्ट: विस्तारित करें `05-agent-architecture` (7 मिनट)

जोड़ें:
1. स्थायी मेमोरी परत (उदाहरण के लिए, बातचीत को JSON पंक्तियों के रूप में जोड़ना)
2. सरल मूल्यांकन रूब्रिक: तथ्यपरकता / स्पष्टता / शैली के प्लेसहोल्डर
3. वैकल्पिक Chainlit फ़्रंट-एंड (दो टैब: बातचीत और ट्रेस)
4. वैकल्पिक LangGraph-शैली की स्टेट मशीन (यदि निर्भरता जोड़ रहे हों) शाखा-निर्णयों के लिए

## सत्यापन चेकलिस्ट

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

टूल इंजेक्शन नोट सहित संरचित पाइपलाइन आउटपुट अपेक्षित है।

## मेमोरी रणनीतियों का अवलोकन

| परत | उद्देश्य | उदाहरण |
|-------|---------|---------|
| अल्पकालिक | संवाद की निरंतरता | अंतिम N संदेश |
| एपिसोडिक | सत्र को याद रखना | प्रति सत्र JSON |
| सिमेंटिक | दीर्घकालिक पुनर्प्राप्ति | सारांशों का वेक्टर स्टोर |
| स्क्रैचपैड | तर्क के चरण | इनलाइन विचार-श्रृंखला (निजी) |

## मूल्यांकन हुक (वैचारिक)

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
| दोहराव वाले उत्तर | संदर्भ विंडो बहुत बड़ी है/छोटी | मेमोरी विंडो पैरामीटर समायोजित करें |
| टूल का आह्वान नहीं हुआ | गलत सिंटैक्स | उपयोग करें `#tool:tool_name` फ़ॉर्मैट |
| धीमा ऑर्केस्ट्रेशन | कई मॉडल ठंडे शुरू होते हैं | पहले से वार्मअप करने वाले प्रॉम्प्ट चलाएँ |

## संदर्भ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (वैकल्पिक अवधारणा): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**सत्र की अवधि**: 30 मिनट  
**कठिनाई**: उन्नत

## नमूना परिदृश्य और कार्यशाला मैपिंग

| कार्यशाला स्क्रिप्ट | परिदृश्य | उद्देश्य | प्रॉम्प्ट का उदाहरण |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | कार्यकारी अधिकारियों के अनुकूल सारांश तैयार करने वाला ज्ञान-अनुसंधान बॉट | दो-एजेंट पाइपलाइन (अनुसंधान → संपादकीय परिष्कार) वैकल्पिक रूप से अलग-अलग मॉडल के साथ | समझाएँ कि अनुपालन के लिए एज इन्फ़रेंस क्यों महत्वपूर्ण है। |
| (विस्तारित) `tools.py` अवधारणा | समय और टोकन अनुमान टूल जोड़ें | हल्के टूल आह्वान पैटर्न का प्रदर्शन करें | #टूल:get_time |

### परिदृश्य विवरण
अनुपालन दस्तावेज़ीकरण टीम को ऐसे तेज़ आंतरिक संक्षिप्त विवरण चाहिए जो स्थानीय ज्ञान से लिए गए हों और जिनके मसौदे क्लाउड सेवाओं पर न भेजे जाएँ। एक शोधकर्ता एजेंट संक्षिप्त तथ्यात्मक बिंदु जुटाता है; एक संपादक एजेंट उन्हें कार्यकारी अधिकारियों के लिए स्पष्ट रूप में फिर से लिखता है। विलंबता को अनुकूलित करने के लिए अलग-अलग मॉडल उपनाम दिए जा सकते हैं (तेज़ SLM) की तुलना में शैलीगत परिष्कार (केवल आवश्यकता पड़ने पर बड़ा मॉडल).

### बहु-मॉडल परिवेश का उदाहरण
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

बाद में रूब्रिक स्कोरिंग के लिए प्रत्येक चरण को JSONL फ़ाइल में स्थायी रूप से सहेजें।

### वैकल्पिक सुधार

| विषय | सुधार | लाभ | कार्यान्वयन की रूपरेखा |
|-------|------------|---------|-----------------------|
| बहु-मॉडल भूमिकाएँ | प्रति एजेंट अलग-अलग मॉडल (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | विशेषज्ञता और गति | उपनाम चुनने के लिए env vars, कॉल करें `chat_once` प्रति भूमिका उपनाम के साथ |
| संरचित ट्रेस | हर क्रिया का JSON ट्रेस(टूल, इनपुट, विलंबता, टोकन) | डीबगिंग और मूल्यांकन | सूची में डिक्शनरी जोड़ें; लिखें `.jsonl` अंत में |
| मेमोरी स्थायित्व | फिर से लोड किया जा सकने वाला संवाद संदर्भ | सत्र की निरंतरता | डंप करें `Agent.memory` में `sessions/<ts>.json` |
| टूल रजिस्ट्री | गतिशील टूल खोज | विस्तार-क्षमता | बनाए रखें `TOOLS` डिक्शनरी और नामों का निरीक्षण करें/विवरण |
| पुनः प्रयास और बैकऑफ़ | लंबी श्रृंखलाओं की विश्वसनीयता | अस्थायी विफलताएँ कम करें | लपेटें `act` try के साथ/except + घातीय बैकऑफ़ |
| रूब्रिक स्कोरिंग | स्वचालित गुणात्मक लेबल | सुधारों पर नज़र रखें | द्वितीयक चरण में मॉडल से प्रॉम्प्ट करें: "स्पष्टता को 1-5 तक रेट करें" |
| वेक्टर मेमोरी | सिमेंटिक स्मरण | समृद्ध दीर्घकालिक संदर्भ | सारांश एम्बेड करें, फिर शीर्ष-k को सिस्टम संदेश में प्राप्त करें |
| स्ट्रीमिंग उत्तर | प्रतिक्रिया अधिक तेज़ महसूस होती है | UX में सुधार | उपलब्ध होते ही स्ट्रीमिंग का उपयोग करें और आंशिक टोकन फ़्लश करें |
| नियतात्मक परीक्षण | रिग्रेशन नियंत्रण | स्थिर CI | इसके साथ चलाएँ `temperature=0`, निश्चित प्रॉम्प्ट सीड के साथ |
| समानांतर शाखाकरण | तेज़ अन्वेषण | थ्रूपुट | उपयोग करें `concurrent.futures` स्वतंत्र एजेंट चरणों के लिए |

#### ट्रेस रिकॉर्ड का उदाहरण

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### सरल मूल्यांकन प्रॉम्प्ट

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

स्थायी रूप से सहेजें (`answer`, `rating`) ऐतिहासिक गुणवत्ता ग्राफ़ बनाने के लिए युग्म।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->