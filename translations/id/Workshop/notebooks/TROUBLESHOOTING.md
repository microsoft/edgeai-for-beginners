# Notebook Workshop - Panduan Pemecahan Masalah

## Daftar Isi

- [Masalah Umum dan Solusinya](#common-issues-and-solutions)
- [Masalah Khusus Sesi 04](#session-04-specific-issues)
- [Masalah Khusus Sesi 05](#session-05-specific-issues)
- [Masalah Khusus Sesi 06](#session-06-specific-issues)
- [Masalah Khusus Perangkat Keras](#hardware-specific-issues)
- [Perintah Diagnostik](#diagnostic-commands)
- [Mendapatkan Bantuan](#getting-help)

---

## Masalah Umum dan Solusinya

### 🔴 Kehabisan Memori CUDA

**Pesan Kesalahan:**
```
CUDA failure 2: out of memory
```

**Akar Penyebab:** GPU tidak memiliki VRAM yang cukup untuk memuat model.

**Solusi:**

#### Opsi 1: Gunakan Varian CPU (Disarankan)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opsi 2: Gunakan Model yang Lebih Kecil di GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opsi 3: Kosongkan Memori GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opsi 4: Tambah Memori GPU (jika memungkinkan)
- Tutup tab browser, editor video, atau aplikasi GPU lainnya
- Kurangi efek visual Windows
- Gunakan GPU khusus jika Anda memiliki GPU terintegrasi dan khusus

---

### 🔴 APIConnectionError: Kesalahan Koneksi

**Pesan Kesalahan:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Akar Penyebab:** Layanan Foundry Local tidak berjalan atau tidak dapat diakses.

**Solusi:**

#### Langkah 1: Periksa Status Layanan
```bash
foundry server status
```

#### Langkah 2: Mulai Layanan jika Berhenti
```bash
foundry server start
```

#### Langkah 3: Verifikasi Endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Langkah 4: Muat Model yang Diperlukan
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Langkah 5: Mulai Ulang Kernel Notebook
Setelah memulai layanan dan memuat model, mulai ulang kernel notebook dan jalankan kembali semua sel.

---

### 🔴 Model Tidak Ditemukan di Katalog

**Pesan Kesalahan:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Akar Penyebab:** Model belum diunduh atau dimuat di Foundry Local.

**Solusi:**

#### Opsi 1: Unduh dan Muat Model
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

#### Opsi 2: Gunakan Mode Pemilihan Otomatis
Perbarui CATALOG agar menggunakan nama model dasar (tanpa `-cpu` akhiran):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK akan memilih varian terbaik secara otomatis (CPU, GPU, atau NPU) untuk perangkat keras Anda.

---

### 🔴 HttpResponseError: 500 - Gagal Memuat Model

**Pesan Kesalahan:**
```
HttpResponseError: 500 - Failed loading model
```

**Akar Penyebab:** File model rusak atau tidak kompatibel dengan perangkat keras.

**Solusi:**

#### Unduh Ulang Model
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

### 🔴 ImportError: Modul Tidak Ditemukan

**Pesan Kesalahan:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Akar Penyebab:** Paket foundry-local-sdk belum diinstal.

**Solusi:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Permintaan Pertama Lambat

**Gejala:** Penyelesaian pertama memerlukan waktu 30+ detik, sedangkan permintaan berikutnya berlangsung cepat.

**Akar Penyebab:** Ini perilaku normal - layanan sedang memuat model ke memori pada permintaan pertama.

**Solusi:**

#### Muat Model Sebelumnya
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Biarkan Layanan Tetap Berjalan
```bash
# Start service manually and leave it running
foundry server start
```

---

## Masalah Khusus Sesi 04

### Konfigurasi Port yang Salah

**Masalah:** Notebook menggunakan endpoint yang sudah usang atau keliru.

**Solusi:**

1. Periksa endpoint yang digunakan Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Perbarui Cell 10 di notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Mulai ulang kernel dan jalankan kembali sel 6, 8, 10, 12, 16, 20, 22

---

### Pemilihan Model yang Salah

**Masalah:** Notebook menampilkan gpt-oss-20b atau qwen2.5-7b, bukan qwen2.5-1.5b

**Solusi:**

1. Mulai ulang kernel notebook (menghapus status variabel lama)
2. Jalankan kembali Cell 10 (Atur Alias Model)
3. Jalankan kembali Cell 12 (Tampilkan Konfigurasi)
4. **Verifikasi:** Cell 12 seharusnya menampilkan `LLM Model: qwen2.5-1.5b`

---

### Sel Diagnostik Gagal

**Masalah:** Cell 16 menampilkan "❌ Layanan Foundry Local tidak ditemukan!"

**Solusi:**

1. Pastikan layanan sedang berjalan:
```bash
foundry server status
```

2. Uji endpoint secara manual:
```bash
curl http://localhost:<port>/v1/models
```

3. Jika curl berfungsi tetapi notebook tidak:
   - Mulai ulang kernel notebook
   - Jalankan kembali sel secara berurutan: 6, 8, 10, 12, 14, 16

4. Jika curl gagal:
   - Mulai layanan: `foundry server start`
   - Muat model: `foundry run phi-4-mini` dan `foundry run qwen2.5-1.5b`

---

### Pemeriksaan Pra-penerbangan Gagal

**Masalah:** Cell 20 menampilkan kesalahan koneksi meskipun diagnostik berhasil

**Solusi:**

1. Pastikan model sudah dimuat:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Jika ada model yang belum dimuat:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Jalankan kembali Cell 20 setelah model dimuat

---

### Perbandingan Gagal dengan Nilai None

**Masalah:** Cell 22 selesai tetapi menampilkan latensi sebagai None

**Solusi:**

1. Pastikan pemeriksaan pra-penerbangan berhasil terlebih dahulu (Cell 20)
2. Jalankan kembali Cell 22 - model mungkin perlu pemanasan pada permintaan pertama
3. Pastikan kedua model sudah dimuat: `foundry model list`

---

## Masalah Khusus Sesi 05

### Agen Menggunakan Model yang Salah

**Masalah:** Agen tidak menggunakan model yang diharapkan

**Solusi:**

Verifikasi konfigurasi:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Mulai ulang kernel jika model tidak sesuai.

---

### Konteks Memori Meluap

**Masalah:** Respons agen memburuk seiring waktu

**Solusi:** Sudah ditangani secara otomatis - agen hanya menyimpan 6 pesan terakhir di memori.

---

## Masalah Khusus Sesi 06

### Kebingungan Model CPU dan GPU

**Masalah:** Muncul kesalahan CUDA saat menggunakan konfigurasi default

**Solusi:** Konfigurasi default kini menggunakan model CPU. Jika Anda melihat kesalahan CUDA:

1. Pastikan Anda menggunakan katalog CPU default:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Mulai ulang kernel dan jalankan kembali semua sel

---

### Deteksi Intent Tidak Berfungsi

**Masalah:** Prompt diarahkan ke model yang salah

**Solusi:**

Uji deteksi intent:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Perbarui RULES jika pola perlu disesuaikan.

---

## Masalah Khusus Perangkat Keras

### GPU NVIDIA

**Periksa Status GPU:**
```bash
nvidia-smi
```

**Masalah Umum:**
- **Driver sudah usang**: Perbarui driver NVIDIA
- **Versi CUDA tidak cocok**: Instal ulang Foundry Local
- **Memori GPU terfragmentasi**: Mulai ulang sistem

### NPU Qualcomm

**Periksa Status NPU:**
```bash
foundry device info
```

**Masalah Umum:**
- **Driver NPU belum diinstal**: Instal driver NPU Qualcomm
- **Varian NPU tidak tersedia**: Gunakan varian CPU
- **Versi Windows terlalu lama**: Perbarui ke Windows 11 terbaru

### Sistem Khusus CPU

**Model yang Disarankan:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Kiat Performa:**
- Gunakan model terkecil
- Kurangi max_tokens
- Bersabarlah lebih lama saat permintaan pertama

---

## Perintah Diagnostik

### Periksa Semuanya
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

### Di Python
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

### 1. Periksa Log
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Masalah GitHub
- Cari masalah yang sudah ada: https://github.com/microsoft/Foundry-Local/issues
- Buat masalah baru dengan:
  - Pesan kesalahan (teks lengkap)
  - Keluaran dari `foundry server status`
  - Keluaran dari `foundry --version`
  - GPU/info NPU (nvidia-smi, dll.)
  - Langkah-langkah untuk mereproduksi

### 3. Dokumentasi
- **Repositori Utama**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referensi CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Pemecahan Masalah**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Daftar Periksa Perbaikan Cepat

Jika terjadi masalah, cobalah langkah-langkah ini secara berurutan:

- [ ] Pastikan layanan sedang berjalan: `foundry server status`
- [ ] Mulai ulang layanan: `foundry server stop && foundry server start`
- [ ] Pastikan model tersedia: `foundry model list | grep phi-4-mini`
- [ ] Muat model yang diperlukan: `foundry run phi-4-mini`
- [ ] Periksa memori GPU: `nvidia-smi` (jika menggunakan NVIDIA)
- [ ] Gunakan alias dasar yang mendukung CPU seperti `qwen3-0.6b`; biarkan katalog memilih variannya
- [ ] Mulai ulang kernel notebook
- [ ] Hapus keluaran notebook dan jalankan kembali semua sel
- [ ] Instal ulang SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Nyalakan ulang sistem (sebagai upaya terakhir)

---

## Kiat Pencegahan

### Praktik Terbaik

1. **Selalu periksa layanan terlebih dahulu:**
   ```bash
   foundry server status
   ```

2. **Gunakan varian CPU secara default:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Muat model terlebih dahulu sebelum menjalankan notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Biarkan layanan tetap berjalan:**
   - Jangan hentikan/lalu mulai layanan tanpa perlu
   - Biarkan berjalan di latar belakang di antara sesi

5. **Pantau sumber daya:**
   - Periksa memori GPU sebelum menjalankan
   - Tutup aplikasi GPU yang tidak diperlukan
   - Gunakan Task Manager / nvidia-smi

6. **Perbarui secara berkala:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Terakhir Diperbarui:** 8 Oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->