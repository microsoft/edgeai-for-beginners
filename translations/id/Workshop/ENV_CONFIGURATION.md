# Panduan Konfigurasi Lingkungan

## Ringkasan

Sampel Workshop menggunakan variabel lingkungan untuk konfigurasi, yang dipusatkan di `.env` file di akar repositori. Ini memungkinkan penyesuaian dengan mudah tanpa mengubah kode.

## Mulai Cepat

### 1. Verifikasi Prasyarat

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Konfigurasikan Lingkungan

File `.env` sudah dikonfigurasi dengan nilai bawaan yang sesuai. Sebagian besar pengguna tidak perlu mengubah apa pun.

**Opsional**: Tinjau dan sesuaikan pengaturan:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Terapkan Konfigurasi

**Untuk Skrip Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Untuk Notebook:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referensi Variabel Lingkungan

### Konfigurasi Inti

| Variabel | Nilai Bawaan | Deskripsi |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Model bawaan untuk sampel |
| `FOUNDRY_LOCAL_ENDPOINT` | (kosong) | Terhubung ke layanan yang kompatibel dengan OpenAI yang sudah ada |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL pengikatan layanan web SDK lokal opsional |
| `PYTHONPATH` | Jalur Workshop | Jalur pencarian modul Python |

**Kapan harus diatur FOUNDRY_LOCAL_ENDPOINT:**
- Instans Foundry Local jarak jauh
- Gunakan HTTPS untuk host non-loopback; HTTP hanya diterima untuk localhost atau IP loopback.

**Contoh:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Variabel Khusus Sesi

#### Sesi 02: Pipeline RAG
| Variabel | Nilai Bawaan | Tujuan |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model embedding |
| `RAG_QUESTION` | Sudah dikonfigurasi sebelumnya | Pertanyaan pengujian |

#### Sesi 03: Benchmarking
| Variabel | Nilai Bawaan | Tujuan |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Model yang akan di-benchmark |
| `BENCH_ROUNDS` | `3` | Iterasi per model |
| `BENCH_PROMPT` | Sudah dikonfigurasi sebelumnya | Prompt pengujian |
| `BENCH_STREAM` | `0` | Ukur latensi token pertama |

#### Sesi 04: Perbandingan Model
| Variabel | Nilai Bawaan | Tujuan |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Model bahasa kecil |
| `LLM_ALIAS` | `qwen2.5-7b` | Model bahasa besar |
| `COMPARE_PROMPT` | Sudah dikonfigurasi sebelumnya | Prompt perbandingan |
| `COMPARE_RETRIES` | `2` | Upaya percobaan ulang |

#### Sesi 05: Orkestrasi Multi-Agen
| Variabel | Nilai Bawaan | Tujuan |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model agen peneliti |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model agen editor |
| `AGENT_QUESTION` | Sudah dikonfigurasi sebelumnya | Pertanyaan pengujian |

### Konfigurasi Keandalan

| Variabel | Nilai Bawaan | Tujuan |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Cetak penggunaan token |
| `RETRY_ON_FAIL` | `1` | Aktifkan logika percobaan ulang |
| `RETRY_BACKOFF` | `1.0` | Jeda percobaan ulang (detik) |

## Konfigurasi Umum

### Pengaturan Pengembangan (Iterasi Cepat)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Pengaturan Produksi (Fokus pada Kualitas)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Pengaturan Benchmarking
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Spesialisasi Multi-Agen
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Pengembangan Jarak Jauh
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Model yang Direkomendasikan

### Berdasarkan Kasus Penggunaan

**Penggunaan Umum:**
- `phi-4-mini` - Kualitas dan kecepatan seimbang

**Respons Cepat:**
- `qwen2.5-0.5b` - Sangat cepat, bagus untuk klasifikasi
- `phi-4-mini` - Cepat dengan kualitas bagus

**Kualitas Tinggi:**
- `qwen2.5-7b` - Kualitas terbaik, penggunaan sumber daya lebih tinggi
- `phi-4-mini` - Kualitas bagus, kebutuhan sumber daya lebih rendah

**Pembuatan Kode:**
- `qwen2.5-coder-0.5b` - Dikhususkan untuk kode
- `phi-4-mini` - Pengodean untuk penggunaan umum

### Berdasarkan Ketersediaan Sumber Daya

**Sumber Daya Rendah (< RAM 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Sumber Daya Menengah (RAM 8–16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Sumber Daya Tinggi (RAM 16GB+):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Konfigurasi Lanjutan

### Endpoint Kustom

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperatur & Pengambilan Sampel (Ganti di Kode)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Pengaturan Hibrida Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Sampel cloud Azure menggunakan API Foundry Models v1 yang tersedia secara umum di
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; tidak diperlukan `api-version` pengaturan bertanggal.
Lihat [siklus hidup API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Pemecahan Masalah

### Variabel Lingkungan Tidak Dimuat

**Gejala:**
- Skrip menggunakan model yang salah
- Kesalahan koneksi
- Variabel tidak dikenali

**Solusi:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Masalah Koneksi Layanan

**Gejala:**
- Kesalahan "Connection refused"
- "Layanan tidak tersedia"
- Kesalahan waktu habis

**Solusi:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model Tidak Ditemukan

**Gejala:**
- Kesalahan "Model not found"
- "Alias tidak dikenali"

**Solusi:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Kesalahan Impor

**Gejala:**
- Kesalahan "Module not found"

**Solusi:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Menguji Konfigurasi

### Verifikasi Pemuatan Lingkungan

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Uji Koneksi Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Praktik Terbaik Keamanan

### 1. Jangan Pernah Meng-commit Rahasia

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Gunakan File .env Terpisah

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Rotasi Kunci API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Gunakan Konfigurasi Khusus Lingkungan

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Dokumentasi SDK

- **Repositori Utama**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Dokumentasi API**: Periksa repositori SDK untuk versi terbaru

## Sumber Daya Tambahan

- `QUICK_START.md` - Panduan memulai
- `Workshop/samples/*/README.md` - Panduan khusus sampel

---

**Terakhir Diperbarui**: 2025-01-08  
**Versi**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->