# ಕಾರ್ಯಾಗಾರ ನೋಟ್‌ಬುಕ್‌ಗಳು - ದೋಷನಿವಾರಣೆ ಮಾರ್ಗದರ್ಶಿ

## ವಿಷಯ ಸೂಚಿ

- [ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು](#common-issues-and-solutions)
- [ಅಧಿವೇಶನ 04ಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು](#session-04-specific-issues)
- [ಅಧಿವೇಶನ 05ಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು](#session-05-specific-issues)
- [ಅಧಿವೇಶನ 06ಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು](#session-06-specific-issues)
- [ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು](#hardware-specific-issues)
- [ರೋಗನಿರ್ಣಯ ಆಜ್ಞೆಗಳು](#diagnostic-commands)
- [ಸಹಾಯ ಪಡೆಯುವುದು](#getting-help)

---

## ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು

### 🔴 CUDA ಮೆಮೊರಿ ತುಂಬಿದೆ

**ದೋಷ ಸಂದೇಶ:**
```
CUDA failure 2: out of memory
```

**ಮೂಲ ಕಾರಣ:** ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಲು GPUಯಲ್ಲಿ ಸಾಕಷ್ಟು VRAM ಇಲ್ಲ.

**ಪರಿಹಾರಗಳು:**

#### ಆಯ್ಕೆ 1: CPU ರೂಪಾಂತರಗಳನ್ನು ಬಳಸಿ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### ಆಯ್ಕೆ 2: GPUಯಲ್ಲಿ ಚಿಕ್ಕ ಮಾದರಿಗಳನ್ನು ಬಳಸಿ
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### ಆಯ್ಕೆ 3: GPU ಮೆಮೊರಿಯನ್ನು ತೆರವುಗೊಳಿಸಿ
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### ಆಯ್ಕೆ 4: GPU ಮೆಮೊರಿಯನ್ನು ಹೆಚ್ಚಿಸಿ (ಸಾಧ್ಯವಾದರೆ)
- ಬ್ರೌಸರ್ ಟ್ಯಾಬ್‌ಗಳು, ವೀಡಿಯೊ ಎಡಿಟರ್‌ಗಳು ಅಥವಾ ಇತರ GPU ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಮುಚ್ಚಿ
- Windows ದೃಶ್ಯ ಪರಿಣಾಮಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಿ
- ಸಂಯೋಜಿತ ಮತ್ತು ಪ್ರತ್ಯೇಕ GPU ಎರಡೂ ಇದ್ದರೆ, ಪ್ರತ್ಯೇಕ GPU ಬಳಸಿ

---

### 🔴 APIConnectionError: ಸಂಪರ್ಕ ದೋಷ

**ದೋಷ ಸಂದೇಶ:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**ಮೂಲ ಕಾರಣ:** Foundry Local ಸೇವೆ ಚಾಲನೆಯಲ್ಲಿಲ್ಲ ಅಥವಾ ಪ್ರವೇಶಿಸಲಾಗುತ್ತಿಲ್ಲ.

**ಪರಿಹಾರಗಳು:**

#### ಹಂತ 1: ಸೇವೆಯ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ
```bash
foundry server status
```

#### ಹಂತ 2: ಸೇವೆ ನಿಂತಿದ್ದರೆ ಪ್ರಾರಂಭಿಸಿ
```bash
foundry server start
```

#### ಹಂತ 3: ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪರಿಶೀಲಿಸಿ
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### ಹಂತ 4: ಅಗತ್ಯವಿರುವ ಮಾದರಿಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ಹಂತ 5: ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ
ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ ಮಾದರಿಗಳನ್ನು ಲೋಡ್ ಮಾಡಿದ ಬಳಿಕ, ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಎಲ್ಲಾ ಸೆಲ್‌ಗಳನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ.

---

### 🔴 ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ

**ದೋಷ ಸಂದೇಶ:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**ಮೂಲ ಕಾರಣ:** Foundry Localನಲ್ಲಿ ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿಲ್ಲ ಅಥವಾ ಲೋಡ್ ಮಾಡಿಲ್ಲ.

**ಪರಿಹಾರಗಳು:**

#### ಆಯ್ಕೆ 1: ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಲೋಡ್ ಮಾಡಿ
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

#### ಆಯ್ಕೆ 2: ಸ್ವಯಂಚಾಲಿತ ಆಯ್ಕೆ ಮೋಡ್ ಬಳಸಿ
ಮೂಲ ಮಾದರಿ ಹೆಸರುಗಳನ್ನು ಬಳಸುವಂತೆ ನಿಮ್ಮ CATALOG ಅನ್ನು ನವೀಕರಿಸಿ (ಇಲ್ಲದೆ `-cpu` ಪ್ರತ್ಯಯ):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಉತ್ತಮ ರೂಪಾಂತರವನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ (CPU, GPU ಅಥವಾ NPU) ನಿಮ್ಮ ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ.

---

### 🔴 HttpResponseError: 500 - ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಲು ವಿಫಲವಾಗಿದೆ

**ದೋಷ ಸಂದೇಶ:**
```
HttpResponseError: 500 - Failed loading model
```

**ಮೂಲ ಕಾರಣ:** ಮಾದರಿಯ ಫೈಲ್ ಹಾಳಾಗಿದೆ ಅಥವಾ ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ.

**ಪರಿಹಾರಗಳು:**

#### ಮಾದರಿಯನ್ನು ಮತ್ತೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### ಬೇರೆ ರೂಪಾಂತರ ಬಳಸಿ
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: ಮಾಡ್ಯೂಲ್ ಕಂಡುಬಂದಿಲ್ಲ

**ದೋಷ ಸಂದೇಶ:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**ಮೂಲ ಕಾರಣ:** foundry-local-sdk ಪ್ಯಾಕೇಜ್ ಸ್ಥಾಪಿಸಲಾಗಿಲ್ಲ.

**ಪರಿಹಾರಗಳು:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🟠 ಮೊದಲ ವಿನಂತಿ ನಿಧಾನವಾಗಿರುತ್ತದೆ

**ಲಕ್ಷಣ:** ಮೊದಲ ಪೂರ್ಣಗೊಳ್ಳುವಿಕೆಗೆ 30ಕ್ಕೂ ಹೆಚ್ಚು ಸೆಕೆಂಡುಗಳು ಬೇಕಾಗುತ್ತವೆ; ನಂತರದ ವಿನಂತಿಗಳು ವೇಗವಾಗಿರುತ್ತವೆ.

**ಮೂಲ ಕಾರಣ:** ಇದು ಸಹಜ ವರ್ತನೆ - ಮೊದಲ ವಿನಂತಿಯಲ್ಲಿ ಸೇವೆಯು ಮಾದರಿಯನ್ನು ಮೆಮೊರಿಗೆ ಲೋಡ್ ಮಾಡುತ್ತದೆ.

**ಪರಿಹಾರಗಳು:**

#### ಮಾದರಿಗಳನ್ನು ಮುಂಚಿತವಾಗಿ ಲೋಡ್ ಮಾಡಿ
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### ಸೇವೆಯನ್ನು ಚಾಲನೆಯಲ್ಲಿರಿಸಿ
```bash
# Start service manually and leave it running
foundry server start
```

---

## ಅಧಿವೇಶನ 04ಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು

### ತಪ್ಪಾದ ಪೋರ್ಟ್ ಸಂರಚನೆ

**ಸಮಸ್ಯೆ:** ನೋಟ್‌ಬುಕ್ ಹಳೆಯ ಅಥವಾ ತಪ್ಪಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಬಳಸುತ್ತಿದೆ.

**ಪರಿಹಾರ:**

1. Foundry Local ಯಾವ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸುತ್ತಿದೆ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಿ:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. ನೋಟ್‌ಬುಕ್‌ನ Cell 10 ಅನ್ನು ನವೀಕರಿಸಿ:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ; 6, 8, 10, 12, 16, 20, 22 ಸೆಲ್‌ಗಳನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ

---

### ತಪ್ಪಾದ ಮಾದರಿ ಆಯ್ಕೆ

**ಸಮಸ್ಯೆ:** ನೋಟ್‌ಬುಕ್‌ನಲ್ಲಿ qwen2.5-1.5b ಬದಲಿಗೆ gpt-oss-20b ಅಥವಾ qwen2.5-7b ತೋರಿಸುತ್ತಿದೆ

**ಪರಿಹಾರ:**

1. ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ (ಹಳೆಯ ವೇರಿಯಬಲ್ ಸ್ಥಿತಿಯನ್ನು ತೆರವುಗೊಳಿಸುತ್ತದೆ)
2. Cell 10 ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ (ಮಾದರಿ ಅಲಿಯಾಸ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ)
3. Cell 12 ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ (ಸಂರಚನೆಯನ್ನು ಪ್ರದರ್ಶಿಸಿ)
4. **ಪರಿಶೀಲಿಸಿ:** Cell 12 ಹೀಗೆ ತೋರಿಸಬೇಕು `LLM Model: qwen2.5-1.5b`

---

### ರೋಗನಿರ್ಣಯ ಸೆಲ್ ವಿಫಲವಾಗುತ್ತದೆ

**ಸಮಸ್ಯೆ:** Cell 16 "❌ Foundry Local ಸೇವೆ ಕಂಡುಬಂದಿಲ್ಲ ಎಂದು ತೋರಿಸುತ್ತದೆ!"

**ಪರಿಹಾರ:**

1. ಸೇವೆ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ:
```bash
foundry server status
```

2. ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಕೈಯಾರೆ ಪರೀಕ್ಷಿಸಿ:
```bash
curl http://localhost:<port>/v1/models
```

3. curl ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದರೂ ನೋಟ್‌ಬುಕ್ ಕೆಲಸ ಮಾಡದಿದ್ದರೆ:
   - ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ
   - ಸೆಲ್‌ಗಳನ್ನು ಕ್ರಮವಾಗಿ ಮತ್ತೆ ಚಲಾಯಿಸಿ: 6, 8, 10, 12, 14, 16

4. curl ವಿಫಲವಾದರೆ:
   - ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ: `foundry server start`
   - ಮಾದರಿಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ: `foundry run phi-4-mini` ಮತ್ತು `foundry run qwen2.5-1.5b`

---

### ಪೂರ್ವಪರಿಶೀಲನೆ ವಿಫಲವಾಗಿದೆ

**ಸಮಸ್ಯೆ:** ರೋಗನಿರ್ಣಯ ಯಶಸ್ವಿಯಾದರೂ Cell 20 ಸಂಪರ್ಕ ದೋಷಗಳನ್ನು ತೋರಿಸುತ್ತದೆ

**ಪರಿಹಾರ:**

1. ಮಾದರಿಗಳು ಲೋಡ್ ಆಗಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. ಮಾದರಿಗಳು ಇಲ್ಲದಿದ್ದರೆ:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. ಮಾದರಿಗಳನ್ನು ಲೋಡ್ ಮಾಡಿದ ನಂತರ Cell 20 ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ

---

### ಹೋಲಿಕೆಯಲ್ಲಿ None ಮೌಲ್ಯಗಳು ಬರುತ್ತವೆ

**ಸಮಸ್ಯೆ:** Cell 22 ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ, ಆದರೆ ಲೇಟೆನ್ಸಿಯನ್ನು None ಎಂದು ತೋರಿಸುತ್ತದೆ

**ಪರಿಹಾರ:**

1. ಮೊದಲು ಪೂರ್ವಪರಿಶೀಲನೆ ಯಶಸ್ವಿಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ (Cell 20)
2. Cell 22 ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ - ಮೊದಲ ವಿನಂತಿಯಲ್ಲಿ ಮಾದರಿಗಳು ಸಿದ್ಧಗೊಳ್ಳಲು ಸಮಯ ಬೇಕಾಗಬಹುದು
3. ಎರಡೂ ಮಾದರಿಗಳು ಲೋಡ್ ಆಗಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ: `foundry model list`

---

## ಅಧಿವೇಶನ 05ಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು

### ಏಜೆಂಟ್ ತಪ್ಪಾದ ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತಿದೆ

**ಸಮಸ್ಯೆ:** ಏಜೆಂಟ್ ನಿರೀಕ್ಷಿತ ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತಿಲ್ಲ

**ಪರಿಹಾರ:**

ಸಂರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

ಮಾದರಿಗಳು ತಪ್ಪಾಗಿದ್ದರೆ ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ.

---

### ಮೆಮೊರಿ ಸಂದರ್ಭ ಮಿತಿ ಮೀರಿದೆ

**ಸಮಸ್ಯೆ:** ಕಾಲ ಕಳೆದಂತೆ ಏಜೆಂಟ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಗಳ ಗುಣಮಟ್ಟ ಕುಸಿಯುತ್ತಿದೆ

**ಪರಿಹಾರ:** ಇದನ್ನು ಈಗಾಗಲೇ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ - ಏಜೆಂಟ್‌ಗಳು ಮೆಮೊರಿಯಲ್ಲಿ ಕೊನೆಯ 6 ಸಂದೇಶಗಳನ್ನು ಮಾತ್ರ ಇರಿಸಿಕೊಳ್ಳುತ್ತವೆ.

---

## ಅಧಿವೇಶನ 06ಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು

### CPU ಮತ್ತು GPU ಮಾದರಿಗಳ ಗೊಂದಲ

**ಸಮಸ್ಯೆ:** ಡೀಫಾಲ್ಟ್ ಸಂರಚನೆಯನ್ನು ಬಳಸುವಾಗ CUDA ದೋಷಗಳು ಬರುತ್ತಿವೆ

**ಪರಿಹಾರ:** ಡೀಫಾಲ್ಟ್ ಸಂರಚನೆಯು ಈಗ CPU ಮಾದರಿಗಳನ್ನು ಬಳಸುತ್ತದೆ. CUDA ದೋಷಗಳು ಕಂಡುಬಂದರೆ:

1. ನೀವು ಡೀಫಾಲ್ಟ್ CPU ಕ್ಯಾಟಲಾಗ್ ಬಳಸುತ್ತಿದ್ದೀರಿ ಎಂದು ಪರಿಶೀಲಿಸಿ:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಎಲ್ಲಾ ಸೆಲ್‌ಗಳನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ

---

### ಉದ್ದೇಶ ಪತ್ತೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ತಪ್ಪಾದ ಮಾದರಿಗಳಿಗೆ ಕಳುಹಿಸಲಾಗುತ್ತಿದೆ

**ಪರಿಹಾರ:**

ಉದ್ದೇಶ ಪತ್ತೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

ಮಾದರಿಗಳನ್ನು ಹೊಂದಿಸಬೇಕಾದರೆ RULES ಅನ್ನು ನವೀಕರಿಸಿ.

---

## ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಸಮಸ್ಯೆಗಳು

### NVIDIA GPU

**GPU ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ:**
```bash
nvidia-smi
```

**ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು:**
- **ಡ್ರೈವರ್ ಹಳೆಯದಾಗಿದೆ**: NVIDIA ಡ್ರೈವರ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ
- **CUDA ಆವೃತ್ತಿ ಹೊಂದಿಕೆಯಾಗುತ್ತಿಲ್ಲ**: Foundry Local ಅನ್ನು ಮರುಸ್ಥಾಪಿಸಿ
- **GPU ಮೆಮೊರಿ ವಿಭಜಿತವಾಗಿದೆ**: ಸಿಸ್ಟಮ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ

### Qualcomm NPU

**NPU ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ:**
```bash
foundry device info
```

**ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು:**
- **NPU ಡ್ರೈವರ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಿಲ್ಲ**: Qualcomm NPU ಡ್ರೈವರ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಿ
- **NPU ರೂಪಾಂತರ ಲಭ್ಯವಿಲ್ಲ**: CPU ರೂಪಾಂತರ ಬಳಸಿ
- **Windows ಆವೃತ್ತಿ ತುಂಬಾ ಹಳೆಯದು**: ಇತ್ತೀಚಿನ Windows 11ಗೆ ನವೀಕರಿಸಿ

### CPU ಮಾತ್ರ ಇರುವ ಸಿಸ್ಟಮ್‌ಗಳು

**ಶಿಫಾರಸು ಮಾಡಲಾದ ಮಾದರಿಗಳು:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**ಕಾರ್ಯಕ್ಷಮತೆಯ ಸಲಹೆಗಳು:**
- ಅತ್ಯಂತ ಚಿಕ್ಕ ಮಾದರಿಗಳನ್ನು ಬಳಸಿ
- ಕಡಿಮೆ ಮಾಡಿ max_tokens
- ಮೊದಲ ವಿನಂತಿಗಾಗಿ ಹೆಚ್ಚು ಸಮಯ ಕಾಯಿರಿ

---

## ರೋಗನಿರ್ಣಯ ಆಜ್ಞೆಗಳು

### ಎಲ್ಲವನ್ನೂ ಪರಿಶೀಲಿಸಿ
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

### Pythonನಲ್ಲಿ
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

## ಸಹಾಯ ಪಡೆಯುವುದು

### 1. ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub ಸಮಸ್ಯೆಗಳು
- ಈಗಿರುವ ಸಮಸ್ಯೆಗಳನ್ನು ಹುಡುಕಿ: https://github.com/microsoft/Foundry-Local/issues
- ಈ ಮಾಹಿತಿಯೊಂದಿಗೆ ಹೊಸ ಸಮಸ್ಯೆಯನ್ನು ದಾಖಲಿಸಿ:
  - ದೋಷ ಸಂದೇಶ (ಪೂರ್ಣ ಪಠ್ಯ)
  - ಔಟ್‌ಪುಟ್ `foundry server status`
  - ಔಟ್‌ಪುಟ್ `foundry --version`
  - GPU/NPU ಮಾಹಿತಿ (nvidia-smi ಇತ್ಯಾದಿ.)
  - ಮರುಸೃಷ್ಟಿಸುವ ಹಂತಗಳು

### 3. ದಸ್ತಾವೇಜುಗಳು
- **ಮುಖ್ಯ ರೆಪೊಸಿಟರಿ**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI ಉಲ್ಲೇಖ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **ದೋಷನಿವಾರಣೆ**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## ತ್ವರಿತ ಪರಿಹಾರಗಳ ಪರಿಶೀಲನಾಪಟ್ಟಿ

ಸಮಸ್ಯೆ ಎದುರಾದಾಗ, ಇವುಗಳನ್ನು ಕ್ರಮವಾಗಿ ಪ್ರಯತ್ನಿಸಿ:

- [ ] ಸೇವೆ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ: `foundry server status`
- [ ] ಸೇವೆಯನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ: `foundry server stop && foundry server start`
- [ ] ಮಾದರಿ ಅಸ್ತಿತ್ವದಲ್ಲಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ: `foundry model list | grep phi-4-mini`
- [ ] ಅಗತ್ಯವಿರುವ ಮಾದರಿಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ: `foundry run phi-4-mini`
- [ ] GPU ಮೆಮೊರಿಯನ್ನು ಪರಿಶೀಲಿಸಿ: `nvidia-smi` (NVIDIA ಆಗಿದ್ದರೆ)
- [ ] ಇಂತಹ CPU-ಸಾಮರ್ಥ್ಯವಿರುವ ಮೂಲ ಅಲಿಯಾಸ್ ಬಳಸಿ `qwen3-0.6b`; ರೂಪಾಂತರವನ್ನು ಕ್ಯಾಟಲಾಗ್ ಆಯ್ಕೆ ಮಾಡಲು ಬಿಡಿ
- [ ] ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ
- [ ] ನೋಟ್‌ಬುಕ್‌ನ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ತೆರವುಗೊಳಿಸಿ ಮತ್ತು ಎಲ್ಲಾ ಸೆಲ್‌ಗಳನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ
- [ ] SDK ಅನ್ನು ಮರುಸ್ಥಾಪಿಸಿ: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] ಸಿಸ್ಟಮ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ (ಕೊನೆಯ ಉಪಾಯವಾಗಿ)

---

## ತಡೆಗಟ್ಟುವ ಸಲಹೆಗಳು

### ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

1. **ಯಾವಾಗಲೂ ಮೊದಲು ಸೇವೆಯನ್ನು ಪರಿಶೀಲಿಸಿ:**
   ```bash
   foundry server status
   ```

2. **ಡೀಫಾಲ್ಟ್ ಆಗಿ CPU ರೂಪಾಂತರಗಳನ್ನು ಬಳಸಿ:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು ಮಾದರಿಗಳನ್ನು ಮುಂಚಿತವಾಗಿ ಲೋಡ್ ಮಾಡಿ:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **ಸೇವೆಯನ್ನು ಚಾಲನೆಯಲ್ಲಿರಿಸಿ:**
   - ಅನಗತ್ಯವಾಗಿ ಸೇವೆಯನ್ನು ನಿಲ್ಲಿಸಬೇಡಿ/ಪ್ರಾರಂಭಿಸಬೇಡಿ
   - ಅಧಿವೇಶನಗಳ ನಡುವೆ ಅದನ್ನು ಹಿನ್ನೆಲೆಯಲ್ಲೇ ಚಾಲನೆಯಲ್ಲಿರಲು ಬಿಡಿ

5. **ಸಂಪನ್ಮೂಲಗಳನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ:**
   - ಚಲಾಯಿಸುವ ಮೊದಲು GPU ಮೆಮೊರಿಯನ್ನು ಪರಿಶೀಲಿಸಿ
   - ಅಗತ್ಯವಿಲ್ಲದ GPU ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಮುಚ್ಚಿ
   - Task Manager ಬಳಸಿ / nvidia-smi

6. **ನಿಯಮಿತವಾಗಿ ನವೀಕರಿಸಿ:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**ಕೊನೆಯದಾಗಿ ನವೀಕರಿಸಿದ ದಿನಾಂಕ:** ಅಕ್ಟೋಬರ್ 8, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->