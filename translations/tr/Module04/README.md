# Bölüm 04: Model Biçimi Dönüştürme ve Kuantizasyon - Bölüm Özeti

EdgeAI'nin ortaya çıkışı, gelişmiş makine öğrenimi yeteneklerini kaynakları kısıtlı cihazlarda kullanıma sunmak için model biçimi dönüştürme ve kuantizasyonu temel teknolojiler hâline getirmiştir. Bu kapsamlı bölüm, uç dağıtım senaryoları için modelleri anlamaya, uygulamaya ve optimize etmeye yönelik eksiksiz bir kılavuz sunar.

## 📚 Bölüm Yapısı ve Öğrenme Yolu

Bu bölüm, uç bilişim için model optimizasyonuna ilişkin kapsamlı bir anlayış oluşturmak üzere öncekinin üzerine inşa edilen, aşamalı yedi bölümden oluşur:

---

## [Bölüm 1: Model Biçimi Dönüştürme ve Kuantizasyonun Temelleri](./01.Introduce.md)

### 🎯 Genel Bakış
Bu temel bölüm, uç bilişim ortamlarında model optimizasyonunun kuramsal çerçevesini oluşturur; 1 bit ile 8 bit hassasiyet düzeyleri arasındaki kuantizasyon sınırlarını ve temel biçim dönüştürme stratejilerini ele alır.

**Temel Konular:**
- Hassasiyet sınıflandırma çerçevesi (çok düşük, düşük, orta hassasiyet)
- GGUF ve ONNX biçimlerinin avantajları ve kullanım alanları
- İşletim verimliliği ve dağıtım esnekliği açısından kuantizasyonun faydaları
- Performans karşılaştırmaları ve bellek ayak izi kıyaslamaları

**Öğrenme Kazanımları:**
- Kuantizasyon sınırlarını ve sınıflandırmalarını anlama
- Uygun biçim dönüştürme tekniklerini belirleme
- Uç dağıtım için gelişmiş optimizasyon stratejilerini öğrenme

---

## [Bölüm 2: Llama.cpp Uygulama Kılavuzu](./02.Llamacpp.md)

### 🎯 Genel Bakış
Çeşitli donanım yapılandırmalarında en az kurulumla Büyük Dil Modeli çıkarımını verimli kılan güçlü bir C++ çerçevesi olan Llama.cpp'yi uygulamaya yönelik kapsamlı bir eğitim.

**Temel Konular:**
- Windows, macOS ve Linux platformlarında kurulum
- GGUF biçimine dönüştürme ve çeşitli kuantizasyon düzeyleri (Q2_K ile Q8_0)
- CUDA, Metal, OpenCL ve Vulkan ile donanım hızlandırma
- Python entegrasyonu ve üretim ortamına dağıtım stratejileri

**Öğrenme Kazanımları:**
- Platformlar arası kuruluma ve kaynak kodundan derlemeye hâkim olma
- Model kuantizasyonu ve optimizasyon tekniklerini uygulama
- REST API entegrasyonuyla modelleri sunucu modunda dağıtma

---

## [Bölüm 3: Microsoft Olive Optimizasyon Paketi](./03.MicrosoftOlive.md)

### 🎯 Genel Bakış
Farklı donanım platformlarında kurumsal düzeyde model dağıtımı için tasarlanmış, 40'tan fazla yerleşik optimizasyon bileşenine sahip ve donanım farkındalığı bulunan model optimizasyon araç takımı Microsoft Olive'in incelenmesi.

**Temel Konular:**
- Dinamik ve statik kuantizasyonla otomatik optimizasyon özellikleri
- CPU, GPU ve NPU dağıtımı için donanım farkındalıklı zekâ
- Yaygın model desteği (Llama, Phi, Qwen, Gemma) kutudan çıktığı hâliyle
- Azure ML ve üretim iş akışlarıyla kurumsal entegrasyon

**Öğrenme Kazanımları:**
- Çeşitli model mimarileri için otomatik optimizasyondan yararlanma
- Platformlar arası dağıtım stratejilerini uygulama
- Kurumsal kullanıma hazır optimizasyon işlem hatları oluşturma

---

## [Bölüm 4: OpenVINO Araç Takımı Optimizasyon Paketi](./04.openvino.md)

### 🎯 Genel Bakış
Intel'in OpenVINO araç takımının kapsamlı incelemesi: Gelişmiş Neural Network Compression Framework yetenekleriyle bulut, şirket içi ve uç ortamlarda yüksek performanslı yapay zekâ çözümleri dağıtmaya yönelik açık kaynaklı bir platform. (NNCF) yetenekleri.

**Temel Konular:**
- Donanım hızlandırmalı, platformlar arası dağıtım (CPU, GPU, VPU, AI hızlandırıcıları)
- Neural Network Compression Framework (NNCF) gelişmiş kuantizasyon ve budama için
- Büyük dil modeli optimizasyonu ve dağıtımı için OpenVINO GenAI
- Kurumsal düzeyde model sunucusu yetenekleri ve ölçeklenebilir dağıtım stratejileri

**Öğrenme Kazanımları:**
- OpenVINO model dönüştürme ve optimizasyon iş akışlarında uzmanlaşma
- NNCF ile gelişmiş kuantizasyon tekniklerini uygulama
- Model Server ile optimize edilmiş modelleri çeşitli donanım platformlarında dağıtma

---

## [Bölüm 5: Apple MLX Çerçevesini Derinlemesine İnceleme](./05.AppleMLX.md)

### 🎯 Genel Bakış
Apple Silicon üzerinde verimli makine öğrenimi için özel olarak tasarlanmış devrim niteliğindeki Apple MLX çerçevesinin kapsamlı ele alınışı; Büyük Dil Modeli yeteneklerine ve yerel dağıtıma odaklanır.

**Temel Konular:**
- Birleşik bellek mimarisinin avantajları ve Metal Performance Shaders
- LLaMA, Mistral, Phi-3, Qwen ve Code Llama modelleri desteği
- Verimli model özelleştirmesi için LoRA ile ince ayar
- Hugging Face entegrasyonu ve kuantizasyon desteği (4 bit ve 8 bit)

**Öğrenme Kazanımları:**
- LLM dağıtımı için Apple Silicon optimizasyonunda uzmanlaşma
- İnce ayar ve model özelleştirme tekniklerini uygulama
- Gelişmiş gizlilik özellikleriyle kurumsal yapay zekâ uygulamaları oluşturma

---

## [Bölüm 6: Uç Yapay Zekâ Geliştirme İş Akışının Sentezi](./06.workflow-synthesis.md)

### 🎯 Genel Bakış
Tüm optimizasyon çerçevelerinin birleşik iş akışları, karar matrisleri ve mobil, masaüstü ve bulut ortamları dâhil olmak üzere çeşitli platform ve kullanım alanlarında üretime hazır Uç Yapay Zekâ dağıtımı için en iyi uygulamalar hâlinde kapsamlı sentezi.

**Temel Konular:**
- Birden fazla optimizasyon çerçevesini bütünleştiren birleşik iş akışı mimarisi
- Çerçeve seçimi karar ağaçları ve performans ödünleşimlerinin analizi
- Üretime hazır olma doğrulaması ve kapsamlı dağıtım stratejileri
- Gelişen donanım ve model mimarilerine uyum sağlama stratejileri

**Öğrenme Kazanımları:**
- Gereksinim ve kısıtlamalara göre sistematik çerçeve seçimine hâkim olma
- Kapsamlı izleme özellikleriyle üretim düzeyinde Uç Yapay Zekâ işlem hatları uygulama
- Gelişen teknolojiler ve gereksinimlerle birlikte evrilen uyarlanabilir iş akışları tasarlama

---

## [Bölüm 7: Qualcomm QNN Optimizasyon Paketi](./07.QualcommQNN.md)

### 🎯 Genel Bakış
Qualcomm QNN'nin kapsamlı incelemesi (Qualcomm Neural Network), mobil ve uç cihazlarda en yüksek performans ve enerji verimliliği için Hexagon NPU, Adreno GPU ve Kryo CPU dâhil Qualcomm'un heterojen bilişim mimarisinden yararlanmak üzere tasarlanmış birleşik bir yapay zekâ çıkarım çerçevesidir.

**Temel Konular:**
- NPU, GPU ve CPU'ya birleşik erişim sağlayan heterojen bilişim
- Akıllı iş yükü dağıtımıyla Snapdragon platformları için donanım farkındalıklı optimizasyon
- Gelişmiş kuantizasyon teknikleri (INT8, INT16, karma hassasiyet) mobil dağıtım için
- Pille çalışan cihazlar ve gerçek zamanlı uygulamalar için optimize edilmiş, enerji verimli çıkarım

**Öğrenme Kazanımları:**
- Mobil yapay zekâ dağıtımı için Qualcomm donanım hızlandırmasında uzmanlaşma
- Uç bilişim için enerji verimli optimizasyon stratejilerini uygulama
- Qualcomm ekosisteminde üretime hazır modelleri en iyi performansla dağıtma

---

## 🎯 Bölümün Öğrenme Kazanımları

Bu kapsamlı bölümün sonunda okuyucular şunları kazanacaktır:

### **Teknik Uzmanlık**
- Kuantizasyon sınırları ve pratik uygulamaları hakkında derinlemesine anlayış
- Birden fazla optimizasyon çerçevesiyle uygulamalı deneyim
- Uç bilişim ortamlarında üretim dağıtımı becerileri

### **Stratejik Anlayış**
- Donanım farkındalıklı optimizasyon seçimi becerileri
- Performans ödünleşimleri konusunda bilinçli karar verme
- Kurumsal kullanıma hazır dağıtım ve izleme stratejileri

### **Performans Karşılaştırmaları**

| Çerçeve | Kuantizasyon | Bellek Kullanımı | Hız Artışı | Kullanım Alanı |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4GB | 2-3x | Platformlar arası dağıtım |
| Olive | INT4 | %60-75 azalma | 2-6x | Kurumsal iş akışları |
| OpenVINO | INT8/INT4 | %50-75 azalma | 2-5x | Intel donanım optimizasyonu |
| QNN | INT8/INT4 | %50-80 azalma | 5-15x | Qualcomm mobil/uç |
| MLX | 4 bit | ~4GB | 2-4x | Apple Silicon optimizasyonu |

## 🚀 Sonraki Adımlar ve Gelişmiş Uygulamalar

- [İsteğe bağlı laboratuvar: NXP FRDM-i.MX95 üzerinde kuantize edilmiş dil modellerini çalıştırma](./examples/frdm-imx95/README.md)
  llama.cpp ile ARM64 CPU üzerinde kuantize edilmiş bir GGUF modeli çalıştırın ve CPU ile Neutron sağlayıcı ayarlarını kullanarak
  ayrı bir ONNX kıyaslaması deneyin.

Bu bölüm aşağıdakiler için eksiksiz bir temel sunar:
- Belirli alanlara yönelik özel model geliştirme
- Uç yapay zekâ optimizasyonu araştırmaları
- Ticari yapay zekâ uygulamaları geliştirme
- Büyük ölçekli kurumsal uç yapay zekâ dağıtımları

Bu yedi bölümdeki bilgiler, hızla gelişen uç yapay zekâ modeli optimizasyonu ve dağıtımı dünyasında yol almak için kapsamlı bir araç seti sunar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->