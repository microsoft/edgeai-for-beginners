# Bölüm 05: SLMOps - Küçük Dil Modeli Operasyonlarına Kapsamlı Bir Kılavuz

## Genel Bakış

SLMOps (Küçük Dil Modeli Operasyonları) verimliliğe, maliyet etkinliğine ve uç bilişim yeteneklerine öncelik veren, yapay zekâ dağıtımına yönelik devrim niteliğinde bir yaklaşımı temsil eder. Bu kapsamlı kılavuz, temel kavramları anlamaktan üretime hazır dağıtımları uygulamaya kadar SLM operasyonlarının tüm yaşam döngüsünü ele alır.

---

## [Bölüm 1: SLMOps'a Giriş](./01.IntroduceSLMOps.md)

**Uç Noktada Yapay Zekâ Operasyonlarında Devrim**

Bu temel bölüm, geleneksel büyük ölçekli yapay zekâ operasyonlarından Küçük Dil Modeli Operasyonlarına geçiş paradigmasını tanıtıyor (SLMOps). SLMOps'un, maliyet verimliliğini ve gizlilik uyumluluğunu korurken yapay zekâyı geniş ölçekte dağıtmanın kritik zorluklarını nasıl ele aldığını keşfedeceksiniz.

**Öğrenecekleriniz:**
- Modern yapay zekâ stratejisinde SLMOps'un ortaya çıkışı ve önemi
- SLM'lerin performans ile kaynak verimliliği arasındaki boşluğu nasıl kapattığı
- Akıllı kaynak yönetimi ve gizliliği önceleyen mimari dâhil temel operasyonel ilkeler
- Gerçek dünyadaki uygulama zorlukları ve çözümleri
- Stratejik iş etkisi ve rekabet avantajları

**Temel Çıkarım:** SLMOps, gelişmiş dil işleme yeteneklerini sınırlı teknik altyapıya sahip kuruluşların kullanımına sunarak yapay zekâ dağıtımını demokratikleştirir; böylece daha hızlı geliştirme döngülerine ve daha öngörülebilir işletim maliyetlerine olanak tanır.

---

## [Bölüm 2: Model Damıtma - Kuramdan Uygulamaya](./02.SLMOps-Distillation.md)

**Bilgi Aktarımıyla Verimli Modeller Oluşturma**

Model damıtma, büyük modellerin performansını koruyan daha küçük ve verimli modeller oluşturmanın temel tekniğidir. Bu bölüm, büyük öğretmen modellerinden küçük öğrenci modellere bilgi aktaran damıtma iş akışlarının uygulanmasına yönelik kapsamlı bir kılavuz sunar.

**Öğrenecekleriniz:**
- Model damıtmanın temel kavramları ve faydaları
- İki aşamalı damıtma süreci: sentetik veri oluşturma ve öğrenci modeli eğitimi
- DeepSeek V3 ve Phi-4-mini gibi son teknoloji modelleri kullanan uygulama stratejileri
- Uygulamalı örneklerle Azure ML damıtma iş akışları
- Hiperparametre ayarlama ve değerlendirme stratejileri için en iyi uygulamalar
- Önemli maliyet ve performans iyileştirmelerini gösteren gerçek dünya vaka çalışmaları

**Temel Çıkarım:** Model damıtma, kuruluşların özgün model doğruluğunun %92'sini korurken çıkarım süresini %85, bellek gereksinimlerini ise %95 azaltmasını sağlar; böylece gelişmiş yapay zekâ yeteneklerinin pratikte kullanıma sunulmasını mümkün kılar.

---

## [Bölüm 3: İnce Ayar - Modelleri Belirli Görevlere Uyarlama](./03.SLMOps-Finetuing.md)

**Önceden Eğitilmiş Modelleri Benzersiz Gereksinimlerinize Uyarlama**

İnce ayar, genel amaçlı modelleri belirli kullanım senaryolarınıza ve alanlarınıza göre uyarlanmış uzmanlaşmış çözümlere dönüştürür. Bu bölüm, temel parametre ayarlamalarından LoRA ve QLoRA gibi verimli model özelleştirme tekniklerine kadar her şeyi ele alır.

**Öğrenecekleriniz:**
- İnce ayar yöntemlerine ve uygulamalarına kapsamlı bir bakış
- Farklı ince ayar türleri: tam ince ayar, parametre açısından verimli ince ayar (PEFT)ve göreve özgü yaklaşımlar
- Pratik örneklerle Microsoft Olive kullanarak uygulamalı çalışma
- Çoklu adaptör eğitimi ve hiperparametre optimizasyonu dâhil gelişmiş teknikler
- Veri hazırlama, eğitim yapılandırması ve kaynak yönetimi için en iyi uygulamalar
- Başarılı ince ayar projeleri için yaygın zorluklar ve kanıtlanmış çözümler

**Temel Çıkarım:** Microsoft Olive gibi araçlarla yapılan ince ayar, kuruluşların önceden eğitilmiş modelleri performans ve kaynak kısıtlarını gözeterek belirli ihtiyaçlara verimli biçimde uyarlamasını sağlar; böylece son teknoloji yapay zekâ çeşitli uygulamalarda erişilebilir hâle gelir.

---

## [Bölüm 4: Dağıtım - Üretime Hazır Model Uygulaması](./04.SLMOps.Deployment.md)

**Foundry Local ile İnce Ayarı Yapılmış Modelleri Üretime Taşıma**

Son bölüm, model dönüştürme, niceleme ve üretim yapılandırmasını ele alarak kritik dağıtım aşamasına odaklanır. İnce ayarı yapılmış, niceleştirilmiş modelleri en iyi performans ve kaynak kullanımı için Foundry Local ile nasıl dağıtacağınızı öğreneceksiniz.

**Öğrenecekleriniz:**
- Eksiksiz ortam kurulumu ve araç yükleme işlemleri
- Farklı dağıtım senaryolarına yönelik model dönüştürme ve niceleme teknikleri
- Modele özgü optimizasyonlarla Foundry Local dağıtım yapılandırması
- Performans kıyaslaması ve kalite doğrulama yöntemleri
- Yaygın dağıtım sorunlarını giderme ve optimizasyon stratejileri
- Üretim izleme ve bakım için en iyi uygulamalar

**Temel Çıkarım:** Niceleme teknikleriyle doğru dağıtım yapılandırması, kabul edilebilir model kalitesini korurken boyutu %75'e kadar azaltabilir ve çeşitli donanım yapılandırmalarında verimli üretim dağıtımlarına olanak tanır.

---

## Başlarken

Bu kılavuz, temel kavramları anlamaktan üretime hazır dağıtımları uygulamaya kadar SLMOps yolculuğunun tüm aşamalarında size eşlik etmek üzere tasarlanmıştır. Her bölüm bir öncekinin üzerine inşa edilir ve hem kuramsal anlayış hem de uygulamalı beceriler kazandırır.

İster model dağıtımını optimize etmek isteyen bir veri bilimci, ister yapay zekâ operasyonlarını uygulayan bir DevOps mühendisi, ister kuruluşunuz için SLMOps'u değerlendiren teknik bir lider olun; bu kapsamlı kılavuz, Küçük Dil Modeli Operasyonlarını başarıyla uygulamak için gereken bilgi ve araçları sunar.

**Başlamaya hazır mısınız?** SLMOps'un temel ilkelerini anlamak ve sonraki bölümlerde ele alınan ileri düzey uygulama teknikleri için sağlam bir temel oluşturmak üzere 1. Bölümden başlayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->