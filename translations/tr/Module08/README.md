# Modül 08: Microsoft Foundry Local ile Uygulamalı Çalışma - Eksiksiz Geliştirici Araç Seti

## Genel Bakış

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) Azure AI Foundry ile sorunsuz tümleştirmeyi sürdürürken geliştiricilere yapay zekâ uygulamalarını yerel olarak oluşturma, dağıtma ve ölçeklendirme konusunda güçlü araçlar sunarak uç yapay zekâ geliştirmenin yeni neslini temsil eder. Bu modülde Foundry Local, kurulumdan gelişmiş aracı geliştirmeye kadar kapsamlı bir şekilde ele alınır.

**Temel Teknolojiler:**
- Microsoft Foundry Local CLI ve SDK
- Azure AI Foundry tümleştirmesi
- Cihaz üzerinde model çıkarımı
- Yerel model önbelleğe alma ve optimizasyon
- Aracı tabanlı mimariler

## Öğrenme Hedefleri

Bu modülü tamamladığınızda şunları yapabileceksiniz:

- **Foundry Local'da Uzmanlaşma**: Windows 11 geliştirme ortamı için yükleme, yapılandırma ve optimizasyon
- **Farklı Modeller Dağıtma**: CLI komutlarıyla phi, qwen, deepseek ve GPT modellerini yerel olarak çalıştırma
- **Üretime Hazır Çözümler Geliştirme**: Gelişmiş istem mühendisliği ve veri tümleştirmesiyle yapay zekâ uygulamaları oluşturma
- **Açık Kaynak Ekosisteminden Yararlanma**: Hugging Face modellerini ve topluluk katkılarını tümleştirme
- **Yapay Zekâ Aracıları Geliştirme**: Temellendirme ve orkestrasyon özelliklerine sahip akıllı aracılar oluşturma
- **Kurumsal Kalıpları Uygulama**: Üretim ortamına dağıtım için modüler, ölçeklenebilir yapay zekâ çözümleri oluşturma

## Oturum Yapısı

### [1: Foundry Local ile Başlarken](./01.FoundryLocalSetup.md)
**Odak**: Kurulum, CLI ayarları, model dağıtımı ve donanım optimizasyonu

**Temel Konular**: Eksiksiz kurulum • CLI komutları • Model önbelleğe alma • Donanım hızlandırması • Çoklu model dağıtımı

**Örnek**: [REST Chat Hızlı Başlangıç](./samples/01/README.md) • [OpenAI SDK Tümleştirmesi](./samples/02/README.md) • [Model Bulma ve Karşılaştırma](./samples/03/README.md)

**Süre**: 2-3 saat | **Düzey**: Başlangıç

---

### [2: Azure AI Foundry ile Yapay Zekâ Çözümleri Geliştirme](./02.AzureAIFoundryIntegration.md)
**Odak**: Gelişmiş istem mühendisliği, veri tümleştirmesi ve bulut bağlantısı

**Temel Konular**: İstem mühendisliği • Veri tümleştirmesi • Azure iş akışları • Performans optimizasyonu • İzleme

**Örnek**: [Chainlit RAG Uygulaması](./samples/04/README.md)

**Süre**: 2-3 saat | **Düzey**: Orta

---

### [3: Foundry Local ile Açık Kaynak Modeller](./03.OpenSourceModels.md)
**Odak**: Hugging Face tümleştirmesi, kendi modelini kullanma stratejileri ve topluluk modelleri

**Temel Konular**: HuggingFace tümleştirmesi • Kendi modelini kullanma • Model Mondays içgörüleri • Topluluk katkıları • Model seçimi

**Örnek**: [Çoklu Aracı Orkestrasyonu](./samples/05/README.md)

**Süre**: 2-3 saat | **Düzey**: Orta

---

### [4: En Yeni Modelleri Keşfetme](./04.CuttingEdgeModels.md)
**Odak**: LLM'ler ve SLM'ler, EdgeAI uygulaması ve gelişmiş demolar

**Temel Konular**: Model karşılaştırması • Uç ve bulut çıkarımı • Phi + ONNX Runtime • Chainlit RAG uygulaması • WebGPU optimizasyonu

**Örnek**: [Araçlar Olarak Modeller Yönlendiricisi](./samples/06/README.md)

**Süre**: 3-4 saat | **Düzey**: İleri

---

### [5: Yapay Zekâ Destekli Aracıları Hızla Geliştirme](./05.AIPoweredAgents.md)
**Odak**: Aracı mimarileri, sistem istemleri, temellendirme ve orkestrasyon

**Temel Konular**: Aracı tasarım kalıpları • Sistem istemi mühendisliği • Temellendirme teknikleri • Çoklu aracı sistemleri • Üretime dağıtım

**Örnek**: [Çoklu Aracı Orkestrasyonu](./samples/05/README.md) • [Gelişmiş Çoklu Aracı Sistemi](./samples/09/README.md)

**Süre**: 3-4 saat | **Düzey**: İleri

---

### [6: Foundry Local - Araçlar Olarak Modeller](./06.ModelsAsTools.md)
**Odak**: Modüler yapay zekâ çözümleri, kurumsal ölçekte büyütme ve üretim kalıpları

**Temel Konular**: Araç olarak modeller • Cihaz üzerinde dağıtım • SDK/API tümleştirmesi • Kurumsal mimariler • Ölçeklendirme stratejileri

**Örnek**: [Araçlar Olarak Modeller Yönlendiricisi](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**Süre**: 3-4 saat | **Düzey**: Uzman

---

### [7: Doğrudan API Tümleştirme Kalıpları](./samples/07/README.md)
**Odak**: En üst düzey denetim için SDK bağımlılıkları olmadan saf REST API tümleştirmesi

**Temel Konular**: HTTP istemcisi uygulaması • Özel kimlik doğrulama • Model durumu izleme • Akış yanıtları • Üretim ortamında hata işleme

**Örnek**: [Doğrudan API İstemcisi](./samples/07/README.md)

**Süre**: 2-3 saat | **Düzey**: Orta

---

### [8: Windows 11 Yerel Sohbet Uygulaması](./samples/08/README.md)
**Odak**: Foundry Local tümleştirmesiyle modern yerel sohbet uygulamaları geliştirme

**Temel Konular**: Electron geliştirme • Fluent Design System • Yerel Windows tümleştirmesi • Gerçek zamanlı akış • Sohbet arayüzü tasarımı

**Örnek**: [Windows 11 Sohbet Uygulaması](./samples/08/README.md)

**Süre**: 3-4 saat | **Düzey**: İleri

---

### [9: Gelişmiş Çoklu Aracı Orkestrasyonu](./samples/09/README.md)
**Odak**: Gelişmiş aracı koordinasyonu, uzmanlaşmış görev devri ve iş birliğine dayalı yapay zekâ iş akışları

**Temel Konular**: Akıllı aracı koordinasyonu • İşlev çağırma kalıpları • Aracılar arası iletişim • İş akışı orkestrasyonu • Kalite güvence mekanizmaları

**Örnek**: [Gelişmiş Çoklu Aracı Sistemi](./samples/09/README.md)

**Süre**: 4-5 saat | **Düzey**: Uzman

---

### [10: Araçlar Çerçevesi Olarak Foundry Local](./samples/10/README.md)
**Odak**: Foundry Local'ı mevcut uygulamalara ve çerçevelere tümleştirmek için araç öncelikli mimari

**Temel Konular**: LangChain tümleştirmesi • Semantic Kernel işlevleri • REST API çerçeveleri • CLI araçları • Jupyter tümleştirmesi • Üretime dağıtım kalıpları

**Örnek**: [Foundry Tools Framework](./samples/10/README.md)

**Süre**: 4-5 saat | **Düzey**: Uzman

## Ön Koşullar

Foundry Local varsayılan olarak dinamik bir bağlantı noktası atar. v2
SDK'sini kullanan Python örnekleri isteğe bağlı HTTP hizmetini başlatır ve URL'sini şu kaynaktan okur `manager.urls`; harici
istemcilerin, tarafından gösterilen bağlantı noktasına ihtiyacı olabilir `foundry server status`.

### Sistem Gereksinimleri
- **İşletim Sistemi**: Windows 11 (22H2 veya üzeri)
- **Bellek**: 16 GB RAM (Daha büyük modeller için 32 GB önerilir)
- **Depolama**: Model önbelleğe alma için 50 GB boş alan
- **Donanım**: NPU özellikli cihaz önerilir (Copilot+ PC), GPU isteğe bağlıdır
- **Ağ**: İlk model indirmeleri için yüksek hızlı internet

### Geliştirme Ortamı
- AI Toolkit uzantısıyla Visual Studio Code
- Python 3.11–3.13 ve pip (paylaşılan Module08 gereksinimleriyle uyumlu)
- Sürüm denetimi için Git
- PowerShell veya Komut İstemi
- Azure CLI (bulut tümleştirmesi için isteğe bağlı)

### Ön Bilgi Gereksinimleri
- Yapay zekâ hakkında temel bilgi/ML kavramları
- Komut satırına aşinalık
- Python programlamanın temelleri
- REST API kavramları
- İstem oluşturma ve model çıkarımı hakkında temel bilgi

## Modül Zaman Çizelgesi

**Bölümlerin tahmini toplam süresi**: On bölümün tahmini süreleri toplandığında 28-38 saat. Birkaç bölümde aynı örnekler yeniden kullanıldığından bu toplam, her benzersiz örneği bir kez tamamlamak için gereken süreyi göstermez.

| Oturum | Odak Alanı | Örnekler | Süre | Karmaşıklık |
|---------|------------|---------|------|------------|
|  1 | Kurulum ve Temeller | 01, 02, 03 | 2-3 saat | Başlangıç |
|  2 | Yapay Zekâ Çözümleri | 04 | 2-3 saat | Orta |
|  3 | Açık Kaynak | 05 | 2-3 saat | Orta |
|  4 | Gelişmiş Modeller | 06 | 3-4 saat | İleri |
|  5 | Yapay Zekâ Aracıları | 05, 09 | 3-4 saat | İleri |
|  6 | Kurumsal Araçlar | 06, 10 | 3-4 saat | Uzman |
|  7 | Doğrudan API Tümleştirmesi | 07 | 2-3 saat | Orta |
|  8 | Windows 11 Sohbet Uygulaması | 08 | 3-4 saat | İleri |
|  9 | Gelişmiş Çoklu Aracı | 09 | 4-5 saat | Uzman |
| 10 | Araçlar Çerçevesi | 10 | 4-5 saat | Uzman |

## Temel Kaynaklar

**Resmî Belgeler:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - Kaynak kodu ve resmî örnekler
- [Azure AI Foundry Belgeleri](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Eksiksiz kurulum ve kullanım kılavuzu
- [Model Mondays Serisi](https://aka.ms/model-mondays) - Haftalık model öne çıkanları ve öğreticiler

**Topluluk ve Destek:**
- [Foundry Local Tartışmaları](https://github.com/microsoft/Foundry-Local/discussions) - Topluluk soru-cevapları ve özellik istekleri
- [Microsoft AI Geliştirici Topluluğu](https://techcommunity.microsoft.com/category/artificialintelligence) - En son haberler ve en iyi uygulamalar

## Öğrenme Çıktıları

Bu modülü tamamladığınızda şunları yapabilecek donanıma sahip olacaksınız:

### Teknik Uzmanlık
- **Dağıtma ve Yönetme**: Geliştirme ve üretim ortamlarında Foundry Local kurulumları
- **Modelleri Tümleştirme**: Microsoft, Hugging Face ve topluluk kaynaklarından çeşitli model aileleriyle sorunsuz çalışma
- **Uygulamalar Geliştirme**: Gelişmiş özelliklere ve optimizasyonlara sahip, üretime hazır yapay zekâ uygulamaları oluşturma
- **Aracılar Geliştirme**: Temellendirme, akıl yürütme ve araç tümleştirmesi özellikli gelişmiş yapay zekâ aracıları uygulama

### Stratejik Anlayış
- **Mimari Kararları**: Yerel ve bulut dağıtımı arasında bilinçli seçimler yapma
- **Performans Optimizasyonu**: Farklı donanım yapılandırmalarında çıkarım performansını optimize etme
- **Kurumsal Ölçekte Büyütme**: Yerel prototiplerden kurumsal dağıtımlara kadar ölçeklenebilen uygulamalar tasarlama
- **Gizlilik ve Güvenlik**: Yerel çıkarımla gizliliği koruyan yapay zekâ çözümleri uygulama

### Yenilik Yetkinlikleri
- **Hızlı Prototipleme**: 10 örnek kalıbın tümünde yapay zekâ uygulaması fikirlerini hızla oluşturma ve test etme
- **Toplulukla Tümleşme**: Açık kaynak modellerden yararlanma ve ekosisteme katkıda bulunma
- **Gelişmiş Kalıplar**: RAG, aracılar ve araç tümleştirmesi gibi en yeni yapay zekâ kalıplarını uygulama
- **Çerçevelerde Uzmanlaşma**: LangChain, Semantic Kernel, Chainlit ve Electron ile uzman düzeyinde tümleştirme
- **Üretime Dağıtım**: Yerel prototiplerden kurumsal sistemlere ölçeklenebilir yapay zekâ çözümleri dağıtma
- **Geleceğe Hazır Geliştirme**: Gelişmekte olan yapay zekâ teknolojileri ve kalıplarına hazır uygulamalar oluşturma

## Başlarken

1. **Ortamı Ayarlama**: Windows 11 ve önerilen donanımın bulunduğundan emin olun (Ön Koşullar'a bakın)
2. **Foundry Local'ı Yükleme**: Eksiksiz kurulum ve yapılandırma için 1. oturumu izleyin
3. **Örnek 01'i Çalıştırma**: Kurulumu doğrulamak için temel REST API tümleştirmesiyle başlayın
4. **Örneklerde İlerleme**: Kapsamlı uzmanlık kazanmak için 01-10 numaralı örnekleri tamamlayın

## Başarı Ölçütleri

10 kapsamlı örneğin tamamındaki ilerlemenizi izleyin:

### Temel Düzey (01-03 numaralı örnekler)
- [ ] Foundry Local'ı başarıyla yükleyip yapılandırma
- [ ] REST API tümleştirmesini tamamlama (Örnek 01)
- [ ] OpenAI SDK uyumluluğunu uygulama (Örnek 02)
- [ ] Model bulma ve karşılaştırma yapma (Örnek 03)

### Uygulama Düzeyi (04-06 numaralı örnekler)
- [ ] En az 4 farklı model ailesini dağıtıp çalıştırma
- [ ] İşlevsel bir RAG sohbet uygulaması oluşturma (Örnek 04)
- [ ] Çoklu aracı orkestrasyon sistemi oluşturma (Örnek 05)
- [ ] Akıllı model yönlendirmesi uygulama (Örnek 06)

### Gelişmiş Tümleştirme Düzeyi (07-10 numaralı örnekler)
- [ ] Üretime hazır API istemcisi oluşturma (Örnek 07)
- [ ] Windows 11 yerel sohbet uygulaması geliştirme (Örnek 08)
- [ ] Gelişmiş çoklu aracı sistemi uygulama (Örnek 09)
- [ ] Kapsamlı araçlar çerçevesi oluşturma (Örnek 10)

### Uzmanlık Göstergeleri
- [ ] 10 örneğin tümünü hatasız çalıştırma
- [ ] Belirli kullanım senaryoları için en az 3 örneği özelleştirme
- [ ] 2 veya daha fazla örneği üretime benzer ortamlarda dağıtma
- [ ] Örnek koduna iyileştirme veya uzantılarla katkıda bulunma
- [ ] Foundry Local kalıplarını kişisel projelere/ve profesyonel projelere tümleştirme

## Hızlı Başlangıç Kılavuzu - 10 Örneğin Tümü

### Ortamı Ayarlama (Tüm Örnekler İçin Gerekli)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Temel Örnekler (01-06)

**Örnek 01: REST Chat Hızlı Başlangıç**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Örnek 02: OpenAI SDK Tümleştirmesi**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Örnek 03: Model Bulma ve Karşılaştırma**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Örnek 04: Chainlit RAG Uygulaması**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Örnek 05: Çoklu Aracı Orkestrasyonu**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Örnek 06: Araçlar Olarak Modeller Yönlendiricisi**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Gelişmiş Tümleştirme Örnekleri (07-10)

**Örnek 07: Doğrudan API İstemcisi**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Örnek 08: Windows 11 Sohbet Uygulaması**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Örnek 09: Gelişmiş Çoklu Aracı Sistemi**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Örnek 10: Foundry Tools Çerçevesi**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Sık Karşılaşılan Sorunları Giderme

**Foundry Local Bağlantı Hataları**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Model Yükleme Sorunları**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Bağımlılık Sorunları**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Özet

Bu modül, Microsoft'un kurumsal düzeydeki araçlarını açık kaynak ekosisteminin esnekliği ve yenilikçiliğiyle birleştirerek uç yapay zekâ geliştirme alanındaki en ileri çalışmaları temsil eder. 10 kapsamlı örneğin tamamında Foundry Local'da uzmanlaşarak yapay zekâ uygulaması geliştirmenin ön saflarında yer alacaksınız.

**Eksiksiz Öğrenme Yolu:**
- **Temel** (Örnekler 01-03): API tümleştirmesi ve model yönetimi
- **Uygulamalar** (Örnekler 04-06): RAG, aracılar ve akıllı yönlendirme 
- **İleri Düzey** (Örnekler 07-10): üretim çerçeveleri ve kurumsal tümleştirme

Azure OpenAI tümleştirmesi için (Oturum 2), gerekli ortam değişkenleri ve API sürümü ayarları için ilgili örnek README dosyalarına bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->