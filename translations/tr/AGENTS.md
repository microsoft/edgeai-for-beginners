# AGENTS.md

> **EdgeAI for Beginners'a Katkıda Bulunmaya Yönelik Geliştirici Kılavuzu**
> 
> Bu belge, bu depoyla çalışan geliştiriciler, yapay zekâ ajanları ve katkıda bulunanlar için kapsamlı bilgiler sunar. Kurulum, geliştirme iş akışları, test ve en iyi uygulamaları kapsar.
> 
> **Son Güncelleme**: 12 Aralık 2026 | **Belge Sürümü**: 3.1

## İçindekiler

- [Projeye Genel Bakış](#project-overview)
- [Depo Yapısı](#repository-structure)
- [Ön Koşullar](#prerequisites)
- [Kurulum Komutları](#setup-commands)
- [Geliştirme İş Akışı](#development-workflow)
- [Test Talimatları](#testing-instructions)
- [Kod Stili Kuralları](#code-style-guidelines)
- [Pull Request Kuralları](#pull-request-guidelines)
- [Çeviri Sistemi](#translation-system)
- [Foundry Local Entegrasyonu](#foundry-local-integration)
- [Derleme ve Dağıtım](#build-and-deployment)
- [Yaygın Sorunlar ve Sorun Giderme](#common-issues-and-troubleshooting)
- [Ek Kaynaklar](#additional-resources)
- [Projeye Özgü Notlar](#project-specific-notes)
- [Yardım Alma](#getting-help)

## Projeye Genel Bakış

EdgeAI for Beginners, Small Language Models ile uç yapay zekâ geliştirmeyi öğreten kapsamlı bir eğitim deposudur (SLM'ler). Kurs; EdgeAI temellerini, model dağıtımını, optimizasyon tekniklerini ve Microsoft Foundry Local ile çeşitli yapay zekâ çerçevelerini kullanarak üretime hazır uygulamaları kapsar.

**Temel Teknolojiler:**
- Genel örnekler için Python 3.8+; Foundry Local SDK örnekleri için Python 3.11+
- .NET C# (Yapay Zekâ/ML Örnekleri)
- JavaScript/Electron ile Node.js (masaüstü uygulamaları için)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Yapay Zekâ Çerçeveleri: LangChain, Semantic Kernel, Chainlit
- Model Optimizasyonu: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Depo Türü:** 8 modül ve 10 kapsamlı örnek uygulama içeren eğitim içerikleri deposu

**Mimari:** Uç yapay zekâ dağıtım kalıplarını gösteren uygulamalı örneklerden oluşan çok modüllü öğrenme yolu

## Depo Yapısı

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Ön Koşullar

### Gerekli Araçlar

- **Python 3.11+** - Foundry Local SDK 2.5.0 örnekleri için; diğer örneklerin farklı gereksinimleri olabilir
- **Node.js 16+** - Electron örnek uygulaması için
- **Git** - Sürüm denetimi için
- **Microsoft Foundry Local** - Yapay zekâ modellerini yerel olarak çalıştırmak için

### Önerilen Araçlar

- **Visual Studio Code** - Python, Jupyter ve Pylance eklentileriyle
- **Windows Terminal** - Daha iyi bir komut satırı deneyimi için (Windows kullanıcıları)
- **Docker** - Kapsayıcılı geliştirme için (isteğe bağlı)

### Sistem Gereksinimleri

- **RAM**: En az 8 GB; çok modelli senaryolar için 16 GB veya üzeri önerilir
- **Depolama**: Modeller ve bağımlılıklar için 10 GB veya üzeri boş alan
- **İşletim Sistemi**: Windows 10/11, macOS 11+ veya Linux (Ubuntu 20.04+)
- **Donanım**: AVX2 destekli CPU; GPU (CUDA, Qualcomm NPU) isteğe bağlı ancak önerilir

### Bilgi Ön Koşulları

- Python programlamanın temel düzeyde anlaşılması
- Komut satırı arayüzlerine aşinalık
- Yapay zekâ/ML kavramlarının anlaşılması (örnek geliştirme için)
- Git iş akışları ve pull request süreçleri

## Kurulum Komutları

### Depo Kurulumu

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python Örneklerinin Kurulumu (Module08 ve Workshop örnekleri)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js Örneklerinin Kurulumu (Örnek 08 - Windows Sohbet Uygulaması)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local Kurulumu

Örnekleri çalıştırmak için Foundry Local gereklidir. Resmî depodan indirip yükleyin:

**Yükleme:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Elle**: Şuradan indirin: [sürümler sayfası](https://github.com/microsoft/Foundry-Local/releases)

**Hızlı Başlangıç:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Not**: Foundry Local, donanımınız için en uygun model varyantını otomatik olarak seçer (CUDA GPU, Qualcomm NPU veya CPU).

### GA Durumu ve API Rehberi

- Microsoft, Foundry Local'ın genel kullanıma sunulduğunu duyurdu; ancak her SDK veya aracın yaşam döngüsünün aynı olduğunu varsaymayın. 2026-12-13 itibarıyla en son Python paketi `foundry-local-sdk` 2.5.0, PyPI'da Alpha olarak sınıflandırılmıştır; önceki 1.2.4 paketi de Alpha olarak sınıflandırılmıştır. Bu örneklerde sabitlenmiş 2.5.0 paketini kullanın; ancak resmî paket meta verileri bir GA sürümü belirtinceye kadar Python API'sini Alpha olarak tanımlayın.
- Foundry Local CLI, Microsoft Learn'de Preview aşamasındadır. En son CLI sürümü `cli-preview-0.14.0`; CLI talimatlarını GA değil, Preview olarak tanımlayın.
- Kursun Azure bulut örnekleri, genel kullanıma sunulmuş Microsoft Foundry Models v1 OpenAI uyumlu API'sini kullanır. Temel URL'yi şu değere ayarlayın: `<resource-endpoint>/openai/v1/`; tarih içeren bir `api-version` parametresi eklemeyin. Kurs şu anda `azure-ai-projects`kullanmıyor; bu nedenle kullanılmayan bir bağımlılık olarak eklemeyin.
- Kurs ortamlarında OpenAI Python istemcisi için gereken en düşük sürüm `3.68.0`. Bu en düşük sürümü requirements dosyaları ve not defteri yükleme hücreleri arasında tutarlı tutun.

Resmî durum referansları:

- [Foundry Local GA duyurusu](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI'da Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI başvurusu](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API yaşam döngüsü](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI'da OpenAI Python SDK](https://pypi.org/project/openai/)

## Geliştirme İş Akışı

### İçerik Geliştirme

Bu depo ağırlıklı olarak **Markdown eğitim içerikleri**. Değişiklik yaparken:

1. Düzenleyin: `.md` ilgili modül dizinlerindeki dosyaları
2. Mevcut biçimlendirme kalıplarını izleyin
3. Kod örneklerinin doğru ve test edilmiş olduğundan emin olun
4. Gerekirse karşılık gelen çevrilmiş içeriği güncelleyin (veya bu işi otomasyona bırakın)

### Örnek Uygulama Geliştirme

Module08 Python örnekleri için (01-07 ve 09-10 numaralı örnekler):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python örnekleri için:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron örneği için (08 numaralı örnek):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Örnek Uygulamaları Test Etme

Python örneklerinin otomatik testleri yoktur, ancak çalıştırılarak doğrulanabilir:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron örneğinin test altyapısı vardır:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Test Talimatları

### İçerik Doğrulama

Depoda otomatik çeviri iş akışları kullanılır. Çeviriler için elle test gerekmez.

**İçerik değişiklikleri için elle doğrulama:**
1. Önizleyerek Markdown'ın görüntülenişini inceleyin: `.md` dosyaları
2. Tüm bağlantıların geçerli hedeflere yöneldiğini doğrulayın
3. Belgelere eklenen tüm kod parçacıklarını test edin
4. Görsellerin doğru yüklendiğini kontrol edin

### Örnek Uygulama Testi

**Module08/örnekleri/08 (Electron uygulaması) kapsamlı testlere sahiptir:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python örnekleri elle test edilmelidir:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Kod Stili Kuralları

### Markdown İçeriği

- Başlık hiyerarşisinde tutarlılık sağlayın (# başlık için, ## ana bölümler için, ### alt bölümler için)
- Dil belirteçleri içeren kod blokları kullanın: ```python, ```bash, ```javascript
- Tablolar, listeler ve vurgular için mevcut biçimlendirmeyi izleyin
- Satırların okunabilir olmasını sağlayın (hedef olarak ~80-100 karakteri alın; ancak bu kesin bir sınır değildir)
- Dahili başvurular için göreli bağlantılar kullanın

### Python Kod Stili

- PEP 8 kurallarını izleyin
- Uygun yerlerde tür ipuçları kullanın
- İşlevler ve sınıflar için docstring ekleyin
- Anlamlı değişken adları kullanın
- İşlevleri amaca odaklı ve kısa tutun

### JavaScript/Node.js Kod Stili

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Temel kurallar:**
- Örnek 08'de ESLint yapılandırması sağlanmıştır
- Kod biçimlendirmesi için Prettier
- Modern ES6+ söz dizimini kullanın
- Kod tabanındaki mevcut kalıpları izleyin

## Pull Request Kuralları

### Katkı İş Akışı

1. **Depoyu çatallayın** ve buradan yeni bir dal oluşturun: `main`
2. **Değişikliklerinizi yapın** kod stili kurallarını izleyerek
3. **Kapsamlı test edin** yukarıdaki test talimatlarını kullanarak
4. **Açık mesajlarla commit oluşturun** Conventional Commits biçimini izleyerek
5. **Çatalladığınız depoya gönderin** ve bir pull request oluşturun
6. **Geri bildirimlere yanıt verin** inceleme sırasında bakım sorumlularından gelen

### Dal Adlandırma Kuralı

- `feature/<module>-<description>` - Yeni özellikler veya içerikler için
- `fix/<module>-<description>` - Hata düzeltmeleri için
- `docs/<description>` - Belge iyileştirmeleri için
- `refactor/<description>` - Kod yeniden düzenlemeleri için

### Commit Mesajı Biçimi

Şunu izleyin: [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Örnekler:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Başlık Biçimi
```
[ModuleXX] Brief description of change
```
veya
```
[Module08/samples/XX] Description for sample changes
```

### Davranış Kuralları

Tüm katkıda bulunanlar şu kurallara uymalıdır: [Microsoft Açık Kaynak Davranış Kuralları](https://opensource.microsoft.com/codeofconduct/). Lütfen katkıda bulunmadan önce [CODE_OF_CONDUCT.md dosyasını](CODE_OF_CONDUCT.md) inceleyin.

### Göndermeden Önce

**İçerik değişiklikleri için:**
- Değiştirilen tüm Markdown dosyalarını önizleyin
- Bağlantıların ve görsellerin çalıştığını doğrulayın
- Yazım ve dil bilgisi hatalarını kontrol edin

**Örnek kod değişiklikleri için (Module08/örnekleri/08):**
```bash
npm run lint
npm test
```

**Python örneklerindeki değişiklikler için:**
- Örneğin başarıyla çalıştığını test edin
- Hata işlemenin çalıştığını doğrulayın
- Foundry Local ile uyumluluğu kontrol edin

### İnceleme Süreci

- Eğitim içeriği değişiklikleri doğruluk ve açıklık açısından incelenir
- Kod örnekleri işlevsellik açısından test edilir
- Çeviri güncellemeleri GitHub Actions tarafından otomatik olarak işlenir

## Çeviri Sistemi

**ÖNEMLİ:** Bu depoda GitHub Actions aracılığıyla otomatik çeviri kullanılır.

- Çeviriler şu konumdadır: `/translations/` dizini (50'den fazla dil)
- Şu iş akışı aracılığıyla otomatikleştirilir: `co-op-translator.yml` iş akışı
- **Çeviri dosyalarını ELLE düzenlemeyin** - üzerine yazılacaklardır
- Yalnızca kök ve modül dizinlerindeki İngilizce kaynak dosyaları düzenleyin
- Çeviriler, şu dala gönderim yapıldığında otomatik olarak oluşturulur: `main` dalı

## Foundry Local Entegrasyonu

Module08 örneklerinin çoğunun çalışması için Microsoft Foundry Local'ın çalışır durumda olması gerekir.

### Yükleme ve Kurulum

**Foundry Local'ı yükleyin:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK'sını yükleyin:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local'ı başlatma
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK Kullanımı (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Foundry Local'ı Doğrulama
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Örnekler için Ortam Değişkenleri

Örneklerin çoğu şu ortam değişkenlerini kullanır:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Not**: Foundry Local SDK 2.5.0, çıkarımı varsayılan olarak işlem içinde çalıştırır. OpenAI uyumlu HTTP kullanan örneklerde isteğe bağlı web hizmeti açıkça başlatılmalı ve bildirilen URL kullanılmalıdır. Katalog takma adları ve kullanılabilir varyantlar donanıma bağlıdır ve zaman içinde değişebilir. Python paketi Alpha, CLI ise Preview olarak sınıflandırılmıştır.

## Derleme ve Dağıtım

### İçerik Dağıtımı

Bu depo öncelikle belgelerdir; içerikler için derleme işlemi gerekmez.

### Örnek Uygulamaların Derlenmesi

**Electron Uygulaması (Module08/örnekleri/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python Örnekleri:**
Derleme işlemi yoktur; örnekler doğrudan Python yorumlayıcısıyla çalıştırılır.

## Yaygın Sorunlar ve Sorun Giderme

> **İpucu**: Bilinen sorunlar ve çözümler için [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) bölümüne bakın.

### Kritik Sorunlar (Engelleyici)

#### Foundry Local Çalışmıyor
**Sorun:** Örnekler bağlantı hataları vererek başarısız oluyor

**Çözüm:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Yaygın Sorunlar (Orta)

#### Python Sanal Ortamı Sorunları
**Sorun:** Modül içe aktarma hataları

**Çözüm:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron Derleme Sorunları
**Sorun:** npm install veya derleme hataları

**Çözüm:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### İş Akışı Sorunları (Düşük)

#### Çeviri İş Akışı Çakışmaları
**Sorun:** Çeviri PR'si değişikliklerinizle çakışıyor

**Çözüm:**
- Yalnızca İngilizce kaynak dosyalarını düzenleyin
- Çevirileri otomatik çeviri iş akışına bırakın
- Çakışma olursa, çeviriler birleştirildikten sonra `main` dalınızı güncelleyin

#### Model İndirme Hataları
**Sorun:** Foundry Local modelleri indiremiyor

**Çözüm:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Ek Kaynaklar

### Öğrenme Yolları
- **Başlangıç Yolu:** Modüller 01-02 (7-9 saat)
- **Orta Düzey Yolu:** Modüller 03-04 (9-11 saat)
- **İleri Düzey Yolu:** Modüller 05-07 (12-15 saat)
- **Uzmanlık Yolu:** Modül 08 (8-10 saat)
- **Uygulamalı Atölye:** Atölye materyalleri (6-8 saat)

### Temel Modül İçerikleri
- **Module01:** EdgeAI temelleri ve gerçek dünyadan örnek olay incelemeleri
- **Module02:** Small Language Model (SLM) aileleri ve mimarileri
- **Module03:** Yerel ve bulut dağıtım stratejileri
- **Module04:** Birden fazla çerçeveyle model optimizasyonu (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - üretim operasyonları
- **Module06:** Yapay zekâ aracıları ve işlev çağırma
- **Module07:** Platforma özgü uygulamalar
- **Module08:** 10 kapsamlı örnek içeren Foundry Local araç seti

### Harici Bağımlılıklar
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI uyumlu API'ye sahip yerel yapay zekâ modeli çalışma zamanı
  - [Belgeler](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Optimizasyon çerçevesi
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Model optimizasyon araç seti
- [OpenVINO](https://docs.openvino.ai/) - Intel'in optimizasyon araç seti

## Projeye Özgü Notlar

### Module08 Örnek Uygulamaları

Depoda 10 kapsamlı örnek uygulama bulunmaktadır:

1. **01-REST Chat Quickstart** - Temel OpenAI SDK entegrasyonu
2. **02-OpenAI SDK Integration** - Gelişmiş SDK özellikleri
3. **03-Model Discovery & Benchmarking** - Model karşılaştırma araçları
4. **04-Chainlit RAG Application** - Getirme destekli üretim
5. **05-Multi-Agent Orchestration** - Temel aracı koordinasyonu
6. **06-Models-as-Tools Router** - Akıllı model yönlendirme
7. **07-Direct API Client** - Düşük seviyeli API entegrasyonu
8. **08-Windows 11 Chat App** - Yerel Electron masaüstü uygulaması
9. **09-Advanced Multi-Agent System** - Karmaşık aracı orkestrasyonu
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel entegrasyonu

### Atölye Örnek Uygulamaları

Atölye, uygulamalı örneklerle ilerleyen 6 oturum içerir:

1. **Oturum 01** - Foundry Local entegrasyonuyla sohbet başlangıcı
2. **Oturum 02** - RAGAS ile RAG işlem hattı ve değerlendirme
3. **Oturum 03** - Açık kaynaklı modelleri kıyaslama
4. **Oturum 04** - Model karşılaştırma ve seçimi
5. **Oturum 05** - Çok aracılı orkestrasyon sistemleri
6. **Oturum 06** - Model yönlendirme ve işlem hattı yönetimi

Her örnek, Foundry Local ile uç yapay zekâ geliştirmenin farklı yönlerini gösterir.

### Performansla İlgili Hususlar

- SLM'ler uç dağıtım için optimize edilmiştir (2-16 GB RAM)
- Yerel çıkarım, 50-500 ms yanıt süreleri sağlar
- Niceleme teknikleri, performansın %85'ini korurken boyutu %75 azaltır
- Yerel modellerle gerçek zamanlı konuşma olanakları

### Güvenlik ve Gizlilik

- Tüm işlemler yerel olarak gerçekleştirilir; buluta veri gönderilmez
- Gizliliğe duyarlı uygulamalar için uygundur (sağlık hizmetleri, finans)
- Veri egemenliği gereksinimlerini karşılar
- Foundry Local tamamen yerel donanımda çalışır

## Yardım Alma

### Belgeler

- **Ana README**: [README.md](README.md) - Depoya genel bakış ve öğrenme yolları
- **Çalışma Rehberi**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Öğrenme kaynakları ve zaman çizelgesi
- **Destek**: [SUPPORT.md](SUPPORT.md) - Nasıl yardım alınır
- **Güvenlik**: [SECURITY.md](SECURITY.md) - Güvenlik sorunlarını bildirme

### Topluluk Desteği

- **GitHub Issues**: [Hataları bildirin veya özellik isteyin](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [Sorular sorun ve fikirlerinizi paylaşın](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local ile ilgili teknik sorunlar](https://github.com/microsoft/Foundry-Local/issues)

### İletişim

- **Bakım Sorumluları**: Bkz. [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Güvenlik Sorunları**: Sorumlu açıklama sürecini şu belgede izleyin: [SECURITY.md](SECURITY.md)
- **Microsoft Desteği**: Kurumsal destek için Microsoft müşteri hizmetleriyle iletişime geçin

### Ek Kaynaklar

- **Microsoft Learn**: [Yapay Zekâ ve Makine Öğrenimi Öğrenme Yolları](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local Belgeleri**: [Resmî Belgeler](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Topluluk Örnekleri**: Şuraya göz atın: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) topluluk katkıları için

---

**Bu, uç yapay zekâ geliştirmeyi öğretmeye odaklanan eğitsel bir depodur. Temel katkı biçimi, eğitsel içeriği iyileştirmek ve uç yapay zekâ kavramlarını gösteren/örnek uygulamaları geliştirmektir.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->