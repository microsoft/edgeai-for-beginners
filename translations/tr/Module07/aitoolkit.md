# Visual Studio Code için AI Toolkit - Edge AI Geliştirme Kılavuzu

## Giriş

Visual Studio Code için AI Toolkit'i Edge AI geliştirmede kullanmaya yönelik kapsamlı kılavuza hoş geldiniz. Yapay zekâ, merkezi bulut bilişimden dağıtık uç cihazlara taşınırken geliştiricilerin, kaynak kısıtlamalarından çevrimdışı çalışma gereksinimlerine kadar uç dağıtımının kendine özgü zorluklarını karşılayabilen güçlü ve tümleşik araçlara ihtiyacı var.

Visual Studio Code için AI Toolkit, uç cihazlarda verimli çalışan yapay zekâ uygulamaları oluşturmak, test etmek ve iyileştirmek için özel olarak tasarlanmış eksiksiz bir geliştirme ortamı sunarak bu boşluğu kapatır. IoT sensörleri, mobil cihazlar, gömülü sistemler veya uç sunucular için geliştirme yapıyor olun, bu araç takımı tanıdık VS Code ortamında tüm geliştirme iş akışınızı kolaylaştırır.

Bu kılavuz, ilk model seçiminden üretime dağıtıma kadar Edge AI projelerinizde AI Toolkit'ten yararlanmanın temel kavramlarını, araçlarını ve en iyi uygulamalarını adım adım ele alacaktır.

## Genel Bakış

Visual Studio Code için AI Toolkit, aracı geliştirmeyi ve yapay zekâ uygulamaları oluşturmayı kolaylaştıran güçlü bir uzantıdır. Araç takımı; Microsoft Foundry Models, Anthropic, OpenAI ve Google gibi sağlayıcılardan yapay zekâ modellerini keşfetme, değerlendirme ve dağıtma konusunda kapsamlı özellikler sunarken ONNX ve Ollama kullanarak yerel model çalıştırmayı da destekler.

AI Toolkit'i farklı kılan, yapay zekâ geliştirme yaşam döngüsünün tamamını kapsayan yaklaşımıdır. Tek bir alana odaklanan geleneksel yapay zekâ geliştirme araçlarının aksine AI Toolkit, model keşfi, deneme, aracı geliştirme, değerlendirme ve dağıtımı tanıdık VS Code ortamında bir araya getiren tümleşik bir ortam sunar.

Platform, istem oluşturma, hızlı başlangıçlar, sorunsuz MCP (Model Context Protocol) araç tümleştirmeleri ve kapsamlı değerlendirme özellikleri gibi özelliklerle hızlı prototip oluşturma ve üretime dağıtım için özel olarak tasarlanmıştır. Edge AI geliştirme açısından bu, VS Code içindeki geliştirme iş akışının tamamını korurken uç dağıtım senaryolarına yönelik yapay zekâ uygulamalarını verimli biçimde geliştirip test edebileceğiniz ve iyileştirebileceğiniz anlamına gelir.

## Öğrenme Hedefleri

Bu kılavuzun sonunda şunları yapabileceksiniz:

### Temel Yetkinlikler
- **Yükleme ve yapılandırma** Edge AI geliştirme iş akışları için Visual Studio Code AI Toolkit'i
- **Gezinme ve kullanma** Model Kataloğu, Oyun Alanı ve Aracı Oluşturucu dâhil AI Toolkit arayüzünü
- **Seçme ve değerlendirme** performans ve kaynak kısıtlamalarına göre uç dağıtımına uygun yapay zekâ modellerini
- **Dönüştürme ve iyileştirme** uç cihazlar için ONNX biçimini ve nicemleme tekniklerini kullanarak modelleri

### Edge AI Geliştirme Becerileri
- **Tasarlama ve uygulama** tümleşik geliştirme ortamını kullanarak Edge AI uygulamalarını
- **Model testi gerçekleştirme** yerel çıkarım ve kaynak izleme kullanarak uca benzer koşullarda
- **Oluşturma ve özelleştirme** uç dağıtım senaryoları için iyileştirilmiş yapay zekâ aracılarını
- **Model performansını değerlendirme** uç bilişimle ilgili ölçümleri kullanarak (gecikme, bellek kullanımı, doğruluk)

### İyileştirme ve Dağıtım
- **Nicemleme ve budama uygulama** kabul edilebilir performansı korurken model boyutunu küçültmeye yönelik teknikleri
- **Modelleri iyileştirme** CPU, GPU ve NPU hızlandırması dâhil belirli uç donanım platformları için
- **En iyi uygulamaları hayata geçirme** kaynak yönetimi ve geri dönüş stratejileri dâhil Edge AI geliştirme için
- **Modelleri ve uygulamaları hazırlama** uç cihazlara üretim dağıtımı için

### İleri Düzey Edge AI Kavramları
- **Uç AI çerçeveleriyle tümleştirme** ONNX Runtime, Windows ML ve TensorFlow Lite dâhil
- **Çok modelli mimariler uygulama** ve uç ortamlar için birleşik öğrenme senaryoları
- **Yaygın Edge AI sorunlarını giderme** bellek kısıtlamaları, çıkarım hızı ve donanım uyumluluğu dâhil
- **İzleme ve günlük kaydı stratejileri tasarlama** üretimdeki Edge AI uygulamaları için

### Uygulamaya Dönük Çalışmalar
- **Uçtan uca Edge AI çözümleri oluşturma** model seçiminden dağıtıma kadar
- **Yetkinlik gösterme** uç odaklı geliştirme iş akışlarında ve iyileştirme tekniklerinde
- **Öğrenilen kavramları uygulama** IoT, mobil ve gömülü uygulamalar dâhil gerçek dünyadaki Edge AI kullanım örneklerine
- **Değerlendirme ve karşılaştırma** farklı Edge AI dağıtım stratejilerini ve ödünleşimlerini

## Edge AI Geliştirmeye Yönelik Temel Özellikler

### 1. Model Kataloğu ve Keşif
- **Çoklu Sağlayıcı Desteği**: Microsoft Foundry Models, Anthropic, OpenAI, Google ve diğer sağlayıcılardan yapay zekâ modellerine göz atın ve erişin
- **Yerel Model Tümleştirmesi**: Uç dağıtım için ONNX ve Ollama modellerinin keşfini kolaylaştırır
- **Microsoft Foundry Models**: Bir Foundry proje uç noktası ve API anahtarı ya da Microsoft Entra kimlik doğrulaması kullanarak dağıtılan modellere bağlanın
- **Model Karşılaştırması**: Uç cihaz kısıtlamaları için en uygun dengeyi bulmak üzere modelleri yan yana karşılaştırın

### 2. Etkileşimli Oyun Alanı
- **Etkileşimli Test Ortamı**: Kontrollü bir ortamda model özelliklerini hızlıca deneyin
- **Çok Modlu Destek**: Uç senaryolarda yaygın olan görüntü, metin ve diğer girdilerle test edin
- **Gerçek Zamanlı Deneme**: Model yanıtları ve performansı hakkında anında geri bildirim alın
- **Parametre İyileştirme**: Uç dağıtım gereksinimleri için model parametrelerini ince ayarlayın

### 3. İstem (Aracı) Oluşturucu
- **Doğal Dil Üretimi**: Doğal dil açıklamalarını kullanarak başlangıç istemleri oluşturun
- **Yinelemeli İyileştirme**: Model yanıtlarına ve performansına göre istemleri geliştirin
- **Görev Ayrıştırma**: İstem zincirleme ve yapılandırılmış çıktılarla karmaşık görevleri parçalara ayırın
- **Değişken Desteği**: Dinamik aracı davranışı için istemlerde değişkenleri kullanın
- **Üretim Kodu Oluşturma**: Hızlı uygulama geliştirme için üretime hazır kod oluşturun

### 4. Toplu Çalıştırma ve Değerlendirme
- **Çoklu Model Testi**: Seçilen modellerde birden fazla istemi eşzamanlı yürütün
- **Ölçekli Verimli Test**: Çeşitli girdileri ve yapılandırmaları verimli biçimde test edin
- **Özel Test Örnekleri**: İşlevselliği doğrulamak için aracıları test örnekleriyle çalıştırın
- **Performans Karşılaştırması**: Farklı modeller ve yapılandırmalar arasındaki sonuçları karşılaştırın

### Veri Kümeleriyle Model Değerlendirmesi
- **Standart Ölçümler**: Yerleşik değerlendiricileri kullanarak yapay zekâ modellerini test edin (F1 puanı, ilgi düzeyi, benzerlik, tutarlılık)
- **Özel Değerlendiriciler**: Belirli kullanım örnekleri için kendi değerlendirme ölçümlerinizi oluşturun
- **Veri Kümesi Tümleştirmesi**: Modelleri kapsamlı veri kümeleriyle test edin
- **Performans Ölçümü**: Uç dağıtım kararları için model performansını nicel olarak belirleyin

### 6. İnce Ayar Özellikleri
- **Model Özelleştirme**: Modelleri belirli kullanım örnekleri ve alanlar için özelleştirin
- **Uzmanlaşmış Uyarlama**: Modelleri uzmanlaşmış alanlara ve gereksinimlere uyarlayın
- **Uç İçin İyileştirme**: Modelleri özellikle uç dağıtım kısıtlamalarına göre ince ayarlayın
- **Alana Özgü Eğitim**: Belirli uç kullanım örneklerine göre uyarlanmış modeller oluşturun

### 7. MCP Araç Tümleştirmesi
- **Harici Araç Bağlantısı**: Model Context Protocol sunucuları aracılığıyla aracıları harici araçlara bağlayın
- **Gerçek Dünya Eylemleri**: Aracıların veri tabanlarını sorgulamasını, API'lere erişmesini veya özel mantık yürütmesini sağlayın
- **Mevcut MCP Sunucuları**: Şu protokolleri kullanan araçlardan yararlanın: (stdio) veya HTTP (sunucu tarafından gönderilen olay) protokolleri
- **Özel MCP Geliştirme**: Aracı Oluşturucu'da test ederek yeni MCP sunucuları oluşturun ve iskeletlerini hazırlayın

### 8. Aracı Geliştirme ve Testi
- **İşlev Çağırma Desteği**: Aracıların harici işlevleri dinamik olarak çağırmasını sağlayın
- **Gerçek Zamanlı Tümleştirme Testi**: Gerçek zamanlı çalıştırmalar ve araç kullanımıyla tümleştirmeleri test edin
- **Aracı Sürümleme**: Değerlendirme sonuçlarını karşılaştırma özellikleriyle aracı sürüm denetimi
- **Hata Ayıklama ve İzleme**: Aracı geliştirme için yerel izleme ve hata ayıklama özellikleri

## Edge AI Geliştirme İş Akışı

### Aşama 1: Model Keşfi ve Seçimi
1. **Model Kataloğunu Keşfedin**: Uç dağıtımına uygun modelleri bulmak için model kataloğunu kullanın
2. **Performansı Karşılaştırın**: Modelleri boyut, doğruluk ve çıkarım hızına göre değerlendirin
3. **Yerel Olarak Test Edin**: Uç dağıtımından önce yerel test için Ollama veya ONNX modellerini kullanın
4. **Kaynak Gereksinimlerini Değerlendirin**: Hedef uç cihazların bellek ve işlem gereksinimlerini belirleyin

### Aşama 2: Model İyileştirme
1. **ONNX'e Dönüştürün**: Seçilen modelleri uç uyumluluğu için ONNX biçimine dönüştürün
2. **Nicemleme Uygulayın**: INT8 veya INT4 nicemleme yoluyla model boyutunu küçültün
3. **Donanım İyileştirmesi**: Hedef uç donanım için iyileştirin (ARM, x86, özel hızlandırıcılar)
4. **Performans Doğrulaması**: İyileştirilmiş modellerin kabul edilebilir doğruluğu koruduğunu doğrulayın

### Aşama 3: Uygulama Geliştirme
1. **Aracı Tasarımı**: Uç için iyileştirilmiş yapay zekâ aracıları oluşturmak üzere Aracı Oluşturucu'yu kullanın
2. **İstem Mühendisliği**: Daha küçük uç modelleriyle etkili biçimde çalışan istemler geliştirin
3. **Tümleştirme Testi**: Aracıları benzetilmiş uç koşullarında test edin
4. **Kod Oluşturma**: Uç dağıtımı için iyileştirilmiş üretim kodu oluşturun

### Aşama 4: Değerlendirme ve Test
1. **Toplu Değerlendirme**: En uygun uç ayarlarını bulmak için birden fazla yapılandırmayı test edin
2. **Performans Profilleme**: Çıkarım hızını, bellek kullanımını ve doğruluğu analiz edin
3. **Uç Benzetimi**: Hedef uç dağıtım ortamına benzer koşullarda test edin
4. **Yük Testi**: Çeşitli yük koşullarındaki performansı değerlendirin

### Aşama 5: Dağıtıma Hazırlık
1. **Son İyileştirmeler**: Test sonuçlarına göre son iyileştirmeleri uygulayın
2. **Dağıtım Paketi Hazırlama**: Modelleri ve kodu uç dağıtımı için paketleyin
3. **Belgelendirme**: Dağıtım gereksinimlerini ve yapılandırmasını belgeleyin
4. **İzleme Kurulumu**: Uç dağıtımı için izleme ve günlük kaydını hazırlayın

## Edge AI Geliştirme için Hedef Kitle

### Edge AI Geliştiricileri
- Yapay zekâ destekli uç cihazlar ve IoT çözümleri geliştiren uygulama geliştiricileri
- Kaynakları kısıtlı cihazlara yapay zekâ özellikleri tümleştiren gömülü sistem geliştiricileri
- Akıllı telefonlar ve tabletler için cihaz üzerinde yapay zekâ uygulamaları oluşturan mobil geliştiriciler

### Edge AI Mühendisleri
- Modelleri uç dağıtımı için iyileştiren ve çıkarım işlem hatlarını yöneten yapay zekâ mühendisleri
- Dağıtık uç altyapısında yapay zekâ modellerini dağıtan ve yöneten DevOps mühendisleri
- Yapay zekâ iş yüklerini uç donanım kısıtlamalarına göre iyileştiren performans mühendisleri

### Araştırmacılar ve Eğitimciler
- Uç bilişim için verimli modeller ve algoritmalar geliştiren yapay zekâ araştırmacıları
- Edge AI kavramlarını öğreten ve iyileştirme tekniklerini gösteren eğitimciler
- Edge AI dağıtımındaki zorlukları ve çözümleri öğrenen öğrenciler

## Edge AI Kullanım Örnekleri

### Akıllı IoT Cihazları
- **Gerçek Zamanlı Görüntü Tanıma**: Bilgisayarlı görü modellerini IoT kameralarına ve sensörlerine dağıtın
- **Ses İşleme**: Akıllı hoparlörlerde konuşma tanıma ve doğal dil işlemeyi uygulayın
- **Kestirimci Bakım**: Endüstriyel uç cihazlarda anomali algılama modellerini çalıştırın
- **Çevresel İzleme**: Çevresel uygulamalar için sensör verisi analiz modellerini dağıtın

### Mobil ve Gömülü Uygulamalar
- **Cihaz Üzerinde Çeviri**: Çevrimdışı çalışan dil çevirisi modellerini uygulayın
- **Artırılmış Gerçeklik**: AR uygulamaları için gerçek zamanlı nesne tanıma ve izleme özelliklerini dağıtın
- **Sağlık İzleme**: Sağlık analizi modellerini giyilebilir cihazlarda ve tıbbi ekipmanlarda çalıştırın
- **Otonom Sistemler**: İHA'lar, robotlar ve araçlar için karar verme modellerini uygulayın

### Uç Bilişim Altyapısı
- **Uç Veri Merkezleri**: Düşük gecikmeli uygulamalar için yapay zekâ modellerini uç veri merkezlerinde dağıtın
- **CDN Tümleştirmesi**: Yapay zekâ işleme özelliklerini içerik dağıtım ağlarına tümleştirin
- **5G Uç**: Yapay zekâ destekli uygulamalar için 5G uç bilişimden yararlanın
- **Sis Bilişimi**: Sis bilişim ortamlarında yapay zekâ işlemeyi uygulayın

## Yükleme ve Kurulum

### Uzantı Yükleme
AI Toolkit uzantısını doğrudan Visual Studio Code Marketplace'ten yükleyin:

**Uzantı Kimliği**: `ms-windows-ai-studio.windows-ai-studio`

**Yükleme Yöntemleri**:
1. **VS Code Marketplace**: Uzantılar görünümünde "AI Toolkit" araması yapın
2. **Komut Satırı**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Doğrudan Yükleme**: Şuradan indirin: [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Edge AI Geliştirme için Ön Koşullar
- **Visual Studio Code**: En son sürüm önerilir
- **Python Ortamı**: Gerekli yapay zekâ kitaplıklarıyla Python 3.8+
- **ONNX Runtime** (İsteğe bağlı): ONNX model çıkarımı için
- **Ollama** (İsteğe bağlı): Yerel model sunumu için
- **Donanım Hızlandırma Araçları**: CUDA, OpenVINO veya platforma özgü hızlandırıcılar

### İlk Yapılandırma
1. **Uzantıyı Etkinleştirme**: VS Code'u açın ve AI Toolkit'in Etkinlik Çubuğu'nda göründüğünü doğrulayın
2. **Model Sağlayıcı Kurulumu**: Microsoft Foundry Models, OpenAI, Anthropic veya diğer model sağlayıcılarına erişimi yapılandırın
3. **Yerel Ortam**: Python ortamını kurun ve gerekli paketleri yükleyin
4. **Donanım Hızlandırma**: GPU'yu yapılandırın/Varsa NPU hızlandırmasını yapılandırın
5. **MCP Tümleştirmesi**: Gerekirse Model Context Protocol sunucularını kurun

### İlk Kurulum Kontrol Listesi
- [ ] AI Toolkit uzantısı yüklendi ve etkinleştirildi
- [ ] Model kataloğuna erişilebiliyor ve modeller bulunabiliyor
- [ ] Oyun Alanı model testi için çalışır durumda
- [ ] Aracı Oluşturucu istem geliştirme için kullanılabilir
- [ ] Yerel geliştirme ortamı yapılandırıldı
- [ ] Donanım hızlandırma (varsa) doğru yapılandırıldı

## AI Toolkit ile Başlarken

### Hızlı Başlangıç Kılavuzu

Bu kılavuzda bulut modelleri için önerilen yol Microsoft Foundry Models'tır. GitHub Models, 30 Temmuz 2026'da kullanımdan kaldırıldı; bu nedenle oyun alanı, katalog ve çıkarım API'si artık kullanılamıyor. Bunun yerine Foundry proje uç noktasını ve bir API anahtarını ya da Microsoft Entra kimlik doğrulamasını kullanın.

1. **Yükleme**: Şu adımları izleyerek [yükleme kılavuzunu](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) cihazınızda AI Toolkit'i kurun
2. **Model Keşfi**: Uzantı ağacı görünümünden şunu seçin: **KATALOG > Modeller** kullanılabilir modelleri keşfetmek için
3. **Foundry'ye Bağlanma**: Sohbet görünümünde şunu seçin: **Dil Modellerini Yönet**, şunu seçin: **Modeller Ekle** > **Azure**, ve geçiş kılavuzunda açıklandığı gibi Foundry proje uç noktasını ve API anahtarını girin.
4. **Oyun Alanında Test**: Herhangi bir model kartında şunu seçin: **Oyun Alanında Dene** model özelliklerini denemeye başlamak için

Foundry proje uç noktası ile OpenAI uyumlu kaynak uç noktası farklı URL'lerdir. Proje uç noktası şu biçimdedir: `https://<resource>.services.ai.azure.com/api/projects/<project>` ve Foundry proje SDK'sıyla kullanılır. OpenAI SDK'sı ise şuna bağlanır: `https://<resource>.openai.azure.com/openai/v1/`.

Örneğin Foundry proje SDK'sı Microsoft Entra kimlik doğrulamasını kullanabilir:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Doğrudan OpenAI SDK'sini kullanan uygulamalarda, `model` değerini dağıtım adı olarak ayarlayın. `AZURE_INFERENCE_CREDENTIAL` değerini Foundry API anahtarı olarak ayarlayın veya bunun yerine Microsoft Entra belirteç sağlayıcısı kullanın.

**Dağıtım inceleme ilkesi:** Bu inceleme, 12 Aralık 2026'dan itibaren en az sekiz aylık çalışma süresi gerektirir. Yalnızca resmi yaşam döngüsü kanıtları, tam GA Microsoft Foundry modelinin/sürümünün/teklifinin/bölgesinde 12 Ağustos 2027'den önce kullanımdan kaldırılmayacağını gösteriyorsa dağıtım yapın. Güncel [Microsoft Foundry model kullanımdan kaldırma takvimini](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) ve [bölge kullanılabilirliğini](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)kontrol edin. Son kullanımdan kaldırma tarihinin belirtilen kesim tarihinden sonra olması, kullanımdan kaldırma tarihinin daha ileri bir tarih olduğunu kanıtlamaz. Kaynaklar gerekli çalışma süresini kanıtlamıyorsa dağıtımı yer tutucu olarak bırakın ve uyumlu olduğunuzu iddia etmeyin.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Bu yaklaşım, alışıldık OpenAI SDK iş akışını korur: kaynak uç noktası Foundry kaynağını tanımlar, ortam değişkeni anahtarı sağlar ve `model` dağıtımın adını belirtir. Geçiş ayrıntıları için bkz. [GitHub Models'tan Microsoft Foundry Models'a geçiş](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Microsoft Foundry SDK'sini kullanmaya başlayın](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)ve [OpenAI SDK'sine geçiş](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Uç AI Geliştirme Adım Adım

#### 1. Adım: Modeli Keşfetme ve Seçme
1. VS Code Etkinlik Çubuğu'ndan AI Toolkit görünümünü açın
2. Uç dağıtıma uygun modeller için Model Kataloğu'na göz atın
3. Sağlayıcıya göre filtreleyin (Microsoft Foundry Models, ONNX, Ollama) uç gereksinimlerinize göre
4. Kullanın **Oyun Alanında Dene** model özelliklerini hemen test etmek için

#### 2. Adım: Aracı Geliştirme
1. Kullanın **İstem (Aracı) Oluşturucusu'nu** uç için optimize edilmiş yapay zekâ aracı oluşturmak üzere
2. Doğal dil açıklamalarını kullanarak başlangıç istemleri oluşturun
3. Model yanıtlarına göre istemleri yineleyin ve iyileştirin
4. Aracın özelliklerini geliştirmek için MCP araçlarını entegre edin

#### 3. Adım: Test ve Değerlendirme
1. Kullanın **Toplu Çalıştır** seçili modellerde birden çok istemi test etmek için
2. İşlevselliği doğrulamak için aracı test senaryolarıyla çalıştırın
3. Yerleşik veya özel ölçümlerle doğruluğu ve performansı değerlendirin
4. Farklı modelleri ve yapılandırmaları karşılaştırın

#### 4. Adım: İnce Ayar ve Optimizasyon
1. Modelleri belirli uç kullanım senaryolarına göre özelleştirin
2. Alana özgü ince ayar uygulayın
3. Uç dağıtım kısıtlamaları için optimize edin
4. Farklı aracı yapılandırmalarını sürümleyin ve karşılaştırın

#### 5. Adım: Dağıtıma Hazırlık
1. Aracı Oluşturucu'yu kullanarak üretime hazır kod oluşturun
2. Üretim kullanımı için MCP sunucusu bağlantılarını ayarlayın
3. Uç cihazlar için dağıtım paketleri hazırlayın
4. İzleme ve değerlendirme ölçümlerini yapılandırın

## AI Toolkit Örnekleri 

Örneklerimizi Deneyin
Bu [AI Toolkit örnekleri](https://github.com/Azure-Samples/AI_Toolkit_Samples) geliştiricilerin ve araştırmacıların yapay zekâ çözümlerini etkili bir şekilde keşfedip uygulamalarına yardımcı olmak için tasarlanmıştır. 

Örneklerimiz şunları içerir:

Örnek Kod: Modelleri uygulamalarda eğitme, dağıtma veya entegre etme gibi yapay zekâ işlevlerini gösteren önceden oluşturulmuş örnekler.
Belgeler: Kullanıcıların AI Toolkit özelliklerini ve bunları nasıl kullanacaklarını anlamalarına yardımcı olan kılavuzlar ve öğreticiler.
Ön koşullar

- Visual Studio Code
- Visual Studio Code için AI Toolkit
- Microsoft Foundry proje uç noktası
- Foundry API anahtarı veya Microsoft Entra kimlik doğrulaması
- Foundry Local

## Uç Yapay Zekâ Geliştirme için En İyi Uygulamalar

### Model Seçimi
- **Boyut Kısıtlamaları**: Hedef cihazların bellek sınırlarına sığan modeller seçin
- **Çıkarım Hızı**: Gerçek zamanlı uygulamalar için hızlı çıkarım sürelerine sahip modellere öncelik verin
- **Doğruluk Dengeleri**: Model doğruluğu ile kaynak kısıtlamaları arasında denge kurun
- **Biçim Uyumluluğu**: Uç dağıtım için ONNX veya donanım için optimize edilmiş biçimleri tercih edin

### Optimizasyon Teknikleri
- **Niceleme**: Model boyutunu küçültmek ve hızı artırmak için INT8 veya INT4 niceleme kullanın
- **Budama**: Hesaplama gereksinimlerini azaltmak için gereksiz model parametrelerini kaldırın
- **Bilgi Damıtma**: Daha büyük modellerin performansını koruyan daha küçük modeller oluşturun
- **Donanım Hızlandırma**: Kullanılabilir olduğunda NPU'lardan, GPU'lardan veya özel hızlandırıcılardan yararlanın

### Geliştirme İş Akışı
- **Yinelemeli Test**: Geliştirme sırasında uç benzeri koşullarda sık sık test edin
- **Performans İzleme**: Kaynak kullanımını ve çıkarım hızını sürekli izleyin
- **Sürüm Denetimi**: Model sürümlerini ve optimizasyon ayarlarını takip edin
- **Belgelendirme**: Tüm optimizasyon kararlarını ve performans ödünleşimlerini belgeleyin

### Dağıtım Hususları
- **Kaynak İzleme**: Üretimde bellek, CPU ve güç kullanımını izleyin
- **Geri Dönüş Stratejileri**: Model hataları için geri dönüş mekanizmaları uygulayın
- **Güncelleme Mekanizmaları**: Model güncellemelerini ve sürüm yönetimini planlayın
- **Güvenlik**: Uç yapay zekâ uygulamaları için uygun güvenlik önlemlerini uygulayın

## Uç Yapay Zekâ Çerçeveleriyle Entegrasyon

### ONNX Runtime
- **Platformlar Arası Dağıtım**: ONNX modellerini farklı uç platformlarda dağıtın
- **Donanım Optimizasyonu**: ONNX Runtime'ın donanıma özgü optimizasyonlarından yararlanın
- **Mobil Destek**: Akıllı telefon ve tablet uygulamaları için ONNX Runtime Mobile kullanın
- **IoT Entegrasyonu**: ONNX Runtime'ın hafif dağıtımlarını kullanarak IoT cihazlarında dağıtım yapın

### Windows ML
- **Windows Cihazları**: Windows tabanlı uç cihazlar ve bilgisayarlar için optimize edin
- **NPU Hızlandırması**: Windows cihazlarındaki Sinir İşlem Birimlerinden yararlanın
- **DirectML**: Windows platformlarında GPU hızlandırması için DirectML kullanın
- **UWP Entegrasyonu**: Universal Windows Platform uygulamalarıyla entegre edin

### TensorFlow Lite
- **Mobil Optimizasyon**: TensorFlow Lite modellerini mobil ve gömülü cihazlarda dağıtın
- **Donanım Yetkilendiricileri**: Hızlandırma için özel donanım yetkilendiricileri kullanın
- **Mikrodenetleyiciler**: TensorFlow Lite Micro kullanarak mikrodenetleyicilere dağıtın
- **Platformlar Arası Destek**: Android, iOS ve gömülü Linux sistemlerinde dağıtım yapın

### Azure IoT Edge
- **Bulut-Uç Karma Yapısı**: Bulut eğitimini uç çıkarımıyla birleştirin
- **Modül Dağıtımı**: Yapay zekâ modellerini IoT Edge modülleri olarak dağıtın
- **Cihaz Yönetimi**: Uç cihazları ve model güncellemelerini uzaktan yönetin
- **Telemetri**: Uç dağıtımlardan performans verilerini ve model ölçümlerini toplayın

## Gelişmiş Uç Yapay Zekâ Senaryoları

### Çoklu Model Dağıtımı
- **Model Toplulukları**: Doğruluğu veya yedekliliği artırmak için birden fazla model dağıtın
- **A/B Testi**: Uç cihazlarda farklı modelleri eş zamanlı olarak test edin
- **Dinamik Seçim**: Geçerli cihaz koşullarına göre modeller seçin
- **Kaynak Paylaşımı**: Dağıtılmış birden fazla model genelinde kaynak kullanımını optimize edin

### Federatif Öğrenme
- **Dağıtık Eğitim**: Birden fazla uç cihazda model eğitin
- **Gizliliğin Korunması**: Model iyileştirmelerini paylaşırken eğitim verilerini yerel olarak tutun
- **İş Birliğine Dayalı Öğrenme**: Cihazların ortak deneyimlerden öğrenmesini sağlayın
- **Uç-Bulut Koordinasyonu**: Uç cihazlarla bulut altyapısı arasındaki öğrenmeyi koordine edin

### Gerçek Zamanlı İşleme
- **Akış İşleme**: Uç cihazlarda sürekli veri akışlarını işleyin
- **Düşük Gecikmeli Çıkarım**: Çıkarım gecikmesini en aza indirecek şekilde optimize edin
- **Toplu İşleme**: Uç cihazlardaki veri gruplarını verimli bir şekilde işleyin
- **Uyarlanabilir İşleme**: İşlemeyi geçerli cihaz özelliklerine göre ayarlayın

## Uç Yapay Zekâ Geliştirmede Sorun Giderme

### Yaygın Sorunlar
- **Bellek Kısıtlamaları**: Model, hedef cihazın belleği için çok büyük
- **Çıkarım Hızı**: Model çıkarımı gerçek zamanlı gereksinimleri karşılayamayacak kadar yavaş
- **Doğrulukta Düşüş**: Optimizasyon, model doğruluğunu kabul edilemez ölçüde düşürüyor
- **Donanım Uyumluluğu**: Model hedef donanımla uyumlu değil

### Hata Ayıklama Stratejileri
- **Performans Profili Oluşturma**: Darboğazları belirlemek için AI Toolkit'in izleme özelliklerini kullanın
- **Kaynak İzleme**: Geliştirme sırasında bellek ve CPU kullanımını izleyin
- **Artımlı Test**: Sorunları yalıtmak için optimizasyonları aşamalı olarak test edin
- **Donanım Simülasyonu**: Hedef donanımı simüle etmek için geliştirme araçlarını kullanın

### Optimizasyon Çözümleri
- **Daha İleri Niceleme**: Daha agresif niceleme teknikleri uygulayın
- **Model Mimarisi**: Uç için optimize edilmiş farklı model mimarilerini değerlendirin
- **Ön İşleme Optimizasyonu**: Veri ön işlemeyi uç kısıtlamalarına göre optimize edin
- **Çıkarım Optimizasyonu**: Donanıma özgü çıkarım optimizasyonlarını kullanın

## Kaynaklar ve Sonraki Adımlar

### Resmî Belgeler
- [AI Toolkit Geliştirici Belgeleri](https://aka.ms/AIToolkit/doc)
- [Yükleme ve Kurulum Kılavuzu](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [VS Code Akıllı Uygulamalar Belgeleri](https://code.visualstudio.com/docs/intelligentapps)
- [GitHub Models'tan Microsoft Foundry Models'a geçiş](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Microsoft Foundry Models uç noktaları](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Microsoft Foundry model kullanımdan kaldırma takvimi](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Azure AI Inference SDK'sinden OpenAI SDK'sine geçiş](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Microsoft Foundry SDK'sini kullanmaya başlayın](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) Belgeleri](https://modelcontextprotocol.io/)

### Topluluk ve Destek
- [AI Toolkit GitHub Deposu](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub Sorunları ve Özellik İstekleri](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord Topluluğu](https://aka.ms/azureaifoundry/discord)
- [VS Code Uzantı Pazaryeri](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Teknik Kaynaklar
- [ONNX Runtime Belgeleri](https://onnxruntime.ai/)
- [Ollama Belgeleri](https://ollama.ai/)
- [Windows ML Belgeleri](https://docs.microsoft.com/en-us/windows/ai/)
- [Azure AI Foundry Belgeleri](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Öğrenme Yolları
- [Uç Yapay Zekâ Temelleri Kursu](../Module01/README.md)
- [Küçük Dil Modelleri Kılavuzu](../Module02/README.md)
- [Uç Dağıtım Stratejileri](../Module03/README.md)
- [Windows Uç Yapay Zekâ Geliştirme](./windowdeveloper.md)

### Ek Kaynaklar
- **Depo İstatistikleri**: 1,8 bin+ yıldız, 150+ çatallanma, 18+ katkıda bulunan
- **Lisans**: MIT Lisansı
- **Güvenlik**: Microsoft güvenlik ilkeleri geçerlidir
- **Telemetri**: VS Code telemetri ayarlarına uyar

## Sonuç

Visual Studio Code için AI Toolkit, modern yapay zekâ geliştirmeye yönelik kapsamlı bir platform sunar ve özellikle Uç Yapay Zekâ uygulamalarında değerli olan kolaylaştırılmış aracı geliştirme özellikleri sağlar. Microsoft Foundry Models, Anthropic, OpenAI ve Google gibi sağlayıcıları destekleyen model kataloğu ile ONNX ve Ollama aracılığıyla yerel çalıştırma özelliklerini bir araya getiren araç seti, çeşitli uç dağıtım senaryoları için gereken esnekliği sunar.

Araç setinin gücü, bütünleşik yaklaşımından gelir: Playground'da model keşfi ve denemelerden Prompt Builder ile gelişmiş aracı geliştirmeye, kapsamlı değerlendirme özelliklerine ve sorunsuz MCP aracı entegrasyonuna kadar uzanır. Uç yapay zekâ geliştiricileri için bu, uç dağıtım öncesinde yapay zekâ aracılarını hızla prototipleme ve test etme, ayrıca kaynakları kısıtlı ortamlar için hızlı yineleme ve optimizasyon yapabilme anlamına gelir.

Uç yapay zekâ geliştirme açısından başlıca avantajlar şunlardır:
- **Hızlı Denemeler**: Uç dağıtıma karar vermeden önce modelleri ve aracıları hızla test edin
- **Birden Fazla Sağlayıcı Esnekliği**: En uygun uç çözümlerini bulmak için çeşitli kaynaklardaki modellere erişin
- **Yerel Geliştirme**: Çevrimdışı ve gizliliği koruyan geliştirme için ONNX ve Ollama ile test edin
- **Üretime Hazırlık**: Üretime hazır kod oluşturun ve MCP aracılığıyla harici araçlarla entegre edin
- **Kapsamlı Değerlendirme**: Uç yapay zekâ performansını doğrulamak için yerleşik ve özel ölçümleri kullanın

Yapay zekâ uç dağıtım senaryolarına doğru ilerlemeyi sürdürürken VS Code için AI Toolkit, kaynakları kısıtlı ortamlar için akıllı uygulamalar geliştirmek, test etmek ve optimize etmek üzere gereken geliştirme ortamını ve iş akışını sağlar. İster IoT çözümleri, ister mobil yapay zekâ uygulamaları ya da gömülü zekâ sistemleri geliştiriyor olun, araç setinin kapsamlı özellikleri ve bütünleşik iş akışı tüm uç yapay zekâ geliştirme yaşam döngüsünü destekler.

Süregelen geliştirme ve etkin bir toplulukla (1,8 binin üzerinde GitHub yıldızı), AI Toolkit uç dağıtım senaryoları için geliştirme yapan modern yapay zekâ geliştiricilerinin gereksinimlerini karşılamak üzere sürekli gelişerek yapay zekâ geliştirme araçlarının ön saflarında yer almaya devam ediyor.

[Sonraki: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->