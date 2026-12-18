# Bölüm 07: EdgeAI Örnekleri

Edge AI, yapay zekânın uç bilişimle buluşmasını ifade eder ve bulut bağlantısına ihtiyaç duymadan doğrudan cihazlarda akıllı işlem yapılmasını sağlar. Bu bölümde farklı platformlar ve çerçeveler üzerinde beş ayrı EdgeAI uygulaması incelenerek yapay zekâ modellerini uçta çalıştırmanın çok yönlülüğü ve gücü gösteriliyor.

## 1. NVIDIA Jetson Orin Nano'da EdgeAI

NVIDIA Jetson Orin Nano, kredi kartı boyutundaki kompakt tasarımıyla 67 TOPS'a kadar yapay zekâ performansı sunarak erişilebilir uç yapay zekâ bilişiminde çığır açıyor. Bu güçlü uç yapay zekâ platformu; meraklılar, öğrenciler ve profesyonel geliştiriciler için üretken yapay zekâ geliştirmeyi erişilebilir kılıyor.

### Temel Özellikler
- 67 TOPS'a kadar yapay zekâ performansı sunar; önceki modele göre 1,7 kat iyileştirme sağlar
- Yapay zekâ işlemleri için 1024 CUDA çekirdeği ve 32 adede kadar Tensor çekirdeği
- En fazla 1,5 GHz frekansa sahip 6 çekirdekli Arm Cortex-A78AE v8.2 64 bit CPU
- Yalnızca $249 fiyatıyla geliştiricilere, öğrencilere ve üreticilere en uygun fiyatlı ve erişilebilir platformu sunar

### Uygulamalar
Jetson Orin Nano; görsel dönüştürücüler, büyük dil modelleri ve görsel-dil modelleri dâhil modern üretken yapay zekâ modellerini çalıştırmada başarılıdır. Özellikle GenAI kullanım senaryoları için tasarlanmıştır ve artık avuç içi boyutundaki bir cihazda çeşitli LLM'leri çalıştırabilirsiniz. Yaygın kullanım alanları arasında yapay zekâ destekli robotlar, akıllı dronlar, akıllı kameralar ve otonom uç cihazlar bulunur.

**Daha Fazla Bilgi**: [NVIDIA Jetson Orin Nano SuperComputer: EdgeAI'da Sıradaki Büyük Gelişme](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. .NET MAUI ve ONNX Runtime GenAI ile Mobil Uygulamalarda EdgeAI

Bu çözüm, Üretken Yapay Zekânın ve Büyük Dil Modellerinin (LLM'lerin) .NET MAUI kullanılarak platformlar arası mobil uygulamalara (Çok Platformlu Uygulama Arabirimi) ve ONNX Runtime GenAI ile nasıl entegre edileceğini gösterir. Bu yaklaşım, .NET geliştiricilerinin Android ve iOS cihazlarda yerel olarak çalışan gelişmiş yapay zekâ destekli mobil uygulamalar geliştirmesini sağlar.

### Temel Özellikler
- Android ve iOS uygulamaları için tek bir kod tabanı sağlayan .NET MAUI çerçevesi üzerine kuruludur
- ONNX Runtime GenAI entegrasyonu, üretken yapay zekâ modellerinin doğrudan mobil cihazlarda çalıştırılmasını sağlar
- CPU, GPU ve özel mobil yapay zekâ işlemcileri dâhil mobil cihazlara uyarlanmış çeşitli donanım hızlandırıcılarını destekler
- ONNX Runtime aracılığıyla iOS için CoreML ve Android için NNAPI gibi platforma özgü iyileştirmeler sunar
- Ön işleme ve son işleme, çıkarım, logits işleme, arama ve örnekleme ile KV önbellek yönetimi dâhil eksiksiz üretken yapay zekâ döngüsünü uygular

### Geliştirme Avantajları
.NET MAUI yaklaşımı, geliştiricilerin mevcut C# ve .NET becerilerinden yararlanarak platformlar arası yapay zekâ uygulamaları geliştirmesine olanak tanır. ONNX Runtime GenAI çerçevesi; Llama, Mistral, Phi, Gemma ve daha birçok model mimarisini destekler. Optimize edilmiş ARM64 çekirdekleri, INT4 nicemlenmiş matris çarpımını hızlandırarak tanıdık .NET geliştirme deneyimini korurken mobil donanımda verimli performans sağlar.

### Kullanım Alanları
.NET teknolojilerini kullanarak akıllı sohbet botları, görüntü tanıma uygulamaları, dil çeviri araçları ve kişiselleştirilmiş öneri sistemleri gibi, gizliliği ve çevrimdışı çalışabilme özelliğini artırmak için tamamen cihaz üzerinde çalışan yapay zekâ destekli mobil uygulamalar geliştirmek isteyenler için ideal bir çözümdür.

**Daha Fazla Bilgi**: [.NET MAUI ONNX Runtime GenAI Örneği](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. Small Language Models Engine ile Azure'da EdgeAI

Microsoft'un Azure tabanlı EdgeAI çözümü, Küçük Dil Modellerini dağıtmaya odaklanır (SLM'leri) bulut ve uç bilişimin birlikte kullanıldığı ortamlarda verimli bir şekilde çalıştırır. Bu yaklaşım, bulut ölçeğindeki yapay zekâ hizmetleriyle uçta dağıtım gereksinimleri arasındaki boşluğu kapatır.

### Mimari Avantajlar
- Azure AI hizmetleriyle sorunsuz entegrasyon
- SLM'leri/ve LLM'leri, ayrıca çok modlu modelleri ONNX Runtime ile cihazda ve bulutta çalıştırma
- Kurumsal ölçekte dağıtım için optimize edilmiştir
- Sürekli model güncellemeleri ve yönetimi desteği

### Kullanım Alanları
Azure EdgeAI uygulaması, bulut yönetimi özellikleriyle kurumsal düzeyde yapay zekâ dağıtımı gerektiren senaryolarda başarılıdır. Buna akıllı belge işleme, gerçek zamanlı analiz ve hem bulut hem de uç bilişim kaynaklarından yararlanan hibrit yapay zekâ iş akışları dâhildir.

**Daha Fazla Bilgi**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. Windows ML ile EdgeAI](./windowdeveloper.md)

Windows ML, Windows AI Foundry'nin temelini oluşturan; cihaz üzerinde yüksek performanslı model çıkarımı ve kolaylaştırılmış dağıtım için optimize edilmiş, Microsoft'un en yeni çalışma zamanı teknolojisidir. Bu platform, geliştiricilerin bilgisayar donanımının tüm olanaklarından yararlanan yapay zekâ destekli Windows uygulamaları oluşturmasını sağlar.

### Platform Özellikleri
- 24H2 sürümünü çalıştıran tüm Windows 11 bilgisayarlarda çalışır (26100 derlemesi) veya üzeri
- NPU'ları ya da GPU'ları olmayan bilgisayarlar dâhil tüm x64 ve ARM64 bilgisayar donanımlarında çalışır
- Geliştiricilerin kendi modellerini kullanarak CPU, GPU ve NPU dâhil AMD, Intel, NVIDIA ve Qualcomm silikon iş ortaklarının ekosisteminde verimli bir şekilde dağıtmasını sağlar
- Altyapı API'lerinden yararlanan geliştiricilerin, farklı silikonları hedeflemek için artık uygulamalarının birden çok derlemesini oluşturması gerekmez

### Geliştirici Avantajları
Windows ML, donanımı ve yürütme sağlayıcılarını soyutlayarak kodunuzu yazmaya odaklanmanızı sağlar. Ayrıca Windows ML, piyasaya sürüldükçe en yeni NPU'ları, GPU'ları ve CPU'ları destekleyecek şekilde otomatik olarak güncellenir. Platform, çok çeşitli Windows donanım ekosisteminde yapay zekâ geliştirmek için birleşik bir çerçeve sunar.

**Daha Fazla Bilgi**: 
- [Windows ML'ye Genel Bakış](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI Geliştirme Kılavuzu](./windowdeveloper.md) - Windows Edge AI geliştirme için kapsamlı kılavuz

## [5. Foundry Local Uygulamalarıyla EdgeAI](./foundrylocal.md)

Foundry Local, Windows ve Mac geliştiricilerinin .NET'te yerel kaynakları kullanarak Bilgi Getirimli Üretim (RAG) uygulamaları geliştirmesini sağlar; yerel dil modellerini anlamsal arama özellikleriyle birleştirir. Bu yaklaşım, tamamen yerel altyapıda çalışan ve gizliliği ön planda tutan yapay zekâ çözümleri sunar.

### Teknik Mimari
- RAG senaryosu oluşturmak için Phi dil modelini, Local Embeddings'i ve Semantic Kernel'i bir araya getirir
- Gömme temsillerini vektörler olarak kullanır (diziler) içeriği ve içeriğin anlamsal anlamını temsil eden kayan noktalı değerlerden oluşan
- Semantic Kernel, Phi ve Smart Components'ı entegre ederek sorunsuz bir RAG işlem hattı oluşturan ana orkestratör görevi görür
- SQLite ve Qdrant dâhil yerel vektör veritabanlarını destekler

### Uygulama Avantajları
RAG, yani Bilgi Getirimli Üretim, basitçe "bazı bilgileri bulup isteme eklemek" demenin süslü bir yoludur. Bu yerel uygulama, özel bilgi tabanlarına dayanan akıllı yanıtlar sunarken veri gizliliğini de sağlar. Bu yaklaşım, özellikle veri egemenliği ve çevrimdışı çalışma gerektiren kurumsal senaryolar için değerlidir.

**Daha Fazla Bilgi**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG Örnekleri](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local, modelleri Windows'ta yerel olarak çalıştırmak için ONNX Runtime tarafından desteklenen, OpenAI uyumlu bir REST sunucusu sağlar. Aşağıda doğrulanmış kısa bir özet yer alıyor; tüm ayrıntılar için resmî belgelere bakın.

- Başlarken: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Mimari: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI başvuru kılavuzu: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Bu depodaki eksiksiz Windows kılavuzu: [foundrylocal.md](./foundrylocal.md)

Windows'ta yükleme veya yükseltme (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

CLI kategorilerini inceleyin:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Bir model çalıştırın ve dinamik uç noktayı bulun:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Windows Foundry Local v2.5.0 örneğinde, `qwen3-0.6b` CLI takma adıdır. Model ve varyant kullanılabilirliği hedef cihaza bağlı olabilir; katalog ayrıntıları için [Foundry Local kılavuzuna](./foundrylocal.md) bakın.

Modelleri listelemek için hızlı REST denetimi (PORT değerini status çıktısından alın):
```cmd
curl -s http://localhost:PORT/v1/models
```

İpuçları:
- SDK entegrasyonu: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kendi modelinizi kullanın (derleyin): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI Geliştirme Kaynakları

Özellikle Windows platformunu hedefleyen geliştiriciler için Windows EdgeAI ekosisteminin tamamını kapsayan kapsamlı bir kılavuz hazırladık. Bu kaynak, Windows'ta EdgeAI geliştirmeye yönelik API'ler, araçlar ve en iyi uygulamalar dâhil Windows AI Foundry hakkında ayrıntılı bilgi sunar.

### Windows AI Foundry Platformu
Windows AI Foundry platformu, Windows cihazlarında Edge AI geliştirme için özel olarak tasarlanmış kapsamlı bir araç ve API paketi sunar. Buna NPU hızlandırmalı donanımlar için özel destek, Windows ML entegrasyonu ve platforma özgü iyileştirme teknikleri dâhildir.

**Kapsamlı Kılavuz**: [Windows EdgeAI Geliştirme Kılavuzu](./windowdeveloper.md)

Bu kılavuz şunları kapsar:
- Windows AI Foundry platformuna ve bileşenlerine genel bakış
- NPU donanımında verimli çıkarım için Phi Silica API'si
- Görüntü işleme ve OCR için Bilgisayarlı Görü API'leri
- Windows ML çalışma zamanı entegrasyonu ve iyileştirmesi
- Yerel geliştirme ve test için Foundry Local CLI
- Windows cihazları için donanım iyileştirme stratejileri
- Uygulamaya yönelik örnekler ve en iyi uygulamalar

### [Edge AI Geliştirme için AI Toolkit](./aitoolkit.md)
Visual Studio Code kullanan geliştiriciler için AI Toolkit uzantısı; Edge AI uygulamaları oluşturma, test etme ve dağıtma amacıyla özel olarak tasarlanmış kapsamlı bir geliştirme ortamı sunar. Bu araç seti, VS Code içindeki tüm Edge AI geliştirme iş akışını kolaylaştırır.

**Geliştirme Kılavuzu**: [Edge AI Geliştirme için AI Toolkit](./aitoolkit.md)

AI Toolkit kılavuzu şunları kapsar:
- Uçta dağıtım için model keşfi ve seçimi
- Yerel test ve iyileştirme iş akışları
- Uç modelleri için ONNX ve Ollama entegrasyonu
- Model dönüştürme ve nicemleme teknikleri
- Uç senaryoları için aracı geliştirme
- Performans değerlendirme ve izleme
- Dağıtıma hazırlık ve en iyi uygulamalar

## Sonuç

Bu beş EdgeAI uygulaması, günümüzde kullanılabilen uç yapay zekâ çözümlerinin olgunluğunu ve çeşitliliğini gösteriyor. Jetson Orin Nano gibi donanım hızlandırmalı uç cihazlardan ONNX Runtime GenAI ve Windows ML gibi yazılım çerçevelerine kadar geliştiriciler, uçta akıllı uygulamalar dağıtmak için daha önce hiç olmadığı kadar fazla seçeneğe sahip. 

Tüm bu platformların ortak noktası, yapay zekâ olanaklarını demokratikleştirerek gelişmiş makine öğrenimini farklı beceri düzeylerindeki geliştiriciler ve kullanım senaryoları için erişilebilir hâle getirmeleridir. İster mobil uygulamalar, ister masaüstü yazılımları veya gömülü sistemler geliştiriyor olun, bu EdgeAI çözümleri uçta verimli ve gizlilik içinde çalışan yeni nesil akıllı uygulamaların temelini oluşturur.

Her platform kendine özgü avantajlar sunar: donanım hızlandırmalı uç bilişim için Jetson Orin Nano, platformlar arası mobil geliştirme için ONNX Runtime GenAI, kurumsal bulut-uç entegrasyonu için Azure EdgeAI, Windows'a özgü uygulamalar için Windows ML ve gizlilik odaklı RAG uygulamaları için Foundry Local. Birlikte, EdgeAI geliştirme için kapsamlı bir ekosistem oluştururlar.

[Sonraki: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->