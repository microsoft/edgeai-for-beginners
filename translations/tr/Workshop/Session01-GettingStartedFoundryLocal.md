# Oturum 1: Foundry Local ile Başlangıç

## Özet

Microsoft Foundry Local'ı kullanarak ilk yapay zekâ modellerinizi yüklemeyi, yapılandırmayı ve çalıştırmayı öğrenin. Bu uygulamalı oturum, Phi-4, Qwen ve DeepSeek gibi modelleri kullanarak kurulumdan ilk sohbet uygulamanızı oluşturmaya kadar yerel çıkarıma adım adım giriş sunar.

**Sürüm durumu:** Foundry Local GA sürümünde bir üründür, ancak mevcut Python SDK
paketi PyPI'da Alpha olarak sınıflandırılmıştır ve CLI, Preview sürümündedir. Bu atölye
örneklerinde mevcut SDK paketini [kullanır](https://pypi.org/project/foundry-local-sdk/)
; bu arayüzleri üretimde kullanmadan önce [CLI yaşam döngüsünü](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
kontrol edin.

## Öğrenme Hedefleri

Bu oturumun sonunda şunları yapabileceksiniz:

- **Yükleme ve Yapılandırma**: Foundry Local'ı uygun yükleme doğrulamasıyla kurma
- **CLI İşlemlerinde Uzmanlaşma**: Model yönetimi ve dağıtımı için Foundry Local CLI'ı kullanma
- **İlk Modelinizi Çalıştırma**: Yerel bir yapay zekâ modelini başarıyla dağıtma ve onunla etkileşim kurma
- **Sohbet Uygulaması Oluşturma**: Foundry Local Python SDK'sını kullanarak temel bir sohbet uygulaması oluşturma
- **Yerel Yapay Z zekâyı Anlama**: Yerel çıkarım ve model yönetiminin temellerini kavrama

## Önkoşullar

### Sistem Gereksinimleri

- **Windows**: Windows 11 (22H2 veya üzeri) VEYA **macOS**: macOS 11+ (sınırlı destek)
- **RAM**: En az 8 GB, 16 GB+ önerilir
- **Depolama**: Modeller için 10 GB+ boş alan
- **Python**: 3.11 veya üzeri yüklü olmalı
- **Yönetici Erişimi**: Yükleme için yönetici ayrıcalıkları

### Geliştirme Ortamı

- Python uzantısıyla Visual Studio Code (önerilir)
- Komut satırı erişimi (Windows'ta PowerShell, macOS'te Terminal)
- Depoları klonlamak için Git (isteğe bağlı)

## Atölye Akışı (30 dakika)

### 1. Adım: Foundry Local'ı Yükleme (5 dakika)

#### Windows'a Yükleme

Foundry Local'ı Windows paket yöneticisini kullanarak yükleyin:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatif: Doğrudan şu adresten indirin: [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS'a Yükleme (Sınırlı Destek)

> [!NOTE]
> macOS desteği şu anda önizleme aşamasındadır. En güncel kullanılabilirlik bilgileri için resmi belgelere bakın.

Kullanılabiliyorsa Homebrew kullanarak yükleyin:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS kullanıcıları için alternatif:**
- Windows 11 sanal makinesi kullanın (Parallels/UTM) ve Windows adımlarını izleyin
- Kullanılabiliyorsa kapsayıcı üzerinden çalıştırıp yapılandırın `FOUNDRY_LOCAL_ENDPOINT`

### 2. Adım: Yüklemeyi Doğrulama (3 dakika)

Yüklemeden sonra terminalinizi yeniden başlatın ve Foundry Local'ın çalıştığını doğrulayın:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Beklenen çıktı, sürüm bilgilerini ve kullanılabilir komutları göstermelidir.

### 3. Adım: Python Ortamını Kurma (5 dakika)

Bu atölye için özel bir Python ortamı oluşturun:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### 4. Adım: İlk Modelinizi Çalıştırma (7 dakika)

Şimdi ilk yapay zekâ modelimizi yerel olarak çalıştıralım!

#### Phi-4 Mini ile başlayın (Önerilen İlk Model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Bu komut modeli ilk (kullanımda) indirir ve Foundry Local hizmetini otomatik olarak başlatır.

#### Çalışanları Kontrol Edin

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Farklı Modelleri Deneyin

phi-4-mini çalıştıktan sonra diğer modelleri deneyin:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### 5. Adım: İlk Sohbet Uygulamanızı Oluşturma (10 dakika)

Şimdi, az önce başlattığımız modelleri kullanan bir Python uygulaması oluşturalım.

#### Sohbet Betiğini Oluşturma

Şu adla yeni bir dosya oluşturun: `my_first_chat.py` (veya sağlanan örneği kullanın):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **İlgili Örnekler**: Daha gelişmiş kullanımlar için şunlara bakın:
>
> - **Python Örneği**: `Workshop/samples/session01/chat_bootstrap.py` - Akış yanıtları ve hata yönetimi içerir
> - **Jupyter Not Defteri**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Ayrıntılı açıklamalar içeren etkileşimli sürüm

#### Sohbet Uygulamanızı Test Etme

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatif: Sağlanan örnekleri doğrudan kullanın

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Ya da etkileşimli not defterini inceleyin
Atölye/notebooks/session01_chat_bootstrap.ipynb dosyasını VS Code'da açın

Şu örnek konuşmaları deneyin:

- "Microsoft Foundry Local nedir?"
- "Yapay zekâ modellerini yerel olarak çalıştırmanın 3 avantajını listele"
- "Uç bilişimi anlamama yardımcı ol"

## Neler Başardınız

Tebrikler! Şunları başarıyla yaptınız:

1. ✅ **Foundry Local'ı yüklediniz** ve çalıştığını doğruladınız
2. ✅ **İlk yapay zekâ modelinizi başlattınız** (qwen3-0.6b) yerel olarak
3. ✅ **Farklı modelleri test ettiniz** komut satırı üzerinden
4. ✅ **Bir sohbet uygulaması oluşturdunuz** ve uygulama yerel yapay zekânıza bağlanıyor
5. ✅ **Yerel yapay zekâ çıkarımını deneyimlediniz** bulut bağımlılığı olmadan

## Neler Olduğunu Anlama

### Yerel Yapay Zekâ Çıkarımı

- Yapay zekâ modelleriniz tamamen bilgisayarınızda çalışır
- Buluta hiçbir veri gönderilmez
- Yanıtlar CPU'nuz/veya GPU'nuz kullanılarak yerel olarak oluşturulur
- Gizlilik ve güvenlik korunur

### Model Yönetimi

- `foundry run` modelleri indirir ve başlatır
- **Foundry Local SDK 2.5.0** yöneticiyi, isteğe bağlı web hizmetini ve katalog modelini başlatır
- Modeller ileride kullanılmak üzere yerel olarak önbelleğe alınır
- Birden fazla model indirilebilir, ancak genellikle aynı anda yalnızca biri çalışır
- Hizmet, model yaşam döngüsünü otomatik olarak yönetir

### SDK ve CLI Yaklaşımları

- **CLI Yaklaşımı**: ile manuel model yönetimi `foundry run <model>`
- **SDK Yaklaşımı**: Şunu başlatın: `FoundryLocalManager` ile `Configuration`, ardından indirin ve/katalog modelini yükleyin
- **Öneri**: Uygulamalar için SDK'yı, test ve keşif için CLI'ı kullanın

## Sık Kullanılan Komutlar Başvurusu

### Temel CLI Komutları

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Model Önerileri

- **qwen3-0.6b**: CPU'da çalışabilen küçük başlangıç modeli
- **phi-4-mini**: Daha büyük, genel amaçlı model
- **qwen2.5-0.5b**: En hızlı çıkarım, en düşük bellek kullanımı
- **gpt-oss-20b**: Daha kaliteli yanıtlar, daha fazla kaynak gerektirir
- **qwen2.5-coder-0.5b**: Programlama ve kodlama görevleri için optimize edilmiştir

## Sorun Giderme

### "Foundry komutu bulunamadı"

**Çözüm:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Model yüklenemedi"

**Çözüm:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost bağlantısı reddedildi"

**Çözüm:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Sonraki Adımlar

### Hemen Yapılabilecekler

1. **Farklı modelleri ve istemleri** deneyin
2. **Sohbet uygulamanızı farklı modelleri denemek için** değiştirin
3. **Kendi istemlerinizi** oluşturun ve yanıtları test edin
4. **Şunu keşfedin:** Oturum 2: RAG uygulamaları oluşturma

### İleri Düzey Öğrenme Yolu

1. **Oturum 2**: RAG ile yapay zekâ çözümleri oluşturma (Getirme Artırımlı Üretim)
2. **Oturum 3**: Farklı açık kaynak modelleri karşılaştırma
3. **Oturum 4**: En yeni modellerle çalışma
4. **Oturum 5**: Çok etmenli yapay zekâ sistemleri oluşturma

## Ortam Değişkenleri (İsteğe Bağlı)

Daha gelişmiş kullanımlar için şu ortam değişkenlerini ayarlayabilirsiniz:

| Değişken | Amaç | Örnek |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Kullanılacak varsayılan model | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Uç nokta URL'sini geçersiz kılma | `http://localhost:<port>/v1` |

Proje dizininizde bir `.env` dosyası oluşturun:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Şunu değiştirin: `<port>` ile; kullanılan bağlantı noktasını `foundry server status`.

## Ek Kaynaklar

### Belgeler

- [Foundry Local Python SDK Başvurusu](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local Yükleme Kılavuzu](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Model Kataloğu](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Örnek Kod

- **Session01 Python Örneği**: `Workshop/samples/session01/chat_bootstrap.py` Akış özelliğine sahip eksiksiz sohbet uygulaması
- **Session01 Not Defteri**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` Etkileşimli eğitim
- [Module08 Sample 01](../Module08/samples/01/README.md) REST Sohbet Hızlı Başlangıç Kılavuzu
- [Module08 Sample 02](../Module08/samples/02/README.md) OpenAI SDK Entegrasyonu
- [Module08 Sample 03](../Module08/samples/03/README.md) Model Keşfi ve Karşılaştırması

### Topluluk

- [Foundry Local GitHub Tartışmaları](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI Topluluğu](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Oturum Süresi**: 30 dakika uygulama + 15 dakika soru-cevap
**Zorluk Düzeyi**: Başlangıç
**Önkoşullar**: Windows 11/macOS 11+, Python 3.11+, yönetici erişimi

## Atölye Örnek Senaryosu

### Gerçek Dünya Bağlamı

**Senaryo**: Bir kurumsal BT ekibinin, hassas çalışan geri bildirimlerini harici hizmetlere veri göndermeden işlemek için cihaz üzerinde yapay zekâ çıkarımını değerlendirmesi gerekiyor.

**Hedefiniz**: Yerel yapay zekâ modellerinin, verilerin tamamen gizli kalmasını sağlarken bir saniyenin altında gecikmeyle kaliteli yanıtlar verebildiğini gösterin.

### Test İstemleri

Kurulumunuzu doğrulamak için şu istemleri kullanın:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Başarı Ölçütleri

- ✅ Tüm istemlere 2 saniyeden kısa sürede yanıt alınır
- ✅ Yerel makinenizden hiçbir veri çıkmaz
- ✅ Yanıtlar konuyla ilgili ve yararlıdır
- ✅ Sohbet uygulamanız sorunsuz çalışır

Bu doğrulama, Foundry Local kurulumunuzun 2-6. oturumlardaki ileri düzey atölyelere hazır olmasını sağlar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->