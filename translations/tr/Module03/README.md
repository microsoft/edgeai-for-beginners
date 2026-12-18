# Bölüm 03: Küçük Dil Modellerini Dağıtma (SLM'ler)

Bu kapsamlı bölüm, Küçük Dil Modellerinin (SLM'lerin) dağıtımını ele alarak tüm yaşam döngülerini inceliyor; teorik temelleri, uygulamaya yönelik stratejileri ve üretime hazır kapsayıcı çözümlerini kapsıyor. Bölüm, okuyucuları temel kavramlardan gelişmiş dağıtım senaryolarına taşıyan üç aşamalı bölümden oluşuyor.

## Bölüm Yapısı ve Öğrenme Yolculuğu

### **[Bölüm 1: SLM'lerle İleri Düzey Öğrenme - Temeller ve Optimizasyon](./01.SLMAdvancedLearning.md)**
İlk bölüm, Küçük Dil Modellerini ve bunların uç yapay zekâ dağıtımlarındaki stratejik önemini anlamak için gereken teorik temeli oluşturuyor. Bu bölüm şunları kapsıyor:

- **Parametre Sınıflandırma Çerçevesi**: Mikro SLM'lerden başlayan SLM kategorilerinin ayrıntılı incelemesi (100 M-1,4 B parametre) Orta Boy SLM'lere (14 B-30 B parametre)kadar; her model katmanı için donanım gereksinimleri ve bellek ayak izi analizleriyle birlikte Phi-4-mini-3.8B, Qwen3 serisi ve Google Gemma3 gibi modellere özellikle odaklanılıyor
- **İleri Düzey Optimizasyon Teknikleri**: Llama.cpp, Microsoft Olive ve Apple MLX çerçevelerini kullanan kuantizasyon yöntemlerinin kapsamlı açıklaması; pratik kod örnekleriyle kuantizasyon işlem hatları ve karşılaştırma sonuçlarını gösteren en yeni BitNET 1 bit kuantizasyonu da buna dâhil
- **Model Edinme Stratejileri**: Kurumsal düzeyde SLM dağıtımı için Hugging Face ekosisteminin ve Azure AI Foundry Model Catalog'un derinlemesine analizi; programatik model indirme, doğrulama ve biçim dönüştürme için kod örnekleriyle birlikte
- **Geliştirici API'leri**: Python, C++ ve C dillerinde kod örnekleri# modellerin nasıl yükleneceğini, çıkarımın nasıl gerçekleştirileceğini ve PyTorch, TensorFlow ve ONNX Runtime gibi popüler çerçevelerle nasıl tümleştirileceğini gösteriyor

Bu temel bölüm, SLM'leri uç bilişim senaryoları için ideal kılan operasyonel verimlilik, dağıtım esnekliği ve maliyet etkinliği arasındaki dengeyi vurguluyor; geliştiricilerin projelerinde doğrudan uygulayabileceği pratik kod örnekleri de sunuyor.

### **[Bölüm 2: Yerel Ortamda Dağıtım - Gizliliği Önceleyen Çözümler](./02.DeployingSLMinLocalEnv.md)**
İkinci bölüm, teoriden uygulamaya geçerek veri egemenliğine ve operasyonel bağımsızlığa öncelik veren yerel dağıtım stratejilerine odaklanıyor. Öne çıkan konular şunlar:

- **Ollama Evrensel Platformu**: Geliştirici dostu iş akışlarına, model yaşam döngüsü yönetimine ve Modelfiles aracılığıyla özelleştirmeye vurgu yapan, platformlar arası dağıtımın kapsamlı incelemesi; eksiksiz REST API tümleştirme örnekleri ve CLI otomasyon betikleriyle birlikte
- **Microsoft Foundry Local**: ONNX tabanlı optimizasyon, Windows ML tümleştirmesi ve kapsamlı güvenlik özellikleriyle kurumsal düzeyde dağıtım çözümleri; ayrıca C# yerel uygulama tümleştirmesine yönelik Python kodu örnekleri
- **Karşılaştırmalı Analiz**: Teknik mimariyi, performans özelliklerini ve kullanım senaryolarına yönelik optimizasyon yönergelerini kapsayan ayrıntılı çerçeve karşılaştırması; farklı donanımlarda çıkarım hızını ve bellek kullanımını değerlendirmek için kıyaslama koduyla birlikte
- **API Tümleştirmesi**: Yerel SLM dağıtımlarını kullanarak web hizmetleri, sohbet uygulamaları ve veri işleme işlem hatları oluşturmayı gösteren örnek uygulamalar; Node.js, Python Flask/FastAPI ve ASP.NET Core'da kod örnekleriyle birlikte
- **Test Çerçeveleri**: SLM uygulamalarında birim ve tümleştirme testleri örnekleri de dâhil olmak üzere, model kalitesini güvence altına almaya yönelik otomatik test yaklaşımları

Bu bölüm, kuruluşların dağıtım ortamları üzerinde tam denetimi korurken gizliliği güvence altına alan yapay zekâ çözümlerini uygulamalarına yönelik pratik rehberlik ve geliştiricilerin kendi gereksinimlerine uyarlayabileceği kullanıma hazır kod örnekleri sunuyor.

### **[Bölüm 3: Bulutta Kapsayıcılarla Dağıtım - Üretim Ölçeğinde Çözümler](./03.DeployingSLMinCloud.md)**
Son bölüm, Microsoft'un Phi-4-mini-instruct modelini başlıca örnek olay olarak ele alarak gelişmiş kapsayıcılı dağıtım stratejilerine odaklanıyor. Bu bölüm şunları kapsıyor:

- **vLLM Dağıtımı**: OpenAI uyumlu API'lerle yüksek performanslı çıkarım optimizasyonu, gelişmiş GPU hızlandırması ve üretim düzeyinde yapılandırma; eksiksiz Dockerfile'lar, Kubernetes bildirimleri ve performans ayarlama parametreleriyle birlikte
- **Ollama Kapsayıcı Orkestrasyonu**: Docker Compose, model optimizasyonu çeşitleri ve web arayüzü tümleştirmesiyle basitleştirilmiş dağıtım iş akışları; otomatik dağıtım ve test için CI/CD işlem hattı örnekleriyle birlikte
- **ONNX Runtime Uygulaması**: Kapsamlı model dönüştürme, kuantizasyon stratejileri ve platformlar arası uyumlulukla uç için optimize edilmiş dağıtım; model optimizasyonu ve dağıtımına yönelik ayrıntılı kod örnekleriyle birlikte
- **İzleme ve Gözlemlenebilirlik**: Prometheus'un uygulanması/Özel ölçümler içeren Grafana panolarıyla SLM performansının izlenmesi; uyarı yapılandırmaları ve günlük toplama dâhil
- **Yük Dengeleme ve Ölçeklendirme**: CPU/kullanımı ve istek örüntülerine dayalı otomatik ölçeklendirme yapılandırmalarıyla yatay ve dikey ölçeklendirme stratejilerinin pratik örnekleri
- **Güvenliği Sıkılaştırma**: Ayrıcalıkların azaltılması, ağ ilkeleri ve API anahtarlarıyla modele erişim kimlik bilgilerinin yönetimi dâhil kapsayıcı güvenliği için en iyi uygulamalar

Her dağıtım yaklaşımı, geliştiricilerin dağıtım iş akışlarında doğrudan uygulayabileceği eksiksiz yapılandırma örnekleri, test prosedürleri, üretime hazırlık kontrol listeleri ve altyapı kodu şablonlarıyla sunuluyor.

## Temel Öğrenme Çıktıları

Okuyucular bu bölümü tamamladıklarında şu konularda yetkinlik kazanacak:

1. **Stratejik Model Seçimi**: Parametre sınırlarını anlama ve kaynak kısıtlamalarıyla performans gereksinimlerine göre uygun SLM'leri seçme
2. **Optimizasyonda Uzmanlaşma**: Performans ile verimlilik arasında en uygun dengeye ulaşmak için farklı çerçevelerde gelişmiş kuantizasyon tekniklerini uygulama
3. **Dağıtım Esnekliği**: Kuruluşun gereksinimlerine göre gizlilik odaklı yerel çözümlerle ölçeklenebilir kapsayıcılı dağıtımlar arasından seçim yapma
4. **Üretime Hazırlık**: Kurumsal düzeyde SLM dağıtımları için izleme, güvenlik ve ölçeklendirme sistemlerini yapılandırma

## Uygulamaya Yönelik Odak ve Gerçek Dünya Uygulamaları

Bölüm boyunca güçlü bir uygulama odaklılık korunuyor ve şu konular ele alınıyor:

- **Uygulamalı Örnekler**: Eksiksiz yapılandırma dosyaları, API test prosedürleri ve dağıtım betikleri
- **Performans Kıyaslaması**: Çıkarım hızı, bellek kullanımı ve kaynak gereksinimlerinin ayrıntılı karşılaştırmaları
- **Güvenlik Hususları**: Kurumsal düzeyde güvenlik uygulamaları, uyumluluk çerçeveleri ve veri koruma stratejileri
- **En İyi Uygulamalar**: İzleme, ölçeklendirme ve bakım için üretimde başarısı kanıtlanmış yönergeler

## Geleceğe Hazır Bakış Açısı

Bölüm, aşağıdakiler dâhil olmak üzere gelişmekte olan eğilimlere yönelik ileriye dönük değerlendirmelerle sona eriyor:

- Verimlilik oranları iyileştirilmiş gelişmiş model mimarileri
- Uzmanlaşmış yapay zekâ hızlandırıcılarıyla daha derin donanım tümleştirmesi
- Standartlaşma ve birlikte çalışabilirliğe doğru gelişen ekosistem
- Gizlilik ve uyumluluk gereksinimlerinin yön verdiği kurumsal benimseme örüntüleri

Bu kapsamlı yaklaşım, okuyucuların hem güncel SLM dağıtım zorluklarıyla hem de gelecekteki teknolojik gelişmelerle başa çıkmaya hazır olmasını sağlar; özel kurumsal gereksinim ve kısıtlamalarıyla uyumlu, bilinçli kararlar almalarına yardımcı olur.

Bu bölüm, hem hemen uygulanabilecek pratik bir rehber hem de uzun vadeli yapay zekâ dağıtım planlaması için stratejik bir kaynak işlevi görüyor. Başarılı SLM dağıtımlarını tanımlayan yetenek, verimlilik ve operasyonel mükemmellik arasındaki kritik dengeyi vurguluyor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->