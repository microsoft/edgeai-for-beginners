# ਸੈਸ਼ਨ 6: Foundry Local – ਮਾਡਲਾਂ ਨੂੰ ਟੂਲ ਵਜੋਂ ਵਰਤਣਾ

## ਸਾਰ

ਮਾਡਲਾਂ ਨੂੰ ਸਥਾਨਕ AI ਓਪਰੇਟਿੰਗ ਲੇਅਰ ਵਿੱਚ ਜੋੜੇ ਜਾ ਸਕਣ ਵਾਲੇ ਟੂਲਾਂ ਵਜੋਂ ਵਰਤੋ। ਇਸ ਸੈਸ਼ਨ ਵਿੱਚ ਦਿਖਾਇਆ ਗਿਆ ਹੈ ਕਿ ਕਈ ਵਿਸ਼ੇਸ਼ SLM/LLM ਕਾਲਾਂ ਨੂੰ ਕਿਵੇਂ ਲੜੀਵਾਰ ਜੋੜਨਾ, ਚੋਣਵੇਂ ਤੌਰ ’ਤੇ ਕੰਮ ਰੂਟ ਕਰਨਾ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਇਕਸਾਰ SDK ਇੰਟਰਫੇਸ ਉਪਲਬਧ ਕਰਵਾਉਣਾ ਹੈ। ਤੁਸੀਂ ਇੱਕ ਹਲਕਾ ਮਾਡਲ ਰਾਊਟਰ + ਟਾਸਕ ਪਲੈਨਰ ਬਣਾਓਗੇ, ਇਸਨੂੰ ਐਪ ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਜੋੜੋਗੇ ਅਤੇ ਪ੍ਰੋਡਕਸ਼ਨ ਵਰਕਲੋਡਾਂ ਲਈ Azure AI Foundry ਤੱਕ ਸਕੇਲ ਕਰਨ ਦਾ ਰਾਹ ਤੈਅ ਕਰੋਗੇ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- **ਧਾਰਣਾ ਬਣਾਓ** ਘੋਸ਼ਿਤ ਸਮਰੱਥਾਵਾਂ ਵਾਲੇ ਮਾਡਲਾਂ ਨੂੰ ਐਟਾਮਿਕ ਟੂਲਾਂ ਵਜੋਂ
- **ਰੂਟ ਕਰੋ** ਇਰਾਦੇ ਦੇ ਆਧਾਰ ’ਤੇ ਬੇਨਤੀਆਂ / ਹਿਊਰਿਸਟਿਕ ਸਕੋਰਿੰਗ
- **ਲੜੀਵਾਰ ਜੋੜੋ** ਬਹੁ-ਪੜਾਅ ਵਾਲੇ ਕੰਮਾਂ ਵਿੱਚ ਆਉਟਪੁੱਟਾਂ (ਵੰਡੋ → ਹੱਲ ਕਰੋ → ਸੁਧਾਰੋ)
- **ਏਕੀਕ੍ਰਿਤ ਕਰੋ** ਅਗਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਇਕਸਾਰ ਕਲਾਇੰਟ API
- **ਸਕੇਲ ਕਰੋ** ਡਿਜ਼ਾਈਨ ਨੂੰ ਕਲਾਊਡ ਤੱਕ (ਉਹੀ OpenAI-ਅਨੁਕੂਲ ਇਕਰਾਰਨਾਮਾ)

## ਪੂਰਵ-ਲੋੜਾਂ

- ਸੈਸ਼ਨ 1–5 ਪੂਰੇ ਕੀਤੇ ਹੋਣ
- ਕਈ ਸਥਾਨਕ ਮਾਡਲ ਕੈਸ਼ ਕੀਤੇ ਹੋਣ (ਉਦਾਹਰਨ ਵਜੋਂ, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### ਕਰਾਸ-ਪਲੇਟਫਾਰਮ ਵਾਤਾਵਰਣ ਸਨਿੱਪਟ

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

ਰਿਮੋਟ/macOS ਤੋਂ VM ਸੇਵਾ ਤੱਕ ਪਹੁੰਚ:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ਡੈਮੋ ਦਾ ਪ੍ਰਵਾਹ (30 ਮਿੰਟ)

### 1. ਟੂਲ ਸਮਰੱਥਾ ਦੀ ਘੋਸ਼ਣਾ (5 ਮਿੰਟ)

ਬਣਾਓ `samples/06-tools/models_catalog.py`:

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

### 2. ਇਰਾਦੇ ਦੀ ਪਛਾਣ ਅਤੇ ਰੂਟਿੰਗ (8 ਮਿੰਟ)

ਬਣਾਓ `samples/06-tools/router.py`:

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

### 3. ਬਹੁ-ਪੜਾਅ ਵਾਲੇ ਕੰਮਾਂ ਦੀ ਲੜੀਬੱਧਤਾ (7 ਮਿੰਟ)

ਬਣਾਓ `samples/06-tools/pipeline.py`:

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

### 4. ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ `06-models-as-tools` (5 ਮਿੰਟ)

ਸੁਧਾਰ:
- ਸਟ੍ਰੀਮਿੰਗ ਟੋਕਨ ਸਹਾਇਤਾ ਜੋੜੋ (ਤਰੱਕੀਸ਼ੀਲ UI ਅੱਪਡੇਟ)
- ਭਰੋਸੇ ਦਾ ਸਕੋਰ ਜੋੜੋ: ਸ਼ਬਦੀ ਓਵਰਲੈਪ ਜਾਂ ਪ੍ਰੌਂਪਟ ਰੂਬ੍ਰਿਕ
- ਟ੍ਰੇਸ JSON ਨਿਰਯਾਤ ਕਰੋ (ਇਰਾਦਾ → ਮਾਡਲ → ਲੇਟੈਂਸੀ → ਟੋਕਨ ਵਰਤੋਂ)
- ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੇ ਉਪ-ਪੜਾਵਾਂ ਲਈ ਕੈਸ਼ ਦੀ ਮੁੜ ਵਰਤੋਂ ਲਾਗੂ ਕਰੋ

### 5. Azure ਤੱਕ ਸਕੇਲ ਕਰਨ ਦਾ ਰਾਹ (5 ਮਿੰਟ)

| ਲੇਅਰ | ਸਥਾਨਕ (Foundry) | ਕਲਾਊਡ (Azure AI Foundry) | ਤਬਦੀਲੀ ਦੀ ਰਣਨੀਤੀ |
|-------|-----------------|--------------------------|---------------------|
| ਰੂਟਿੰਗ | ਹਿਊਰਿਸਟਿਕ Python | ਟਿਕਾਊ ਮਾਈਕ੍ਰੋਸਰਵਿਸ | API ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਪੈਕ ਕਰਕੇ ਡਿਪਲੌਇ ਕਰੋ |
| ਮਾਡਲ | ਕੈਸ਼ ਕੀਤੇ SLM | ਪ੍ਰਬੰਧਿਤ ਡਿਪਲੌਇਮੈਂਟ | ਸਥਾਨਕ ਨਾਂਵਾਂ ਨੂੰ ਡਿਪਲੌਇਮੈਂਟ ID ਨਾਲ ਜੋੜੋ |
| ਨਿਗਰਾਨੀਯੋਗਤਾ | CLI ਅੰਕੜੇ/ਹੱਥੀਂ | ਕੇਂਦਰੀ ਲੌਗਿੰਗ ਅਤੇ ਮੈਟ੍ਰਿਕਸ | ਸੰਰਚਿਤ ਟ੍ਰੇਸ ਇਵੈਂਟ ਜੋੜੋ |
| ਸੁਰੱਖਿਆ | ਸਿਰਫ਼ ਸਥਾਨਕ ਹੋਸਟ | Azure ਪ੍ਰਮਾਣੀਕਰਨ / ਨੈੱਟਵਰਕਿੰਗ | ਰਾਜ਼ਾਂ ਲਈ ਕੀ ਵਾਲਟ ਸ਼ਾਮਲ ਕਰੋ |
| ਲਾਗਤ | ਡਿਵਾਈਸ ਸਰੋਤ | ਵਰਤੋਂ-ਅਧਾਰਿਤ ਬਿਲਿੰਗ | ਬਜਟ ਸੁਰੱਖਿਆ ਹੱਦਾਂ ਜੋੜੋ |

## ਪੜਤਾਲ ਸੂਚੀ

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

ਉਮੀਦ ਹੈ ਕਿ ਇਰਾਦੇ ਦੇ ਆਧਾਰ ’ਤੇ ਮਾਡਲ ਚੁਣਿਆ ਜਾਵੇਗਾ ਅਤੇ ਅੰਤਿਮ ਆਉਟਪੁੱਟ ਨੂੰ ਸੁਧਾਰਿਆ ਜਾਵੇਗਾ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

| ਸਮੱਸਿਆ | ਕਾਰਨ | ਹੱਲ |
|---------|-------|-----|
| ਸਾਰੇ ਕੰਮ ਇੱਕੋ ਮਾਡਲ ਵੱਲ ਰੂਟ ਹੋ ਰਹੇ ਹਨ | ਕਮਜ਼ੋਰ ਨਿਯਮ | ਵਧਾਓ INTENT_RULES regex ਸਮੂਹ |
| ਪਾਈਪਲਾਈਨ ਵਿਚਕਾਰਲੇ ਪੜਾਅ ’ਤੇ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦੀ ਹੈ | ਮਾਡਲ ਲੋਡ ਨਹੀਂ ਕੀਤਾ ਗਿਆ | ਚਲਾਓ `foundry run <model>` |
| ਆਉਟਪੁੱਟਾਂ ਵਿੱਚ ਘੱਟ ਤਾਲਮੇਲ | ਸੁਧਾਰ ਪੜਾਅ ਨਹੀਂ ਹੈ | ਸਾਰ ਬਣਾਉਣਾ ਜੋੜੋ/ਪੜਤਾਲ ਪਾਸ |

## ਹਵਾਲੇ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry ਦਸਤਾਵੇਜ਼: https://learn.microsoft.com/azure/ai-foundry
- ਪ੍ਰੌਂਪਟ ਗੁਣਵੱਤਾ ਦੇ ਪੈਟਰਨ: ਸੈਸ਼ਨ 2 ਵੇਖੋ

---

**ਸੈਸ਼ਨ ਦੀ ਮਿਆਦ**: 30 ਮਿੰਟ  
**ਮੁਸ਼ਕਲ ਪੱਧਰ**: ਮਾਹਰ

## ਨਮੂਨਾ ਦ੍ਰਿਸ਼ ਅਤੇ ਵਰਕਸ਼ਾਪ ਮੈਪਿੰਗ

| ਵਰਕਸ਼ਾਪ ਸਕ੍ਰਿਪਟਾਂ / ਨੋਟਬੁੱਕਾਂ | ਦ੍ਰਿਸ਼ | ਉਦੇਸ਼ | ਡੇਟਾਸੈੱਟ / ਕੈਟਾਲੌਗ ਸਰੋਤ |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | ਮਿਸ਼ਰਤ ਇਰਾਦੇ ਵਾਲੇ ਪ੍ਰੌਂਪਟਾਂ ਸੰਭਾਲਣ ਵਾਲਾ ਡਿਵੈਲਪਰ ਸਹਾਇਕ (ਰੀਫੈਕਟਰ, ਸਾਰ ਬਣਾਓ, ਵਰਗੀਕ੍ਰਿਤ ਕਰੋ) | ਹਿਊਰਿਸਟਿਕ ਇਰਾਦਾ → ਮਾਡਲ ਅਲਿਆਸ ਰੂਟਿੰਗ ਅਤੇ ਟੋਕਨ ਵਰਤੋਂ | ਇਨਲਾਈਨ `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | ਕੋਡਿੰਗ ਸਹਾਇਤਾ ਦੇ ਜਟਿਲ ਕੰਮ ਲਈ ਬਹੁ-ਪੜਾਅ ਯੋਜਨਾਬੰਦੀ ਅਤੇ ਸੁਧਾਰ | ਵੰਡੋ → ਵਿਸ਼ੇਸ਼ ਕਾਰਜ-ਨਿਭਾਈ → ਸਾਰ ਬਣਾਉਣ ਅਤੇ ਸੁਧਾਰਨ ਦਾ ਪੜਾਅ | ਉਹੀ `CATALOG`; ਪੜਾਅ ਯੋਜਨਾ ਦੇ ਆਉਟਪੁੱਟ ਤੋਂ ਲਏ ਗਏ ਹਨ |

### ਦ੍ਰਿਸ਼ ਦਾ ਵੇਰਵਾ
ਇੰਜੀਨੀਅਰਿੰਗ ਉਤਪਾਦਕਤਾ ਟੂਲ ਨੂੰ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਕੰਮ ਮਿਲਦੇ ਹਨ: ਕੋਡ ਰੀਫੈਕਟਰ ਕਰਨਾ, ਆਰਕੀਟੈਕਚਰਲ ਨੋਟਾਂ ਦਾ ਸਾਰ ਬਣਾਉਣਾ ਅਤੇ ਫੀਡਬੈਕ ਨੂੰ ਵਰਗੀਕ੍ਰਿਤ ਕਰਨਾ। ਲੇਟੈਂਸੀ ਅਤੇ ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ ਘੱਟ ਕਰਨ ਲਈ, ਇੱਕ ਛੋਟਾ ਆਮ-ਉਦੇਸ਼ੀ ਮਾਡਲ ਯੋਜਨਾ ਬਣਾਉਂਦਾ ਅਤੇ ਸਾਰ ਕਰਦਾ ਹੈ, ਕੋਡ ਲਈ ਵਿਸ਼ੇਸ਼ ਮਾਡਲ ਰੀਫੈਕਟਰਿੰਗ ਸੰਭਾਲਦਾ ਹੈ ਅਤੇ ਵਰਗੀਕਰਨ-ਸਮਰੱਥ ਹਲਕਾ ਮਾਡਲ ਫੀਡਬੈਕ ਨੂੰ ਲੇਬਲ ਕਰਦਾ ਹੈ। ਪਾਈਪਲਾਈਨ ਸਕ੍ਰਿਪਟ ਲੜੀਵਾਰ ਜੋੜਨ + ਸੁਧਾਰ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਕਰਦੀ ਹੈ; ਰਾਊਟਰ ਸਕ੍ਰਿਪਟ ਅਨੁਕੂਲ ਇਕੱਲੇ-ਪ੍ਰੌਂਪਟ ਰੂਟਿੰਗ ਨੂੰ ਵੱਖ ਰੱਖਦੀ ਹੈ।

### ਕੈਟਾਲੌਗ ਸਨੈਪਸ਼ਾਟ
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### ਟੈਸਟ ਪ੍ਰੌਂਪਟਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### ਟ੍ਰੇਸ ਵਿਸਥਾਰ (ਵਿਕਲਪਿਕ)
ਹਰੇਕ ਪੜਾਅ ਲਈ ਟ੍ਰੇਸ JSON ਲਾਈਨਾਂ ਜੋੜੋ, ਜਿਵੇਂ `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### ਐਸਕਲੇਸ਼ਨ ਹਿਊਰਿਸਟਿਕ (ਵਿਚਾਰ)
ਜੇ ਯੋਜਨਾ ਵਿੱਚ "optimize", "security" ਵਰਗੇ ਕੀਵਰਡ ਹੋਣ ਜਾਂ ਪੜਾਅ ਦੀ ਲੰਬਾਈ > 280 ਅੱਖਰ → ਵੱਡੇ ਮਾਡਲ ਵੱਲ ਭੇਜੋ (ਉਦਾਹਰਨ ਵਜੋਂ, `gpt-oss-20b`) ਸਿਰਫ਼ ਉਸ ਪੜਾਅ ਲਈ।

### ਵਿਕਲਪਿਕ ਸੁਧਾਰ

| ਖੇਤਰ | ਸੁਧਾਰ | ਮੁੱਲ | ਸੰਕੇਤ |
|------|-------------|-------|------|
| ਕੈਸ਼ਿੰਗ | ਮੈਨੇਜਰ + ਕਲਾਇੰਟ ਆਬਜੈਕਟਾਂ ਦੀ ਮੁੜ ਵਰਤੋਂ ਕਰੋ | ਘੱਟ ਲੇਟੈਂਸੀ, ਘੱਟ ਓਵਰਹੈੱਡ | ਵਰਤੋ `workshop_utils.get_client` |
| ਵਰਤੋਂ ਮੈਟ੍ਰਿਕਸ | ਟੋਕਨ ਅਤੇ ਹਰੇਕ ਪੜਾਅ ਦੀ ਲੇਟੈਂਸੀ ਦਰਜ ਕਰੋ | ਪ੍ਰੋਫਾਈਲਿੰਗ ਅਤੇ ਅਨੁਕੂਲਨ | ਹਰ ਰੂਟ ਕੀਤੀ ਕਾਲ ਦਾ ਸਮਾਂ ਮਾਪੋ; ਇਸਨੂੰ ਟ੍ਰੇਸ ਸੂਚੀ ਵਿੱਚ ਸੰਭਾਲੋ |
| ਅਨੁਕੂਲ ਰੂਟਿੰਗ | ਭਰੋਸਾ / ਲਾਗਤ ਪ੍ਰਤੀ ਜਾਗਰੂਕ | ਗੁਣਵੱਤਾ ਅਤੇ ਲਾਗਤ ਵਿਚਕਾਰ ਬਿਹਤਰ ਸੰਤੁਲਨ | ਸਕੋਰਿੰਗ ਜੋੜੋ: ਜੇ ਪ੍ਰੌਂਪਟ ਵਿੱਚ > N ਅੱਖਰ ਹੋਣ ਜਾਂ regex ਡੋਮੇਨ ਨਾਲ ਮੇਲ ਖਾਵੇ → ਵੱਡੇ ਮਾਡਲ ਵੱਲ ਭੇਜੋ |
| ਗਤੀਸ਼ੀਲ ਸਮਰੱਥਾ ਰਜਿਸਟਰੀ | ਕੈਟਾਲੌਗ ਨੂੰ ਹੌਟ ਰੀਲੋਡ ਕਰੋ | ਦੁਬਾਰਾ ਸ਼ੁਰੂ ਕਰਨ ਜਾਂ ਡਿਪਲੌਇ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ | ਲੋਡ ਕਰੋ `catalog.json` ਰਨਟਾਈਮ ’ਤੇ; ਫ਼ਾਈਲ ਦਾ ਟਾਈਮਸਟੈਂਪ ਦੇਖਦੇ ਰਹੋ |
| ਫਾਲਬੈਕ ਰਣਨੀਤੀ | ਨਾਕਾਮੀਆਂ ਦੌਰਾਨ ਮਜ਼ਬੂਤੀ | ਵੱਧ ਉਪਲਬਧਤਾ | ਪਹਿਲਾਂ ਮੁੱਖ ਅਜ਼ਮਾਓ → ਅਪਵਾਦ ਆਉਣ ’ਤੇ ਫਾਲਬੈਕ ਅਲਿਆਸ |
| ਸਟ੍ਰੀਮਿੰਗ ਪਾਈਪਲਾਈਨ | ਜਲਦੀ ਫੀਡਬੈਕ | UX ਵਿੱਚ ਸੁਧਾਰ | ਹਰੇਕ ਪੜਾਅ ਸਟ੍ਰੀਮ ਕਰੋ ਅਤੇ ਅੰਤਿਮ ਸੁਧਾਰ ਲਈ ਇਨਪੁੱਟ ਬਫ਼ਰ ਕਰੋ |
| ਵੈਕਟਰ ਇਰਾਦਾ ਐਂਬੈਡਿੰਗ | ਹੋਰ ਬਾਰੀਕ ਰੂਟਿੰਗ | ਇਰਾਦੇ ਦੀ ਵੱਧ ਸਟੀਕਤਾ | ਪ੍ਰੌਂਪਟ ਐਂਬੈਡ ਕਰੋ, ਕਲੱਸਟਰ ਬਣਾਓ ਅਤੇ ਸੈਂਟਰੋਇਡ ਨੂੰ ਸਮਰੱਥਾ ਨਾਲ ਜੋੜੋ |
| ਟ੍ਰੇਸ ਨਿਰਯਾਤ | ਆਡਿਟ ਕਰਨ ਯੋਗ ਲੜੀ | ਅਨੁਕੂਲਤਾ/ਰਿਪੋਰਟਿੰਗ | JSON ਲਾਈਨਾਂ ਜਾਰੀ ਕਰੋ: ਪੜਾਅ, ਇਰਾਦਾ, ਮਾਡਲ, latency_ms, ਟੋਕਨ |
| ਲਾਗਤ ਸਿਮੂਲੇਸ਼ਨ | ਕਲਾਊਡ ਤੋਂ ਪਹਿਲਾਂ ਅੰਦਾਜ਼ਾ | ਬਜਟ ਯੋਜਨਾਬੰਦੀ | ਕਲਪਿਤ ਲਾਗਤ ਨਿਰਧਾਰਤ ਕਰੋ/ਹਰੇਕ ਮਾਡਲ ਲਈ ਪ੍ਰਤੀ ਟੋਕਨ ਅਤੇ ਹਰ ਕੰਮ ਲਈ ਕੁੱਲ |
| ਨਿਰਧਾਰਤ ਮੋਡ | ਦੁਹਰਾਉਣਯੋਗਤਾ | ਸਥਿਰ ਬੈਂਚਮਾਰਕਿੰਗ | ਵਾਤਾਵਰਣ: `temperature=0`, ਪੜਾਵਾਂ ਦੀ ਨਿਰਧਾਰਤ ਗਿਣਤੀ |

#### ਟ੍ਰੇਸ ਬਣਤਰ ਦੀ ਉਦਾਹਰਨ

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### ਅਨੁਕੂਲ ਐਸਕਲੇਸ਼ਨ ਦਾ ਖਾਕਾ

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### ਮਾਡਲ ਕੈਟਾਲੌਗ ਹੌਟ ਰੀਲੋਡ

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
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->