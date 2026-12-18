# Değişiklik Günlüğü

EdgeAI for Beginners'da yapılan tüm önemli değişiklikler burada belgelenmiştir. Bu projede tarihe dayalı girdiler ve Keep a Changelog biçimi kullanılır (Eklendi, Değiştirildi, Düzeltildi, Kaldırıldı, Belgeler, Taşındı).

## 2026-12-13

### Değiştirildi
- Tarihli Azure bulut örneklerini şu uç noktadan `2024-08-01-preview` genel kullanıma sunulan Microsoft Foundry Models v1 API'sine taşıdı `/openai/v1/`.
- Kurs gereksinimleri ve kurulum örneklerinde gereken minimum Python OpenAI SDK sürümünü 3.68.0'a yükseltti.
- Foundry Local'ın GA ürünü olduğunu, ancak mevcut Python SDK paketinin PyPI'da hâlâ Alpha, CLI'ın ise Preview olduğunu belgeledi; GA Python SDK sürümü doğrulanmadığından kursta en güncel Python paketi sabitlemesi korunuyor.
- Workshop bağımlılık sürümlerini, kursun minimum Python 3.11 sürümünü destekleyen en yeni sürümlere güncelledi: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 ve Rich 15.0.0. NumPy 2.5 ve scikit-learn 1.10 için Python 3.12 gerekiyor.
- Module08 `requests` sabitlemesini 2.34.2'ye güncelledi.
- Workshop Oturum 2 RAGAS örneğini ve not defterini kullanımdan kaldırılan `ragas.metrics` örneklerinden ve `evaluate()` çağrısından `ragas.metrics.collections` kullanımına taşıdı `llm_factory`.
- Module08 örnek 10'daki LangChain ve Semantic Kernel örneklerini LangChain 1.x `create_agent` ve Semantic Kernel'in `async_client` ve anahtar sözcük `kernel.invoke` bağımsız değişkenlerini kullanacak şekilde güncelledi ve karşılık gelen minimum gereksinimleri yükseltti.

### Kaldırıldı
- Module08 örnekleri 09 ve 10'dan kullanımdan kaldırılan `asyncio` PyPI backport'unu kaldırdı; `asyncio` Python ile birlikte gelir.
- Module08 örnek 10'dan kullanılmayan `langchain-community` bağımlılığını kaldırdı.

## 2026-12-12

### Değiştirildi
- Foundry Local CLI örneklerini güncel `foundry run`, `foundry server`, ve model/önbelleği komutlarını kullanacak şekilde güncelledi.
- Foundry Local'ın dinamik bir bağlantı noktası atadığını ve örneklerde şu komutun gösterdiği uç noktanın kullanılması gerektiğini açıkladı: `foundry server status`.
- Desteklenmeyen toplam kurs süresi ve Phi Silica performans iddialarını kaldırdı.
- Gemma ve Qwen yönergelerini, kullanılabilir model ağırlıklarını lisans koşullarından ayıracak ve güncel model kartlarına başvuracak şekilde güncelledi.

### Düzeltildi
- Workshop doğrulama betiğindeki içe aktarma eşleştirmesini ve bir Python sözdizimi hatasını düzeltti.
- Workshop duman test aracını örnekleri modül olarak çalıştıracak ve güncel Foundry Local durum komutlarını kullanacak şekilde güncelledi.
- Markdown CLI denetleyicisini desteklenen `foundry model info`, `download`, ve `unload` komutlarına izin verecek şekilde düzeltti; İngilizce örneklerini geri yükledi ve regresyon testleri ekledi.
- Module08 sohbet örneğinin Chainlit bağımlılığını güncel, yamalanmış bir sürüme yükseltti.

## 2025-10-30

### Eklendi - Module06 AI Agents Kapsamlı İyileştirme
- **Microsoft Agent Framework Entegrasyonu** (`Module06/01.IntroduceAgent.md`):
  - Üretime hazır aracı geliştirme için Microsoft Agent Framework hakkında eksiksiz bölüm
  - Uç dağıtımı için Foundry Local ile ayrıntılı entegrasyon kalıpları
  - Uzmanlaşmış SLM modelleriyle çok etmenli düzenleme örnekleri
  - Kaynak yönetimi ve izleme içeren kurumsal dağıtım kalıpları
  - Uç etmen sistemleri için güvenlik ve uyumluluk özellikleri
  - Gerçek dünyadan uygulama örnekleri (perakende, sağlık hizmetleri, müşteri hizmetleri)

- **Üretim Ortamında SLM Etmeni Dağıtım Stratejileri**:
  - **Foundry Local**: Kurulum, yapılandırma ve üretim kalıplarını içeren eksiksiz kurumsal düzeyde uç AI çalışma zamanı belgeleri
  - **Ollama**: Kapsamlı izleme ve model yönetimiyle geliştirilmiş, topluluk odaklı dağıtım
  - **VLLM**: Gelişmiş optimizasyon teknikleri ve kurumsal özellikler içeren yüksek performanslı çıkarım motoru
  - Üç platformun tümü için üretim dağıtımı kontrol listeleri ve karşılaştırma tabloları

- **Uç için Optimize Edilmiş SLM Çerçeveleri İyileştirmesi**:
  - **ONNX Runtime**: Platformlar arası SLM etmeni dağıtımı için yeni ve kapsamlı bölüm
  - Windows, Linux, macOS, iOS ve Android genelinde evrensel dağıtım kalıpları
  - Donanım hızlandırma seçenekleri (CPU, GPU, NPU) otomatik algılamayla
  - Üretime hazır özellikler ve etmen odaklı optimizasyonlar
  - Microsoft Agent Framework entegrasyonuyla eksiksiz uygulama örnekleri

- **Kaynaklar ve İleri Okuma**:
  - 100'den fazla yetkili kaynağı içeren kapsamlı kaynak kitaplığı
  - AI etmenleri ve Küçük Dil Modelleri üzerine temel araştırma makaleleri
  - Tüm büyük çerçevelerin ve araçların resmî belgeleri
  - Sektör raporları, pazar analizleri ve teknik kıyaslamalar
  - Eğitim kaynakları, konferanslar ve topluluk forumları
  - Standartlar, belirtimler ve uyumluluk çerçeveleri

### Değiştirildi - Module06 İçerik Modernizasyonu
- **Geliştirilmiş Öğrenme Hedefleri**: Microsoft Agent Framework uzmanlığı ve uç dağıtım yetenekleri eklendi
- **Üretim Odaklılık**: Kavramsal yönergelerden, üretim örnekleriyle uygulamaya hazır yönergelere geçildi
- **Kod Örnekleri**: Tüm örnekler modern SDK kalıpları ve en iyi uygulamalar kullanılacak şekilde güncellendi
- **Mimari Kalıplar**: Hiyerarşik etmen mimarileri ve uç ile bulut koordinasyonu eklendi
- **Performans Optimizasyonu**: Kaynak yönetimi ve otomatik ölçeklendirme önerileriyle geliştirildi

### Belgeler - Module06 Yapı İyileştirmesi
- **Agent Framework'ün Kapsamlı Ele Alınışı**: Temel kavramlardan kurumsal dağıtıma kadar
- **Üretim Dağıtımı Stratejileri**: Foundry Local, Ollama ve VLLM için eksiksiz kılavuzlar
- **Platformlar Arası Optimizasyon**: Evrensel dağıtım için ONNX Runtime eklendi
- **Kaynak Kitaplığı**: Öğrenmeye ve uygulamaya devam etmek için kapsamlı referanslar

### Eklendi - Module06 Model Context Protocol (MCP) Belgeleri Güncellemesi
- **MCP Girişinin Modernleştirilmesi** (`Module06/03.IntroduceMCP.md`):
  - modelcontextprotocol.io'daki en güncel MCP belirtimleriyle güncellendi (2025-06-18 sürümü)
  - Standartlaştırılmış AI uygulaması bağlantıları için resmî USB-C benzetmesi eklendi
  - Mimari bölümü, resmî iki katmanlı tasarımla güncellendi (Veri Katmanı + Taşıma Katmanı)
  - Sunucu ilkelleriyle temel ilkelere ilişkin belgeler geliştirildi (Araçlar, Kaynaklar, İstemler) ve istemci ilkelleri (Örnekleme, Bilgi İsteme, Günlük Kaydı)

- **Kapsamlı MCP Referansları ve Kaynakları**:
  - Eklendi **Başlangıç Seviyesi İçin MCP** bağlantısı (https://aka.ms/mcp-for-beginners) 
  - Resmî MCP belgeleri ve belirtimleri (modelcontextprotocol.io)
  - MCP Inspector ve referans uygulamaları da içeren geliştirme kaynakları
  - Teknik standartlar (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Eklendi - Module04 Qualcomm QNN Entegrasyonu
- **Yeni Bölüm 7: Qualcomm QNN Optimizasyon Paketi** (`Module04/05.QualcommQNN.md`):
  - Qualcomm'un birleşik AI çıkarım çerçevesini kapsayan, 400'den fazla satırlık kapsamlı kılavuz
  - Heterojen bilişime ilişkin ayrıntılı kapsam (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Akıllı iş yükü dağıtımıyla Snapdragon platformlarına yönelik donanım farkındalıklı optimizasyon
  - Gelişmiş niceleme teknikleri (INT8, INT16, karma duyarlık) mobil dağıtım için
  - Pille çalışan cihazlar ve gerçek zamanlı uygulamalar için güç tasarruflu çıkarım optimizasyonu
  - QNN SDK kurulumu ve ortam yapılandırmasıyla eksiksiz kurulum kılavuzu
  - Uygulamalı örnekler: PyTorch'tan QNN'ye dönüştürme, çoklu arka uç optimizasyonu, bağlam ikilisi oluşturma
  - Gelişmiş kullanım kalıpları: özel arka uç yapılandırması, dinamik niceleme, performans profili oluşturma
  - Kapsamlı sorun giderme bölümü ve topluluk kaynakları

- **Module04 yapısı geliştirildi**:
  - README.md, ilerlemeli 7 bölüm içerecek şekilde güncellendi (6'ydı)
  - Performans kıyaslama tablosuna Qualcomm QNN eklendi (5-15 kat hız artışı, %50-80 bellek azalması)
  - Mobil AI dağıtımı ve güç optimizasyonu için kapsamlı öğrenme çıktıları

### Değiştirildi - Module04 Belgeleri Güncellemeleri
- **Microsoft Olive belgeleri iyileştirmesi** (`Module04/03.MicrosoftOlive.md`):
  - 100'den fazla önceden oluşturulmuş optimizasyon tarifini kapsayan kapsamlı "Olive Tarifleri Deposu" bölümü eklendi
  - Desteklenen model ailelerinin ayrıntılı kapsamı (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Tarifleri özelleştirme ve topluluk katkıları için uygulamalı kullanım örnekleri
  - Performans kıyaslamaları ve entegrasyon yönergeleriyle geliştirildi

- **Module04 bölüm sıralaması**:
  - Apple MLX, Bölüm 5'e taşındı (6. Bölüm'dü)
  - İş Akışı Sentezi, Bölüm 6'ya taşındı (7. Bölüm'dü)  
  - Qualcomm QNN, 7. Bölüm olarak konumlandırıldı (uzmanlaşmış mobil/uç odaklı)
  - Tüm dosya referansları ve gezinme bağlantıları buna göre güncellendi

### Düzeltildi - Workshop Örnek Doğrulaması
- **chat_bootstrap.py doğrulaması ve onarımı**:
  - Bozulmuş içe aktarma deyimi düzeltildi (`util.util.workshop_utils` → `util.workshop_utils`)
  - Eksik olan oluşturuldu `__init__.py` Python modül çözümlemesinin doğru çalışması için util paketinde
  - Gerekli bağımlılıklar yüklendi (openai, foundry-local-sdk) conda ortamında
  - Örnek yürütme, hem varsayılan hem de özel istemlerle başarıyla doğrulandı
  - Foundry Local hizmeti ve model yüklemeyle entegrasyon doğrulandı (CUDA optimizasyonuyla phi-4-mini)

### Belgeler - Kapsamlı Kılavuz Güncellemeleri
- **Module04 README.md tamamen yeniden yapılandırıldı**:
  - OpenVINO, Olive ve MLX'in yanında önemli bir optimizasyon çerçevesi olarak Qualcomm QNN eklendi
  - Bölüm öğrenme çıktılarına mobil AI dağıtımı ve güç optimizasyonu eklendi
  - Performans karşılaştırma tablosu, QNN ölçümleri ve mobil/uç kullanım senaryolarıyla geliştirildi
  - Kurumsal çözümlerden platforma özgü optimizasyonlara uzanan mantıksal ilerleyiş korundu

- **Çapraz referanslar ve gezinme**:
  - Yeni bölüm numaralandırması için tüm iç bağlantılar ve dosya referansları güncellendi
  - İş akışı sentezi açıklaması; mobil, masaüstü ve bulut ortamlarını içerecek şekilde geliştirildi
  - Qualcomm geliştirici ekosistemi için kapsamlı kaynak bağlantıları eklendi

## 2025-10-08

### Eklendi - Workshop Kapsamlı Güncellemesi
- **Workshop README.md tamamen yeniden yazıldı**:
  - Edge AI'ın değer önerisini açıklayan kapsamlı bir giriş eklendi (gizlilik, performans, maliyet)
  - Ayrıntılı yeterliliklerle 6 temel öğrenme hedefi oluşturuldu
  - Teslimatları ve yeterlilik matrisini içeren öğrenme çıktıları tablosu eklendi
  - Sektörle bağlantı için kariyere hazır beceriler bölümü eklendi
  - Ön koşullar ve 3 adımlı kurulum içeren hızlı başlangıç kılavuzu eklendi
  - Python örnekleri için kaynak tabloları oluşturuldu (çalışma süreleriyle birlikte 8 dosya)
  - Jupyter not defterleri tablosu eklendi (zorluk dereceleriyle birlikte 8 not defteri)
  - Belge tablosu oluşturuldu ("Ne Zaman Kullanılır" yönergeleri içeren 7 temel belge)
  - Farklı beceri düzeyleri için öğrenme yolu önerileri eklendi

- **Workshop doğrulama ve test altyapısı**:
  - Oluşturuldu `scripts/validate_samples.py` - Sözdizimi, içe aktarmalar ve en iyi uygulamalar için kapsamlı doğrulama aracı
  - Oluşturuldu `scripts/test_samples.py` - Tüm Python örnekleri için duman testi çalıştırıcısı
  - Doğrulama belgeleri eklendi: `scripts/README.md`

- **Kapsamlı belgeler**:
  - Oluşturuldu `SAMPLES_UPDATE_SUMMARY.md` - Tüm iyileştirmeleri kapsayan 400'den fazla satırlık ayrıntılı kılavuz
  - Oluşturuldu `UPDATE_COMPLETE.md` - Güncelleme tamamlanmasına ilişkin yönetici özeti
  - Oluşturuldu `QUICK_REFERENCE.md` - Workshop için hızlı başvuru kartı

### Değiştirildi - Workshop Python Örneklerinin Modernleştirilmesi
- **En iyi uygulamaları kullanacak şekilde güncellenen 8 Python örneğinin tümü**:
  - Tüm I/O işlemlerinin çevresine try-except blokları eklenerek hata işleme geliştirildi
  - Tür ipuçları ve kapsamlı docstring'ler eklendi
  - Tutarlı [INFO]/[ERROR]/[RESULT] günlük kaydı kalıbı uygulandı
  - İsteğe bağlı içe aktarmalar kurulum yönergeleriyle korumaya alındı
  - Tüm örneklerde kullanıcı geri bildirimi iyileştirildi

- **session01/chat_bootstrap.py**:
  - Kapsamlı hata iletileriyle istemci başlatma geliştirildi
  - Parça doğrulamasıyla akış hatası işleme iyileştirildi
  - Hizmet kullanılamadığında daha iyi istisna işleme eklendi

- **session02/rag_pipeline.py**:
  - sentence-transformers için kurulum yönergeleri içeren içe aktarma korumaları eklendi
  - Gömme ve üretim işlemlerinin hata işlemesi geliştirildi
  - Yapılandırılmış sonuçlarla çıktı biçimlendirmesi iyileştirildi

- **session02/rag_eval_ragas.py**:
  - İsteğe bağlı içe aktarmalar korumaya alındı (ragas, datasets) kullanıcı dostu hata iletileriyle
  - Değerlendirme ölçütleri için hata işleme eklendi
  - Değerlendirme sonuçlarının çıktı biçimlendirmesi geliştirildi

- **session03/benchmark_oss_models.py**:
  - Zarif bir kısıtlı çalışma davranışı uygulandı (model hatalarında çalışmaya devam eder)
  - Ayrıntılı ilerleme raporlaması ve model başına hata işleme eklendi
  - Kapsamlı hata kurtarmayla istatistik hesaplaması geliştirildi

- **session04/model_compare.py**:
  - Tür ipuçları eklendi (Tuple dönüş türleri)
  - Yapılandırılmış JSON sonuçlarıyla çıktı biçimlendirmesi geliştirildi
  - Kurtarma özelliğiyle model başına hata işleme uygulandı

- **session05/agents_orchestrator.py**:
  - Agent.act geliştirildi() kapsamlı docstring'lerle
  - Aşama aşama günlük kaydıyla işlem hattı hata işleme eklendi
  - Bellek yönetimi ve durum takibi iyileştirildi

- **session06/models_router.py**:
  - Tüm yönlendirme bileşenlerinin işlev belgeleri geliştirildi
  - route işlevine ayrıntılı günlük kaydı eklendi() işlevi
  - Yapılandırılmış sonuçlarla test çıktısı iyileştirildi

- **session06/models_pipeline.py**:
  - chat işlevine hata işleme eklendi() yardımcı işlev
  - İşlem hattı geliştirildi() aşama günlük kaydı ve ilerleme raporlamasıyla
  - main işlevi iyileştirildi() kapsamlı hata kurtarmayla

### Belgeler - Workshop Belgelerinin İyileştirilmesi
- Uygulamalı öğrenme yolunu öne çıkaran Workshop bölümü ana README.md dosyasına eklendi
- Geliştirildi STUDY_GUIDE.md dosyasına aşağıdakileri içeren kapsamlı bir Workshop bölümü eklendi:
  - Öğrenme hedefleri ve çalışma odak alanları
  - Öz değerlendirme soruları
  - Tahmini süreleriyle uygulamalı alıştırmalar
  - Yoğun ve yarı zamanlı çalışma için süre planlaması
  - İlerleme izleme şablonuna Workshop eklendi
- Süre planlama kılavuzu 20 saatten 30 saate güncellendi (Workshop dahil)
- README'ye Workshop örnek açıklamaları ve öğrenme çıktıları eklendi

### Düzeltildi
- Workshop örnekleri genelindeki tutarsız hata işleme kalıpları giderildi
- İsteğe bağlı bağımlılık içe aktarma hataları uygun korumalarla düzeltildi
- Önemli işlevlerde eksik tür ipuçları düzeltildi
- Hata senaryolarında yetersiz kullanıcı geri bildirimi giderildi
- Kapsamlı test altyapısıyla doğrulama sorunları düzeltildi

---

## 2025-09-23

### Değişiklikler - Başlıca Module 08 Modernizasyonu
- **Microsoft Foundry-Local deposundaki kalıplarla kapsamlı uyum**
  - Tüm kod örnekleri modern `FoundryLocalManager` ve OpenAI SDK tümleştirmesini kullanacak şekilde güncellendi
  - Kullanımdan kaldırılmış manuel `requests` çağrılar uygun SDK kullanımıyla değiştirildi
  - Uygulama kalıpları resmi Microsoft belgeleri ve örnekleriyle uyumlu hâle getirildi

- **05.AIPoweredAgents.md modernizasyonu**:
  - Çoklu aracı düzenleme, modern SDK kalıplarını kullanacak şekilde güncellendi
  - Koordinatör uygulaması gelişmiş özelliklerle zenginleştirildi (geri bildirim döngüleri, performans izleme)
  - Kapsamlı hata işleme ve hizmet durumu denetimi eklendi
  - Yerel örneklere uygun referanslar eklendi (`samples/05/multi_agent_orchestration.ipynb`)
  - Fonksiyon çağırma örnekleri modern `tools` kullanacak şekilde güncellendi; kullanımdan kaldırılmış `functions`
  - parametresi yerine

- **İzleme ve istatistik takibi içeren, üretime hazır kalıplar eklendi**:
  - 06.ModelsAsTools.md baştan yazıldı
  - Temel araç kaydı, akıllı model yönlendirici uygulamasıyla değiştirildi (Farklı görev türleri için anahtar kelime tabanlı model seçimi eklendi)
  - genel, akıl yürütme, kod, yaratıcı
  - Esnek model ataması sağlayan, ortam tabanlı yapılandırma tümleştirildi
  - Kapsamlı hizmet durumu izleme ve hata işleme özellikleriyle geliştirildi
  - İstek izleme ve performans takibi içeren üretim dağıtımı kalıpları eklendi `samples/06/router.py` Yerel uygulamayla uyumlu hâle getirildi `samples/06/model_router.ipynb`

- **ve**:
  - Belge yapısında iyileştirmeler
  - Modernizasyonu ve SDK uyumunu vurgulayan genel bakış bölümleri eklendi
  - Okunabilirliği artırmak için emojiler ve daha iyi biçimlendirme eklendi
  - Belgeler boyunca yerel örnek dosyalarına uygun referanslar eklendi

### Üretime hazır uygulama kılavuzları ve en iyi uygulamalar eklendi
- Eklendi
- Modern SDK tümleştirmesini vurgulayan Module 08 dosyalarında kapsamlı genel bakış bölümleri (Gelişmiş özellikleri öne çıkaran mimari vurguları)
- çoklu aracı sistemleri, akıllı yönlendirme
- Uygulamalı deneyim için yerel örnek uygulamalara doğrudan referanslar
- İzleme ve hata işleme kalıplarıyla üretim dağıtımı kılavuzu

### Gelişmiş özellikler ve karşılaştırmalar içeren etkileşimli Jupyter not defteri örnekleri
- Düzeltildi
- Belgeler ile gerçek örnek uygulamalar arasındaki uyum tutarsızlıkları
- Module 08 genelinde güncelliğini yitirmiş SDK kullanım kalıpları
- Kapsamlı yerel örnek kitaplığına yönelik eksik referanslar

---

## 2025-09-18

### Farklı bölümlerde tutarsız uygulama yaklaşımları
- Eklendi
  - Module 08: Microsoft Foundry Local – Eksiksiz Geliştirici Araç Seti
  - Altı oturum: kurulum, Azure AI Foundry tümleştirmesi, açık kaynaklı modeller, en yeni demolar, aracılar ve araç olarak modeller `Module08/samples/01`–`06` Çalıştırılabilir örnekler
    - `01` Windows cmd yönergeleriyle (`chat_quickstart.py`)
    - `02` REST ile hızlı sohbet/OpenAI ile SDK hızlı başlangıç (`sdk_quickstart.py`)
    - `03` Foundry Local ve Azure OpenAI desteği (`list_and_bench.cmd`)
    - `04` CLI ile listeleme ve kıyaslama (`app.py`)
    - `05` Chainlit demosu (`python -m samples.05.agents.coordinator`)
    - `06` Çoklu aracı düzenleme (`router.py`)
- Araç olarak modeller yönlendiricisi
- `.vscode/settings.json` Ortam değişkeni yapılandırmasıyla Oturum 2 SDK örneğine Azure OpenAI desteği `Module08/.venv` işaret edecek şekilde
- `.env` ve Python analiz çözümlemesini iyileştirmek için `PYTHONPATH` VS Code için/Pylance farkındalığı ipucuyla

### Değiştirildi
- Varsayılan model şu olarak güncellendi: `phi-4-mini` Module 08 belgeleri ve örneklerinin tamamında; Module 08 içindeki kalan `phi-3.5` ifadeleri kaldırıldı
- Yönlendiricide (`Module08/samples/06/router.py`) iyileştirmeler:
  - Uç nokta keşfi `foundry service status` düzenli ifade ayrıştırmasıyla
  - `/v1/models` başlangıçta durum denetimi
  - Ortam değişkenleriyle yapılandırılabilen model kaydı (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Gereksinimler güncellendi: `Module08/requirements.txt` artık şunları içeriyor: `openai` (ile birlikte `requests`, `chainlit`)
- Chainlit örneğine ilişkin yönergeler netleştirildi ve sorun giderme bilgileri eklendi; çalışma alanı ayarlarıyla içe aktarma çözümlemesi

### Düzeltildi
- İçe aktarma sorunları giderildi:
  - Yönlendirici artık mevcut olmayan bir `utils` modüle bağlı değil; işlevler doğrudan eklendi
  - Koordinatör göreli içe aktarma kullanıyor (`from .specialists import ...`) ve modül yolu üzerinden çağrılıyor
  - VS Code/çözümlemek için Pylance yapılandırması `chainlit` ve paket içe aktarmalarını
- İçindeki küçük yazım hatası düzeltildi `STUDY_GUIDE.md` ve Module 08 kapsamı eklendi

### Kaldırıldı
- Kullanılmayan `Module08/infra/obs.py` silindi ve boş `infra/` dizini kaldırıldı; gözlemlenebilirlik kalıpları belgelerde isteğe bağlı olarak korundu

### Taşındı
- Module 08 demoları şu konumda bir araya getirildi: `Module08/samples` oturum numaralı klasörlerle
  - Chainlit uygulaması şuraya taşındı: `samples/04`
  - Aracılar şuraya taşındı: `samples/05` ve `__init__.py` paket çözümlemesi için dosyalar eklendi

### Belgeler
- Module 08 oturum belgeleri ve tüm örnek README dosyaları Microsoft Learn ve güvenilir satıcı referanslarıyla zenginleştirildi
- `Module08/README.md` Örnekler Genel Bakışı, yönlendirici yapılandırması ve doğrulama ipuçlarıyla güncellendi
- `Module07/README.md` Windows Foundry Local bölümü Learn belgelerine göre doğrulandı
- `STUDY_GUIDE.md` güncellendi:
  - Module 08 genel bakışa, takvimlere ve ilerleme izleyicisine eklendi
  - Kapsamlı bir Referanslar bölümü eklendi (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Geçmiş (özeti)
- Ders mimarisi ve modüller oluşturuldu (Modüller 01–07)
- İçerik aşamalı olarak modernleştirildi, biçimlendirme standartlaştırıldı ve vaka çalışmaları eklendi
- Optimizasyon çerçevelerinin kapsamı genişletildi (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Yayımlanmamış / İş listesi (önerileri)
- Foundry Local kullanılabilirliğini doğrulamak için örnek başına isteğe bağlı duman testleri
- Model referanslarını uyumlu hâle getirmek için çevirileri gözden geçirin (ör. `phi-4-mini`) uygun olduğu yerlerde
- Ekipler çalışma alanı genelinde katı denetimi tercih ederse minimal bir pyright yapılandırması ekleyin

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->