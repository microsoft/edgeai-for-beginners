# Modül 08 Örnekleri: Foundry Local Geliştirme Kılavuzu

## Genel Bakış

Bu kapsamlı koleksiyon, üretime hazır yapay zekâ uygulamaları geliştirmek için hem **Foundry Local SDK** hem de **Kabuk Komutları** yaklaşımlarını gösterir. Her örnek, temel REST entegrasyonundan gelişmiş çoklu aracı sistemlerine kadar uç yapay zekâ geliştirmenin farklı yönlerini sergiler.

Python örnekleri Foundry Local Python SDK 2.5.0'ı kullanır. Örnekler başlatır
`FoundryLocalManager`, açıkça indirir/katalogdan bir modeli yükler, ardından
isteğe bağlı HTTP hizmetini başlatır ve `manager.urls[0]` OpenAI ile uyumlu istekler için kullanır.
Harici istemciler, tarafından bildirilen uç noktayı kullanabilir `foundry server status`.

## Geliştirme Yaklaşımı: SDK mı, Kabuk Komutları mı?

### Şu Durumlarda Foundry Local SDK'yı Kullanın:

- **Programatik Denetim**: Aracı yaşam döngüsü, değerlendirme veya dağıtım iş akışları üzerinde tam denetime ihtiyacınız varsa
- **Özel Araçlar**: Foundry Local çevresinde otomasyon geliştiriyorsanız (CI/CD entegrasyonu, çoklu aracı düzenlemesi)
- **Ayrıntılı Erişim**: Ayrıntılı aracı meta verileri, sürüm oluşturma veya değerlendirme çalıştırıcısı denetimi gerekiyorsa
- **Python Entegrasyonu**: Python ağırlıklı ortamlarda çalışıyorsanız veya Foundry mantığını daha kapsamlı uygulamalara yerleştiriyorsanız
- **Kurumsal İş Akışları**: Microsoft referans mimarileriyle uyumlu modüler iş akışları ve tekrarlanabilir değerlendirme işlem hatları uyguluyorsanız

### Şu Durumlarda Kabuk Komutlarını Kullanın:

- **Hızlı Test**: Hızlı yerel testler yapıyor, aracıları elle başlatıyor veya kurulumu doğruluyorsanız
- **Basit CLI Kullanımı**: Başlatma için basit CLI işlemlerine ihtiyaç duyuyorsanız/aracıları durdurma, günlükleri denetleme veya temel değerlendirmeler yapma
- **Hafif Otomasyon**: Tam SDK entegrasyonu gerektirmeden basit otomasyon betikleri yazıyorsanız
- **Hızlı Yineleme**: Özellikle kısıtlı ortamlarda veya kaynak grubu düzeyindeki dağıtımlarda hata ayıklama ve geliştirme döngüleri için
- **Kurulum ve Doğrulama**: İlk ortam yapılandırması ve hızlı doğrulama görevleri için

## En İyi Uygulamalar ve Önerilen İş Akışı

Aracı yaşam döngüsü yönetimi, bağımlılık takibi ve en az ayrıcalıkla tekrarlanabilirlik ilkelerine dayalı olarak:

### Aşama 1: Temel Hazırlık ve Kurulum
1. **Kabuk Komutlarıyla Başlayın** ilk kurulum ve hızlı doğrulama için
2. **Ortamı Doğrulayın** CLI araçları ve temel model dağıtımını kullanarak
3. **Bağlantıyı Test Edin** basit REST çağrıları ve sistem durumu denetimleriyle

### Aşama 2: Geliştirme ve Entegrasyon
1. **SDK'ya Geçin** ölçeklenebilir, izlenebilir iş akışları için
2. **Programatik Denetim Uygulayın** karmaşık aracı etkileşimleri için
3. **Özel Araçlar Geliştirin** topluluk tarafından kullanılmaya hazır şablonlar ve Azure OpenAI entegrasyonu için

### Aşama 3: Üretim ve Ölçeklendirme
1. **Hibrit Yaklaşım** operasyonlar için CLI'ı, uygulama mantığı için SDK'yı birleştirerek
2. **Kurumsal Entegrasyon** izleme, günlük kaydı ve dağıtım işlem hatlarıyla
3. **Topluluğa Katkı** yeniden kullanılabilir şablonlar ve en iyi uygulamalar aracılığıyla

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->