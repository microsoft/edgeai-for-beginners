# Buku Nota Bengkel - Panduan Penyelesaian Masalah

## Jadual Kandungan

- [Isu Lazim dan Penyelesaian](#common-issues-and-solutions)
- [Isu Khusus Sesi 04](#session-04-specific-issues)
- [Isu Khusus Sesi 05](#session-05-specific-issues)
- [Isu Khusus Sesi 06](#session-06-specific-issues)
- [Isu Khusus Perkakasan](#hardware-specific-issues)
- [Perintah Diagnostik](#diagnostic-commands)
- [Mendapatkan Bantuan](#getting-help)

---

## Isu Lazim dan Penyelesaian

### 🔴 Kehabisan Memori CUDA

**Mesej Ralat:**
```
CUDA failure 2: out of memory
```

**Punca Utama:** GPU tidak mempunyai VRAM yang mencukupi untuk memuatkan model.

**Penyelesaian:**

#### Pilihan 1: Gunakan Varian CPU (Disyorkan)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Pilihan 2: Gunakan Model Lebih Kecil pada GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Pilihan 3: Kosongkan Memori GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Pilihan 4: Tambah Memori GPU (jika boleh)
- Tutup tab pelayar, editor video atau aplikasi GPU lain
- Kurangkan kesan visual Windows
- Gunakan GPU khusus jika anda mempunyai GPU bersepadu dan khusus

---

### 🔴 APIConnectionError: Ralat Sambungan

**Mesej Ralat:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Punca Utama:** Perkhidmatan Foundry Local tidak berjalan atau tidak boleh dicapai.

**Penyelesaian:**

#### Langkah 1: Semak Status Perkhidmatan
```bash
foundry server status
```

#### Langkah 2: Mulakan Perkhidmatan Jika Dihentikan
```bash
foundry server start
```

#### Langkah 3: Sahkan Titik Akhir
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Langkah 4: Muatkan Model yang Diperlukan
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Langkah 5: Mulakan Semula Kernel Notebook
Selepas memulakan perkhidmatan dan memuatkan model, mulakan semula kernel notebook dan jalankan semula semua sel.

---

### 🔴 Model Tidak Ditemui dalam Katalog

**Mesej Ralat:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Punca Utama:** Model belum dimuat turun atau dimuatkan dalam Foundry Local.

**Penyelesaian:**

#### Pilihan 1: Muat Turun dan Muatkan Model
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

#### Pilihan 2: Gunakan Mod Pemilihan Automatik
Kemas kini CATALOG anda untuk menggunakan nama model asas (tanpa `-cpu` akhiran):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

SDK Foundry Local akan memilih varian terbaik secara automatik (CPU, GPU atau NPU) untuk perkakasan anda.

---

### 🔴 HttpResponseError: 500 - Gagal Memuatkan Model

**Mesej Ralat:**
```
HttpResponseError: 500 - Failed loading model
```

**Punca Utama:** Fail model rosak atau tidak serasi dengan perkakasan.

**Penyelesaian:**

#### Muat Turun Semula Model
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Gunakan Varian Lain
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Tiada Modul Ditemui

**Mesej Ralat:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Punca Utama:** pakej foundry-local-sdk tidak dipasang.

**Penyelesaian:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Permintaan Pertama Perlahan

**Gejala:** Pelengkapan pertama mengambil masa lebih 30 saat, permintaan seterusnya pantas.

**Punca Utama:** Ini tingkah laku biasa - perkhidmatan sedang memuatkan model ke dalam memori pada permintaan pertama.

**Penyelesaian:**

#### Muatkan Model Terlebih Dahulu
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Pastikan Perkhidmatan Terus Berjalan
```bash
# Start service manually and leave it running
foundry server start
```

---

## Isu Khusus Sesi 04

### Konfigurasi Port yang Salah

**Isu:** Notebook menggunakan titik akhir yang lapuk atau tidak betul.

**Penyelesaian:**

1. Semak titik akhir yang digunakan oleh Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Kemas kini Sel 10 dalam notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Mulakan semula kernel dan jalankan semula sel 6, 8, 10, 12, 16, 20, 22

---

### Pemilihan Model yang Salah

**Isu:** Notebook memaparkan gpt-oss-20b atau qwen2.5-7b dan bukannya qwen2.5-1.5b

**Penyelesaian:**

1. Mulakan semula kernel notebook (mengosongkan keadaan pemboleh ubah lama)
2. Jalankan semula Sel 10 (Tetapkan Alias Model)
3. Jalankan semula Sel 12 (Paparkan Konfigurasi)
4. **Sahkan:** Sel 12 sepatutnya memaparkan `LLM Model: qwen2.5-1.5b`

---

### Sel Diagnostik Gagal

**Isu:** Sel 16 memaparkan "❌ Perkhidmatan Foundry Local tidak ditemui!"

**Penyelesaian:**

1. Sahkan perkhidmatan sedang berjalan:
```bash
foundry server status
```

2. Uji titik akhir secara manual:
```bash
curl http://localhost:<port>/v1/models
```

3. Jika curl berfungsi tetapi notebook tidak:
   - Mulakan semula kernel notebook
   - Jalankan semula sel mengikut turutan: 6, 8, 10, 12, 14, 16

4. Jika curl gagal:
   - Mulakan perkhidmatan: `foundry server start`
   - Muatkan model: `foundry run phi-4-mini` dan `foundry run qwen2.5-1.5b`

---

### Semakan Prajalankan Gagal

**Isu:** Sel 20 memaparkan ralat sambungan walaupun diagnostik berjaya

**Penyelesaian:**

1. Semak model telah dimuatkan:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Jika model tiada:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Jalankan semula Sel 20 selepas model dimuatkan

---

### Perbandingan Gagal dengan Nilai None

**Isu:** Sel 22 selesai tetapi memaparkan latensi sebagai None

**Penyelesaian:**

1. Pastikan semakan prajalan berjaya terlebih dahulu (Sel 20)
2. Jalankan semula Sel 22 - model mungkin perlu dipanaskan pada permintaan pertama
3. Sahkan kedua-dua model telah dimuatkan: `foundry model list`

---

## Isu Khusus Sesi 05

### Ejen Menggunakan Model yang Salah

**Isu:** Ejen tidak menggunakan model yang dijangkakan

**Penyelesaian:**

Sahkan konfigurasi:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Mulakan semula kernel jika model tidak betul.

---

### Konteks Memori Melimpah

**Isu:** Respons ejen semakin merosot dari semasa ke semasa

**Penyelesaian:** Sudah dikendalikan secara automatik - ejen hanya menyimpan 6 mesej terakhir dalam memori.

---

## Isu Khusus Sesi 06

### Kekeliruan Model CPU dan GPU

**Isu:** Mendapatkan ralat CUDA apabila menggunakan konfigurasi lalai

**Penyelesaian:** Konfigurasi lalai kini menggunakan model CPU. Jika anda melihat ralat CUDA:

1. Sahkan anda menggunakan katalog CPU lalai:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Mulakan semula kernel dan jalankan semula semua sel

---

### Pengesanan Niat Tidak Berfungsi

**Isu:** Prom dipadankan dengan model yang salah

**Penyelesaian:**

Uji pengesanan niat:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Kemas kini RULES jika corak perlu diselaraskan.

---

## Isu Khusus Perkakasan

### GPU NVIDIA

**Semak Status GPU:**
```bash
nvidia-smi
```

**Isu Lazim:**
- **Pemacu sudah lapuk**: Kemas kini pemacu NVIDIA
- **Versi CUDA tidak sepadan**: Pasang semula Foundry Local
- **Memori GPU terpecah-pecah**: Mulakan semula sistem

### NPU Qualcomm

**Semak Status NPU:**
```bash
foundry device info
```

**Isu Lazim:**
- **Pemacu NPU tidak dipasang**: Pasang pemacu NPU Qualcomm
- **Varian NPU tidak tersedia**: Gunakan varian CPU
- **Versi Windows terlalu lama**: Kemas kini kepada Windows 11 terkini

### Sistem CPU Sahaja

**Model yang Disyorkan:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Petua Prestasi:**
- Gunakan model paling kecil
- Kurangkan max_tokens
- Bersabar lebih lama untuk permintaan pertama

---

## Perintah Diagnostik

### Semak Semuanya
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

### Dalam Python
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

## Mendapatkan Bantuan

### 1. Semak Log
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Isu GitHub
- Cari isu sedia ada: https://github.com/microsoft/Foundry-Local/issues
- Buat isu baharu dengan:
  - Mesej ralat (teks penuh)
  - Output bagi `foundry server status`
  - Output bagi `foundry --version`
  - GPU/maklumat NPU (nvidia-smi dan sebagainya.)
  - Langkah untuk menghasilkan semula

### 3. Dokumentasi
- **Repositori Utama**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Rujukan CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Penyelesaian Masalah**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Senarai Semak Pembaikan Pantas

Apabila berlaku masalah, cuba langkah berikut mengikut turutan:

- [ ] Semak sama ada perkhidmatan sedang berjalan: `foundry server status`
- [ ] Mulakan semula perkhidmatan: `foundry server stop && foundry server start`
- [ ] Sahkan model wujud: `foundry model list | grep phi-4-mini`
- [ ] Muatkan model yang diperlukan: `foundry run phi-4-mini`
- [ ] Semak memori GPU: `nvidia-smi` (jika NVIDIA)
- [ ] Gunakan alias asas yang menyokong CPU seperti `qwen3-0.6b`; biarkan katalog memilih varian
- [ ] Mulakan semula kernel notebook
- [ ] Kosongkan output notebook dan jalankan semula semua sel
- [ ] Pasang semula SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] But semula sistem (sebagai pilihan terakhir)

---

## Petua Pencegahan

### Amalan Terbaik

1. **Sentiasa semak perkhidmatan terlebih dahulu:**
   ```bash
   foundry server status
   ```

2. **Gunakan varian CPU secara lalai:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Muatkan model terlebih dahulu sebelum menjalankan notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Pastikan perkhidmatan terus berjalan:**
   - Jangan hentikan/dan mulakan perkhidmatan tanpa sebab
   - Biarkan ia berjalan di latar belakang antara sesi

5. **Pantau sumber:**
   - Semak memori GPU sebelum menjalankan
   - Tutup aplikasi GPU yang tidak diperlukan
   - Gunakan Pengurus Tugas / nvidia-smi

6. **Kemas kini secara berkala:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Kemas Kini Terakhir:** 8 Oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->