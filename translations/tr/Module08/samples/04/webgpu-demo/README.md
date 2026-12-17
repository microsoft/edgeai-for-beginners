# WebGPU + ONNX Runtime Demosu

Bu demo, donanım hızlandırması için WebGPU kullanarak yapay zekâ modellerinin doğrudan tarayıcıda nasıl çalıştırılacağını gösterir.

## Bu Demoda Gösterilenler

- **Tarayıcı tabanlı yapay zekâ**: Modelleri tamamen tarayıcıda çalıştırma
- **WebGPU hızlandırması**: Kullanılabilir olduğunda donanım hızlandırmalı çıkarım
- **Gizlilik öncelikli**: Cihazınızdan hiçbir veri çıkmaz
- **Kurulum gerekmez**: Uyumlu tüm tarayıcılarda çalışır
- **Sorunsuz geri dönüş**: WebGPU kullanılamıyorsa CPU'ya geçer

## Gereksinimler

**Tarayıcı uyumluluğu:**
- Chrome/WebGPU etkinleştirilmiş Edge 113+
- WebGPU durumunu kontrol edin: `chrome://gpu`
- WebGPU'yu etkinleştirin: `chrome://flags/#enable-unsafe-webgpu`

## Demoyu Çalıştırma

### Seçenek 1: Yerel Sunucu (Önerilen)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Seçenek 2: VS Code Live Server

1. VS Code'da "Live Server" eklentisini yükleyin
2. Sağ tıklayın `index.html` → "Live Server ile aç"
3. Demo tarayıcıda otomatik olarak açılır

## Görecekleriniz

1. **WebGPU algılama**: Tarayıcı uyumluluğunu kontrol eder
2. **Model yükleme**: MNIST sınıflandırıcısını indirir ve başlatır
3. **Çıkarım yürütme**: Örnek veriler üzerinde tahmin yapar
4. **Performans ölçümleri**: Yükleme süresini ve çıkarım hızını gösterir
5. **Sonuçların görüntülenmesi**: Tahmin güven skoru ve ham çıktılar

## Beklenen Performans

| Yürütme sağlayıcısı | Model yükleme | Çıkarım | Notlar |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 sn | ~10-50 ms | Donanım hızlandırmalı |
| **CPU (WASM)** | ~2-5 sn | ~50-200 ms | Yazılım geri dönüşü |

## Sorun Giderme

**WebGPU Kullanılamıyor:**
- Chrome'u güncelleyin/Edge 113+
- WebGPU'yu etkinleştirin: `chrome://flags`
- GPU sürücülerinin güncel olduğunu kontrol edin
- Demo otomatik olarak CPU'ya geçer

**Yükleme Hataları:**
- HTTP üzerinden sunulduğundan emin olun (file: değil//)
- Modelin indirilmesi için ağ bağlantısını kontrol edin
- CORS'un ONNX modelini engellemediğini doğrulayın

**Performans Sorunları:**
- WebGPU, CPU'ya kıyasla önemli ölçüde hız sağlar
- Modelin indirilmesi nedeniyle ilk çalıştırma daha yavaş olabilir
- Sonraki çalıştırmalarda tarayıcı önbelleği kullanılır

## Foundry Local ile Entegrasyon

Bu WebGPU demosu, aşağıdakileri göstererek Foundry Local'ı tamamlar:

- **İstemci tarafında çıkarım** en üst düzey gizlilik için
- **Çevrimdışı çalışma olanağı** internet olmadığında  
- **Uç dağıtım** kaynakları kısıtlı ortamlar için
- **Hibrit mimariler** yerel ve sunucu tarafı çıkarımı birleştiren

Üretim uygulamaları için şunları değerlendirin:
- Sunucu tarafı çıkarım için Foundry Local'ı kullanın
- İstemci tarafı ön işleme/son işleme için WebGPU kullanın
- Yerel/uzak çıkarım arasında akıllı yönlendirme uygulayın

## Teknik Ayrıntılar

**Kullanılan Model:**
- MNIST rakam sınıflandırıcısı (ONNX biçimi)
- Girdi: 28x28 gri tonlamalı görüntüler
- Çıktı: 10 sınıflı olasılık dağılımı
- Boyut: ~500 KB (hızlı indirme)

**ONNX Runtime Web:**
- GPU hızlandırması için WebGPU yürütme sağlayıcısı
- CPU geri dönüşü için WASM yürütme sağlayıcısı
- Otomatik optimizasyon ve grafik optimizasyonu

**Tarayıcı API'leri:**
- Donanıma erişim için WebGPU
- Arka plan işlemleri için Web Workers (gelecekte iyileştirme)
- Verimli hesaplama için WebAssembly

## Sonraki Adımlar

- Özel ONNX modelleriyle deneyin
- Gerçek görüntü yükleme ve sınıflandırma özelliğini uygulayın
- Daha büyük modeller için akışlı çıkarım ekleyin
- Kamera/ve mikrofon girişini entegre edin

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->