# Windows Edge AI Geliştirme Kılavuzu

## Giriş

Windows Edge AI Geliştirme'ye hoş geldiniz. Bu kapsamlı kılavuz, Microsoft'un Windows AI Foundry platformunu kullanarak cihaz üzerinde yapay zekânın gücünden yararlanan akıllı uygulamalar oluşturmanıza yardımcı olur. Bu kılavuz, Windows donanım hızlandırmasının tüm olanaklarından yararlanırken en yeni uç yapay zekâ özelliklerini uygulamalarına entegre etmek isteyen Windows geliştiricileri için özel olarak hazırlanmıştır.

### Windows AI'ın Avantajı

Windows AI Foundry; model seçiminden ve ince ayardan optimizasyona ve CPU, GPU, NPU ile hibrit bulut mimarilerinde dağıtıma kadar yapay zekâ geliştirmenin tüm yaşam döngüsünü destekleyen birleşik, güvenilir ve güvenli bir platformdur. Platform, şu olanakları sağlayarak yapay zekâ geliştirmeyi herkes için erişilebilir hâle getirir:

- **Donanım Soyutlaması**: AMD, Intel, NVIDIA ve Qualcomm yongalarında sorunsuz dağıtım
- **Cihaz Üzerinde Zekâ**: Tamamen yerel donanımda çalışan, gizliliği koruyan yapay zekâ
- **Optimize Edilmiş Performans**: Windows donanım yapılandırmaları için önceden optimize edilmiş modeller
- **Kurumsal Kullanıma Hazır**: Üretim düzeyinde güvenlik ve uyumluluk özellikleri

### Windows ML 
Windows Machine Learning (ML) C#, C++ ve Python geliştiricilerinin ONNX Runtime aracılığıyla ONNX yapay zekâ modellerini Windows bilgisayarlarda yerel olarak çalıştırmasını sağlar ve farklı donanımlar için yürütme sağlayıcılarını otomatik olarak yönetir (CPU'lar, GPU'lar, NPU'lar). [ONNX Runtime](https://onnxruntime.ai/docs/) PyTorch, Tensorflow/Keras, TFLite, scikit-learn ve diğer çerçevelerden modellerle kullanılabilir.


![WindowsML: Bir ONNX modelinin Windows ML'den geçerek NPU'lara, GPU'lara ve CPU'lara ulaştığını gösteren şema.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML, Windows genelinde paylaşılan bir ONNX Runtime kopyası ve yürütme sağlayıcılarını dinamik olarak indirme olanağı sunar (EP'ler).

### Uç Yapay Zekâ için Neden Windows?

**Evrensel Donanım Desteği**
Windows ML, tüm Windows ekosisteminde donanımı otomatik olarak optimize ederek yapay zekâ uygulamalarınızın, altında yatan yonga mimarisinden bağımsız olarak en iyi performansı göstermesini sağlar.

**Tümleşik Yapay Zekâ Çalışma Zamanı**
Yerleşik Windows ML çıkarım altyapısı, karmaşık kurulum gereksinimlerini ortadan kaldırarak geliştiricilerin altyapı sorunları yerine uygulama mantığına odaklanmasını sağlar.

**Copilot+ PC'ler için Optimizasyon**
Özel Nöral İşlem Birimlerine sahip yeni nesil Windows cihazları için özel olarak tasarlanmış API'ler (NPU'lar) watt başına olağanüstü performans sunar.

**Geliştirici Ekosistemi**
Visual Studio tümleştirmesi, kapsamlı belgeler ve geliştirme döngülerini hızlandıran örnek uygulamalar dâhil zengin araçlar.

## Öğrenme Hedefleri

Bu Windows Edge AI geliştirme kılavuzunu tamamlayarak Windows platformunda üretime hazır yapay zekâ uygulamaları oluşturmak için gereken temel becerilerde uzmanlaşacaksınız.

### Temel Teknik Yetkinlikler

**Windows AI Foundry'de Uzmanlaşma**
- Windows AI Foundry platformunun mimarisini ve bileşenlerini anlama
- Windows ekosisteminde yapay zekâ geliştirme yaşam döngüsünün tüm aşamalarında ilerleme
- Cihaz üzerindeki yapay zekâ uygulamaları için güvenlik en iyi uygulamalarını hayata geçirme
- Uygulamaları farklı Windows donanım yapılandırmaları için optimize etme

**API Tümleştirme Uzmanlığı**
- Metin, görüntü ve çok modlu uygulamalar için Windows AI API'lerinde uzmanlaşma
- Metin oluşturma ve akıl yürütme için Phi Silica dil modeli tümleştirmesini uygulama
- Yerleşik görüntü işleme API'lerini kullanarak bilgisayarlı görü özelliklerini dağıtma
- LoRA kullanarak önceden eğitilmiş modelleri özelleştirme (Düşük Dereceli Uyarlama) teknikleri

**Foundry Local Uygulaması**
- Foundry Local CLI kullanarak açık kaynaklı dil modellerini keşfetme, değerlendirme ve dağıtma
- Yerel dağıtım için model optimizasyonunu ve nicelemeyi anlama
- İnternet bağlantısı olmadan çalışan çevrimdışı yapay zekâ özelliklerini uygulama
- Üretim ortamlarında model yaşam döngülerini ve güncellemelerini yönetme

**Windows ML Dağıtımı**
- Windows ML kullanarak özel ONNX modellerini Windows uygulamalarına ekleme
- CPU, GPU ve NPU mimarilerinde otomatik donanım hızlandırmasından yararlanma
- Kaynakları en iyi şekilde kullanarak gerçek zamanlı çıkarım uygulama
- Farklı Windows cihaz kategorileri için ölçeklenebilir yapay zekâ uygulamaları tasarlama

### Uygulama Geliştirme Becerileri

**Çapraz Platform Windows Geliştirme**
- Evrensel Windows dağıtımı için .NET MAUI kullanarak yapay zekâ destekli uygulamalar oluşturma
- Yapay zekâ özelliklerini Win32, UWP ve aşamalı web uygulamalarına entegre etme
- Yapay zekâ işleme durumlarına uyum sağlayan duyarlı kullanıcı arabirimleri tasarlama
- Asenkron yapay zekâ işlemlerini uygun kullanıcı deneyimi örüntüleriyle yönetme

**Performans Optimizasyonu**
- Farklı donanım yapılandırmalarında yapay zekâ çıkarım performansını profilleme ve optimize etme
- Büyük dil modelleri için verimli bellek yönetimi uygulama
- Kullanılabilir donanım özelliklerine göre uygun şekilde basitleşen uygulamalar tasarlama
- Sık kullanılan yapay zekâ işlemleri için önbelleğe alma stratejileri uygulama

**Üretime Hazırlık**
- Kapsamlı hata işleme ve geri dönüş mekanizmaları uygulama
- Yapay zekâ uygulamalarının performansı için telemetri ve izleme tasarlama
- Yerel yapay zekâ modeli depolama ve yürütme için güvenlik en iyi uygulamalarını uygulama
- Kurumsal ve tüketici uygulamaları için dağıtım stratejileri planlama

### İş ve Strateji Anlayışı

**Yapay Zekâ Uygulama Mimarisi**
- Yerel ve bulut yapay zekâ işlemleri arasında en uygun dengeyi sağlayan hibrit mimariler tasarlama
- Model boyutu, doğruluk ve çıkarım hızı arasındaki ödünleşimleri değerlendirme
- Gizliliği korurken zekâ özellikleri sunan veri akışı mimarileri planlama
- Kullanıcı talepleriyle ölçeklenen, uygun maliyetli yapay zekâ çözümleri uygulama

**Pazarda Konumlandırma**
- Windows'a özgü yapay zekâ uygulamalarının rekabet avantajlarını anlama
- Cihaz üzerinde yapay zekânın daha iyi kullanıcı deneyimleri sunduğu kullanım alanlarını belirleme
- Yapay zekâyla geliştirilmiş Windows uygulamaları için pazara giriş stratejileri geliştirme
- Windows ekosisteminin avantajlarından yararlanacak şekilde uygulamaları konumlandırma

## Windows App SDK Yapay Zekâ Örnekleri

Windows App SDK; birden çok çerçeve ve dağıtım senaryosunda yapay zekâ tümleştirmesini gösteren kapsamlı örnekler sunar. Bu örnekler, Windows yapay zekâ geliştirme örüntülerini anlamak için temel başvuru kaynaklarıdır.

### Windows AI Foundry Örnekleri

| Örnek | Çerçeve | Odak Alanı | Temel Özellikler |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI API'leri Tümleştirmesi | Windows AI API'lerini, ARM64 optimizasyonunu ve paketlenmiş dağıtımı gösteren eksiksiz WinUI uygulaması |

**Temel Teknolojiler:**
- Windows AI API'leri
- WinUI 3 çerçevesi
- ARM64 platform optimizasyonu
- Copilot+ PC uyumluluğu
- Paketlenmiş uygulama dağıtımı

**Önkoşullar:**
- Copilot+ PC önerilen Windows 11
- Visual Studio 2022
- ARM64 derleme yapılandırması
- Windows App SDK 1.8.1 veya üzeri

### Windows ML Örnekleri

#### C++ Örnekleri

| Örnek | Tür | Odak Alanı | Temel Özellikler |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsol Uygulaması | Temel Windows ML | EP keşfi, komut satırı seçenekleri, model derleme |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsol Uygulaması | Çerçeve Bağımlı Dağıtım | Paylaşılan çalışma zamanı, daha küçük dağıtım boyutu |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsol Uygulaması | Bağımsız Dağıtım | Tek başına dağıtım, çalışma zamanı bağımlılığı yok |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Kitaplık Kullanımı | Paylaşılan kitaplıkta WindowsML, bellek yönetimi |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | ResNet Öğreticisi | Model dönüştürme, EP derlemesi, Build 2025 öğreticisi |

#### C# Örnekler

**Konsol Uygulamaları**

| Örnek | Tür | Odak Alanı | Temel Özellikler |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsol Uygulaması | Temel C# Tümleştirme | Paylaşılan yardımcı kullanımı, komut satırı arabirimi |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | ResNet Öğreticisi | Model dönüştürme, EP derlemesi, Build 2025 öğreticisi |

**GUI Uygulamaları**

| Örnek | Çerçeve | Odak Alanı | Temel Özellikler |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Masaüstü GUI | WPF arabirimiyle görüntü sınıflandırma |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Geleneksel GUI | Windows Forms ile görüntü sınıflandırma |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Modern GUI | WinUI 3 arabirimiyle görüntü sınıflandırma |

#### Python Örnekleri

| Örnek | Dil | Odak Alanı | Temel Özellikler |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Görüntü Sınıflandırma | WinML Python bağlamaları, toplu görüntü işleme |

### Örnekler için Önkoşullar

**Sistem Gereksinimleri:**
- 24H2 sürümünü çalıştıran Windows 11 bilgisayar (derleme 26100) veya üzeri
- C++ ve .NET iş yükleri yüklü Visual Studio 2022
- Windows App SDK 1.8.1 veya üzeri
- x64 ve ARM64 cihazlarda Python örnekleri için Python 3.10-3.13

**Windows AI Foundry'ye Özgü:**
- En iyi performans için Copilot+ PC önerilir
- Windows AI örnekleri için ARM64 derleme yapılandırması
- Paket kimliği gereklidir (paketlenmemiş uygulamalar artık desteklenmiyor)

### Yaygın Örnek İş Akışı

Windows ML örneklerinin çoğu şu standart örüntüyü izler:

1. **Ortamı Başlatma** - ONNX Runtime ortamı oluşturma
2. **Yürütme Sağlayıcılarını Kaydetme** - Kullanılabilir donanım hızlandırıcılarını bulma ve kaydetme (CPU, GPU, NPU)
3. **Modeli Yükleme** - ONNX modelini yükleme, isteğe bağlı olarak hedef donanım için derleme
4. **Girdiyi Ön İşleme** - Görüntüleri/veriyi model giriş biçimine dönüştürme
5. **Çıkarımı Çalıştırma** - Modeli çalıştırma ve tahminleri alma
6. **Sonuçları İşleme** - Softmax uygulama ve en iyi tahminleri görüntüleme

### Kullanılan Model Dosyaları

| Model | Amaç | Dâhil | Notlar |
|-------|---------|----------|-------|
| SqueezeNet | Hafif görüntü sınıflandırma | ✅ Dâhil | Önceden eğitilmiş, kullanıma hazır |
| ResNet-50 | Yüksek doğruluklu görüntü sınıflandırma | ❌ Dönüştürme gerekir | Dönüştürmek için [AI Toolkit'i](https://code.visualstudio.com/docs/intelligentapps/modelconversion) kullanın |

### Donanım Desteği

Tüm örnekler kullanılabilir donanımı otomatik olarak algılar ve kullanır:
- **CPU** - Tüm Windows cihazlarında evrensel destek
- **GPU** - Kullanılabilir grafik donanımını otomatik algılama ve optimize etme
- **NPU** - Desteklenen cihazlardaki Nöral İşlem Birimlerinden yararlanma (Copilot+ PC'ler)

## Windows AI Foundry Platform Bileşenleri

### 1. Windows AI API'leri

Windows AI API'leri, kullanıma hazır cihaz üzeri modellerle desteklenen yapay zekâ özellikleri sunar. En az kurulum gerektirerek Copilot+ PC cihazlarında verimlilik ve performans için optimize edilmiştir.

#### Temel API Kategorileri

**Phi Silica Dil Modeli**
- Metin oluşturma ve akıl yürütme için küçük ama güçlü dil modeli
- En düşük güç tüketimiyle gerçek zamanlı çıkarım için optimize edilmiştir
- LoRA teknikleriyle özel ince ayar desteği
- Windows anlamsal arama ve bilgi erişimiyle tümleştirme

**Bilgisayarlı Görü API'leri**
- **Metin Tanıma (OCR)**: Görüntülerden yüksek doğrulukla metin çıkarma
- **Görüntü Süper Çözünürlüğü**: Yerel yapay zekâ modellerini kullanarak görüntüleri büyütme
- **Görüntü Bölütleme**: Görüntülerdeki belirli nesneleri belirleme ve yalıtma
- **Görüntü Açıklaması**: Görsel içerik için ayrıntılı metin açıklamaları oluşturma
- **Nesne Silme**: Yapay zekâ destekli görüntü içi boyama yöntemiyle istenmeyen nesneleri görüntülerden kaldırma

**Çok Modlu Özellikler**
- **Görü ve Dil Tümleştirmesi**: Metin ve görüntü anlama özelliklerini birleştirme
- **Anlamsal Arama**: Multimedya içeriğinde doğal dil sorgularına olanak tanıma
- **Bilgi Erişimi**: Yerel verilerle akıllı arama deneyimleri oluşturma

### 2. Foundry Local

Foundry Local, geliştiricilere Windows yongalarında kullanıma hazır açık kaynaklı dil modellerine hızlı erişim sağlar; modelleri keşfetme, test etme, onlarla etkileşim kurma ve yerel uygulamalarda dağıtma olanağı sunar.

#### Foundry Local Örnek Uygulamaları

Bu [Foundry Local deposu](https://github.com/microsoft/Foundry-Local/tree/main/samples) birden çok programlama dili ve çerçevesinde kapsamlı örnekler sunarak çeşitli tümleştirme örüntülerini ve kullanım alanlarını gösterir.

| Örnek | Dil/Çerçeve | Odak Alanı | Temel Özellikler |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG Uygulaması | Semantic Kernel tümleştirmesi, Qdrant vektör deposu, JINA gömmeleri, belge alımı, akışlı sohbet |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Masaüstü Sohbet Uygulaması | Çapraz platform sohbet, yerel/ve bulut modeli arasında geçiş, OpenAI SDK tümleştirmesi, gerçek zamanlı akış |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Temel Tümleştirme | Basit SDK kullanımı, model başlatma, temel sohbet işlevleri |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Temel Tümleştirme | Python SDK kullanımı, akışlı yanıtlar, OpenAI uyumlu API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Sistem Tümleştirmesi | Düşük seviyeli SDK kullanımı, asenkron işlemler, reqwest HTTP istemcisi |

#### Kullanım Alanlarına Göre Örnek Kategorileri

**RAG (Bilgi Erişimli Üretim)**
- **dotNET/rag**: Semantic Kernel, Qdrant vektör veritabanı ve JINA gömmeleri kullanılarak eksiksiz RAG uygulaması
- **Mimari**: Belge alımı → Metin parçalama → Vektör gömmeleri → Benzerlik araması → Bağlam farkındalıklı yanıtlar
- **Teknolojiler**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX gömmeleri, akışlı sohbet tamamlama

**Masaüstü Uygulamaları**
- **electron/foundry-chat**: Yerel modeller arasında geçiş yapabilen, üretime hazır sohbet uygulaması/ve bulut modelleri
- **Özellikler**: Model seçici, akışlı yanıtlar, hata işleme, çapraz platform dağıtımı
- **Mimari**: Electron ana işlemi, IPC iletişimi, güvenli preload betikleri

**SDK Tümleştirme Örnekleri**
- **JavaScript (Node.js)**: Temel model etkileşimi ve akışlı yanıtlar
- **Python**: Asenkron akışla OpenAI uyumlu API kullanımı
- **Rust**: Asenkron işlemler için reqwest ve tokio ile düşük seviyeli tümleştirme

#### Foundry Local Örnekleri için Önkoşullar

**Sistem Gereksinimleri:**
- Foundry Local yüklü Windows 11
- JavaScript için Node.js v16+/Electron örnekleri
- C için .NET 8.0+# örnekleri
- Python örnekleri için Python 3.10+
- Rust örnekleri için Rust 1.70+

**Kurulum:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Örneğe Özel Kurulum

**dotNET RAG Örneği:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron Sohbet Örneği:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust Örnekleri:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Temel Özellikler

**Model Kataloğu**
- Önceden optimize edilmiş açık kaynaklı modellerden oluşan kapsamlı koleksiyon
- Anında dağıtım için CPU'lar, GPU'lar ve NPU'lar genelinde optimize edilmiş modeller
- Llama, Mistral, Phi ve özel alan modelleri dahil popüler model aileleri desteği

**CLI Entegrasyonu**
- Model yönetimi ve dağıtımı için komut satırı arayüzü
- Otomatik optimizasyon ve niceleme iş akışları
- Popüler geliştirme ortamları ve CI/CD işlem hatlarıyla entegrasyon

**Yerel Dağıtım**
- Bulut bağımlılığı olmadan tamamen çevrimdışı çalışma
- Özel model biçimleri ve yapılandırmaları desteği
- Otomatik donanım optimizasyonuyla verimli model sunumu

### 3. Windows ML

Windows ML, Windows'taki temel yapay zekâ platformu ve tümleşik çıkarım çalışma zamanı olarak hizmet verir ve geliştiricilerin özel modelleri geniş Windows donanım ekosisteminde verimli biçimde dağıtmasını sağlar.

#### Mimari Avantajlar

**Evrensel Donanım Desteği**
- AMD, Intel, NVIDIA ve Qualcomm yongaları için otomatik optimizasyon
- Şeffaf geçişle CPU, GPU ve NPU yürütme desteği
- Platforma özel optimizasyon çalışmalarını ortadan kaldıran donanım soyutlaması

**Model Esnekliği**
- Popüler çerçevelerden otomatik dönüştürmeyle ONNX model biçimi desteği
- Üretim düzeyinde performansla özel model dağıtımı
- Mevcut Windows uygulama mimarileriyle entegrasyon

**Kurumsal Entegrasyon**
- Windows güvenlik ve uyumluluk çerçeveleriyle uyumlu
- Kurumsal dağıtım ve yönetim araçları desteği
- Windows cihaz yönetimi ve izleme sistemleriyle entegrasyon

## Geliştirme İş Akışı

### Aşama 1: Ortam Kurulumu ve Araç Yapılandırması

**Geliştirme Ortamının Hazırlanması**
1. C++ ve .NET iş yükleriyle Visual Studio 2022'yi yükleyin
2. Windows App SDK 1.8.1 veya üzerini yükleyin
3. Windows AI Foundry CLI araçlarını yapılandırın
4. Visual Studio Code için AI Toolkit uzantısını kurun
5. Performans profilleme ve izleme araçlarını hazırlayın
6. Copilot+ PC optimizasyonu için ARM64 derleme yapılandırmasını sağlayın

**Örnek Deposu Kurulumu**
1. Klonlayın: [Windows App SDK Samples deposu](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Şuraya gidin: `Samples/WindowsAIFoundry/cs-winui` Windows AI API örnekleri için
3. Şuraya gidin: `Samples/WindowsML` kapsamlı Windows ML örnekleri için
4. İnceleyin: [derleme gereksinimlerini](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) hedef platformlarınız için

**AI Dev Gallery'yi Keşfetme**
- Örnek uygulamaları ve başvuru uygulamalarını keşfedin
- Etkileşimli tanıtımlarla Windows AI API'lerini test edin
- En iyi uygulamalar ve kalıplar için kaynak kodunu inceleyin
- Kullanım durumunuza uygun örnekleri belirleyin

### Aşama 2: Model Seçimi ve Entegrasyonu

**Gereksinim Analizi**
- Yapay zekâ özellikleri için işlevsel gereksinimleri tanımlayın
- Performans kısıtlarını ve optimizasyon hedeflerini belirleyin
- Gizlilik ve güvenlik gereksinimlerini değerlendirin
- Dağıtım mimarisini ve ölçeklendirme stratejilerini planlayın

**Model Değerlendirmesi**
- Kullanım durumunuz için açık kaynaklı modelleri Foundry Local ile test edin
- Windows AI API'lerini özel model gereksinimlerine göre karşılaştırmalı olarak değerlendirin
- Model boyutu, doğruluk ve çıkarım hızı arasındaki ödünleşimleri değerlendirin
- Seçilen modellerle entegrasyon yaklaşımlarının prototipini oluşturun

### Aşama 3: Uygulama Geliştirme

**Temel Entegrasyon**
- Windows AI API entegrasyonunu uygun hata işlemeyle uygulayın
- Yapay zekâ işleme iş akışlarını destekleyen kullanıcı arayüzleri tasarlayın
- Model çıkarımı için önbelleğe alma ve optimizasyon stratejileri uygulayın
- Yapay zekâ işlemlerinin performansı için telemetri ve izleme ekleyin

**Test ve Doğrulama**
- Uygulamaları farklı Windows donanım yapılandırmalarında test edin
- Çeşitli yük koşullarında performans ölçümlerini doğrulayın
- Yapay zekâ işlevlerinin güvenilirliği için otomatik testler uygulayın
- Yapay zekâyla geliştirilmiş özelliklerde kullanıcı deneyimi testleri yapın

### Aşama 4: Optimizasyon ve Dağıtım

**Performans Optimizasyonu**
- Uygulama performansını hedef donanım yapılandırmalarında profilleyin
- Bellek kullanımını ve model yükleme stratejilerini optimize edin
- Mevcut donanım özelliklerine göre uyarlanabilir davranış uygulayın
- Farklı performans senaryoları için kullanıcı deneyimini iyileştirin

**Üretim Dağıtımı**
- Uygulamaları uygun yapay zekâ model bağımlılıklarıyla paketleyin
- Modeller ve uygulama mantığı için güncelleme mekanizmaları uygulayın
- Üretim ortamları için izleme ve analiz yapılandırın
- Kurumsal ve tüketici dağıtımları için kullanıma sunma stratejileri planlayın

## Uygulamaya Yönelik Örnekler

### Örnek 1: Akıllı Belge İşleme Uygulaması

Birden fazla yapay zekâ özelliği kullanarak belgeleri işleyen bir Windows uygulaması oluşturun:

**Kullanılan Teknolojiler:**
- Belge özetleme ve soru yanıtlama için Phi Silica
- Taranmış belgelerden metin çıkarmak için OCR API'leri
- Grafik ve diyagram analizi için Görüntü Açıklama API'leri
- Belge sınıflandırması için özel ONNX modelleri

**Uygulama Yaklaşımı:**
- Takılabilir yapay zekâ bileşenleriyle modüler mimari tasarlayın
- Büyük belge gruplarını işlemek için eşzamansız işlem uygulayın
- Uzun süren işlemler için ilerleme göstergeleri ve iptal desteği ekleyin
- Hassas belgelerin işlenmesi için çevrimdışı çalışma özelliği ekleyin

### Örnek 2: Perakende Stok Yönetim Sistemi

Perakende uygulamaları için yapay zekâ destekli bir stok sistemi oluşturun:

**Kullanılan Teknolojiler:**
- Ürün tanımlama için Görüntü Segmentasyonu
- Marka ve kategori sınıflandırması için özel görüntü modelleri
- Özel perakende dil modellerinin Foundry Local ile dağıtımı
- Mevcut POS ve stok sistemleriyle entegrasyon

**Uygulama Yaklaşımı:**
- Gerçek zamanlı ürün taraması için kamera entegrasyonu oluşturun
- Barkod ve görsel ürün tanıma uygulayın
- Yerel dil modellerini kullanarak doğal dille stok sorguları ekleyin
- Birden fazla mağazaya dağıtım için ölçeklenebilir mimari tasarlayın

### Örnek 3: Sağlık Hizmetleri Belgelendirme Asistanı

Gizliliği koruyan bir sağlık hizmetleri belgelendirme aracı geliştirin:

**Kullanılan Teknolojiler:**
- Tıbbi not oluşturma ve klinik karar desteği için Phi Silica
- El yazısı tıbbi kayıtları dijitalleştirmek için OCR
- Windows ML aracılığıyla dağıtılan özel tıbbi dil modelleri
- Tıbbi bilgi erişimi için yerel vektör depolama

**Uygulama Yaklaşımı:**
- Hasta gizliliği için tamamen çevrimdışı çalışmayı sağlayın
- Tıbbi terimlerin doğrulanmasını ve önerilmesini uygulayın
- Mevzuata uygunluk için denetim günlüğü ekleyin
- Mevcut Elektronik Sağlık Kaydı sistemleriyle entegrasyon tasarlayın

## Performans Optimizasyonu Stratejileri

### Donanım Farkındalıklı Geliştirme

**NPU Optimizasyonu**
- Uygulamaları Copilot+ PC'lerde NPU özelliklerinden yararlanacak şekilde tasarlayın
- GPU'ya sorunsuz geri dönüş uygulayın/NPU bulunmayan cihazlarda CPU'ya
- NPU'ya özgü hızlandırma için model biçimlerini optimize edin
- NPU kullanımını ve termal özellikleri izleyin

**Bellek Yönetimi**
- Verimli model yükleme ve önbelleğe alma stratejileri uygulayın
- Başlangıç süresini azaltmak için büyük modellerde bellek eşlemesi kullanın
- Kaynakları kısıtlı cihazlara yönelik, belleği verimli kullanan uygulamalar tasarlayın
- Bellek optimizasyonu için model nicelemesi uygulayın

**Pil Verimliliği**
- Yapay zekâ işlemlerini güç tüketimini en aza indirecek şekilde optimize edin
- Pil durumuna göre uyarlanabilir işlem uygulayın
- Sürekli yapay zekâ işlemleri için verimli arka plan işleme tasarlayın
- Enerji kullanımını optimize etmek için güç profilleme araçlarını kullanın

### Ölçeklenebilirlik Konuları

**Çoklu İş Parçacığı**
- Eşzamanlı işleme için iş parçacığı güvenli yapay zekâ işlemleri tasarlayın
- Kullanılabilir çekirdekler arasında verimli iş dağıtımı uygulayın
- Yapay zekâ işlemlerinde engellemeyen davranış için async/await kalıplarını kullanın
- Farklı donanım yapılandırmaları için iş parçacığı havuzu optimizasyonunu planlayın

**Önbelleğe Alma Stratejileri**
- Sık kullanılan yapay zekâ işlemleri için akıllı önbelleğe alma uygulayın
- Model güncellemeleri için önbellek geçersizleştirme stratejileri tasarlayın
- Maliyetli ön işleme işlemleri için kalıcı önbelleğe alma kullanın
- Çok kullanıcılı senaryolar için dağıtılmış önbelleğe alma uygulayın

## Güvenlik ve Gizlilik İçin En İyi Uygulamalar

### Veri Koruması

**Yerel İşleme**
- Hassas verilerin yerel cihazdan asla çıkmadığından emin olun
- Yapay zekâ modelleri ve geçici veriler için güvenli depolama uygulayın
- Uygulamaları korumalı alana almak için Windows güvenlik özelliklerini kullanın
- Depolanan modeller ve ara işleme sonuçları için şifreleme uygulayın

**Model Güvenliği**
- Yüklemeden ve çalıştırmadan önce model bütünlüğünü doğrulayın
- Güvenli model güncelleme mekanizmaları uygulayın
- Kurcalamayı önlemek için imzalı modeller kullanın
- Model dosyaları ve yapılandırmalar için erişim denetimleri uygulayın

### Uyumluluk Konuları

**Mevzuata Uyum**
- Uygulamaları GDPR, HIPAA ve diğer mevzuat gereksinimlerini karşılayacak şekilde tasarlayın
- Yapay zekâ karar alma süreçleri için denetim günlüğü uygulayın
- Yapay zekâ tarafından oluşturulan sonuçlar için şeffaflık özellikleri sağlayın
- Kullanıcıların yapay zekâ veri işleme süreçlerini denetlemesine olanak tanıyın

**Kurumsal Güvenlik**
- Windows kurumsal güvenlik ilkeleriyle tümleştirin
- Kurumsal yönetim araçlarıyla yönetilen dağıtımı destekleyin
- Yapay zekâ özellikleri için rol tabanlı erişim denetimleri uygulayın
- Yapay zekâ işlevleri için yönetim denetimleri sağlayın

## Sorun Giderme ve Hata Ayıklama

### Yaygın Geliştirme Zorlukları

**Derleme Yapılandırması Sorunları**
- Windows AI API örnekleri için ARM64 platform yapılandırmasını sağlayın
- Windows App SDK sürüm uyumluluğunu doğrulayın (1.8.1+ gerekir)
- Paket kimliğinin doğru yapılandırıldığını denetleyin (Windows AI API'leri için gereklidir)
- Derleme araçlarının hedef çerçeve sürümünü desteklediğini doğrulayın

**Model Yükleme Sorunları**
- ONNX modelinin Windows ML ile uyumluluğunu doğrulayın
- Model dosyasının bütünlüğünü ve biçim gereksinimlerini denetleyin
- Belirli modellerin donanım özellikleri gereksinimlerini doğrulayın
- Model yükleme sırasında bellek ayırma sorunlarında hata ayıklayın
- Donanım hızlandırması için yürütme sağlayıcısının kaydedildiğinden emin olun

**Dağıtım Modu Konuları**
- **Kendi İçinde Çalışan Mod**: Daha büyük dağıtım boyutuyla tamamen desteklenir
- **Çerçeveye Bağımlı Mod**: Daha küçük boyutludur ancak paylaşılan çalışma zamanını gerektirir
- **Paketsiz Uygulamalar**: Windows AI API'leri için artık desteklenmiyor
- Kullanım: `dotnet run -p:Platform=ARM64 -p:SelfContained=true` kendi içinde çalışan ARM64 dağıtımı için

**Performans Sorunları**
- Uygulama performansını farklı donanım yapılandırmalarında profilleyin
- Yapay zekâ işleme hatlarındaki darboğazları belirleyin
- Veri ön işleme ve son işleme işlemlerini optimize edin
- Performans izleme ve uyarı uygulayın

**Entegrasyon Zorlukları**
- Uygun hata işlemeyle API entegrasyonu sorunlarında hata ayıklayın
- Girdi veri biçimlerini ve ön işleme gereksinimlerini doğrulayın
- Uç durumları ve hata koşullarını kapsamlı biçimde test edin
- Üretim sorunlarında hata ayıklamak için kapsamlı günlük kaydı uygulayın

### Hata Ayıklama Araçları ve Teknikleri

**Visual Studio Entegrasyonu**
- Model yürütmesini analiz etmek için AI Toolkit hata ayıklayıcısını kullanın
- Yapay zekâ işlemleri için performans profillemesi uygulayın
- Uygun özel durum işlemeyle eşzamansız yapay zekâ işlemlerinde hata ayıklayın
- Optimizasyon için bellek profilleme araçlarını kullanın

**Windows AI Foundry Araçları**
- Model testi ve doğrulaması için Foundry Local CLI'dan yararlanın
- Entegrasyonu doğrulamak için Windows AI API test araçlarını kullanın
- Yapay zekâ işlemlerini izlemek için özel günlük kaydı uygulayın
- Yapay zekâ işlevlerinin güvenilirliği için otomatik testler oluşturun

## Uygulamalarınızı Geleceğe Hazırlama

### Gelişen Teknolojiler

**Yeni Nesil Donanım**
- Uygulamaları gelecekteki NPU özelliklerinden yararlanacak şekilde tasarlayın
- Artan model boyutları ve karmaşıklığı için plan yapın
- Gelişen donanıma uyum sağlayan mimariler uygulayın
- Gelecekteki uyumluluk için kuantuma hazır algoritmaları değerlendirin

**Gelişmiş Yapay Zekâ Yetenekleri**
- Daha fazla veri türünde çok modlu yapay zekâ entegrasyonuna hazırlanın
- Birden fazla cihaz arasında gerçek zamanlı işbirliğine dayalı yapay zekâ planlayın
- Birleşik öğrenme yetenekleri için tasarım yapın
- Uç-bulut karma zekâ mimarilerini değerlendirin

### Sürekli Öğrenme ve Uyarlama

**Model Güncellemeleri**
- Sorunsuz model güncelleme mekanizmaları uygulayın
- Uygulamaları gelişmiş model yeteneklerine uyum sağlayacak şekilde tasarlayın
- Mevcut modellerle geriye dönük uyumluluk planlayın
- Model performansını değerlendirmek için A/B testini uygulayın

**Özelliklerin Gelişimi**
- Yeni yapay zekâ yeteneklerine uyum sağlayan modüler mimariler tasarlayın
- Gelişmekte olan Windows AI API'lerinin entegrasyonunu planlayın
- Yeteneklerin aşamalı olarak kullanıma sunulması için özellik bayrakları uygulayın
- Gelişmiş yapay zekâ özelliklerine uyum sağlayan kullanıcı arayüzleri tasarlayın

## Sonuç

Windows Edge AI geliştirme, güçlü yapay zekâ yeteneklerinin sağlam, güvenli ve ölçeklenebilir Windows platformuyla buluşmasını temsil eder. Windows AI Foundry ekosisteminde uzmanlaşan geliştiriciler, en yüksek gizlilik, güvenlik ve performans standartlarını korurken olağanüstü kullanıcı deneyimleri sunan akıllı uygulamalar oluşturabilir.

Windows AI API'leri, Foundry Local ve Windows ML'in birleşimi, yeni nesil akıllı Windows uygulamalarını geliştirmek için benzersiz bir temel sağlar. Yapay zekâ gelişmeye devam ederken Windows platformu, uygulamalarınızın uyumluluğu ve performansı çeşitli Windows donanım ekosisteminde koruyarak gelişen teknolojilerle ölçeklenmesini sağlar.

Tüketici uygulamaları, kurumsal çözümler veya sektöre özel araçlar geliştiriyor olun, Windows Edge AI geliştirme; modern Windows cihazlarının tüm potansiyelinden yararlanan akıllı, duyarlı ve derinlemesine tümleşik deneyimler oluşturmanızı sağlar.

## Ek Kaynaklar

### Belgeler ve Öğrenme
- [Windows AI Foundry Belgeleri](https://learn.microsoft.com/windows/ai/)
- [Windows AI API'leri Başvurusu](https://learn.microsoft.com/windows/ai/apis/)
- [Windows AI API'leriyle uygulama geliştirmeye başlayın](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Foundry Local Başlangıç Kılavuzu](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML'ye Genel Bakış](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK Sistem Gereksinimleri](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK Geliştirme Ortamı Kurulumu](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Örnek Depolar ve Kod
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime Çıkarım Örnekleri](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples Deposu](https://github.com/microsoft/WindowsAppSDK-Samples)

### Geliştirme Araçları
- [Visual Studio Code için AI Toolkit](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI Örnekleri](https://learn.microsoft.com/windows/ai/samples/)
- [Model Dönüştürme Araçları](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Teknik Destek
- [Windows ML Belgeleri](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime Belgeleri](https://onnxruntime.ai/docs/)
- [Windows App SDK Belgeleri](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Sorun Bildir - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Topluluk ve Destek
- [Windows Geliştirici Topluluğu](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry Blogu](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn Yapay Zekâ Eğitimi](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Bu kılavuz, hızla gelişen Windows AI ekosistemiyle birlikte güncellenmek üzere tasarlanmıştır. Düzenli güncellemeler, en yeni platform yetenekleri ve geliştirme en iyi uygulamalarıyla uyumu sağlar.*

[08. Microsoft Foundry Local ile Uygulamalı Çalışma - Eksiksiz Geliştirici Araç Seti](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->