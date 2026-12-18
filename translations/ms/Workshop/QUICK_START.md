# Panduan Mula Pantas Bengkel

## Prasyarat

### 1. Pasang Foundry Local

Ikuti panduan pemasangan rasmi:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Pasang Kebergantungan Python

Dari direktori Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Menjalankan Contoh Workshop

### Sesi 01: Sembang Asas

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Pemboleh Ubah Persekitaran:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sesi 02: Saluran Paip RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Pemboleh Ubah Persekitaran:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sesi 02: Penilaian RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Nota**: Memerlukan kebergantungan tambahan yang dipasang menggunakan `requirements.txt`

### Sesi 03: Penanda Aras

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Pemboleh Ubah Persekitaran:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Output**: JSON dengan metrik latensi, daya pemprosesan dan token pertama

### Sesi 04: Perbandingan Model

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Pemboleh Ubah Persekitaran:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sesi 05: Orkestrasi Berbilang Ejen

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Pemboleh Ubah Persekitaran:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sesi 06: Penghala Model

```bash
cd Workshop/samples
python -m session06.models_router
```

**Menguji logik penghalaan** dengan berbilang niat (kod, ringkasan, pengelasan)

### Sesi 06: Saluran Paip

```bash
python -m session06.models_pipeline
```

**Saluran paip berbilang langkah yang kompleks** dengan perancangan, pelaksanaan dan pemurnian

## Skrip

### Eksport Laporan Penanda Aras

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Output**: Jadual Markdown + metrik JSON

### Corak CLI Lint Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Tujuan**: Mengesan corak CLI yang tidak lagi disyorkan dalam dokumentasi

## Pengujian

### Ujian Asas

```bash
cd Workshop
python -m tests.smoke
```

**Menguji**: Fungsi asas bagi contoh utama

## Penyelesaian Masalah

### Perkhidmatan Tidak Berjalan

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Ralat Import Modul

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Ralat Sambungan

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model Tidak Ditemui

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Rujukan Pemboleh Ubah Persekitaran

### Konfigurasi Teras
| Pemboleh ubah | Lalai | Perihalan |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Berbeza-beza | Alias model yang hendak digunakan |
| `FOUNDRY_LOCAL_ENDPOINT` | (kosong) | Sambung ke perkhidmatan serasi OpenAI yang sedia ada |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL pengikatan perkhidmatan SDK setempat (pilihan) |
| `SHOW_USAGE` | `0` | Paparkan statistik penggunaan token |
| `RETRY_ON_FAIL` | `1` | Dayakan logik percubaan semula |
| `RETRY_BACKOFF` | `1.0` | Kelewatan awal percubaan semula (saat) |

### Khusus Sesi
| Pemboleh ubah | Lalai | Perihalan |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model pembenaman |
| `RAG_QUESTION` | Lihat contoh | Soalan ujian RAG |
| `BENCH_MODELS` | Berbeza-beza | Model dipisahkan koma |
| `BENCH_ROUNDS` | `3` | Ulangan penanda aras |
| `BENCH_PROMPT` | Lihat contoh | Prompt penanda aras |
| `BENCH_STREAM` | `0` | Ukur latensi token pertama |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model ejen utama |
| `AGENT_MODEL_EDITOR` | Utama | Model ejen editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Model bahasa kecil |
| `LLM_ALIAS` | `qwen2.5-7b` | Model bahasa besar |
| `COMPARE_PROMPT` | Lihat contoh | Prompt perbandingan |

## Model yang Disyorkan

### Pembangunan & Pengujian
- **qwen3-0.6b** - Titik permulaan kecil yang mampu dijalankan pada CPU
- **phi-4-mini** - Keseimbangan kualiti dan kelajuan
- **qwen2.5-0.5b** - Sangat pantas untuk pengelasan
- **qwen3-1.7b** - Pilihan Qwen 3 yang lebih besar

### Senario Pengeluaran
- **phi-4-mini** - Tujuan umum
- **qwen2.5-coder-0.5b** - Penjanaan kod
- **qwen2.5-7b** - Respons berkualiti tinggi

## Dokumentasi SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Dapatkan Bantuan

1. Semak status perkhidmatan: `foundry server status`
2. Lihat log: Semak log perkhidmatan Foundry Local
3. Semak dokumentasi SDK: https://github.com/microsoft/Foundry-Local
4. Semak kod contoh: Semua contoh mempunyai docstring terperinci

## Langkah Seterusnya

1. Lengkapkan semua sesi bengkel mengikut turutan
2. Cuba model yang berbeza
3. Ubah suai contoh mengikut kes penggunaan anda

---

**Kemas Kini Terakhir**: 2025-01-08  
**Versi Workshop**: Terkini  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->