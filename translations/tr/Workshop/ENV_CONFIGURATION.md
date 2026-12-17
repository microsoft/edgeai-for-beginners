# Ortam Yapılandırma Kılavuzu

## Genel Bakış

Workshop örnekleri, yapılandırma için ortam değişkenlerini kullanır; bunlar merkezi olarak `.env` depo kökündeki dosyada tutulur. Böylece kodu değiştirmeden kolayca özelleştirme yapılabilir.

## Hızlı Başlangıç

### 1. Ön Koşulları Doğrulayın

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Ortamı Yapılandırın

Dosyası `.env` makul varsayılanlarla zaten yapılandırılmıştır. Çoğu kullanıcının herhangi bir şeyi değiştirmesi gerekmez.

**İsteğe Bağlı**: Ayarları gözden geçirip özelleştirin:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Yapılandırmayı Uygulayın

**Python betikleri için:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Not defterleri için:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Ortam Değişkenleri Başvurusu

### Temel Yapılandırma

| Değişken | Varsayılan | Açıklama |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Örnekler için varsayılan model |
| `FOUNDRY_LOCAL_ENDPOINT` | (boş) | Mevcut OpenAI uyumlu bir hizmete bağlanma |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | İsteğe bağlı yerel SDK web hizmeti bağlama URL'si |
| `PYTHONPATH` | Workshop yolları | Python modülü arama yolu |

**Ne zaman ayarlanmalı FOUNDRY_LOCAL_ENDPOINT:**
- Uzak Foundry Local örneği
- Döngüsel olmayan ana bilgisayarlar için HTTPS kullanın; HTTP yalnızca localhost veya döngüsel bir IP adresi için kabul edilir.

**Örnek:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Oturuma Özgü Değişkenler

#### Oturum 02: RAG İşlem Hattı
| Değişken | Varsayılan | Amaç |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Gömme modeli |
| `RAG_QUESTION` | Önceden yapılandırılmış | Test sorusu |

#### Oturum 03: Kıyaslama
| Değişken | Varsayılan | Amaç |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Kıyaslanacak modeller |
| `BENCH_ROUNDS` | `3` | Model başına yineleme sayısı |
| `BENCH_PROMPT` | Önceden yapılandırılmış | Test istemi |
| `BENCH_STREAM` | `0` | İlk belirteç gecikmesini ölçme |

#### Oturum 04: Model Karşılaştırması
| Değişken | Varsayılan | Amaç |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Küçük dil modeli |
| `LLM_ALIAS` | `qwen2.5-7b` | Büyük dil modeli |
| `COMPARE_PROMPT` | Önceden yapılandırılmış | Karşılaştırma istemi |
| `COMPARE_RETRIES` | `2` | Yeniden deneme sayısı |

#### Oturum 05: Çoklu Aracı Düzenlemesi
| Değişken | Varsayılan | Amaç |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Araştırmacı aracı modeli |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Editör aracı modeli |
| `AGENT_QUESTION` | Önceden yapılandırılmış | Test sorusu |

### Güvenilirlik Yapılandırması

| Değişken | Varsayılan | Amaç |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Belirteç kullanımını yazdırma |
| `RETRY_ON_FAIL` | `1` | Yeniden deneme mantığını etkinleştirme |
| `RETRY_BACKOFF` | `1.0` | Yeniden deneme gecikmesi (saniye) |

## Yaygın Yapılandırmalar

### Geliştirme Kurulumu (Hızlı Yineleme)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Üretim Kurulumu (Kaliteye Odaklanma)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Kıyaslama Kurulumu
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Çoklu Aracı Uzmanlaşması
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Uzak Geliştirme
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Önerilen Modeller

### Kullanım Durumuna Göre

**Genel Amaçlı:**
- `phi-4-mini` - Kalite ve hız arasında dengeli

**Hızlı Yanıtlar:**
- `qwen2.5-0.5b` - Çok hızlı; sınıflandırma için iyi
- `phi-4-mini` - İyi kaliteyle hızlı

**Yüksek Kalite:**
- `qwen2.5-7b` - En iyi kalite, daha yüksek kaynak kullanımı
- `phi-4-mini` - İyi kalite, daha düşük kaynak kullanımı

**Kod Oluşturma:**
- `qwen2.5-coder-0.5b` - Kod için özelleştirilmiş
- `phi-4-mini` - Genel amaçlı kodlama

### Kullanılabilir Kaynağa Göre

**Düşük Kaynak (< 8 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Orta Düzey Kaynak (8-16 GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Yüksek Kaynak (16 GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Gelişmiş Yapılandırma

### Özel Uç Noktalar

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

### Sıcaklık ve Örnekleme (Kodda Geçersiz Kılma)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI Hibrit Kurulumu

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure bulut örnekleri, genel kullanıma sunulmuş Foundry Models v1 API'sini kullanır:
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; tarihli bir `api-version` ayarı gerekmez.
Bkz. [v1 API yaşam döngüsü](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Sorun Giderme

### Ortam Değişkenleri Yüklenmedi

**Belirtiler:**
- Betikler yanlış modelleri kullanıyor
- Bağlantı hataları
- Değişkenler tanınmıyor

**Çözümler:**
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

### Hizmet Bağlantısı Sorunları

**Belirtiler:**
- "Bağlantı reddedildi" hataları
- "Hizmet kullanılamıyor"
- Zaman aşımı hataları

**Çözümler:**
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

### Model Bulunamadı

**Belirtiler:**
- "Model bulunamadı" hataları
- "Diğer ad tanınmadı"

**Çözümler:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### İçe Aktarma Hataları

**Belirtiler:**
- "Modül bulunamadı" hataları

**Çözümler:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Yapılandırmayı Test Etme

### Ortam Yüklemesini Doğrulama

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

### Foundry Local Bağlantısını Test Etme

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

## Güvenlik İçin En İyi Uygulamalar

### 1. Gizli Bilgileri Asla Depoya Ekleme

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Ayrı .env Dosyaları Kullanın

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. API Anahtarlarını Yenileyin

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Ortama Özgü Yapılandırma Kullanın

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK Belgeleri

- **Ana Depo**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API Belgeleri**: En güncel bilgiler için SDK deposunu kontrol edin

## Ek Kaynaklar

- `QUICK_START.md` - Başlangıç kılavuzu
- `Workshop/samples/*/README.md` - Örneğe özgü kılavuzlar

---

**Son Güncelleme**: 2025-01-08  
**Sürüm**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->