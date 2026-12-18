# Buku Catatan Workshop - Panduan Memulai Cepat

## Daftar Isi

- [Prasyarat](#prerequisites)
- [Penyiapan Awal](#initial-setup)
- [Sesi 04: Perbandingan Model](#session-04-model-comparison)
- [Sesi 05: Orkestrator Multi-Agen](#session-05-multi-agent-orchestrator)
- [Sesi 06: Perutean Model Berbasis Intensi](#session-06-intent-based-model-routing)
- [Variabel Lingkungan](#environment-variables)
- [Perintah Umum](#common-commands)

---

## Prasyarat

### 1. Instal Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifikasi Instalasi:**
```bash
foundry --version
```

### 2. Instal Dependensi Python

```bash
cd Workshop
pip install -r requirements.txt
```

Atau instal satu per satu:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Penyiapan Awal

### Mulai Layanan Foundry Local

**Wajib dilakukan sebelum menjalankan notebook apa pun:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Output yang diharapkan:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Unduh dan Muat Model

Notebook menggunakan model berikut secara default:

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

### Verifikasi Penyiapan

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sesi 04: Perbandingan Model

### Tujuan
Bandingkan performa antara Model Bahasa Kecil (SLM) dan Model Bahasa Besar (LLM).

### Penyiapan Cepat

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Menjalankan Notebook

1. **Buka** `session04_model_compare.ipynb` di VS Code atau Jupyter
2. **Mulai ulang kernel** (Kernel → Mulai Ulang Kernel)
3. **Jalankan semua sel** secara berurutan

### Konfigurasi Utama

**Model Default:**
- **SLM:** `phi-4-mini` (~RAM 4GB, lebih cepat)
- **LLM:** `qwen2.5-1.5b` (~RAM 3GB, dioptimalkan untuk memori)

**Variabel Lingkungan (opsional):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Output yang Diharapkan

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

**Gunakan model lain:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Prompt khusus:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Daftar Periksa Validasi

- [ ] Sel 12 menampilkan model yang benar (phi-4-mini, qwen2.5-1.5b)
- [ ] Sel 12 menampilkan endpoint yang benar (port <port>)
- [ ] Diagnostik Sel 16 berhasil (✅ Layanan sedang berjalan)
- [ ] Pemeriksaan awal Sel 20 berhasil (kedua model OK)
- [ ] Perbandingan Sel 22 selesai dengan nilai latensi
- [ ] Validasi Sel 24 menampilkan 🎉 SEMUA PEMERIKSAAN BERHASIL!

### Perkiraan Waktu
- **Proses pertama:** 5-10 menit (termasuk pengunduhan model)
- **Proses berikutnya:** 1-2 menit

---

## Sesi 05: Orkestrator Multi-Agen

### Tujuan
Menunjukkan kolaborasi multi-agen menggunakan Foundry Local SDK - agen bekerja sama untuk menghasilkan output yang lebih baik.

### Penyiapan Cepat

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Menjalankan Notebook

1. **Buka** `session05_agents_orchestrator.ipynb`
2. **Mulai ulang kernel**
3. **Jalankan semua sel** secara berurutan

### Konfigurasi Utama

**Penyiapan Default (Model yang Sama untuk Kedua Agen):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Penyiapan Lanjutan (Model Berbeda):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arsitektur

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

### Output yang Diharapkan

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

### Ekstensi

**Tambahkan agen lain:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Pengujian batch:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Perkiraan Waktu
- **Proses pertama:** 3-5 menit
- **Proses berikutnya:** 1-2 menit per pertanyaan

---

## Sesi 06: Perutean Model Berbasis Intensi

### Tujuan
Rutekan prompt secara cerdas ke model khusus berdasarkan intensi yang terdeteksi.

### Penyiapan Cepat

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Catatan:** Sesi 06 menggunakan model CPU secara default untuk kompatibilitas maksimum.

### Menjalankan Notebook

1. **Buka** `session06_models_router.ipynb`
2. **Mulai ulang kernel**
3. **Jalankan semua sel** secara berurutan

### Konfigurasi Utama

**Katalog Default (Model CPU):**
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

### Deteksi Intensi

Perute menggunakan pola regex untuk mendeteksi intensi:

| Intensi | Contoh Pola | Dirutekan Ke |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Semua yang lain | qwen3-0.6b |

### Output yang Diharapkan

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

**Tambahkan intensi khusus:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Aktifkan pelacakan token:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Beralih ke Model GPU

Jika Anda memiliki VRAM 8GB atau lebih:

1. Di **Sel #6**, beri komentar pada katalog CPU
2. Hapus komentar pada katalog GPU
3. Muat model GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Mulai ulang kernel dan jalankan kembali notebook

### Perkiraan Waktu
- **Proses pertama:** 5-10 menit (pemuatan model)
- **Proses berikutnya:** 30-60 detik per pengujian

---

## Variabel Lingkungan

### Konfigurasi Global

Atur sebelum memulai Jupyter/VS Code:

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

### Konfigurasi Dalam Notebook

Atur di awal notebook mana pun:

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

## Perintah Umum

### Manajemen Layanan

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

### Manajemen Model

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

### Menguji Endpoint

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

## Praktik Terbaik

### Sebelum Memulai Notebook Apa Pun

1. **Pastikan layanan sedang berjalan:**
   ```bash
   foundry server status
   ```

2. **Pastikan model telah dimuat:**
   ```bash
   foundry model list
   ```

3. **Mulai ulang kernel notebook** jika menjalankan ulang

4. **Hapus semua output** agar eksekusi bersih

### Manajemen Sumber Daya

1. **Gunakan model CPU secara default** demi kompatibilitas
2. **Beralih ke model GPU** hanya jika Anda memiliki VRAM 8GB atau lebih
3. **Tutup aplikasi GPU lain** sebelum menjalankan
4. **Biarkan layanan tetap berjalan** di antara sesi notebook
5. **Pantau penggunaan sumber daya** dengan Task Manager / nvidia-smi

### Pemecahan Masalah

1. **Selalu periksa layanan terlebih dahulu** sebelum menelusuri masalah kode
2. **Mulai ulang kernel** jika melihat konfigurasi yang sudah usang
3. **Jalankan ulang sel diagnostik** setelah ada perubahan
4. **Periksa nama model** agar sesuai dengan model yang dimuat
5. **Pastikan port endpoint** sesuai dengan status layanan

---

## Referensi Cepat: Alias Model

### Model Umum

| Alias | Ukuran | Terbaik Untuk | RAM/VRAM | Varian |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Obrolan umum, peringkasan | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Pembuatan kode, refaktor | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Tugas umum, efisien | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Cepat, hemat sumber daya | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klasifikasi, penggunaan sumber daya minimal | 1-2GB | `-cpu`, `-cuda-gpu` |

### Penamaan Varian

- **Nama dasar** (mis., `phi-4-mini`): Memilih varian terbaik secara otomatis untuk perangkat keras Anda
- **`-cpu`**: Dioptimalkan untuk CPU, dapat digunakan di mana saja
- **`-cuda-gpu`**: Dioptimalkan untuk GPU NVIDIA, memerlukan VRAM 8GB atau lebih
- **`-npu`**: Dioptimalkan untuk NPU Qualcomm, memerlukan driver NPU

**Rekomendasi:** Gunakan nama dasar (tanpa akhiran) dan biarkan Foundry Local memilih varian terbaik secara otomatis.

---

## Indikator Keberhasilan

Anda siap jika melihat:

✅ `foundry server status` menampilkan "running"
✅ `foundry model list` menampilkan model yang Anda perlukan
✅ Layanan dapat diakses di endpoint yang benar
✅ Pemeriksaan kesehatan mengembalikan 200 OK
✅ Sel diagnostik notebook berhasil
✅ Tidak ada kesalahan koneksi pada output

---

## Mendapatkan Bantuan

### Dokumentasi
- **Repositori Utama**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referensi CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Pemecahan Masalah**: Lihat `troubleshooting.md` di direktori ini

### Masalah GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Terakhir Diperbarui:** 8 Oktober 2025
**Versi:** Buku Catatan Workshop 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->