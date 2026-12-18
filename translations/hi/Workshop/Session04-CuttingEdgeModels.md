# सत्र 4: अत्याधुनिक मॉडल्स का अन्वेषण – LLMs, SLMs और ऑन-डिवाइस इंफेरेंस

## सारांश

स्थानीय बनाम क्लाउड इंफेरेंस परिदृश्यों के लिए Large Language Models (LLMs) और Small Language Models (SLMs) की तुलना करें। ONNX Runtime एक्सेलेरेशन, WebGPU निष्पादन और हाइब्रिड RAG अनुभवों का उपयोग करके डिप्लॉयमेंट पैटर्न सीखें। इसमें स्थानीय मॉडल के साथ एक Chainlit RAG डेमो और वैकल्पिक OpenWebUI अन्वेषण शामिल है। आप WebGPU इंफेरेंस स्टार्टर को अनुकूलित करेंगे और Phi बनाम GPT-OSS-20B की क्षमता और लागत/प्रदर्शन के समझौते का मूल्यांकन करेंगे।

## सीखने के उद्देश्य

- **SLM और LLM की तुलना करें** विलंबता, मेमोरी, गुणवत्ता के आधार पर
- **मॉडल्स को डिप्लॉय करें** ONNXRuntime और (जहां समर्थित हो) WebGPU के साथ
- **ब्राउज़र-आधारित इंफेरेंस चलाएं** (गोपनीयता-संरक्षित इंटरैक्टिव डेमो)
- **एकीकृत करें** एक Chainlit RAG पाइपलाइन को स्थानीय SLM बैकएंड के साथ
- **मूल्यांकन करें** हल्के गुणवत्ता + लागत के मापदंडों का उपयोग करके

## आवश्यकताएँ

- सत्र 1–3 पूरे हुए
- `chainlit` इंस्टॉल किया गया (पहले से मौजूद `requirements.txt` Module08 के लिए)
- WebGPU-सक्षम ब्राउज़र (Edge / Windows 11 पर नवीनतम Chrome)
- Foundry Local चल रहा है (`foundry server status`)

### क्रॉस-प्लेटफॉर्म नोट्स

Windows प्राथमिक लक्ष्य वातावरण बना हुआ है। macOS डेवलपर्स जो नेटिव बाइनरी की प्रतीक्षा कर रहे हैं:
1. Windows 11 VM में Foundry Local चलाएँ (Parallels / UTM) या किसी दूरस्थ Windows वर्कस्टेशन पर।
2. सेवा को केवल किसी विश्वसनीय नेटवर्क पर उपलब्ध कराएँ, और द्वारा दिखाया गया URL उपयोग करें `foundry server status`, और macOS पर एंडपॉइंट सेट करें:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```
3. पिछले सत्रों के समान Python वर्चुअल वातावरण चरणों का उपयोग करें।

Chainlit इंस्टॉल (दोनों प्लेटफॉर्म्स):
```bash
pip install chainlit
```

## डेमो फ्लो (30 मिनट)

### 1. Phi (SLM) बनाम GPT-OSS-20B (LLM) की तुलना करें (6 मिनट)

```powershell
foundry run phi-4-mini
foundry run gpt-oss-20b

# Quick capability probes (one-shot non-interactive)
foundry complete phi-4-mini "Summarize retrieval augmented generation in 2 sentences."
foundry complete gpt-oss-20b "Summarize retrieval augmented generation in 2 sentences."

# Basic token / latency test (repeat a few times for intuition)
foundry complete phi-4-mini "List 5 creative IoT edge AI ideas."
foundry complete gpt-oss-20b "List 5 creative IoT edge AI ideas."
```

ट्रैक करें: प्रतिक्रिया की गहराई, तथ्यात्मक सटीकता, शैलीगत समृद्धता, विलंबता।

GPU सक्षम करने के बाद थ्रूपुट में बदलाव देखें बनाम केवल CPU।

### 3. ब्राउज़र में WebGPU इंफेरेंस (6 मिनट)

स्टार्टर `04-webgpu-inference` को अनुकूलित करें (बनाएं `samples/04-cutting-edge/webgpu_demo.html`):

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Foundry Local WebGPU Demo</title>
  <style>body{font-family:system-ui;margin:2rem;max-width:820px;} textarea{width:100%;height:120px;} pre{background:#111;color:#eee;padding:1rem;} .resp{white-space:pre-wrap;margin-top:1rem;border:1px solid #444;padding:1rem;border-radius:6px;}</style>
</head>
<body>
  <h1>WebGPU Inference (Experimental)</h1>
  <p>Demonstration placeholder for a WebGPU-backed transformer (concept). Replace with actual JS runtime once exposed by Foundry Local or associated runtime libs.</p>
  <textarea id="prompt" placeholder="Enter your prompt..."></textarea>
  <button id="run">Generate</button>
  <div id="out" class="resp"></div>
  <script>
    document.getElementById('run').onclick = async () => {
      const p = document.getElementById('prompt').value.trim();
      if(!p) return;
      document.getElementById('out').textContent = 'Running (simulated)...';
      // Placeholder: in a real implementation you'd call into a WASM/WebGPU pipeline or local gateway endpoint.
      const resp = await fetch('http://localhost:<port>/v1/chat/completions', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          model: 'qwen3-0.6b-generic-cpu:4',
          messages: [ { role: 'user', content: p } ],
          max_tokens: 200, temperature: 0.5
        })
      }).then(r=>r.json()).catch(e=>({error:e.toString()}));
      if(resp.error){
        document.getElementById('out').textContent = 'Error: '+resp.error;
      } else {
        document.getElementById('out').textContent = resp.choices?.[0]?.message?.content || JSON.stringify(resp,null,2);
      }
    };
  </script>
</body>
</html>
```

फाइल को ब्राउज़र में खोलें; कम विलंबता वाले स्थानीय राउंडट्रिप को देखें।

### 4. Chainlit RAG चैट ऐप (7 मिनट)

मिनिमल `samples/04-cutting-edge/chainlit_app.py`:

```python
#!/usr/bin/env python3
"""Chainlit RAG demo using Foundry Local SLM as backend."""
import chainlit as cl
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."  
]

FoundryLocalManager.initialize(
    Configuration(
        app_name="edgeai-workshop-session04",
        web=Configuration.WebService(urls="http://127.0.0.1:0"),
    )
)
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise ValueError("Model 'qwen3-0.6b' was not found in the Foundry Local catalog")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none",
)

def build_context(query: str):
    # Naive lexical scoring
    scored = sorted(DOCS, key=lambda d: sum(w in d.lower() for w in query.lower().split()), reverse=True)
    return "\n".join(scored[:2])

@cl.on_message
async def main(message: cl.Message):
    ctx = build_context(message.content)
    resp = client.chat.completions.create(
        model=model.id,
        messages=[
            {"role": "system", "content": "Answer using ONLY the provided context. If insufficient, say so."},
            {"role": "user", "content": f"Context:\n{ctx}\n\nQuestion: {message.content}"}
        ],
        max_tokens=300,
        temperature=0.3
    )
    await cl.Message(content=resp.choices[0].message.content).send()
```

चलाएं:

```powershell
chainlit run samples/04-cutting-edge/chainlit_app.py -w
```

### 5. स्टार्टर प्रोजेक्ट: `04-webgpu-inference` को अनुकूलित करें (6 मिनट)

डिलीवरबल्स:
- प्लेसहोल्डर फेच लॉजिक को स्ट्रीमिंग टोकन्स से बदलें (एक बार `stream=True` एंडपॉइंट वेरिएंट सक्षम होने पर उपयोग करें)
- विलंबता चार्ट (क्लाइंट-साइड) जोड़ें phi बनाम gpt-oss-20b टॉगल्स के लिए
- RAG संदर्भ को इनलाइन एम्बेड करें (रेफरेंस डॉक्स के लिए टेक्स्टएरिया)

## मूल्यांकन मापदंड

| श्रेणी | Phi-4-mini | GPT-OSS-20B | अवलोकन |
|--------|------------|-------------|---------|
| विलंबता (कोल्ड) | तेज़ | धीमा | SLM जल्दी गर्म होता है |
| मेमोरी | कम | उच्च | डिवाइस की व्यवहार्यता |
| संदर्भ पालन | अच्छा | मजबूत | बड़ा मॉडल अधिक विस्तृत हो सकता है |
| लागत (स्थानीय) | न्यूनतम | उच्च (संसाधन) | ऊर्जा/समय का समझौता |
| सर्वोत्तम उपयोग मामला | एज ऐप्स | गहन तर्क | हाइब्रिड पाइपलाइन संभव |

## पर्यावरण मान्यता

```powershell
# List catalog (no --running flag; loaded models are those you have previously run)
foundry model list

# For runtime metrics use the Python benchmark script (Session 3) and OS tools (Task Manager / nvidia-smi) instead of 'model stats'
# Example:
#   cd Workshop/samples
#   set BENCH_MODELS=phi-4-mini,gpt-oss-20b
#   python -m session03.benchmark_oss_models
```

## समस्या निवारण

| लक्षण | कारण | कार्रवाई |
|-------|-------|----------|
| वेब पेज फेच विफल | CORS या सेवा डाउन | एंडपॉइंट सत्यापित करने के लिए `curl` का उपयोग करें; यदि आवश्यक हो तो CORS प्रॉक्सी सक्षम करें |
| Chainlit खाली | Env सक्रिय नहीं | venv सक्रिय करें और डिप्स को पुनः इंस्टॉल करें |
| उच्च विलंबता | मॉडल अभी लोड हुआ है | छोटे प्रॉम्प्ट अनुक्रम के साथ गर्म करें |

## संदर्भ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Chainlit Docs: https://docs.chainlit.io
- RAG मूल्यांकन (Ragas): https://docs.ragas.io

---

**सत्र अवधि**: 30 मिनट  
**कठिनाई स्तर**: उन्नत

## नमूना परिदृश्य और कार्यशाला मैपिंग

| कार्यशाला आर्टिफैक्ट्स | परिदृश्य | उद्देश्य | डेटा / प्रॉम्प्ट स्रोत |
|------------------------|----------|----------|------------------------|
| `samples/session04/model_compare.py` / `notebooks/session04_model_compare.ipynb` | आर्किटेक्चर टीम जो कार्यकारी सारांश जनरेटर के लिए SLM बनाम LLM का मूल्यांकन कर रही है | विलंबता + टोकन उपयोग डेल्टा को मापें | एकल `COMPARE_PROMPT` env var |
| `chainlit_app.py` (RAG डेमो) | आंतरिक ज्ञान सहायक प्रोटोटाइप | न्यूनतम लेक्सिकल पुनर्प्राप्ति के साथ छोटे उत्तरों को आधार बनाना | फाइल में इनलाइन `DOCS` सूची |
| `webgpu_demo.html` | भविष्यवादी ऑन-डिवाइस ब्राउज़र इंफेरेंस पूर्वावलोकन | कम-विलंबता स्थानीय राउंडट्रिप + UX कथा दिखाएं | केवल लाइव उपयोगकर्ता प्रॉम्प्ट |

### परिदृश्य कथा
उत्पाद संगठन एक कार्यकारी ब्रीफिंग जनरेटर चाहता है। एक हल्का SLM (phi‑4‑mini) सारांश तैयार करता है; एक बड़ा LLM (gpt‑oss‑20b) केवल उच्च प्राथमिकता वाली रिपोर्ट्स को परिष्कृत कर सकता है। सत्र स्क्रिप्ट्स अनुभवजन्य विलंबता और टोकन मेट्रिक्स को कैप्चर करते हैं ताकि एक हाइब्रिड डिज़ाइन को सही ठहराया जा सके, जबकि Chainlit डेमो यह दिखाता है कि कैसे ग्राउंडेड पुनर्प्राप्ति छोटे मॉडल के उत्तरों को तथ्यात्मक बनाए रखती है। WebGPU कॉन्सेप्ट पेज पूरी तरह से क्लाइंट-साइड प्रोसेसिंग के लिए एक विज़न पथ प्रदान करता है जब ब्राउज़र एक्सेलेरेशन परिपक्व हो जाता है।

### न्यूनतम RAG संदर्भ (Chainlit)
```python
DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."
]
```

### हाइब्रिड ड्राफ्ट→परिष्कृत प्रवाह (छद्म)
```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":prompt}], max_tokens=280)
if len(draft) < 600:  # heuristic: escalate only for longer briefs or flagged topics
    final = draft
else:
    final, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Refine and polish:\n{draft}"}], max_tokens=220)
```

दोनों विलंबता घटकों को ट्रैक करें ताकि मिश्रित औसत लागत की रिपोर्ट की जा सके।

### वैकल्पिक सुधार

| फोकस | सुधार | क्यों | कार्यान्वयन संकेत |
|------|-------|------|-------------------|
| तुलनात्मक मेट्रिक्स | टोकन उपयोग + पहले टोकन की विलंबता ट्रैक करें | समग्र प्रदर्शन दृश्य | उन्नत बेंचमार्क स्क्रिप्ट का उपयोग करें (सत्र 3) `BENCH_STREAM=1` के साथ |
| हाइब्रिड पाइपलाइन | SLM ड्राफ्ट → LLM परिष्कृत करें | विलंबता और लागत कम करें | phi-4-mini के साथ जनरेट करें, gpt-oss-20b के साथ सारांश परिष्कृत करें |
| स्ट्रीमिंग UI | Chainlit में बेहतर UX | क्रमिक प्रतिक्रिया | एक बार स्थानीय स्ट्रीमिंग एक्सपोज़ होने पर `stream=True` का उपयोग करें; चंक्स को इकट्ठा करें |
| WebGPU कैशिंग | तेज़ JS प्रारंभ | पुनः संकलन ओवरहेड कम करें | संकलित शेडर आर्टिफैक्ट्स को कैश करें (भविष्य की रनटाइम क्षमता) |
| निर्धारक QA सेट | उचित मॉडल तुलना | भिन्नता हटाएं | फिक्स्ड प्रॉम्प्ट सूची + मूल्यांकन रन के लिए `temperature=0` |
| आउटपुट स्कोरिंग | संरचित गुणवत्ता लेंस | उपाख्यानों से आगे बढ़ें | सरल रूब्रिक: सामंजस्य / तथ्यात्मकता / संक्षिप्तता (1–5) |
| ऊर्जा / संसाधन नोट्स | कक्षा चर्चा | समझौते दिखाएं | OS मॉनिटर्स (टास्क मैनेजर, `nvidia-smi`) + बेंचमार्क स्क्रिप्ट आउटपुट का उपयोग करें |
| लागत अनुकरण | प्री-क्लाउड औचित्य | स्केलिंग की योजना बनाएं | टोकन्स को TCO कथा के लिए काल्पनिक क्लाउड प्राइसिंग पर मैप करें |
| विलंबता विघटन | बाधाओं की पहचान करें | अनुकूलन लक्षित करें | प्रॉम्प्ट तैयारी, अनुरोध भेजें, पहला टोकन, पूर्ण समापन को मापें |
| RAG + LLM फॉलबैक | गुणवत्ता सुरक्षा जाल | कठिन प्रश्नों में सुधार करें | यदि SLM उत्तर लंबाई < थ्रेशोल्ड या कम आत्मविश्वास → एस्केलेट करें |

#### उदाहरण हाइब्रिड ड्राफ्ट/परिष्कृत पैटर्न

```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":task}], max_tokens=300, temperature=0.4)
refine, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Improve clarity but keep facts:\n{draft}"}], max_tokens=220, temperature=0.3)
```

#### विलंबता ब्रेकडाउन स्केच

```python
import time
t0 = time.time(); # build messages
prep_ms = (time.time()-t0)*1000
t1 = time.time(); text,_ = chat_once(alias, messages=msgs, max_tokens=180)
full_ms = (time.time()-t1)*1000
print({"prep_ms": prep_ms, "full_gen_ms": full_ms})
```

न्यायपूर्ण तुलना के लिए मॉडल्स के बीच सुसंगत मापन ढांचे का उपयोग करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->