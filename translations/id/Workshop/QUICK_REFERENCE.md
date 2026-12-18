# Contoh Workshop - Kartu Referensi Cepat

**Terakhir Diperbarui**: 8 Oktober 2025

---

## 🚀 Mulai Cepat

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Ikhtisar Contoh

| Sesi | Contoh | Tujuan | Durasi |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Chat dasar + streaming | ~30 dtk |
| 02 | `rag_pipeline.py` | RAG dengan embedding | ~45 dtk |
| 02 | `rag_eval_ragas.py` | Evaluasi RAG | ~60 dtk |
| 03 | `benchmark_oss_models.py` | Tolok ukur model | ~2 mnt |
| 04 | `model_compare.py` | SLM vs LLM | ~45 dtk |
| 05 | `agents_orchestrator.py` | Sistem multi-agen | ~60 dtk |
| 06 | `models_router.py` | Perutean intent | ~45 dtk |
| 06 | `models_pipeline.py` | Pipeline multi-langkah | ~60 dtk |

---

## 🛠️ Variabel Lingkungan

### Penting
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Khusus Sesi
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Validasi & Pengujian

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Pemecahan Masalah

### Kesalahan Koneksi
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Kesalahan Impor
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Model Tidak Ditemukan
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Performa Lambat
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Pola Umum

### Chat Dasar
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Dapatkan Klien
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Penanganan Kesalahan
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streaming
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Pemilihan Model

| Model | Ukuran | Terbaik Untuk | Kecepatan |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Klasifikasi cepat | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Pembuatan kode cepat | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Penulisan kreatif | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Kode, pemfaktoran ulang | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Umum, ringkasan | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Umum, ringkasan | ⚡⚡ |
| `qwen2.5-7b` | 7B | Penalaran kompleks | ⚡ |

---

## 🔗 Sumber Daya

- **Dokumentasi SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referensi Cepat**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Tips

1. **Simpan klien dalam cache**: `workshop_utils` menyimpannya dalam cache untuk Anda
2. **Gunakan model yang lebih kecil**: Mulailah dengan `qwen3-0.6b` untuk pengujian
3. **Aktifkan statistik penggunaan**: Atur `SHOW_USAGE=1` untuk melacak token
4. **Pemrosesan batch**: Proses beberapa prompt secara berurutan
5. **Turunkan max_tokens**: Mengurangi latensi untuk respons cepat

---

## 🎯 Alur Kerja Contoh

### Uji Semuanya
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Tolok Ukur Model
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Pipeline RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Sistem Multi-Agen
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Bantuan Cepat**: Jalankan contoh apa pun dengan `--help` dari `samples` direktori atau periksa docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Semua contoh diperbarui pada Oktober 2025 dengan praktik terbaik Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->