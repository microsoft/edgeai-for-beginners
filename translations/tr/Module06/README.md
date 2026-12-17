# Bölüm 06: SLM Aracılı Sistemler: Kapsamlı Bir Genel Bakış

Bu bölüm, yapay zekâ aracılarını ve Küçük Dil Modellerini (SLM'leri) üç ders üzerinden tanıtır: aracı kavramları ve belgelenmiş bir yerel entegrasyon, işlev çağırma ve Model Context Protocol (MCP). Örneklerde, her API'yi güncel belgelerine göre kontrol edebilmeniz için çalıştırılabilir Python ile kavramsal karşılaştırmalar birbirinden ayrılır.

## [Bölüm 1: Yapay Zekâ Aracıları ve Küçük Dil Modellerinin Temelleri](./01.IntroduceAgent.md)

İlk bölümde aracı kavramları, küçük modeller ve uç dağıtımındaki ödünleşimler tanıtılır. Bölümde, Microsoft Agent Framework ile Foundry Local'ı kullanan, belgelenmiş bir Python örneği yer alır. Diğer çalışma zamanlarıyla yapılan karşılaştırmalar kavramsaldır; kurulum talimatı veya doğrulanmış API örnekleri değildir.

### Ele Alınan Temel Kavramlar:
- **Aracı kavramları**: Modellerin, araçların ve uygulamaların birlikte nasıl çalıştığı
- **SLM temelleri**: Yerel model boyutunun ve kapasitesinin cihaz gereksinimlerini nasıl etkilediği
- **Uç dağıtımı ödünleşimleri**: Model biçimleri, donanım ve yerel çıkarım konusundaki değerlendirmeler
- **Belgelenmiş entegrasyon**: Bir aracıyı Foundry Local'a bağlamaya yönelik bir Python örneği

Ders, diğer çalışma zamanı yaklaşımlarını kavramsal düzeyde ele alır. Yalnızca yerel işlemenin gizliliği, güvenliği veya çevrimdışı çalışmayı garanti ettiğini ileri sürmez.

## [Bölüm 2: Küçük Dil Modellerinde İşlev Çağırma](./02.FunctionCalling.md)

İkinci bölüm, **işlev çağırma yeteneklerini**, statik dil modellerini gerçek dünyayla etkileşime girebilen dinamik yapay zekâ aracılarına dönüştüren mekanizmayı derinlemesine inceler. Bu teknik derinlemesine inceleme, niyet algılamadan yanıtın entegrasyonuna kadar tüm iş akışını ele alır.

### Temel Uygulama Alanları:
- **Sistematik İş Akışı**: Araç entegrasyonu, işlev tanımı, niyet algılama, JSON çıktı oluşturma ve harici yürütmenin ayrıntılı incelenmesi
- **Foundry Local entegrasyonu**: Güncel SDK'yı ve OpenAI ile uyumlu araç çağırma istek biçimini kullanan bir Python örneği
- **Kavramsal kalıplar**: Özel araçlara, çok adımlı iş akışlarına ve uygulama tarafında doğrulamaya ilişkin örnekler
- **Üretim Ortamına İlişkin Hususlar**: Hız sınırlama, denetim günlükleri, güvenlik önlemleri ve performans iyileştirme stratejileri

Ders, çalıştırılabilir Foundry Local örneğini; kendi güncel paketini ve hizmet kurulumunu gerektiren kavramsal veya harici barındırılan entegrasyonlardan ayırır.

## [Bölüm 3: Model Context Protocol (MCP) Entegrasyonu](./03.IntroduceMCP.md)

Son bölüm, **Model Context Protocol'ü (MCP'yi)**, yapay zekâ uygulamalarını araçlara ve verilere bağlamaya yönelik açık bir standart olarak tanıtır. Örneklerde resmî Python SDK'sı kullanılır `mcp` ve stdio ile güncel Streamable HTTP aktarımı ele alınır (2.3.0).

### Entegrasyonun Öne Çıkanları:
- **Protokol mimarisi**: Ana bilgisayarlar, istemciler, sunucular ve bunların sunduğu araçlar, kaynaklar ve istemler
- **Güncel protokol akışı**: Keşif meta verileri, durumsuz HTTP POST istekleri ve istek kapsamındaki yanıtlar
- **Aktarımlar**: Yerel alt süreçler için stdio ve ağ erişimi için Streamable HTTP; eski GET akışı artık eski sürüme aittir
- **Güvenlik**: Origin doğrulama, yerel bağlama, kimlik doğrulama, güvenilmeyen araç çıktısı ve korumalı alan kullanımı

MCP, model boyutundan veya sağlayıcıdan bağımsızdır. Bir sunucuya bağlanmak, araçlarını otomatik olarak güvenli hâle getirmez; çıktıları doğrulamak ve izinleri denetlemek ana makine uygulamasının sorumluluğundadır.

## Stratejik Çıkarımlar

Bu üç bölüm birlikte, aracıların temellerinden işlev çağırmaya ve MCP birlikte çalışabilirliğine uzanan bir ilerleme sunar:

- **Model seçimi** görev kalitesi ile cihaz kısıtlarını dengeler
- **Uygulama denetimindeki araçlar** bir modelin yeteneklerini genişletebilir
- **MCP** istemcileri ve sunucuları bağlamak için ortak bir protokol sağlar
- **Güvenlik denetimleri** uygulamanın ve sunucunun sorumluluğunda kalır

Derslerde, mevcut olduğu yerlerde belgelenmiş yerel bir entegrasyon kullanılır ve doğrulanmamış kod kalıpları kavramsal olarak açıkça işaretlenir. Örnekleri bir uygulamaya uyarlamadan önce paket sürümlerini, modelin yeteneklerini ve güvenlik davranışını doğrulayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->