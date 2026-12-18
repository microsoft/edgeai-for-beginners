# Yeni Başlayanlar İçin Edge AI'ye Giriş

![Edge AI'ye Giriş](../../translated_images/tr/cover.eb18d1b9605d754b.webp)

Şu alandaki yolculuğunuza hoş geldiniz: **Uç Yapay Zekâ** – yapay zekânın gücünü doğrudan verilerin oluşturulduğu ve kararların alınması gereken yerlere taşıyan devrim niteliğinde bir yaklaşım. Bu giriş, Edge AI'nin neden akıllı bilişimin geleceğini temsil ettiğini ve uygulamasında nasıl ustalaşabileceğinizi anlamanız için temel oluşturacaktır.

## Edge AI nedir?

Edge AI, geleneksel bulut tabanlı yapay zekâ işlemeden **yerel, cihaz üzerinde çalışan zekâya**. temel bir geçişi temsil eder. Verileri uzak sunuculara göndermek yerine Edge AI, bilgileri doğrudan uç cihazlarda işler: akıllı telefonlarda, IoT sensörlerinde, endüstriyel ekipmanlarda, otonom araçlarda ve gömülü sistemlerde.

### Edge AI Paradigması

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Bir uygulama, bulut hizmetini çağırmak yerine çıkarımı yerel olarak gerçekleştirdiğinde ağ üzerinden gidiş-dönüşü önleyebilir:
- **Daha düşük gecikme** model ve gerekli veriler yerel olarak kullanılabilir olduğunda; gerçek yanıt süresi cihaza ve iş yüküne bağlıdır
- **Veriler üzerinde daha fazla denetim** çünkü uygulama verileri bulut hizmetine göndermek yerine yerel olarak işleyebilir
- **Çevrimdışı çalışma** uygulama, model ve bağımlılıkları ağ bağlantısı gerektirmediğinde
- **Daha az veri aktarımı** ve bulut bilişimi kullanımının potansiyel olarak azalması; buna karşılık yerel donanım, enerji ve bakım maliyetleri de göz önünde bulundurulmalıdır

## Edge AI neden şimdi önemli?

### Yeniliğin Kusursuz Fırtınası

Üç teknolojik eğilim bir araya gelerek Edge AI'yi yalnızca mümkün değil, aynı zamanda vazgeçilmez hâle getirdi:

1. **Donanım Devrimi**: Modern yonga setleri (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) artık yapay zekâ hızlandırmasını kompakt ve enerji tasarruflu paketlere sığdırıyor
2. **Model Optimizasyonu**: Küçük Dil Modelleri (SLM'ler) dağıtım gereksinimlerini azaltabilir; ancak kalite ve kaynak kullanımı modele, göreve, donanıma ve optimizasyon yöntemine bağlıdır
3. **Gerçek Dünya Talebi**: Sektörler, bulut çözümlerinin sağlayamadığı anlık, gizli ve güvenilir yapay zekâya ihtiyaç duyuyor

### Temel İşletme Gereksinimleri

**Gizlilik ve Uyumluluk**
- Sağlık: Hasta bilgilerini koruyun ve kuruluş ile dağıtım için geçerli gerekliliklere uyun
- Finans: İşlem verilerine ilişkin veri yönetişimi ve veri yerleşimi gerekliliklerini uygulayın
- Üretim: Operasyonel ve mülkiyete tabi verileri yetkisiz erişime karşı koruyun

**Performans Gereksinimleri**
- Otonom araçlar: Milisaniyeler içinde hayati kararlar
- Endüstriyel otomasyon: Gerçek zamanlı kalite kontrolü ve güvenlik izleme
- Oyun ve AR/VR: Sürükleyici deneyimler, algılanabilir gecikmenin sıfır olmasını gerektirir

**Ekonomik Verimlilik**
- Telekomünikasyon: Milyonlarca IoT sensör ölçümünün yerel olarak işlenmesi
- Perakende: Yüksek bant genişliği maliyetleri olmadan mağaza içi analiz
- Akıllı şehirler: Binlerce cihaza yayılan dağıtık zekâ

## Edge AI ile Dönüşen Sektörler

### 🏭 **Üretim ve Endüstri 4.0**
- **Kestirimci Bakım**: Endüstriyel ekipmanlardaki yapay zekâ modelleri, arızalar meydana gelmeden önce bunları tahmin eder
- **Kalite Kontrolü**: Üretim hatlarında gerçek zamanlı kusur tespiti
- **Güvenlik İzleme**: Tehlikelerin anında tespiti ve bunlara müdahale
- **Tedarik Zinciri**: Her noktada akıllı envanter yönetimi

**Örnek kullanım alanı**: Yerel bir model, ekipman sensör verilerini analiz edebilir ve bakım ekibinin incelemesi gereken durumları belirlemeye yardımcı olabilir.

### 🏥 **Sağlık ve Tıbbi Cihazlar**
- **Tanısal Görüntüleme**: Bakım noktasında yapay zekâ destekli röntgen ve MR analizi
- **Hasta İzleme**: Giyilebilir cihazlarla sürekli sağlık değerlendirmesi
- **Cerrahi Destek**: İşlemler sırasında gerçek zamanlı yönlendirme
- **İlaç Keşfi**: Moleküler simülasyonların yerel olarak işlenmesi

**Örnek kullanım alanı**: Bir görüntüleme iş akışı, klinik inceleme için görüntülere öncelik verilmesine yardımcı olmak üzere modeli cihazın yakınında çalıştırabilir. Klinik amaçlı her kullanım uygun doğrulama ve gözetim gerektirir.

### 🚗 **Otonom Sistemler ve Ulaşım**
- **Sürücüsüz Araçlar**: Navigasyon ve güvenlik için saniyeden kısa sürede karar verme
- **Trafik Yönetimi**: Akıllı kavşak denetimi ve trafik akışının optimizasyonu
- **Filo Operasyonları**: Gerçek zamanlı rota optimizasyonu ve araç sağlığının izlenmesi
- **Lojistik**: Otonom depo robotları ve teslimat sistemleri

**Örnek kullanım alanı**: Bir araç, navigasyon ve sürücü destek özelliklerini desteklemek için sensör verilerini yerel olarak işleyebilir. Güvenlik açısından kritik sistemler titiz doğrulama gerektirir.

### 🏙️ **Akıllı Şehirler ve Altyapı**
- **Kamu Güvenliği**: Tehditlerin gerçek zamanlı tespiti ve acil durumlara müdahale
- **Enerji Yönetimi**: Akıllı şebeke optimizasyonu ve yenilenebilir enerjinin entegrasyonu
- **Çevresel İzleme**: Hava kalitesi, gürültü kirliliği ve iklim takibi
- **Şehir Planlaması**: Trafik akışı analizi ve altyapı optimizasyonu

**Örnek kullanım alanı**: Bir trafik sistemi, kamera veya sensör verilerini yerel olarak işleyip yalnızca trafik yönetimi için gerekli bilgileri paylaşabilir.

### 📱 **Tüketici Teknolojileri ve Mobil Cihazlar**
- **Akıllı Telefon Yapay Zekâsı**: Gelişmiş fotoğrafçılık, sesli asistanlar ve kişiselleştirme
- **Akıllı Evler**: Akıllı otomasyon ve güvenlik sistemleri
- **Giyilebilir Cihazlar**: Sağlık izleme ve fitness optimizasyonu
- **Oyun**: Gerçek zamanlı grafik iyileştirme ve oyun performansı optimizasyonu

**Örnek kullanım alanı**: Telefonlar ve bilgisayarlar, görüntü iyileştirme veya çeviri gibi özellikler için görüntü ve dil modellerini yerel olarak çalıştırabilir.

## Küçük Dil Modelleri: Edge AI'nin Motoru

### Küçük Dil Modelleri (SLM'ler)?

Küçük Dil Modelleri (SLM'ler) birçok büyük dil modeline kıyasla daha az kaynak kullanacak şekilde tasarlanmış veya uyarlanmış dil modelleridir. Boyutları ve yetenekleri modele göre değişir:

- **Phi-4**: Akıl yürütme ve dil görevleri için tasarlanmış, 14B parametreli bir model ailesi üyesi
- **Gemma 3**: Farklı varyantlarında çeşitli boyutlara ve yeteneklere sahip Google model ailesi
- **Mistral**: Bir dil modeli ailesi; seçtiğiniz modelin lisansını ve dağıtım gereksinimlerini kontrol edin
- **Qwen**: Yetenekleri ve lisansları sürüme göre değişen çok dilli bir model ailesi

### SLM'lerin Avantajı

| Özellik | Büyük Dil Modelleri | Küçük Dil Modelleri |
|------------|----------------------|----------------------|
| **Boyut** | Genellikle büyüktür, ancak modele göre değişir | Genellikle daha küçüktür, ancak modele göre değişir |
| **Bellek** | Modele, bağlama ve sunum yapılandırmasına bağlıdır | Modele, kuantizasyona, bağlama ve çalışma zamanına bağlıdır |
| **Çıkarım hızı** | Seçtiğiniz model ve iş yükü için ölçün | Hedef cihaz ve iş yükü üzerinde ölçün |
| **Dağıtım** | Genellikle sunucularda barındırılır | Gereksinimlerini karşılayan bilgisayarlarda, telefonlarda veya gömülü cihazlarda çalışabilir |
| **Maliyet** | Süregelen barındırma ve kullanım maliyetleri içerebilir | Bazı bulut çıkarım maliyetlerini ortadan kaldırır; ancak yerel donanım ve enerji kullanmaya devam eder |
| **Gizlilik** | Verilerin işlenme biçimi hizmete ve yapılandırmaya bağlıdır | Uygulama bu şekilde yapılandırıldığında yerel işleme, verilerin cihazda kalmasını sağlayabilir |

### Performans Gerçekleri

SLM'ler kısıtlı donanımlarda yararlı işler yapabilir; ancak tüm modeller ve görevler için geçerli tek bir performans değeri yoktur. Aday modelleri temsili istemlerle karşılaştırın; dağıtmayı planladığınız donanımda gecikmeyi, kaliteyi ve kaynak kullanımını ölçün.

Modele ve çalışma zamanına bağlı olarak SLM uygulamaları sohbet, kod yardımı, çeviri ve belge özetleme işlevlerini destekleyebilir.

## Öğrenme Hedefleri

Yeni Başlayanlar İçin EdgeAI kursunu tamamladığınızda şunları yapabileceksiniz:

### 🎯 **Temel Bilgiler**
- Edge AI'nin benimsenmesinin ardındaki teknik ve ticari etkenleri anlayın
- Uç ve bulut yapay zekâ mimarilerini ve uygun kullanım alanlarını karşılaştırın
- Farklı SLM ailelerinin özelliklerini ve yeteneklerini belirleyin
- Uç yapay zekâ dağıtımı için gereken donanımı analiz edin

### 🛠️ **Teknik Beceriler**
- SLM'leri çeşitli platformlarda dağıtın (Windows, mobil, gömülü, bulut-uç hibrit)
- Kuantizasyon, budama ve sıkıştırma kullanarak modelleri uçtaki kısıtlamalara göre optimize edin
- İzleme ve ölçeklendirme özelliklerine sahip, üretime hazır Edge AI uygulamaları geliştirin
- Karmaşık iş akışları için çok etmenli sistemler ve işlev çağırma çerçeveleri oluşturun

### 🏗️ **Uygulamalı Geliştirme**
- Yerel model değiştirme ve sohbet yönetimi özelliklerine sahip sohbet uygulamaları oluşturun
- RAG (Getirim Destekli Üretim) sistemlerini yerel belge işleme özellikleriyle geliştirin
- Uzmanlaşmış yapay zekâ modelleri arasında akıllıca seçim yapan model yönlendiricileri oluşturun
- Akış, sistem sağlığı izleme ve hata işleme özelliklerine sahip API çerçeveleri tasarlayın

### 🚀 **Üretim Ortamına Dağıtım**
- Model sürümleme, test ve dağıtım için SLMOps işlem hatları oluşturun
- Uç yapay zekâ uygulamaları için güvenlik en iyi uygulamalarını hayata geçirin
- Uç ve bulut işlemeyi dengeleyen ölçeklenebilir mimariler tasarlayın
- Üretim ortamındaki uç yapay zekâ sistemleri için izleme ve bakım stratejileri oluşturun

## Öğrenme Çıktıları

Kursu tamamladığınızda şunları yapabilecek donanıma sahip olacaksınız:

### **Teknik Yetkinlik**
✅ **Üretime hazır Edge AI çözümlerini dağıtın** Windows, mobil ve gömülü platformlarda  
✅ **Uç kısıtlamaları için model optimizasyonunu değerlendirin**, boyut, gecikme ve görev kalitesi üzerindeki etkileri dâhil
✅ **Akıllı etmen sistemleri oluşturun** işlev çağırma ve çok modelli düzenleme özellikleriyle  
✅ **Ölçeklenebilir uç-bulut hibrit mimariler oluşturun** kurumsal uygulamalar için

### **Sektörel Uygulamalar**
✅ **Üretim çözümleri tasarlayın** kestirimci bakım ve kalite kontrolü için  
✅ **Sağlık uygulamaları geliştirin** gizlilik mevzuatına uygun hasta verisi işleme özellikleriyle  
✅ **Otomotiv sistemleri oluşturun** gerçek zamanlı karar verme ve güvenlik için  
✅ **Akıllı şehir altyapısı oluşturun** trafik, güvenlik ve çevresel izleme için

### **Kariyer Gelişimi**
✅ **EdgeAI Çözüm Mimarı**: Kapsamlı uç yapay zekâ stratejileri tasarlayın  
✅ **Makine Öğrenimi Mühendisi (Uç Uzmanlığı)**: Uç ortamlar için modelleri optimize edin ve dağıtın  
✅ **IoT Yapay Zekâ Geliştiricisi**: Yerel işleme özelliklerine sahip akıllı IoT sistemleri oluşturun  
✅ **Mobil Yapay Zekâ Geliştiricisi**: Yerel çıkarım kullanan yapay zekâ destekli mobil uygulamalar geliştirin

## Kursun Yapısı

Bu kurs, **adım adım yetkinlik geliştirme yaklaşımını**:

### **1. Aşama: Temeller** (Modüller 01-02)
Kavramsal anlayışınızı geliştirin ve model ailelerini keşfedin

### **2. Aşama: Uygulama** (Modüller 03-04) 
Dağıtım ve optimizasyon tekniklerinde ustalaşın

### **3. Aşama: Üretim** (Modüller 05-06)
SLMOps ve gelişmiş etmen çerçevelerini öğrenin

### **4. Aşama: Uzmanlaşma** (Modüller 07-08)
Platforma özgü uygulama ve kapsamlı örnekler

## Başarı Ölçütleri

İlerlemenizi şu somut çıktılarla takip edin:

- **Portföy Projeleri**: Bir veya daha fazla örnek uygulamayı tamamlayıp belgeleyin
- **Performans Karşılaştırmaları**: Seçtiğiniz uç cihazda model gecikmesini ve kaynak kullanımını ölçün
- **Dağıtım Hedefleri**: Windows, mobil ve gömülü platformlarda çalışan uygulamalar
- **Kurumsal Hazırlık**: İzleme, ölçeklendirme ve güvenlik çerçevelerine sahip çözümler

## Başlangıç

Yapay zekâ dağıtımına ilişkin anlayışınızı dönüştürmeye hazır mısınız? Yolculuğunuz şu modülle başlıyor: **[Modül 01: EdgeAI Temelleri](./Module01/README.md)**, Burada Edge AI'yi mümkün kılan teknik temelleri keşfedecek ve sektör liderlerinin gerçek dünya vaka incelemelerini ele alacaksınız.

**Sonraki Adım**: [📚 Modül 01 - EdgeAI Temelleri →](./Module01/README.md)

---

**Yapay zekânın geleceği yerel, anlık ve gizlidir. Yeni nesil akıllı uygulamalar geliştirmek için Edge AI'de ustalaşın.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->