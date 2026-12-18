# Panduan Konfigurasi Persekitaran

## Gambaran Keseluruhan

Sampel Workshop menggunakan pemboleh ubah persekitaran untuk konfigurasi, yang dipusatkan dalam `.env` fail di akar repositori. Ini membolehkan penyesuaian dengan mudah tanpa mengubah kod.

## Mula Pantas

### 1. Sahkan Prasyarat

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Konfigurasikan Persekitaran

Fail `.env` telah dikonfigurasikan dengan tetapan lalai yang sesuai. Kebanyakan pengguna tidak perlu mengubah apa-apa.

**Pilihan**: Semak dan sesuaikan tetapan:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Gunakan Konfigurasi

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

## Rujukan Pemboleh Ubah Persekitaran

### Konfigurasi Teras

| Pemboleh ubah | Lalai | Perihalan |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Model lalai untuk sampel |
| `FOUNDRY_LOCAL_ENDPOINT` | (kosong) | Sambungkan kepada perkhidmatan serasi OpenAI sedia ada |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL ikatan perkhidmatan web SDK setempat pilihan |
| `PYTHONPATH` | Laluan Workshop | Laluan carian modul Python |

**Bila perlu ditetapkan FOUNDRY_LOCAL_ENDPOINT:**
- Instance Foundry Local jauh
- Gunakan HTTPS untuk hos bukan gelung balik; HTTP hanya diterima untuk localhost atau alamat IP gelung balik.

**Contoh:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Pemboleh Ubah Khusus Sesi

#### Sesi 02: Saluran Paip RAG
| Pemboleh ubah | Lalai | Tujuan |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model pembenaman |
| `RAG_QUESTION` | Dikonfigurasikan terlebih dahulu | Soalan ujian |

#### Sesi 03: Penandaarasan
| Pemboleh ubah | Lalai | Tujuan |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Model untuk ditanda aras |
| `BENCH_ROUNDS` | `3` | Lelaran bagi setiap model |
| `BENCH_PROMPT` | Dikonfigurasikan terlebih dahulu | Gesaan ujian |
| `BENCH_STREAM` | `0` | Ukur kependaman token pertama |

#### Sesi 04: Perbandingan Model
| Pemboleh ubah | Lalai | Tujuan |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Model bahasa kecil |
| `LLM_ALIAS` | `qwen2.5-7b` | Model bahasa besar |
| `COMPARE_PROMPT` | Dikonfigurasikan terlebih dahulu | Gesaan perbandingan |
| `COMPARE_RETRIES` | `2` | Percubaan semula |

#### Sesi 05: Orkestrasi Berbilang Ejen
| Pemboleh ubah | Lalai | Tujuan |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model ejen penyelidik |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Model ejen penyunting |
| `AGENT_QUESTION` | Dikonfigurasikan terlebih dahulu | Soalan ujian |

### Konfigurasi Kebolehpercayaan

| Pemboleh ubah | Lalai | Tujuan |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Cetak penggunaan token |
| `RETRY_ON_FAIL` | `1` | Dayakan logik percubaan semula |
| `RETRY_BACKOFF` | `1.0` | Tempoh kelewatan percubaan semula (saat) |

## Konfigurasi Lazim

### Persediaan Pembangunan (Lelaran Pantas)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Persediaan Pengeluaran (Fokus pada Kualiti)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Persediaan Penandaarasan
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Pengkhususan Berbilang Ejen
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Pembangunan Jauh
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Model yang Disyorkan

### Mengikut Kes Penggunaan

**Kegunaan Umum:**
- `phi-4-mini` - Kualiti dan kelajuan yang seimbang

**Respons Pantas:**
- `qwen2.5-0.5b` - Sangat pantas, sesuai untuk pengelasan
- `phi-4-mini` - Pantas dengan kualiti yang baik

**Kualiti Tinggi:**
- `qwen2.5-7b` - Kualiti terbaik, penggunaan sumber lebih tinggi
- `phi-4-mini` - Kualiti baik, penggunaan sumber lebih rendah

**Penjanaan Kod:**
- `qwen2.5-coder-0.5b` - Dikhususkan untuk kod
- `phi-4-mini` - Pengekodan kegunaan umum

### Mengikut Ketersediaan Sumber

**Sumber Rendah (< RAM 8GB):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Sumber Sederhana (RAM 8-16GB):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Sumber Tinggi (RAM 16GB+):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Konfigurasi Lanjutan

### Titik Akhir Tersuai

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

### Suhu dan Persampelan (Gantikan dalam Kod)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Persediaan Hibrid Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Sampel awan Azure menggunakan API Foundry Models v1 yang tersedia secara umum pada
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; tiada tetapan `api-version` bertarikh diperlukan.
Lihat [kitar hayat API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Penyelesaian Masalah

### Pemboleh Ubah Persekitaran Tidak Dimuatkan

**Gejala:**
- Skrip menggunakan model yang salah
- Ralat sambungan
- Pemboleh ubah tidak dikenali

**Penyelesaian:**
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

### Masalah Sambungan Perkhidmatan

**Gejala:**
- Ralat "Connection refused"
- "Service not available"
- Ralat tamat masa

**Penyelesaian:**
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

### Model Tidak Ditemui

**Gejala:**
- Ralat "Model not found"
- "Alias not recognized"

**Penyelesaian:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Ralat Import

**Gejala:**
- Ralat "Module not found"

**Penyelesaian:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Menguji Konfigurasi

### Sahkan Pemuatan Persekitaran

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

### Uji Sambungan Foundry Local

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

## Amalan Terbaik Keselamatan

### 1. Jangan Sekali-kali Komit Rahsia

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Gunakan Fail .env Berasingan

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Putar Kunci API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Gunakan Konfigurasi Khusus Persekitaran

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
- **Dokumentasi API**: Semak repositori SDK untuk mendapatkan maklumat terkini

## Sumber Tambahan

- `QUICK_START.md` - Panduan untuk bermula
- `Workshop/samples/*/README.md` - Panduan khusus sampel

---

**Kemas Kini Terakhir**: 2025-01-08  
**Versi**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->