# Atölye Örnekleri - Hızlı Başvuru Kartı

**Son Güncelleme**: 8 Ekim 2025

---

## 🚀 Hızlı Başlangıç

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

## 📂 Örneklere Genel Bakış

| Oturum | Örnek | Amaç | Süre |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Temel sohbet + akış | ~30 sn |
| 02 | `rag_pipeline.py` | Gömme vektörleriyle RAG | ~45 sn |
| 02 | `rag_eval_ragas.py` | RAG değerlendirmesi | ~60 sn |
| 03 | `benchmark_oss_models.py` | Model kıyaslaması | ~2 dk |
| 04 | `model_compare.py` | SLM ve LLM karşılaştırması | ~45 sn |
| 05 | `agents_orchestrator.py` | Çok aracılı sistem | ~60 sn |
| 06 | `models_router.py` | Niyet yönlendirme | ~45 sn |
| 06 | `models_pipeline.py` | Çok adımlı işlem hattı | ~60 sn |

---

## 🛠️ Ortam Değişkenleri

### Gerekli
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

### Oturuma Özel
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

## ✅ Doğrulama ve Test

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

## 🐛 Sorun Giderme

### Bağlantı Hatası
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### İçe Aktarma Hatası
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Model Bulunamadı
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Yavaş Performans
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Yaygın Kalıplar

### Temel Sohbet
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### İstemciyi Alma
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Hata İşleme
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Akış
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

## 📊 Model Seçimi

| Model | Boyut | En Uygun Kullanım | Hız |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Hızlı sınıflandırma | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Hızlı kod üretimi | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Yaratıcı yazım | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Kod, yeniden düzenleme | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Genel kullanım, özetleme | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Genel kullanım, özetleme | ⚡⚡ |
| `qwen2.5-7b` | 7B | Karmaşık akıl yürütme | ⚡ |

---

## 🔗 Kaynaklar

- **SDK Belgeleri**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Hızlı Başvuru**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 İpuçları

1. **İstemcileri önbelleğe alın**: `workshop_utils` sizin için önbelleğe alır
2. **Daha küçük modeller kullanın**: Şununla başlayın: `qwen3-0.6b` test için
3. **Kullanım istatistiklerini etkinleştirin**: Şunu ayarlayın: `SHOW_USAGE=1` belirteçleri izlemek için
4. **Toplu işleme**: Birden çok istemi sırayla işleyin
5. **Düşürün max_tokens**: Hızlı yanıtlar için gecikmeyi azaltır

---

## 🎯 Örnek İş Akışları

### Her Şeyi Test Edin
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Modelleri Kıyaslayın
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG İşlem Hattı
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Çok Aracılı Sistem
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Hızlı Yardım**: Herhangi bir örneği `--help` komutuyla ... dizininden `samples` çalıştırın veya docstring'i kontrol edin:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Tüm örnekler, Foundry Local SDK en iyi uygulamalarıyla Ekim 2025'te güncellendi ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->