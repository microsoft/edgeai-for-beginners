# Atölye Hızlı Başlangıç Kılavuzu

## Ön koşullar

### 1. Foundry Local'ı yükleyin

Resmî kurulum kılavuzunu izleyin:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python Bağımlılıklarını Yükleyin

Atölye dizininden:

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

## Atölye Örneklerini Çalıştırma

### Oturum 01: Temel Sohbet

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Ortam Değişkenleri:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Oturum 02: RAG İşlem Hattı

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Ortam Değişkenleri:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Oturum 02: RAG Değerlendirmesi (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Not**: Şu komut aracılığıyla ek bağımlılıkların yüklenmesini gerektirir `requirements.txt`

### Oturum 03: Kıyaslama

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Ortam Değişkenleri:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Çıktı**: gecikme, aktarım hızı ve ilk belirteç ölçümlerini içeren JSON

### Oturum 04: Model Karşılaştırması

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Ortam Değişkenleri:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Oturum 05: Çoklu Aracı Düzenleme

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Ortam Değişkenleri:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Oturum 06: Model Yönlendiricisi

```bash
cd Workshop/samples
python -m session06.models_router
```

**Yönlendirme mantığını test eder** birden fazla amaçla (kod, özetleme, sınıflandırma)

### Oturum 06: İşlem Hattı

```bash
python -m session06.models_pipeline
```

**Karmaşık, çok adımlı işlem hattı** planlama, yürütme ve iyileştirme içeren

## Betikler

### Kıyaslama Raporunu Dışa Aktarma

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Çıktı**: Markdown tablosu + JSON ölçümleri

### Markdown CLI Kalıplarını Lint Etme

```bash
python lint_markdown_cli.py --verbose
```

**Amaç**: Belgelerde kullanımdan kaldırılmış CLI kalıplarını tespit etme

## Test

### Duman Testleri

```bash
cd Workshop
python -m tests.smoke
```

**Testler**: Önemli örneklerin temel işlevleri

## Sorun Giderme

### Hizmet Çalışmıyor

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Modül İçe Aktarma Hataları

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Bağlantı Hataları

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model Bulunamadı

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Ortam Değişkenleri Başvurusu

### Temel Yapılandırma
| Değişken | Varsayılan | Açıklama |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Değişebilir | Kullanılacak model takma adı |
| `FOUNDRY_LOCAL_ENDPOINT` | (boş) | Mevcut OpenAI uyumlu bir hizmete bağlanma |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | İsteğe bağlı yerel SDK hizmeti bağlama URL'si |
| `SHOW_USAGE` | `0` | Belirteç kullanım istatistiklerini gösterme |
| `RETRY_ON_FAIL` | `1` | Yeniden deneme mantığını etkinleştirme |
| `RETRY_BACKOFF` | `1.0` | İlk yeniden deneme gecikmesi (saniye) |

### Oturuma Özel
| Değişken | Varsayılan | Açıklama |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Gömme modeli |
| `RAG_QUESTION` | Örneğe bakın | RAG test sorusu |
| `BENCH_MODELS` | Değişebilir | Virgülle ayrılmış modeller |
| `BENCH_ROUNDS` | `3` | Kıyaslama yinelemeleri |
| `BENCH_PROMPT` | Örneğe bakın | Kıyaslama istemi |
| `BENCH_STREAM` | `0` | İlk belirteç gecikmesini ölçme |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Birincil aracı modeli |
| `AGENT_MODEL_EDITOR` | Birincil | Düzenleyici aracı modeli |
| `SLM_ALIAS` | `qwen3-0.6b` | Küçük dil modeli |
| `LLM_ALIAS` | `qwen2.5-7b` | Büyük dil modeli |
| `COMPARE_PROMPT` | Örneğe bakın | Karşılaştırma istemi |

## Önerilen Modeller

### Geliştirme ve Test
- **qwen3-0.6b** - CPU'da çalışabilen küçük bir başlangıç seçeneği
- **phi-4-mini** - Dengeli kalite ve hız
- **qwen2.5-0.5b** - Sınıflandırma için çok hızlı
- **qwen3-1.7b** - Daha büyük bir Qwen 3 seçeneği

### Üretim Senaryoları
- **phi-4-mini** - Genel amaçlı
- **qwen2.5-coder-0.5b** - Kod üretimi
- **qwen2.5-7b** - Yüksek kaliteli yanıtlar

## SDK Belgeleri

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Yardım Alma

1. Hizmet durumunu kontrol edin: `foundry server status`
2. Günlükleri görüntüleyin: Foundry Local hizmet günlüklerini kontrol edin
3. SDK belgelerini kontrol edin: https://github.com/microsoft/Foundry-Local
4. Örnek kodu inceleyin: Tüm örneklerde ayrıntılı docstring'ler bulunur

## Sonraki Adımlar

1. Tüm atölye oturumlarını sırayla tamamlayın
2. Farklı modellerle denemeler yapın
3. Örnekleri kullanım senaryolarınıza göre değiştirin

---

**Son Güncelleme**: 2025-01-08  
**Atölye Sürümü**: En son  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->