# Sampel Bengkel - Kad Rujukan Pantas

**Kemas Kini Terakhir**: 8 Oktober 2025

---

## 🚀 Mula Pantas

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

## 📂 Gambaran Keseluruhan Sampel

| Sesi | Sampel | Tujuan | Masa |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Sembang asas + penstriman | ~30s |
| 02 | `rag_pipeline.py` | RAG dengan embedding | ~45s |
| 02 | `rag_eval_ragas.py` | Penilaian RAG | ~60s |
| 03 | `benchmark_oss_models.py` | Penanda aras model | ~2m |
| 04 | `model_compare.py` | SLM vs LLM | ~45s |
| 05 | `agents_orchestrator.py` | Sistem berbilang ejen | ~60s |
| 06 | `models_router.py` | Penghalaan niat | ~45s |
| 06 | `models_pipeline.py` | Saluran paip berbilang langkah | ~60s |

---

## 🛠️ Pemboleh Ubah Persekitaran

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

## ✅ Pengesahan & Pengujian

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

## 🐛 Penyelesaian Masalah

### Ralat Sambungan
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Ralat Import
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Model Tidak Ditemui
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Prestasi Perlahan
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Corak Lazim

### Sembang Asas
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

### Pengendalian Ralat
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Penstriman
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

| Model | Saiz | Sesuai Untuk | Kelajuan |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Pengelasan pantas | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Penjanaan kod pantas | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Penulisan kreatif | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Kod, pemfaktoran semula | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Umum, ringkasan | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Umum, ringkasan | ⚡⚡ |
| `qwen2.5-7b` | 7B | Penaakulan kompleks | ⚡ |

---

## 🔗 Sumber

- **Dokumentasi SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Rujukan Pantas**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Petua

1. **Cache klien**: `workshop_utils` menyimpan cache untuk anda
2. **Gunakan model yang lebih kecil**: Mulakan dengan `qwen3-0.6b` untuk pengujian
3. **Dayakan statistik penggunaan**: Tetapkan `SHOW_USAGE=1` untuk menjejaki token
4. **Pemprosesan kelompok**: Proses berbilang prompt secara berjujukan
5. **Kurangkan max_tokens**: Mengurangkan kependaman untuk respons pantas

---

## 🎯 Aliran Kerja Sampel

### Uji Segala-galanya
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Tanda Aras Model
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Saluran Paip RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Sistem Berbilang Ejen
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Bantuan Pantas**: Jalankan mana-mana sampel dengan `--help` daripada `samples` direktori atau semak docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Semua sampel dikemas kini pada Oktober 2025 dengan amalan terbaik Foundry Local SDK** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->