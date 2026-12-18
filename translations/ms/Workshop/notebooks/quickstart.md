# Buku Nota Bengkel - Panduan Mula Pantas

## Kandungan

- [Prasyarat](#prerequisites)
- [Persediaan Awal](#initial-setup)
- [Sesi 04: Perbandingan Model](#session-04-model-comparison)
- [Sesi 05: Pengatur Orkestra Berbilang Ejen](#session-05-multi-agent-orchestrator)
- [Sesi 06: Penghalaan Model Berasaskan Niat](#session-06-intent-based-model-routing)
- [Pemboleh Ubah Persekitaran](#environment-variables)
- [Perintah Lazim](#common-commands)

---

## Prasyarat

### 1. Pasang Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Sahkan Pemasangan:**
```bash
foundry --version
```

### 2. Pasang Kebergantungan Python

```bash
cd Workshop
pip install -r requirements.txt
```

Atau pasang satu demi satu:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Persediaan Awal

### Mulakan Perkhidmatan Foundry Local

**Diperlukan sebelum menjalankan mana-mana buku nota:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Output yang dijangka:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Muat Turun dan Muatkan Model

Buku nota menggunakan model ini secara lalai:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Sahkan Persediaan

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sesi 04: Perbandingan Model

### Tujuan
Bandingkan prestasi antara Model Bahasa Kecil (SLM) dan Model Bahasa Besar (LLM).

### Persediaan Pantas

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Menjalankan Buku Nota

1. **Buka** `session04_model_compare.ipynb` dalam VS Code atau Jupyter
2. **Mulakan semula kernel** (Kernel → Mulakan Semula Kernel)
3. **Jalankan semua sel** mengikut turutan

### Konfigurasi Utama

**Model Lalai:**
- **SLM:** `phi-4-mini` (~RAM 4GB, lebih pantas)
- **LLM:** `qwen2.5-1.5b` (~RAM 3GB, dioptimumkan untuk memori)

**Pemboleh Ubah Persekitaran (pilihan):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Output yang Dijangka

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Penyesuaian

**Gunakan model yang berbeza:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Gesaan tersuai:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Senarai Semak Pengesahan

- [ ] Sel 12 memaparkan model yang betul (phi-4-mini, qwen2.5-1.5b)
- [ ] Sel 12 memaparkan titik akhir yang betul (port <port>)
- [ ] Diagnostik Sel 16 lulus (✅ Perkhidmatan sedang berjalan)
- [ ] Semakan awal Sel 20 lulus (kedua-dua model ok)
- [ ] Perbandingan Sel 22 selesai dengan nilai kependaman
- [ ] Pengesahan Sel 24 memaparkan 🎉 SEMUA SEMAKAN LULUS!

### Anggaran Masa
- **Larian pertama:** 5-10 minit (termasuk muat turun model)
- **Larian seterusnya:** 1-2 minit

---

## Sesi 05: Pengatur Orkestra Berbilang Ejen

### Tujuan
Menunjukkan kerjasama berbilang ejen menggunakan Foundry Local SDK - ejen bekerjasama untuk menghasilkan output yang diperhalus.

### Persediaan Pantas

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Menjalankan Buku Nota

1. **Buka** `session05_agents_orchestrator.ipynb`
2. **Mulakan semula kernel**
3. **Jalankan semua sel** mengikut turutan

### Konfigurasi Utama

**Persediaan Lalai (Model yang Sama untuk Kedua-dua Ejen):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Persediaan Lanjutan (Model yang Berbeza):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Seni Bina

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Output yang Dijangka

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Sambungan

**Tambah lebih banyak ejen:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Ujian kelompok:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Anggaran Masa
- **Larian pertama:** 3-5 minit
- **Larian seterusnya:** 1-2 minit bagi setiap soalan

---

## Sesi 06: Penghalaan Model Berasaskan Niat

### Tujuan
Halakan gesaan dengan bijak kepada model khusus berdasarkan niat yang dikesan.

### Persediaan Pantas

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Nota:** Sesi 06 menggunakan model CPU secara lalai untuk keserasian maksimum.

### Menjalankan Buku Nota

1. **Buka** `session06_models_router.ipynb`
2. **Mulakan semula kernel**
3. **Jalankan semua sel** mengikut turutan

### Konfigurasi Utama

**Katalog Lalai (Model CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatif (Model GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Pengesanan Niat

Penghala menggunakan corak regex untuk mengesan niat:

| Niat | Contoh Corak | Dihalakan Kepada |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Semua yang lain | qwen3-0.6b |

### Output yang Dijangka

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Penyesuaian

**Tambah niat tersuai:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Dayakan penjejakan token:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Bertukar kepada Model GPU

Jika anda mempunyai VRAM 8GB+:

1. Dalam **Sel #6**, nyahkomen katalog CPU
2. Nyahkomen katalog GPU
3. Muatkan model GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Mulakan semula kernel dan jalankan semula buku nota

### Anggaran Masa
- **Larian pertama:** 5-10 minit (pemuatan model)
- **Larian seterusnya:** 30-60 saat bagi setiap ujian

---

## Pemboleh Ubah Persekitaran

### Konfigurasi Global

Tetapkan sebelum memulakan Jupyter/VS Code:

**Windows (Command Prompt):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Konfigurasi Dalam Buku Nota

Tetapkan pada permulaan mana-mana buku nota:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Perintah Lazim

### Pengurusan Perkhidmatan

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Pengurusan Model

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Menguji Titik Akhir

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Perintah Diagnostik

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Amalan Terbaik

### Sebelum Memulakan Mana-mana Buku Nota

1. **Pastikan perkhidmatan sedang berjalan:**
   ```bash
   foundry server status
   ```

2. **Sahkan model telah dimuatkan:**
   ```bash
   foundry model list
   ```

3. **Mulakan semula kernel buku nota** jika menjalankannya semula

4. **Kosongkan semua output** untuk larian yang bersih

### Pengurusan Sumber

1. **Gunakan model CPU secara lalai** demi keserasian
2. **Bertukar kepada model GPU** hanya jika anda mempunyai VRAM 8GB+
3. **Tutup aplikasi GPU yang lain** sebelum menjalankan
4. **Pastikan perkhidmatan terus berjalan** antara sesi buku nota
5. **Pantau penggunaan sumber** dengan Task Manager / nvidia-smi

### Penyelesaian Masalah

1. **Sentiasa semak perkhidmatan dahulu** sebelum menyahpepijat kod
2. **Mulakan semula kernel** jika anda melihat konfigurasi lapuk
3. **Jalankan semula sel diagnostik** selepas sebarang perubahan
4. **Pastikan nama model** sepadan dengan model yang dimuatkan
5. **Sahkan port titik akhir** sepadan dengan status perkhidmatan

---

## Rujukan Pantas: Alias Model

### Model Lazim

| Alias | Saiz | Paling Sesuai Untuk | RAM/VRAM | Varian |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Sembang umum, peringkasan | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Penjanaan kod, pemfaktoran semula | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Tugas umum, cekap | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Pantas, penggunaan sumber rendah | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Pengelasan, penggunaan sumber minimum | 1-2GB | `-cpu`, `-cuda-gpu` |

### Penamaan Varian

- **Nama asas** (cth., `phi-4-mini`): Memilih varian terbaik secara automatik untuk perkakasan anda
- **`-cpu`**: Dioptimumkan untuk CPU, berfungsi di mana-mana
- **`-cuda-gpu`**: Dioptimumkan untuk GPU NVIDIA, memerlukan VRAM 8GB+
- **`-npu`**: Dioptimumkan untuk NPU Qualcomm, memerlukan pemacu NPU

**Syor:** Gunakan nama asas (tanpa akhiran) dan biarkan Foundry Local memilih varian terbaik secara automatik.

---

## Petunjuk Kejayaan

Anda sudah bersedia apabila melihat:

✅ `foundry server status` menunjukkan "running"
✅ `foundry model list` menunjukkan model yang diperlukan
✅ Perkhidmatan boleh dicapai pada titik akhir yang betul
✅ Semakan kesihatan memulangkan 200 OK
✅ Sel diagnostik buku nota lulus
✅ Tiada ralat sambungan dalam output

---

## Dapatkan Bantuan

### Dokumentasi
- **Repositori Utama**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Rujukan CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Penyelesaian Masalah**: Lihat `troubleshooting.md` dalam direktori ini

### Isu GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Kemas Kini Terakhir:** 8 Oktober 2025
**Versi:** Buku Nota Bengkel 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->