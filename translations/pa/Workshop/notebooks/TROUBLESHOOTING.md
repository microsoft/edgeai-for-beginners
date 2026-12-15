# ਵਰਕਸ਼ਾਪ ਨੋਟਬੁੱਕਾਂ - ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ](#common-issues-and-solutions)
- [ਸੈਸ਼ਨ 04 ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ](#session-04-specific-issues)
- [ਸੈਸ਼ਨ 05 ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ](#session-05-specific-issues)
- [ਸੈਸ਼ਨ 06 ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ](#session-06-specific-issues)
- [ਹਾਰਡਵੇਅਰ-ਵਿਸ਼ੇਸ਼ ਸਮੱਸਿਆਵਾਂ](#hardware-specific-issues)
- [ਨਿਦਾਨ ਕਮਾਂਡਾਂ](#diagnostic-commands)
- [ਮਦਦ ਪ੍ਰਾਪਤ ਕਰਨਾ](#getting-help)

---

## ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ

### 🔴 CUDA ਮੈਮੋਰੀ ਖਤਮ

**ਗਲਤੀ ਸੁਨੇਹਾ:**
```
CUDA failure 2: out of memory
```

**ਮੂਲ ਕਾਰਨ:** ਮਾਡਲ ਲੋਡ ਕਰਨ ਲਈ GPU ਵਿੱਚ ਕਾਫ਼ੀ VRAM ਨਹੀਂ ਹੈ।

**ਹੱਲ:**

#### ਵਿਕਲਪ 1: CPU ਰੂਪਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ (ਸਿਫ਼ਾਰਸ਼ੀ)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### ਵਿਕਲਪ 2: GPU ਉੱਤੇ ਛੋਟੇ ਮਾਡਲ ਵਰਤੋ
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### ਵਿਕਲਪ 3: GPU ਮੈਮੋਰੀ ਖਾਲੀ ਕਰੋ
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### ਵਿਕਲਪ 4: GPU ਮੈਮੋਰੀ ਵਧਾਓ (ਜੇ ਸੰਭਵ ਹੋਵੇ)
- ਬ੍ਰਾਊਜ਼ਰ ਟੈਬਾਂ, ਵੀਡੀਓ ਐਡੀਟਰਾਂ ਜਾਂ GPU ਵਰਤਣ ਵਾਲੀਆਂ ਹੋਰ ਐਪਾਂ ਬੰਦ ਕਰੋ
- Windows ਦੇ ਵਿਜ਼ੂਅਲ ਪ੍ਰਭਾਵ ਘਟਾਓ
- ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਇੰਟੀਗ੍ਰੇਟਿਡ ਅਤੇ ਸਮਰਪਿਤ GPU ਦੋਵੇਂ ਹਨ ਤਾਂ ਸਮਰਪਿਤ GPU ਵਰਤੋ

---

### 🔴 APIConnectionError: ਕਨੈਕਸ਼ਨ ਗਲਤੀ

**ਗਲਤੀ ਸੁਨੇਹਾ:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**ਮੂਲ ਕਾਰਨ:** Foundry Local ਸੇਵਾ ਚੱਲ ਨਹੀਂ ਰਹੀ ਜਾਂ ਇਸ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਕੀਤੀ ਜਾ ਸਕਦੀ।

**ਹੱਲ:**

#### ਕਦਮ 1: ਸੇਵਾ ਦੀ ਸਥਿਤੀ ਜਾਂਚੋ
```bash
foundry server status
```

#### ਕਦਮ 2: ਰੁਕੀ ਹੋਈ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ
```bash
foundry server start
```

#### ਕਦਮ 3: ਐਂਡਪੌਇੰਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### ਕਦਮ 4: ਲੋੜੀਂਦੇ ਮਾਡਲ ਲੋਡ ਕਰੋ
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ਕਦਮ 5: ਨੋਟਬੁੱਕ ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ
ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਨ ਅਤੇ ਮਾਡਲ ਲੋਡ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਨੋਟਬੁੱਕ ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ ਅਤੇ ਸਾਰੇ ਸੈੱਲ ਦੁਬਾਰਾ ਚਲਾਓ।

---

### 🔴 ਕੈਟਾਲੌਗ ਵਿੱਚ ਮਾਡਲ ਨਹੀਂ ਮਿਲਿਆ

**ਗਲਤੀ ਸੁਨੇਹਾ:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**ਮੂਲ ਕਾਰਨ:** ਮਾਡਲ Foundry Local ਵਿੱਚ ਡਾਊਨਲੋਡ ਜਾਂ ਲੋਡ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।

**ਹੱਲ:**

#### ਵਿਕਲਪ 1: ਮਾਡਲ ਡਾਊਨਲੋਡ ਅਤੇ ਲੋਡ ਕਰੋ
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ਵਿਕਲਪ 2: ਆਟੋ-ਚੋਣ ਮੋਡ ਵਰਤੋ
ਬੇਸ ਮਾਡਲ ਨਾਮ ਵਰਤਣ ਲਈ ਆਪਣੇ CATALOG ਨੂੰ ਅੱਪਡੇਟ ਕਰੋ (ਤੋਂ ਬਿਨਾਂ `-cpu` ਸਫ਼ਿਕਸ):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK ਆਪਣੇ ਆਪ ਸਭ ਤੋਂ ਢੁੱਕਵਾਂ ਰੂਪ ਚੁਣੇਗਾ (CPU, GPU ਜਾਂ NPU) ਤੁਹਾਡੇ ਹਾਰਡਵੇਅਰ ਲਈ।

---

### 🔴 HttpResponseError: 500 - ਮਾਡਲ ਲੋਡ ਕਰਨ ਵਿੱਚ ਅਸਫਲ

**ਗਲਤੀ ਸੁਨੇਹਾ:**
```
HttpResponseError: 500 - Failed loading model
```

**ਮੂਲ ਕਾਰਨ:** ਮਾਡਲ ਫ਼ਾਈਲ ਖ਼ਰਾਬ ਹੈ ਜਾਂ ਹਾਰਡਵੇਅਰ ਨਾਲ ਅਨੁਕੂਲ ਨਹੀਂ ਹੈ।

**ਹੱਲ:**

#### ਮਾਡਲ ਮੁੜ ਡਾਊਨਲੋਡ ਕਰੋ
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### ਵੱਖਰਾ ਰੂਪ ਵਰਤੋ
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: ਕੋਈ ਮੋਡੀਊਲ ਨਹੀਂ ਮਿਲਿਆ

**ਗਲਤੀ ਸੁਨੇਹਾ:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**ਮੂਲ ਕਾਰਨ:** foundry-local-sdk ਪੈਕੇਜ ਇੰਸਟਾਲ ਨਹੀਂ ਹੈ।

**ਹੱਲ:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � ਪਹਿਲੀ ਬੇਨਤੀ ਹੌਲੀ

**ਲੱਛਣ:** ਪਹਿਲੀ ਪੂਰਤੀ ਵਿੱਚ 30+ ਸਕਿੰਟ ਲੱਗਦੇ ਹਨ, ਪਰ ਇਸ ਤੋਂ ਬਾਅਦ ਦੀਆਂ ਬੇਨਤੀਆਂ ਤੇਜ਼ ਹੁੰਦੀਆਂ ਹਨ।

**ਮੂਲ ਕਾਰਨ:** ਇਹ ਆਮ ਵਰਤਾਰਾ ਹੈ - ਪਹਿਲੀ ਬੇਨਤੀ ਉੱਤੇ ਸੇਵਾ ਮਾਡਲ ਨੂੰ ਮੈਮੋਰੀ ਵਿੱਚ ਲੋਡ ਕਰਦੀ ਹੈ।

**ਹੱਲ:**

#### ਮਾਡਲ ਪਹਿਲਾਂ ਤੋਂ ਲੋਡ ਕਰੋ
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### ਸੇਵਾ ਚਾਲੂ ਰੱਖੋ
```bash
# Start service manually and leave it running
foundry server start
```

---

## ਸੈਸ਼ਨ 04 ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ

### ਗਲਤ ਪੋਰਟ ਸੰਰਚਨਾ

**ਸਮੱਸਿਆ:** ਨੋਟਬੁੱਕ ਪੁਰਾਣਾ ਜਾਂ ਗਲਤ ਐਂਡਪੌਇੰਟ ਵਰਤ ਰਹੀ ਹੈ।

**ਹੱਲ:**

1. ਜਾਂਚੋ ਕਿ Foundry Local ਕਿਹੜਾ ਐਂਡਪੌਇੰਟ ਵਰਤ ਰਿਹਾ ਹੈ:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. ਨੋਟਬੁੱਕ ਵਿੱਚ ਸੈੱਲ 10 ਅੱਪਡੇਟ ਕਰੋ:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ ਅਤੇ ਸੈੱਲ 6, 8, 10, 12, 16, 20, 22 ਦੁਬਾਰਾ ਚਲਾਓ

---

### ਗਲਤ ਮਾਡਲ ਚੋਣ

**ਸਮੱਸਿਆ:** ਨੋਟਬੁੱਕ qwen2.5-1.5b ਦੀ ਬਜਾਏ gpt-oss-20b ਜਾਂ qwen2.5-7b ਦਿਖਾ ਰਹੀ ਹੈ

**ਹੱਲ:**

1. ਨੋਟਬੁੱਕ ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ (ਇਸ ਨਾਲ ਪੁਰਾਣੀ ਵੇਰੀਏਬਲ ਸਥਿਤੀ ਸਾਫ਼ ਹੋ ਜਾਂਦੀ ਹੈ)
2. ਸੈੱਲ 10 ਦੁਬਾਰਾ ਚਲਾਓ (ਮਾਡਲ ਉਪਨਾਮ ਸੈੱਟ ਕਰੋ)
3. ਸੈੱਲ 12 ਦੁਬਾਰਾ ਚਲਾਓ (ਸੰਰਚਨਾ ਦਿਖਾਓ)
4. **ਪੁਸ਼ਟੀ ਕਰੋ:** ਸੈੱਲ 12 ਵਿੱਚ ਇਹ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ `LLM Model: qwen2.5-1.5b`

---

### ਨਿਦਾਨ ਸੈੱਲ ਅਸਫਲ ਹੁੰਦਾ ਹੈ

**ਸਮੱਸਿਆ:** ਸੈੱਲ 16 ਵਿੱਚ "❌ Foundry Local ਸੇਵਾ ਨਹੀਂ ਮਿਲੀ!"

**ਹੱਲ:**

1. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸੇਵਾ ਚੱਲ ਰਹੀ ਹੈ:
```bash
foundry server status
```

2. ਐਂਡਪੌਇੰਟ ਨੂੰ ਹੱਥੀਂ ਜਾਂਚੋ:
```bash
curl http://localhost:<port>/v1/models
```

3. ਜੇ curl ਕੰਮ ਕਰਦਾ ਹੈ ਪਰ ਨੋਟਬੁੱਕ ਨਹੀਂ:
   - ਨੋਟਬੁੱਕ ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ
   - ਸੈੱਲ ਕ੍ਰਮਵਾਰ ਦੁਬਾਰਾ ਚਲਾਓ: 6, 8, 10, 12, 14, 16

4. ਜੇ curl ਅਸਫਲ ਹੁੰਦਾ ਹੈ:
   - ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ: `foundry server start`
   - ਮਾਡਲ ਲੋਡ ਕਰੋ: `foundry run phi-4-mini` ਅਤੇ `foundry run qwen2.5-1.5b`

---

### ਪਹਿਲਾਂ ਦੀ ਜਾਂਚ ਅਸਫਲ ਹੁੰਦੀ ਹੈ

**ਸਮੱਸਿਆ:** ਨਿਦਾਨ ਸਫਲ ਹੋਣ ਦੇ ਬਾਵਜੂਦ ਸੈੱਲ 20 ਕਨੈਕਸ਼ਨ ਗਲਤੀਆਂ ਦਿਖਾਉਂਦਾ ਹੈ

**ਹੱਲ:**

1. ਜਾਂਚੋ ਕਿ ਮਾਡਲ ਲੋਡ ਹਨ:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. ਜੇ ਮਾਡਲ ਮੌਜੂਦ ਨਹੀਂ ਹਨ:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. ਮਾਡਲ ਲੋਡ ਹੋਣ ਤੋਂ ਬਾਅਦ ਸੈੱਲ 20 ਦੁਬਾਰਾ ਚਲਾਓ

---

### ਤੁਲਨਾ ਵਿੱਚ None ਮੁੱਲਾਂ ਕਾਰਨ ਅਸਫਲਤਾ

**ਸਮੱਸਿਆ:** ਸੈੱਲ 22 ਪੂਰਾ ਹੁੰਦਾ ਹੈ ਪਰ ਲੇਟੈਂਸੀ None ਦਿਖਾਉਂਦੀ ਹੈ

**ਹੱਲ:**

1. ਪਹਿਲਾਂ ਜਾਂਚੋ ਕਿ ਪਹਿਲਾਂ ਦੀ ਜਾਂਚ ਸਫਲ ਰਹੀ ਹੈ (ਸੈੱਲ 20)
2. ਸੈੱਲ 22 ਦੁਬਾਰਾ ਚਲਾਓ - ਪਹਿਲੀ ਬੇਨਤੀ ਉੱਤੇ ਮਾਡਲਾਂ ਨੂੰ ਤਿਆਰ ਹੋਣ ਲਈ ਸਮਾਂ ਲੱਗ ਸਕਦਾ ਹੈ
3. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਦੋਵੇਂ ਮਾਡਲ ਲੋਡ ਹਨ: `foundry model list`

---

## ਸੈਸ਼ਨ 05 ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ

### ਏਜੰਟ ਗਲਤ ਮਾਡਲ ਵਰਤ ਰਿਹਾ ਹੈ

**ਸਮੱਸਿਆ:** ਏਜੰਟ ਉਮੀਦ ਕੀਤਾ ਮਾਡਲ ਨਹੀਂ ਵਰਤ ਰਿਹਾ

**ਹੱਲ:**

ਸੰਰਚਨਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

ਜੇ ਮਾਡਲ ਗਲਤ ਹਨ ਤਾਂ ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ।

---

### ਮੈਮੋਰੀ ਸੰਦਰਭ ਭਰ ਜਾਣਾ

**ਸਮੱਸਿਆ:** ਸਮੇਂ ਦੇ ਨਾਲ ਏਜੰਟ ਦੇ ਜਵਾਬਾਂ ਦੀ ਗੁਣਵੱਤਾ ਘਟਦੀ ਜਾਂਦੀ ਹੈ

**ਹੱਲ:** ਇਹ ਪਹਿਲਾਂ ਹੀ ਆਪਣੇ ਆਪ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ - ਏਜੰਟ ਮੈਮੋਰੀ ਵਿੱਚ ਸਿਰਫ਼ ਆਖ਼ਰੀ 6 ਸੁਨੇਹੇ ਰੱਖਦੇ ਹਨ।

---

## ਸੈਸ਼ਨ 06 ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ

### CPU ਅਤੇ GPU ਮਾਡਲ ਬਾਰੇ ਉਲਝਣ

**ਸਮੱਸਿਆ:** ਡਿਫ਼ਾਲਟ ਸੰਰਚਨਾ ਵਰਤਣ ਵੇਲੇ CUDA ਗਲਤੀਆਂ ਆ ਰਹੀਆਂ ਹਨ

**ਹੱਲ:** ਡਿਫ਼ਾਲਟ ਸੰਰਚਨਾ ਹੁਣ CPU ਮਾਡਲ ਵਰਤਦੀ ਹੈ। ਜੇ ਤੁਹਾਨੂੰ CUDA ਗਲਤੀਆਂ ਦਿਖਣ:

1. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਤੁਸੀਂ ਡਿਫ਼ਾਲਟ CPU ਕੈਟਾਲੌਗ ਵਰਤ ਰਹੇ ਹੋ:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ ਅਤੇ ਸਾਰੇ ਸੈੱਲ ਦੁਬਾਰਾ ਚਲਾਓ

---

### ਇਰਾਦੇ ਦੀ ਪਛਾਣ ਕੰਮ ਨਹੀਂ ਕਰਦੀ

**ਸਮੱਸਿਆ:** ਪ੍ਰੌਂਪਟ ਗਲਤ ਮਾਡਲਾਂ ਵੱਲ ਭੇਜੇ ਜਾ ਰਹੇ ਹਨ

**ਹੱਲ:**

ਇਰਾਦੇ ਦੀ ਪਛਾਣ ਜਾਂਚੋ:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

ਜੇ ਪੈਟਰਨਾਂ ਵਿੱਚ ਸੋਧ ਦੀ ਲੋੜ ਹੋਵੇ ਤਾਂ RULES ਅੱਪਡੇਟ ਕਰੋ।

---

## ਹਾਰਡਵੇਅਰ-ਵਿਸ਼ੇਸ਼ ਸਮੱਸਿਆਵਾਂ

### NVIDIA GPU

**GPU ਦੀ ਸਥਿਤੀ ਜਾਂਚੋ:**
```bash
nvidia-smi
```

**ਆਮ ਸਮੱਸਿਆਵਾਂ:**
- **ਡਰਾਈਵਰ ਪੁਰਾਣਾ ਹੈ**: NVIDIA ਡਰਾਈਵਰ ਅੱਪਡੇਟ ਕਰੋ
- **CUDA ਵਰਜਨ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ**: Foundry Local ਮੁੜ ਇੰਸਟਾਲ ਕਰੋ
- **GPU ਮੈਮੋਰੀ ਖੰਡਿਤ ਹੈ**: ਸਿਸਟਮ ਮੁੜ-ਚਾਲੂ ਕਰੋ

### Qualcomm NPU

**NPU ਦੀ ਸਥਿਤੀ ਜਾਂਚੋ:**
```bash
foundry device info
```

**ਆਮ ਸਮੱਸਿਆਵਾਂ:**
- **NPU ਡਰਾਈਵਰ ਇੰਸਟਾਲ ਨਹੀਂ ਹਨ**: Qualcomm NPU ਡਰਾਈਵਰ ਇੰਸਟਾਲ ਕਰੋ
- **NPU ਰੂਪ ਉਪਲਬਧ ਨਹੀਂ ਹੈ**: CPU ਰੂਪ ਵਰਤੋ
- **Windows ਵਰਜਨ ਬਹੁਤ ਪੁਰਾਣਾ ਹੈ**: ਨਵੀਨਤਮ Windows 11 ਉੱਤੇ ਅੱਪਡੇਟ ਕਰੋ

### ਸਿਰਫ਼ CPU ਵਾਲੇ ਸਿਸਟਮ

**ਸਿਫ਼ਾਰਸ਼ੀ ਮਾਡਲ:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**ਕਾਰਗੁਜ਼ਾਰੀ ਸੁਝਾਅ:**
- ਸਭ ਤੋਂ ਛੋਟੇ ਮਾਡਲ ਵਰਤੋ
- ਘਟਾਓ max_tokens
- ਪਹਿਲੀ ਬੇਨਤੀ ਲਈ ਹੋਰ ਸਮਾਂ ਦਿਓ

---

## ਨਿਦਾਨ ਕਮਾਂਡਾਂ

### ਸਭ ਕੁਝ ਜਾਂਚੋ
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Python ਵਿੱਚ
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## ਮਦਦ ਪ੍ਰਾਪਤ ਕਰਨਾ

### 1. ਲੌਗ ਜਾਂਚੋ
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub ਮੁੱਦੇ
- ਮੌਜੂਦਾ ਮੁੱਦੇ ਖੋਜੋ: https://github.com/microsoft/Foundry-Local/issues
- ਇਹ ਜਾਣਕਾਰੀ ਦੇ ਕੇ ਨਵਾਂ ਮੁੱਦਾ ਬਣਾਓ:
  - ਗਲਤੀ ਸੁਨੇਹੇ ਦਾ (ਪੂਰਾ ਪਾਠ)
  - ਦਾ ਆਉਟਪੁੱਟ `foundry server status`
  - ਦਾ ਆਉਟਪੁੱਟ `foundry --version`
  - GPU/NPU ਜਾਣਕਾਰੀ (nvidia-smi ਆਦਿ।)
  - ਦੁਹਰਾਉਣ ਦੇ ਕਦਮ

### 3. ਦਸਤਾਵੇਜ਼
- **ਮੁੱਖ ਰਿਪੋਜ਼ਟਰੀ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI ਹਵਾਲਾ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ਸਮੱਸਿਆ-ਨਿਵਾਰਣ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## ਤੁਰੰਤ ਹੱਲਾਂ ਦੀ ਜਾਂਚ-ਸੂਚੀ

ਜਦੋਂ ਕੁਝ ਗਲਤ ਹੋਵੇ, ਇਹ ਕਦਮ ਇਸੇ ਕ੍ਰਮ ਵਿੱਚ ਅਜ਼ਮਾਓ:

- [ ] ਜਾਂਚੋ ਕਿ ਸੇਵਾ ਚੱਲ ਰਹੀ ਹੈ: `foundry server status`
- [ ] ਸੇਵਾ ਮੁੜ-ਚਾਲੂ ਕਰੋ: `foundry server stop && foundry server start`
- [ ] ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਮਾਡਲ ਮੌਜੂਦ ਹੈ: `foundry model list | grep phi-4-mini`
- [ ] ਲੋੜੀਂਦੇ ਮਾਡਲ ਲੋਡ ਕਰੋ: `foundry run phi-4-mini`
- [ ] GPU ਮੈਮੋਰੀ ਜਾਂਚੋ: `nvidia-smi` (ਜੇ NVIDIA ਹੈ)
- [ ] CPU-ਸਮਰੱਥ ਬੇਸ ਉਪਨਾਮ ਵਰਤੋ, ਜਿਵੇਂ `qwen3-0.6b`; ਕੈਟਾਲੌਗ ਨੂੰ ਰੂਪ ਚੁਣਨ ਦਿਓ
- [ ] ਨੋਟਬੁੱਕ ਕਰਨਲ ਮੁੜ-ਚਾਲੂ ਕਰੋ
- [ ] ਨੋਟਬੁੱਕ ਦੇ ਆਉਟਪੁੱਟ ਸਾਫ਼ ਕਰੋ ਅਤੇ ਸਾਰੇ ਸੈੱਲ ਦੁਬਾਰਾ ਚਲਾਓ
- [ ] SDK ਮੁੜ ਇੰਸਟਾਲ ਕਰੋ: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] ਸਿਸਟਮ ਰੀਬੂਟ ਕਰੋ (ਆਖ਼ਰੀ ਉਪਾਅ)

---

## ਰੋਕਥਾਮ ਲਈ ਸੁਝਾਅ

### ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ

1. **ਹਮੇਸ਼ਾ ਪਹਿਲਾਂ ਸੇਵਾ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   foundry server status
   ```

2. **ਮੂਲ ਰੂਪ ਵਿੱਚ CPU ਰੂਪ ਵਰਤੋ:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **ਨੋਟਬੁੱਕਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮਾਡਲ ਲੋਡ ਕਰੋ:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **ਸੇਵਾ ਚਾਲੂ ਰੱਖੋ:**
   - ਬੰਦ ਨਾ ਕਰੋ/ਬੇਵਜ੍ਹਾ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ
   - ਸੈਸ਼ਨਾਂ ਦੇ ਵਿਚਕਾਰ ਇਸਨੂੰ ਪਿਛੋਕੜ ਵਿੱਚ ਚੱਲਣ ਦਿਓ

5. **ਸਰੋਤਾਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ:**
   - ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ GPU ਮੈਮੋਰੀ ਜਾਂਚੋ
   - ਬੇਲੋੜੀਆਂ GPU ਐਪਲੀਕੇਸ਼ਨਾਂ ਬੰਦ ਕਰੋ
   - Task Manager ਵਰਤੋ / nvidia-smi

6. **ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਅੱਪਡੇਟ ਕਰੋ:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**ਆਖ਼ਰੀ ਵਾਰ ਅੱਪਡੇਟ ਕੀਤਾ:** 8 ਅਕਤੂਬਰ, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->