# Bölüm 02: Küçük Dil Modeli Temelleri 

Bu kapsamlı temel bölüm, Küçük Dil Modellerini (KDM'leri)teorik ilkeleri, pratik uygulama stratejilerini ve üretime hazır dağıtım çözümlerini kapsayarak temel düzeyde incelemektedir. Bölüm, modern verimli yapay zekâ mimarilerini ve bunların çeşitli bilgi işlem ortamlarında stratejik olarak dağıtılmasını anlamak için gerekli kritik bilgi temelini oluşturur.

## Bölüm Mimarisi ve Aşamalı Öğrenme Çerçevesi

### **[Bölüm 1: Microsoft Phi Model Ailesinin Temelleri](./01.PhiFamily.md)**
Açılış bölümü, Microsoft'un çığır açan Phi model ailesini tanıtır ve kompakt, verimli modellerin önemli ölçüde daha düşük bilgi işlem gereksinimlerini korurken nasıl olağanüstü performans gösterebildiğini ortaya koyar. Bu temel bölüm şunları kapsar:

- **Tasarım Felsefesinin Evrimi**: Microsoft'un Phi-1'den Phi-4'e uzanan Phi ailesini geliştirme sürecinin kapsamlı incelemesi; devrim niteliğindeki "ders kitabı kalitesinde" eğitim metodolojisine ve çıkarım sırasında ölçeklendirmeye vurgu yapar
- **Önce Verimlilik Mimarisi**: Parametre verimliliği optimizasyonunun, çok modlu entegrasyon yeteneklerinin ve CPU, GPU ile uç cihazlardaki donanıma özgü optimizasyonların ayrıntılı analizi
- **Özelleştirilmiş Yetenekler**: Phi model varyantlarının yanı sıra Phi Silica ve desteklenen Windows API'sine ayrı bir girişin derinlemesine ele alınması

Bu bölüm, yenilikçi eğitim metodolojileri ve mimari optimizasyon sayesinde model verimliliği ile yeteneğinin bir arada bulunabileceği temel ilkesini ortaya koyar.

### **[Bölüm 2: Qwen Ailesinin Temelleri](./02.QwenFamily.md)**
İkinci bölüm, Alibaba'nın Qwen model ailesini ve mevcut ağırlık seçeneklerini tanıtır. Modeli kullanmadan veya yeniden dağıtmadan önce ilgili varyantın lisansını inceleyin. Başlıca odak alanları şunlardır:

- **Model Ailesine Genel Bakış**: Seçili Qwen nesillerine ve belgelenmiş yeteneklerine giriş
- **Gelişmiş Akıl Yürütme Mimarisi**: Qwen3'ün yenilikçi "düşünme modu" yeteneklerinin, uzman karışımı uygulamalarının ve kodlama için özelleştirilmiş varyantlarının ayrıntılı ele alınması (Qwen-Coder) ve matematik (Qwen-Math)
- **Ölçeklenebilir Dağıtım Seçenekleri**: Mobil cihazlardan kurumsal kümelere kadar farklı dağıtım senaryolarına olanak tanıyan, 0.5B ile 235B parametre arasındaki ölçeklerin derinlemesine analizi

Bu bölüm, model seçimini, dağıtım seçeneklerini ve her varyantın model kartını ve lisansını kontrol etmenin önemini vurgular.

### **[Bölüm 3: Gemma Ailesinin Temelleri](./03.GemmaFamily.md)**
Üçüncü bölüm, Google'ın Gemma Koşulları kapsamında sunulan açık ağırlıklı Gemma modellerini tanıtır. Bu bölüm şunları kapsar:

- **Araştırma Odaklı Yenilik**: Çığır açan Katman Başına Gömme özelliklerine sahip Gemma 3 ve Gemma 3n mimarilerinin kapsamlı ele alınması (PLE) teknolojisi ve önceliği mobil kullanım olan optimizasyon stratejileri
- **Çok Modlulukta Mükemmellik**: Kapsamlı yapay zekâ deneyimleri sunan görüntü-dil entegrasyonunun, ses işleme yeteneklerinin ve işlev çağırma özelliklerinin ayrıntılı incelenmesi
- **Mobil Odaklı Modeller**: Gemma 3n varyantlarına genel bakış ve çalışma ortamına özgü bellek gereksinimlerini kontrol etme hatırlatması

Bu bölüm, en ileri araştırmaların yeni uygulama kategorilerine olanak tanıyan pratik ve erişilebilir yapay zekâ çözümlerine nasıl dönüştürülebileceğini gösterir.

### **[Bölüm 4: BitNET Ailesinin Temelleri](./04.BitNETFamily.md)**
Dördüncü bölüm, ultra verimli yapay zekâ dağıtımının ön saflarını temsil eden, Microsoft'un 1 bitlik nicelemeye yönelik devrim niteliğindeki yaklaşımını sunar. Bu ileri düzey bölüm şunları kapsar:

- **Devrim Niteliğinde Niceleme**: Üç değerli ağırlıklar kullanan 1,58 bitlik nicelemenin kapsamlı incelenmesi {-1, 0, +1}, %55-82 enerji tasarrufu sağlarken 1,37x ile 6,17x arasında hız artışı sunar
- **Optimize Edilmiş Çıkarım Çerçevesi**: bitnet.cpp uygulamasının ayrıntılı ele alınması: [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), özel çekirdekler ve benzeri görülmemiş verimlilik artışları sağlayan platformlar arası optimizasyonlar
- **Sürdürülebilir Yapay Zekâda Liderlik**: Çevresel faydaların, yapay zekâya erişimi yaygınlaştıran dağıtım olanaklarının ve aşırı verimlilik sayesinde mümkün olan yeni uygulama senaryolarının derinlemesine analizi

Bu bölüm, devrim niteliğindeki niceleme tekniklerinin rekabetçi performansı korurken yapay zekâ verimliliğini nasıl çarpıcı biçimde artırabileceğini gösterir.

### **[Bölüm 5: Microsoft Mu Modelinin Temelleri](./05.mumodel.md)**
Beşinci bölüm, Windows'ta cihaz üzerinde dağıtım için özel olarak tasarlanmış Microsoft'un çığır açan Mu modelini inceler. Bu özelleştirilmiş bölüm şunları kapsar:

- **Önce Cihaz Mimarisi**: Windows 11 cihazlarında yerleşik olarak bulunan, Microsoft'un cihaz üzerinde çalışmaya yönelik özelleştirilmiş modelinin kapsamlı incelemesi
- **Sistem Entegrasyonu**: Windows 11 ile derin entegrasyonun ayrıntılı analizi; yapay zekânın yerel uygulama yoluyla sistem işlevselliğini nasıl geliştirebileceğini gösterir
- **Gizliliği Koruyan Tasarım**: Çevrimdışı çalışma, yerel işleme ve kullanıcı verilerini cihazda tutan gizlilik öncelikli mimarinin derinlemesine ele alınması

Bu bölüm, Windows geliştirme için Phi Silica'yı tanıtır. Kullanılabilirlik ve hızlandırma, desteklenen Windows sürümüne ve cihaza bağlıdır; dağıtım hedefi seçmeden önce resmî belgelere başvurun.

### **[Bölüm 6: Phi-Silica'nın Temelleri](./06.phisilica.md)**
Son bölüm, desteklenen cihazlarda Windows AI API'leri aracılığıyla kullanılabilen, Microsoft'un cihaz üzerinde çalışan modeli Phi Silica'yı tanıtır. Bu bölüm şunları kapsar:

- **Cihaz Desteği**: Geçerli Windows ve donanım gereksinimlerinin nasıl kontrol edileceği
- **Performans**: Ölçümlerin neden cihaza, iş yüküne ve çıkarımın NPU mu yoksa GPU mu kullandığına bağlı olduğu
- **Geliştirici Entegrasyonu**: Desteklenen Windows AI API'sine ve güncel örneklerine bağlantılar

Bu bölüm, sabit bir hız, güç değeri veya API kapsamı varsaymak yerine güncel Windows belgelerine yönlendirir.

## Kapsamlı Öğrenme Çıktıları

Bu temel bölümü tamamlayan okurlar şu konularda yetkinlik kazanacaktır:

1. **Mimariyi Anlama**: Farklı KDM tasarım felsefelerinin ve bunların dağıtım senaryolarına etkilerinin derinlemesine kavranması
2. **Performans-Verimlilik Dengesi**: Hesaplama kısıtlarına ve performans gereksinimlerine göre uygun model mimarilerini seçmeye yönelik stratejik karar verme yetenekleri
3. **Dağıtım Esnekliği**: Phi, Qwen, Gemma, BitNet ve μModel ailelerinin model yeteneklerini, donanım gereksinimlerini ve lisans koşullarını karşılaştırma
4. **Geleceğe Hazır Bakış Açısı**: Verimli yapay zekâ mimarisindeki gelişen eğilimlere ve bunların yeni nesil dağıtım stratejileri üzerindeki etkilerine ilişkin öngörüler

## Pratik Uygulama Odağı

Bölüm boyunca güçlü bir pratik yaklaşım sürdürülür ve şu unsurlara yer verilir:

- **Eksiksiz Kod Örnekleri**: İnce ayar prosedürleri, optimizasyon stratejileri ve dağıtım yapılandırmaları dâhil her model ailesi için üretime hazır uygulama örnekleri
- **Kapsamlı Karşılaştırmalı Değerlendirme**: Verimlilik ölçütleri, yetenek değerlendirmeleri ve kullanım senaryosu optimizasyonu dâhil farklı model mimarilerinin ayrıntılı performans karşılaştırmaları
- **Kurumsal Güvenlik**: Üretim düzeyinde güvenlik uygulamaları, izleme stratejileri ve güvenilir dağıtım için en iyi uygulamalar
- **Çerçeve Entegrasyonu**: Hugging Face Transformers, vLLM, ONNX Runtime ve özel optimizasyon araçları dâhil popüler çerçevelerle entegrasyona yönelik pratik kılavuz

## Stratejik Teknoloji Yol Haritası

Bölüm, geleceğe yönelik şu analizlerle sona erer:

- **Mimari Evrim**: Verimli model tasarımı ve optimizasyonundaki gelişen eğilimler
- **Donanım Entegrasyonu**: Özelleştirilmiş yapay zekâ hızlandırıcılarındaki ilerlemeler ve bunların dağıtım stratejilerine etkisi
- **Ekosistem Gelişimi**: Farklı model aileleri arasında standardizasyon çalışmaları ve birlikte çalışabilirlikteki iyileştirmeler
- **Kurumsal Benimseme**: Kurumsal yapay zekâ dağıtım planlamasına yönelik stratejik değerlendirmeler

## Gerçek Dünya Uygulama Senaryoları

Her bölüm, pratik uygulamaları kapsamlı biçimde ele alır:

- **Mobil ve Uç Bilişim**: Kaynakların kısıtlı olduğu ortamlar için optimize edilmiş dağıtım stratejileri
- **Kurumsal Uygulamalar**: İş zekâsı, otomasyon ve müşteri hizmetleri için ölçeklenebilir çözümler
- **Eğitim Teknolojisi**: Kişiselleştirilmiş öğrenme ve içerik üretimi için erişilebilir yapay zekâ
- **Küresel Dağıtım**: Çok dilli ve kültürler arası yapay zekâ uygulamaları

## Teknik Mükemmellik Standartları

Bölüm, üretime hazır uygulamayı şu unsurlar aracılığıyla vurgular:

- **Optimizasyonda Uzmanlık**: Gelişmiş niceleme teknikleri, çıkarım optimizasyonu ve kaynak yönetimi
- **Performans İzleme**: Kapsamlı ölçüm verisi toplama, uyarı sistemleri ve performans analitiği
- **Güvenlik Uygulaması**: Kurumsal düzeyde güvenlik önlemleri, gizlilik koruması ve uyumluluk çerçeveleri
- **Ölçeklenebilirlik Planlaması**: Artan bilgi işlem gereksinimlerine yönelik yatay ve dikey ölçeklendirme stratejileri

Bu temel bölüm, ileri düzey KDM dağıtım stratejileri için gerekli önkoşulu oluşturur ve başarılı uygulama için gereken teorik anlayış ile pratik yetenekleri kazandırır. Kapsamlı içeriği, okurların bilinçli mimari kararlar alabilmesini ve belirli kurumsal gereksinimlerini karşılayan, aynı zamanda gelecekteki teknolojik gelişmelere hazırlık sağlayan sağlam ve verimli yapay zekâ çözümleri uygulayabilmesini sağlar.

Bölüm, en ileri yapay zekâ araştırmaları ile pratik dağıtım gerçekleri arasındaki boşluğu kapatır ve modern KDM mimarilerinin operasyonel verimliliği, maliyet etkinliğini ve çevresel sürdürülebilirliği korurken olağanüstü performans sunabileceğini vurgular.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->