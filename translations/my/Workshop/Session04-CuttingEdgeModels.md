# အစည်းအဝေး ၄: နောက်ဆုံးပေါ်မော်ဒယ်များကို ရှာဖွေပါ – LLMs, SLMs နှင့် On-Device Inference

## အကျဉ်းချုပ်

Local နှင့် Cloud inference အခြေအနေများအတွက် Large Language Models (LLMs) နှင့် Small Language Models (SLMs) ကို နှိုင်းယှဉ်ပါ။ ONNX Runtime acceleration, WebGPU execution နှင့် hybrid RAG အတွေ့အကြုံများကို အသုံးပြု၍ deployment ပုံစံများကို လေ့လာပါ။ Chainlit RAG demo တစ်ခုနှင့် local model ကို အသုံးပြုထားပြီး OpenWebUI ကို ရွေးချယ်၍ ရှာဖွေမှုများပါဝင်သည်။ WebGPU inference starter ကို ပြင်ဆင်ပြီး Phi နှင့် GPT-OSS-20B ၏ စွမ်းရည်နှင့် ကုန်ကျစရိတ်/စွမ်းဆောင်ရည် အကျိုးကျေးဇူးများကို အကဲဖြတ်ပါ။

## သင်ယူရမည့် ရည်ရွယ်ချက်များ

- **နှိုင်းယှဉ်ပါ** SLM နှင့် LLM ကို latency, memory, quality အချက်များအပေါ်
- **Deploy** မော်ဒယ်များကို ONNXRuntime နှင့် (ထောက်ပံ့မှုရှိသောနေရာတွင်) WebGPU ဖြင့်
- **Run** browser-based inference (privacy-preserving interactive demo)
- **ပေါင်းစည်းပါ** Chainlit RAG pipeline ကို local SLM backend နှင့်
- **အကဲဖြတ်ပါ** lightweight quality + cost heuristics အသုံးပြု၍

## ကြိုတင်လိုအပ်ချက်များ

- Session 1–3 ပြီးစီးပြီး
- `chainlit` ထည့်သွင်းပြီး (တွင် ရှိနှင့်ပြီး `requirements.txt` Module08 အတွက်)
- WebGPU အသုံးပြုနိုင်သော browser (Edge / Windows 11 တွင် နောက်ဆုံးဗားရှင်း Chrome)
- Foundry Local လုပ်ဆောင်နေသည် (`foundry server status`)

### Cross-Platform မှတ်ချက်များ

Windows သည် အဓိကပစ်မှတ်ပတ်ဝန်းကျင်ဖြစ်သည်။ macOS developer များအတွက် native binaries ကို စောင့်ဆိုင်းနေစဉ်:
1. Windows 11 VM တစ်ခုတွင် Foundry Local ကို လုပ်ဆောင်ပါ (Parallels / UTM) သို့မဟုတ် အဝေးမှ Windows workstation တစ်ခုကို အသုံးပြုပါ။
2. ဝန်ဆောင်မှုကို ယုံကြည်စိတ်ချရသော ကွန်ရက်တွင်သာ ဖွင့်ထားပြီး၊ URL ကို `foundry server status`မှ ပြထားသည့်အတိုင်း အသုံးပြုပြီး၊ macOS တွင် endpoint ကို သတ်မှတ်ပါ:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```
3. အစည်းအဝေးများတွင် အသုံးပြုခဲ့သော Python virtual environment အဆင့်များကို အသုံးပြုပါ။

Chainlit install (နှစ်ခု platform အတွက်):
```bash
pip install chainlit
```

## Demo Flow (၃၀ မိနစ်)

### ၁. Phi (SLM) နှင့် GPT-OSS-20B (LLM) ကို နှိုင်းယှဉ်ပါ (၆ မိနစ်)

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

Track: response depth, factual accuracy, stylistic richness, latency.

GPU ကို enable လုပ်ပြီး CPU-only နှင့် throughput ပြောင်းလဲမှုကို ကြည့်ရှုပါ။

### ၃. WebGPU Inference ကို Browser တွင် (၆ မိနစ်)

Starter `04-webgpu-inference` ကို ပြင်ဆင်ပါ (create `samples/04-cutting-edge/webgpu_demo.html`):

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

ဖိုင်ကို browser တွင် ဖွင့်ပါ။ low-latency local roundtrip ကို ကြည့်ရှုပါ။

### ၄. Chainlit RAG Chat App (၇ မိနစ်)

Minimal `samples/04-cutting-edge/chainlit_app.py`:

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

Run:

```powershell
chainlit run samples/04-cutting-edge/chainlit_app.py -w
```

### ၅. Starter Project: `04-webgpu-inference` ကို ပြင်ဆင်ပါ (၆ မိနစ်)

Deliverables:
- Placeholder fetch logic ကို streaming tokens ဖြင့် အစားထိုးပါ (`stream=True` endpoint variant ကို enable လုပ်ပြီးနောက် အသုံးပြုပါ)
- Latency chart (client-side) ကို ထည့်ပါ phi နှင့် gpt-oss-20b toggles အတွက်
- RAG context ကို inline ထည့်ပါ (textarea for reference docs)

## အကဲဖြတ်မှု Heuristics

| Category | Phi-4-mini | GPT-OSS-20B | Observation |
|----------|------------|-------------|-------------|
| Latency (cold) | အလွန်လျင်မြန် | ပိုနှေး | SLM သည် အလျင်အမြန် အပူပေးနိုင်သည် |
| Memory | နည်း | များ | Device feasibility |
| Context adherence | ကောင်း | အလွန်ကောင်း | Model ကြီးသည် ပိုမိုအသေးစိတ်ဖြစ်နိုင်သည် |
| Cost (local) | အနည်းငယ် | ပိုများ (resource) | Energy/time trade-off |
| Best use case | Edge apps | Deep reasoning | Hybrid pipeline ဖြစ်နိုင်သည် |

## Environment ကို Validate လုပ်ခြင်း

```powershell
# List catalog (no --running flag; loaded models are those you have previously run)
foundry model list

# For runtime metrics use the Python benchmark script (Session 3) and OS tools (Task Manager / nvidia-smi) instead of 'model stats'
# Example:
#   cd Workshop/samples
#   set BENCH_MODELS=phi-4-mini,gpt-oss-20b
#   python -m session03.benchmark_oss_models
```

## Troubleshooting

| Symptom | Cause | Action |
|---------|-------|--------|
| Web page fetch မအောင်မြင် | CORS သို့မဟုတ် service down | Endpoint ကို `curl` ဖြင့် verify လုပ်ပါ; CORS proxy ကို enable လုပ်ပါ |
| Chainlit blank | Env မ active ဖြစ် | venv ကို activate လုပ်ပြီး deps ကို reinstall လုပ်ပါ |
| High latency | Model သာလျှင် loaded | Small prompt sequence ဖြင့် warm လုပ်ပါ |

## References

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Chainlit Docs: https://docs.chainlit.io
- RAG Evaluation (Ragas): https://docs.ragas.io

---

**Session Duration**: ၃၀ မိနစ်  
**Difficulty**: Advanced

## Sample Scenario & Workshop Mapping

| Workshop Artifacts | Scenario | Objective | Data / Prompt Source |
|--------------------|----------|-----------|----------------------|
| `samples/session04/model_compare.py` / `notebooks/session04_model_compare.ipynb` | Architecture team သည် executive summary generator အတွက် SLM နှင့် LLM ကို အကဲဖြတ်နေသည် | Latency + token usage delta ကို တိုင်းတာပါ | Single `COMPARE_PROMPT` env var |
| `chainlit_app.py` (RAG demo) | Internal knowledge assistant prototype | Short answers ကို minimal lexical retrieval ဖြင့် ground လုပ်ပါ | Inline `DOCS` list in file |
| `webgpu_demo.html` | Futuristic on‑device browser inference preview | Low‑latency local roundtrip + UX narrative ကို ပြပါ | Live user prompt only |

### Scenario Narrative
Product org သည် executive briefing generator ကို လိုအပ်သည်။ Lightweight SLM (phi‑4‑mini) သည် summary များကို draft လုပ်ပြီး; LLM (gpt‑oss‑20b) သည် high‑priority reports များကို refine လုပ်နိုင်သည်။ Session scripts သည် empirical latency & token metrics ကို capture လုပ်ပြီး hybrid design ကို အတည်ပြုရန် အသုံးပြုသည်။ Chainlit demo သည် grounded retrieval သည် small model answers ကို factual ဖြစ်စေသည့်အတိုင်း ပြသသည်။ WebGPU concept page သည် browser acceleration mature ဖြစ်သောအခါ fully client‑side processing အတွက် vision path ကို ပေးသည်။

### Minimal RAG Context (Chainlit)
```python
DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."
]
```

### Hybrid Draft→Refine Flow (Pseudo)
```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":prompt}], max_tokens=280)
if len(draft) < 600:  # heuristic: escalate only for longer briefs or flagged topics
    final = draft
else:
    final, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Refine and polish:\n{draft}"}], max_tokens=220)
```

Latency components နှစ်ခုလုံးကို track လုပ်ပြီး blended average cost ကို report လုပ်ပါ။

### Optional Enhancements

| Focus | Enhancement | Why | Implementation Hint |
|-------|------------|-----|---------------------|
| Comparative Metrics | Token usage + first-token latency ကို track လုပ်ပါ | Holistic perf view | Enhanced benchmark script (Session 3) ကို `BENCH_STREAM=1` ဖြင့် အသုံးပြုပါ |
| Hybrid Pipeline | SLM draft → LLM refine | Latency & cost ကို လျှော့ချရန် | phi-4-mini ဖြင့် generate လုပ်ပြီး summary ကို gpt-oss-20b ဖြင့် refine လုပ်ပါ |
| Streaming UI | Chainlit တွင် UX ကို ပိုမိုကောင်းမွန်စေရန် | Incremental feedback | `stream=True` ကို local streaming expose ဖြစ်သောအခါ အသုံးပြုပါ; chunks များကို စုစည်းပါ |
| WebGPU Caching | JS init ကို ပိုမိုလျင်မြန်စေရန် | Recompile overhead ကို လျှော့ချရန် | Compiled shader artifacts ကို cache လုပ်ပါ (runtime capability အနာဂတ်တွင်) |
| Deterministic QA Set | Model comparison ကို တရားမျှတစေရန် | Variance ကို ဖယ်ရှားရန် | Fixed prompt list + `temperature=0` ကို evaluation runs အတွက် အသုံးပြုပါ |
| Output Scoring | Structured quality lens | Anecdotes အပြင် အခြားအချက်များကို အသုံးပြုရန် | Simple rubric: coherence / factuality / brevity (1–5) |
| Energy / Resource Notes | Classroom discussion | Trade-offs ကို ပြသရန် | OS monitors (Task Manager, `nvidia-smi`) + benchmark script outputs ကို အသုံးပြုပါ |
| Cost Emulation | Pre-cloud justification | Scaling ကို စီမံရန် | Tokens ကို hypothetical cloud pricing နှင့် mapping လုပ်ပြီး TCO narrative ကို ပြုလုပ်ပါ |
| Latency Decomposition | Bottlenecks ကို ရှာဖွေရန် | Optimizations ကို ပစ်မှတ်ထားရန် | Prompt prep, request send, first token, full completion ကို တိုင်းတာပါ |
| RAG + LLM Fallback | Quality safety net | ခက်ခဲသော queries များကို တိုးတက်စေရန် | SLM answer length < threshold သို့မဟုတ် low confidence ဖြစ်ပါက → escalate လုပ်ပါ |

#### Example Hybrid Draft/Refine Pattern

```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":task}], max_tokens=300, temperature=0.4)
refine, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Improve clarity but keep facts:\n{draft}"}], max_tokens=220, temperature=0.3)
```

#### Latency Breakdown Sketch

```python
import time
t0 = time.time(); # build messages
prep_ms = (time.time()-t0)*1000
t1 = time.time(); text,_ = chat_once(alias, messages=msgs, max_tokens=180)
full_ms = (time.time()-t1)*1000
print({"prep_ms": prep_ms, "full_gen_ms": full_ms})
```

Model များအတွက် fair comparisons အတွက် consistent measurement scaffolding ကို အသုံးပြုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->