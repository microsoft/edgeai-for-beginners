# សម័យទី ៤៖ ស្វែងយល់ពីម៉ូដែលទំនើបបំផុត – LLMs, SLMs និងការសន្និដ្ឋានលើឧបករណ៍

## សេចក្តីសង្ខេប

ប្រៀបធៀប Large Language Models (LLMs) និង Small Language Models (SLMs) សម្រាប់សេណារីយ៉ូការសន្និដ្ឋានក្នុងម៉ាស៊ីនមូលដ្ឋាន និងលើ cloud។ ស្វែងយល់ពីលំនាំដាក់ឱ្យប្រើប្រាស់ ដែលប្រើការបង្កើនល្បឿន ONNX Runtime ការប្រតិបត្តិ WebGPU និងបទពិសោធន៍ RAG បែបកូនកាត់។ រួមមានការបង្ហាញ Chainlit RAG ជាមួយម៉ូដែលមូលដ្ឋាន និងការស្វែងយល់បន្ថែមតាមជម្រើសអំពី OpenWebUI។ អ្នកនឹងកែសម្រួល WebGPU inference starter ហើយវាយតម្លៃសមត្ថភាព និងការដោះដូរផ្នែកចំណាយរវាង Phi និង GPT-OSS-20B/ការដោះដូរផ្នែកប្រសិទ្ធភាព។

## គោលបំណងសិក្សា

- **ប្រៀបធៀប** SLM និង LLM លើអ័ក្សពេលឆ្លើយតប អង្គចងចាំ និងគុណភាព
- **ដាក់ឱ្យប្រើប្រាស់** ម៉ូដែលដោយប្រើ ONNXRuntime និង (នៅកន្លែងដែលគាំទ្រ) WebGPU
- **ដំណើរការ** ការសន្និដ្ឋានផ្អែកលើ browser (ការបង្ហាញអន្តរកម្មដែលការពារឯកជនភាព)
- **បញ្ចូល** បំពង់ RAG Chainlit ជាមួយ backend SLM មូលដ្ឋាន
- **វាយតម្លៃ** ដោយប្រើវិធីសាស្ត្រសាមញ្ញសម្រាប់គុណភាព និងចំណាយ

## តម្រូវការជាមុន

- បានបញ្ចប់វគ្គទី 1–3
- `chainlit` បានដំឡើង (រួចហើយនៅក្នុង `requirements.txt` សម្រាប់ Module08)
- browser ដែលគាំទ្រ WebGPU (Edge / Chrome កំណែចុងក្រោយលើ Windows 11)
- Foundry Local កំពុងដំណើរការ (`foundry server status`)

### កំណត់ចំណាំឆ្លងវេទិកា

Windows នៅតែជាបរិស្ថានគោលដៅចម្បង។ សម្រាប់អ្នកអភិវឌ្ឍន៍ macOS ដែលកំពុងរង់ចាំ binary ដើម៖
1. ដំណើរការ Foundry Local ក្នុងម៉ាស៊ីននិម្មិត Windows 11 (Parallels / UTM) ឬកុំព្យូទ័រ Windows ពីចម្ងាយ។
2. បង្ហាញសេវាកម្មតែលើបណ្តាញដែលទុកចិត្តប៉ុណ្ណោះ ប្រើ URL ដែលបង្ហាញដោយ `foundry server status`ហើយកំណត់ endpoint នៅលើ macOS៖
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```
3. ប្រើជំហានដូចគ្នាសម្រាប់បរិស្ថាននិម្មិត Python ដូចវគ្គមុនៗ។

ការដំឡើង Chainlit (ទាំងពីរវេទិកា):
```bash
pip install chainlit
```

## លំហូរការបង្ហាញ (30 នាទី)

### 1. ប្រៀបធៀប Phi (SLM) និង GPT-OSS-20B (LLM) (6 នាទី)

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

តាមដាន៖ ជម្រៅនៃចម្លើយ ភាពត្រឹមត្រូវនៃការពិត ភាពសម្បូរបែបនៃរចនាប័ទ្ម និងពេលឆ្លើយតប។

សង្កេតការផ្លាស់ប្តូរល្បឿនដំណើរការ បន្ទាប់ពីបើក GPU ប្រៀបធៀបនឹងប្រើ CPU តែប៉ុណ្ណោះ។

### 3. ការសន្និដ្ឋាន WebGPU ក្នុង Browser (6 នាទី)

កែសម្រួល starter `04-webgpu-inference` (បង្កើត `samples/04-cutting-edge/webgpu_demo.html`):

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

បើកឯកសារនៅក្នុង browser; សង្កេតការឆ្លើយតបត្រឡប់មកវិញក្នុងមូលដ្ឋានដែលមានពេលយឺតទាប។

### 4. កម្មវិធីជជែក RAG របស់ Chainlit (7 នាទី)

អប្បបរមា `samples/04-cutting-edge/chainlit_app.py`:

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

ដំណើរការ៖

```powershell
chainlit run samples/04-cutting-edge/chainlit_app.py -w
```

### 5. គម្រោង Starter៖ កែសម្រួល `04-webgpu-inference` (6 នាទី)

អ្វីដែលត្រូវប្រគល់៖
- ជំនួសតក្កវិជ្ជា fetch បណ្តោះអាសន្ន ដោយបញ្ចូន token ជាបន្តបន្ទាប់ (ប្រើ `stream=True` វ៉ារ្យ៉ង់ endpoint បន្ទាប់ពីបើកដំណើរការ)
- បន្ថែមក្រាបពេលឆ្លើយតប (ផ្នែកខាង client) សម្រាប់បិទបើក phi និង gpt-oss-20b
- បង្កប់បរិបទ RAG នៅក្នុង (textarea សម្រាប់ឯកសារយោង)

## វិធីសាស្ត្រវាយតម្លៃ

| ប្រភេទ | Phi-4-mini | GPT-OSS-20B | ការសង្កេត |
|----------|------------|-------------|-------------|
| ពេលឆ្លើយតប (ដំបូង) | លឿន | យឺតជាង | SLM កក់ក្តៅបានលឿន |
| អង្គចងចាំ | ទាប | ខ្ពស់ | ភាពអាចប្រើបានលើឧបករណ៍ |
| ការប្រកាន់ខ្ជាប់បរិបទ | ល្អ | ខ្លាំង | ម៉ូដែលធំជាងអាចឆ្លើយវែងជាង |
| ចំណាយ (ក្នុងមូលដ្ឋាន) | តិចតួចបំផុត | ខ្ពស់ជាង (ធនធាន) | ថាមពល/ការដោះដូរពេលវេលា |
| ករណីប្រើប្រាស់ល្អបំផុត | កម្មវិធី Edge | ការគិតស៊ីជម្រៅ | អាចប្រើបំពង់បែបកូនកាត់បាន |

## ការផ្ទៀងផ្ទាត់បរិស្ថាន

```powershell
# List catalog (no --running flag; loaded models are those you have previously run)
foundry model list

# For runtime metrics use the Python benchmark script (Session 3) and OS tools (Task Manager / nvidia-smi) instead of 'model stats'
# Example:
#   cd Workshop/samples
#   set BENCH_MODELS=phi-4-mini,gpt-oss-20b
#   python -m session03.benchmark_oss_models
```

## ការដោះស្រាយបញ្ហា

| រោគសញ្ញា | មូលហេតុ | សកម្មភាព |
|---------|-------|--------|
| ការទាញយកទំព័របណ្ដាញបរាជ័យ | CORS ឬសេវាកម្មមិនដំណើរការ | ប្រើ `curl` ដើម្បីផ្ទៀងផ្ទាត់ endpoint; បើក CORS proxy ប្រសិនបើចាំបាច់ |
| Chainlit បង្ហាញទទេ | Env មិនសកម្ម | បើក venv ហើយដំឡើង deps ឡើងវិញ |
| ពេលឆ្លើយតបខ្ពស់ | ម៉ូដែលទើបតែផ្ទុក | កម្តៅម៉ូដែលដោយលំដាប់ prompt ខ្លីៗ |

## ឯកសារយោង

- Foundry Local SDK៖ https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- ឯកសារ Chainlit៖ https://docs.chainlit.io
- ការវាយតម្លៃ RAG (Ragas): https://docs.ragas.io

---

**រយៈពេលវគ្គ**: 30 នាទី  
**កម្រិតលំបាក**: កម្រិតខ្ពស់

## សេណារីយ៉ូគំរូ និងការផ្គូផ្គងសិក្ខាសាលា

| ធាតុសិក្ខាសាលា | សេណារីយ៉ូ | គោលបំណង | ទិន្នន័យ / ប្រភព Prompt |
|--------------------|----------|-----------|----------------------|
| `samples/session04/model_compare.py` / `notebooks/session04_model_compare.ipynb` | ក្រុមស្ថាបត្យកម្មកំពុងវាយតម្លៃ SLM និង LLM សម្រាប់បង្កើតសេចក្តីសង្ខេបសម្រាប់ថ្នាក់ដឹកនាំ | គណនាភាពខុសគ្នានៃពេលឆ្លើយតប និងការប្រើប្រាស់ token | តែមួយ `COMPARE_PROMPT` អថេរ env |
| `chainlit_app.py` (ការបង្ហាញ RAG) | គំរូដើមជំនួយការចំណេះដឹងផ្ទៃក្នុង | បង្កើតចម្លើយខ្លីៗដោយផ្អែកលើប្រភព ដោយប្រើការទាញយកតាមពាក្យតិចតួច | បញ្ចូលក្នុងបន្ទាត់ `DOCS` បញ្ជីនៅក្នុងឯកសារ |
| `webgpu_demo.html` | ការមើលជាមុនអនាគតនៃការសន្និដ្ឋាន browser លើឧបករណ៍ | បង្ហាញការឆ្លើយតបត្រឡប់ក្នុងមូលដ្ឋានដែលមានពេលយឺតទាប និងការពន្យល់ UX | មានតែ prompt ផ្ទាល់ពីអ្នកប្រើប្រាស់ |

### សាច់រឿងសេណារីយ៉ូ
អង្គភាពផលិតផលចង់បានកម្មវិធីបង្កើតសេចក្តីសង្ខេបសម្រាប់ថ្នាក់ដឹកនាំ។ SLM ទម្ងន់ស្រាល (phi‑4‑mini) រៀបចំសេចក្តីព្រាងសេចក្តីសង្ខេប; LLM ធំជាង (gpt‑oss‑20b) អាចកែលម្អតែរបាយការណ៍អាទិភាពខ្ពស់ប៉ុណ្ណោះ។ ស្គ្រីបវគ្គកត់ត្រាពេលឆ្លើយតប និងសូចនាករ token ជាក់ស្តែង ដើម្បីគាំទ្រការរចនាបែបកូនកាត់ ខណៈការបង្ហាញ Chainlit បង្ហាញពីរបៀបដែលការទាញយកផ្អែកលើប្រភពជួយឱ្យចម្លើយរបស់ម៉ូដែលតូចមានភាពត្រឹមត្រូវ។ ទំព័រគំនិត WebGPU ផ្តល់ផ្លូវចក្ខុវិស័យសម្រាប់ការដំណើរការទាំងស្រុងនៅខាង client នៅពេលការបង្កើនល្បឿន browser មានភាពទំនើប។

### បរិបទ RAG អប្បបរមា (Chainlit)
```python
DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."
]
```

### លំហូរកូនកាត់ សេចក្តីព្រាង→កែលម្អ (សម្មតិកម្ម)
```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":prompt}], max_tokens=280)
if len(draft) < 600:  # heuristic: escalate only for longer briefs or flagged topics
    final = draft
else:
    final, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Refine and polish:\n{draft}"}], max_tokens=220)
```

តាមដានសមាសធាតុពេលឆ្លើយតបទាំងពីរ ដើម្បីរាយការណ៍ចំណាយមធ្យមរួម។

### ការកែលម្អជាជម្រើស

| ចំណុចផ្តោត | ការកែលម្អ | មូលហេតុ | គន្លឹះអនុវត្ត |
|-------|------------|-----|---------------------|
| សូចនាករប្រៀបធៀប | តាមដានការប្រើប្រាស់ token និងពេលទៅដល់ token ដំបូង | ទិដ្ឋភាពប្រសិទ្ធភាពទូលំទូលាយ | ប្រើស្គ្រីប benchmark ដែលបានពង្រឹង (វគ្គ 3) ជាមួយ `BENCH_STREAM=1` |
| បំពង់កូនកាត់ | SLM រៀបចំសេចក្តីព្រាង → LLM កែលម្អ | កាត់បន្ថយពេលឆ្លើយតប និងចំណាយ | បង្កើតដោយ phi-4-mini កែលម្អសេចក្តីសង្ខេបដោយប្រើ/ gpt-oss-20b |
| UI បញ្ចូនជាបន្តបន្ទាប់ | បទពិសោធន៍អ្នកប្រើប្រាស់កាន់តែប្រសើរក្នុង Chainlit | មតិត្រឡប់ជាបន្តបន្ទាប់ | ប្រើ `stream=True` នៅពេលការបញ្ចូនជាបន្តបន្ទាប់ក្នុងមូលដ្ឋានត្រូវបានបើក; ប្រមូលផ្នែកអត្ថបទជាបន្តបន្ទាប់ |
| ការរក្សាទុក WebGPU | ចាប់ផ្តើម JS លឿនជាងមុន | កាត់បន្ថយការចំណាយលើការចងក្រងឡើងវិញ | រក្សាទុកធាតុ shader ដែលបានចងក្រង (សមត្ថភាព runtime នាពេលអនាគត) |
| សំណុំ QA មានលទ្ធផលកំណត់ជាក់លាក់ | ការប្រៀបធៀបម៉ូដែលដោយយុត្តិធម៌ | លុបបំបាត់ភាពប្រែប្រួល | បញ្ជី prompt ថេរ + `temperature=0` សម្រាប់ដំណើរការវាយតម្លៃ |
| ការដាក់ពិន្ទុលទ្ធផល | មុំមើលគុណភាពមានរចនាសម្ព័ន្ធ | ឈានហួសពីការរៀបរាប់តាមអារម្មណ៍ | រូបមន្តវាយតម្លៃសាមញ្ញ៖ ភាពស៊ីសង្វាក់គ្នា / ភាពត្រឹមត្រូវនៃការពិត / ភាពខ្លីសង្ខេប (1–5) |
| ថាមពល / កំណត់ចំណាំអំពីធនធាន | ការពិភាក្សាក្នុងថ្នាក់ | បង្ហាញការដោះដូរ | ប្រើកម្មវិធីតាមដាន OS (Task Manager, `nvidia-smi`) + លទ្ធផលស្គ្រីប benchmark |
| ការធ្វើគំរូចំណាយ | ហេតុផលមុនប្រើ cloud | រៀបចំផែនការពង្រីក | ផ្គូផ្គង token ទៅនឹងតម្លៃ cloud សម្មតិកម្ម សម្រាប់ការពន្យល់ TCO |
| ការបំបែកពេលឆ្លើយតប | កំណត់អត្តសញ្ញាណចំណុចរាំងស្ទះ | កំណត់គោលដៅការធ្វើឱ្យប្រសើរ | វាស់ការរៀបចំ prompt ការផ្ញើសំណើ token ដំបូង និងការបញ្ចប់ទាំងស្រុង |
| RAG + ការបម្រុងទុកដោយ LLM | សំណាញ់សុវត្ថិភាពគុណភាព | កែលម្អសំណួរលំបាក | ប្រសិនបើប្រវែងចម្លើយរបស់ SLM < លើសកម្រិត ឬមានទំនុកចិត្តទាប → បញ្ជូនបន្តទៅម៉ូដែលខ្ពស់ |

#### ឧទាហរណ៍សេចក្តីព្រាងកូនកាត់/លំនាំកែលម្អ

```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":task}], max_tokens=300, temperature=0.4)
refine, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Improve clarity but keep facts:\n{draft}"}], max_tokens=220, temperature=0.3)
```

#### គំនូសបង្ហាញការបំបែកពេលឆ្លើយតប

```python
import time
t0 = time.time(); # build messages
prep_ms = (time.time()-t0)*1000
t1 = time.time(); text,_ = chat_once(alias, messages=msgs, max_tokens=180)
full_ms = (time.time()-t1)*1000
print({"prep_ms": prep_ms, "full_gen_ms": full_ms})
```

ប្រើគ្រោងការវាស់វែងដូចគ្នានៅគ្រប់ម៉ូដែល ដើម្បីប្រៀបធៀបដោយយុត្តិធម៌។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->