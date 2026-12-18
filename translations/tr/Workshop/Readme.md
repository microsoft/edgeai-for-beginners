# Yeni Başlayanlar için EdgeAI - Atölye Çalışması

> **Üretime Hazır Edge AI Uygulamaları Oluşturmaya Yönelik Uygulamalı Öğrenme Yolu**
>
> İlk sohbet tamamlamasından çoklu aracı düzenlemesine kadar, Microsoft Foundry Local ile yerel AI dağıtımında ustalaşın; bunu 6 aşamalı oturumda gerçekleştirin.

---

## 🎯 Giriş

Hoş geldiniz **Yeni Başlayanlar için EdgeAI Atölye Çalışması'na** - tamamen yerel donanımda çalışan akıllı uygulamalar oluşturmak için hazırlanan pratik ve uygulamalı kılavuzunuz. Bu atölye, Microsoft Foundry Local ve Küçük Dil Modellerini kullanarak giderek zorlaşan alıştırmalarla kuramsal Edge AI kavramlarını gerçek dünya becerilerine dönüştürür (SLM'ler).

### Bu Atölye Neden?

**Edge AI Devrimi Başladı**

Dünya çapındaki kuruluşlar üç temel nedenle buluta bağımlı AI'dan uç bilişime geçiyor:

1. **Gizlilik ve Uyumluluk** - Hassas verileri buluta aktarmadan yerel olarak işleyin (HIPAA, GDPR, finansal düzenlemeler)
2. **Performans** - Ağ gecikmesini ortadan kaldırın (Yerelde 50-500 ms, buluta gidiş-dönüşte 500-2000 ms)
3. **Maliyet Kontrolü** - Belirteç başına API maliyetlerini ortadan kaldırın ve bulut gideri olmadan ölçeklendirin

**Ancak Edge AI Farklıdır**

AI'yı şirket içinde çalıştırmak yeni beceriler gerektirir:
- Kaynak kısıtlarına uygun model seçimi ve optimizasyonu
- Yerel hizmet yönetimi ve donanım hızlandırma
- Daha küçük modeller için istem mühendisliği
- Uç cihazlar için üretim dağıtım kalıpları

**Bu Atölye Bu Becerileri Kazandırır**

Altı odaklı oturum boyunca basit bir yerel sohbet örneğinden model karşılaştırma, erişim artırma ve çoklu aracı kalıplarına ilerleyeceksiniz. Kurulumunuza ve ayırabileceğiniz zamana göre isteğe bağlı alıştırmaları seçin.

---

## 📚 Öğrenme Hedefleri

Bu atölyeyi tamamladığınızda şunları yapabileceksiniz:

### Temel Yetkinlikler
1. **Yerel AI Hizmetlerini Dağıtma ve Yönetme**
   - Microsoft Foundry Local'ı kurma ve yapılandırma
   - Uç dağıtımı için uygun modelleri seçme
   - Model yaşam döngüsünü yönetme (indirme, yükleme, önbelleğe alma)
   - Kaynak kullanımını izleme ve performansı iyileştirme

2. **AI Destekli Uygulamalar Oluşturma**
   - OpenAI uyumlu sohbet tamamlamalarını yerel olarak uygulama
   - Küçük Dil Modelleri için etkili istemler tasarlama
   - Daha iyi kullanıcı deneyimi için akış yanıtlarını işleme
   - Yerel modelleri mevcut uygulamalara entegre etme

3. **RAG (Erişim Artırımlı Üretim) sistemleri oluşturma**
   - Gömüleri kullanarak anlamsal arama oluşturma
   - LLM yanıtlarını alana özgü bilgilerle temellendirme
   - RAG kalitesini sektör standardı ölçütlerle değerlendirme
   - Prototipten üretime ölçeklendirme

4. **Model Performansını İyileştirme**
   - Kullanım durumunuz için birden çok modeli karşılaştırma
   - Gecikmeyi, verimi ve ilk belirteç süresini ölçme
   - Hıza göre en uygun modelleri seçme/kalite ödünleşimleri
   - Gerçek senaryolarda SLM ve LLM ödünleşimlerini karşılaştırma

5. **Çoklu Aracı Sistemlerini Düzenleme**
   - Farklı görevler için uzmanlaşmış aracılar tasarlama
   - Aracı belleğini ve bağlam yönetimini uygulama
   - Karmaşık iş akışlarında aracıları koordine etme
   - İstekleri birden çok model arasında akıllıca yönlendirme

6. **Üretime Hazır Çözümler Dağıtma**
   - Hata işleme ve yeniden deneme mantığı uygulama
   - Belirteç kullanımını ve sistem kaynaklarını izleme
   - Modeli araç olarak kullanma kalıplarıyla ölçeklenebilir mimariler oluşturma
   - Uçtan hibrit yapıya geçiş yollarını planlama (uç + bulut)

---

## 🎓 Öğrenme Çıktıları

### Neler Oluşturacaksınız?

Bu atölyenin sonunda şunları oluşturmuş olacaksınız:

| Oturum | Teslim Edilecek Ürün | Gösterilen Beceriler |
|---------|-------------|---------------------|
| **1** | Akışlı sohbet uygulaması | Hizmet kurulumu, temel tamamlamalar, akış kullanıcı deneyimi |
| **2** | Değerlendirmeli RAG sistemi | Gömüler, anlamsal arama, kalite ölçütleri |
| **3** | Çoklu model karşılaştırma paketi | Performans ölçümü, model karşılaştırması |
| **4** | SLM ve LLM karşılaştırıcısı | Ödünleşim analizi, optimizasyon stratejileri |
| **5** | Çoklu aracı düzenleyicisi | Aracı tasarımı, bellek yönetimi, koordinasyon |
| **6** | Akıllı yönlendirme sistemi | Amaç algılama, model seçimi, ölçeklenebilirlik |

### Yetkinlik Matrisi

| Beceri Düzeyi | 1.-2. Oturum | 3.-4. Oturum | 5.-6. Oturum |
|-------------|-------------|-------------|-------------|
| **Başlangıç** | ✅ Kurulum ve temel bilgiler | ⚠️ Zorlayıcı | ❌ Fazla ileri düzey |
| **Orta** | ✅ Hızlı gözden geçirme | ✅ Temel öğrenme | ⚠️ İleri hedefler |
| **İleri** | ✅ Kolayca tamamlayın | ✅ Derinleştirme | ✅ Üretim kalıpları |

### Kariyere Hazırlayan Beceriler

**Bu atölyeden sonra şunları yapmaya hazır olacaksınız::**

✅ **Gizliliği Önceleyen Uygulamalar Oluşturma**
- PHI işleyen sağlık uygulamaları/PII'yi yerel olarak
- Uyumluluk gereksinimleri olan finansal hizmetler
- Veri egemenliği gereksinimleri olan devlet sistemleri

✅ **Uç Ortamlar için Optimizasyon**
- Kaynakları kısıtlı IoT cihazları
- Önce çevrimdışı çalışan mobil uygulamalar
- Düşük gecikmeli gerçek zamanlı sistemler

✅ **Akıllı Mimariler Tasarlama**
- Karmaşık iş akışları için çoklu aracı sistemleri
- Hibrit uç-bulut dağıtımları
- Maliyet açısından optimize edilmiş AI altyapısı

✅ **Edge AI Girişimlerine Öncülük Etme**
- Projeler için Edge AI uygunluğunu değerlendirme
- Uygun modelleri ve çerçeveleri seçme
- Ölçeklenebilir yerel AI çözümleri tasarlama

---

## 🗺️ Atölye Yapısı

### Oturumlara Genel Bakış (6 Oturum × 30 Dakika = 3 Saat)

| Oturum | Konu | Odak | Süre |
|---------|-------|-------|----------|
| **1** | Foundry Local'ı Kullanmaya Başlama | Kurulum, doğrulama, ilk tamamlamalar | 30 dk |
| **2** | RAG ile AI Çözümleri Oluşturma | İstem mühendisliği, gömüler, değerlendirme | 30 dk |
| **3** | Açık Kaynak Modeller | Model keşfi, karşılaştırma, seçim | 30 dk |
| **4** | En Yeni Modeller | SLM ve LLM, optimizasyon, çerçeveler | 30 dk |
| **5** | AI Destekli Aracılar | Aracı tasarımı, düzenleme, bellek | 30 dk |
| **6** | Araç Olarak Modeller | Yönlendirme, zincirleme, ölçeklendirme stratejileri | 30 dk |

---

## 🚀 Hızlı Başlangıç

### Önkoşullar

**Sistem Gereksinimleri:**
- **İşletim Sistemi**: Windows 10/11, macOS 11+ veya Linux (Ubuntu 20.04+)
- **RAM**: En az 8 GB, 16 GB+ önerilir
- **Depolama**: Modeller için 10 GB+ boş alan
- **CPU**: AVX2 destekli modern işlemci
- **GPU** (isteğe bağlı): hızlandırma için CUDA uyumlu GPU veya Qualcomm NPU

**Yazılım Gereksinimleri:**
- **Python 3.11+** ([İndir](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Kurulum Kılavuzu](#1-install-foundry-local))
- **Git** ([İndir](https://git-scm.com/downloads))
- **Visual Studio Code** (önerilir) ([İndir](https://code.visualstudio.com/))

### 3 Adımda Kurulum

#### 1. Foundry Local'ı yükleyin

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Kurulumu Doğrulayın:**
```bash
foundry --version
foundry server status
```

**Bu örnek için Foundry Local'ı belirli bir bağlantı noktasıyla başlatın**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Çalıştığını doğrulayın:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Kullanılabilir Modelleri Bulma**
Foundry Local örneğinizde hangi modellerin kullanılabildiğini görmek için modeller uç noktasını sorgulayabilirsiniz:

```bash
# cmd/bash/powershell
foundry model list
```

Web Uç Noktasını Kullanma 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Depoyu Klonlayın ve Bağımlılıkları Yükleyin

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. İlk Örneğinizi Çalıştırın

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Başarılı!** Edge AI hakkında akışlı bir yanıt görmelisiniz.

---

## 📦 Atölye Kaynakları

### Python Örnekleri

Her kavramı gösteren, aşamalı ve uygulamalı örnekler:

| Oturum | Örnek | Açıklama | Çalışma Süresi |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Temel ve akışlı sohbet | ~30 sn |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | Gömülerle RAG | ~45 sn |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG kalite değerlendirmesi | ~60 sn |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Çoklu model karşılaştırması | ~2-3 dk |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM ve LLM karşılaştırması | ~45 sn |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Çoklu aracı sistemi | ~60 sn |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Amaca dayalı yönlendirme | ~45 sn |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Çok adımlı işlem hattı | ~60 sn |

### Jupyter Not Defterleri

Açıklamalar ve görselleştirmelerle etkileşimli keşif:

| Oturum | Not Defteri | Açıklama | Zorluk |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Sohbet temelleri ve akış | ⭐ Başlangıç |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG sistemi oluşturma | ⭐⭐ Orta |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG kalitesini değerlendirme | ⭐⭐ Orta |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Model karşılaştırması | ⭐⭐ Orta |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Model karşılaştırması | ⭐⭐ Orta |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Aracı düzenlemesi | ⭐⭐⭐ İleri |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Amaç yönlendirmesi | ⭐⭐⭐ İleri |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | İşlem hattı düzenlemesi | ⭐⭐⭐ İleri |

### Belgeler

Kapsamlı kılavuzlar ve başvuru kaynakları:

| Belge | Açıklama | Kullanım Zamanı |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Hızlı kurulum kılavuzu | Sıfırdan başlarken |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Komut ve API kısa başvuru kılavuzu | Hızlı yanıtlara ihtiyaç duyduğunuzda |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK kalıpları ve örnekleri | Kod yazarken |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Ortam değişkeni kılavuzu | Örnekleri yapılandırırken |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Yaygın sorunlar ve çözümleri | Sorun ayıklarken |

---

## 🎓 Öğrenme Yolu Önerileri

### Yeni Başlayanlar için (3-4 saat)
1. ✅ 1. Oturum: Başlangıç (kuruluma ve temel sohbete odaklanın)
2. ✅ 2. Oturum: RAG Temelleri (başlangıçta değerlendirme adımını atlayın)
3. ✅ 3. Oturum: Basit Karşılaştırma (yalnızca 2 model)
4. ⏭️ Şimdilik 4.-6. Oturumları Atlayın
5. 🔄 İlk uygulamanızı oluşturduktan sonra 4.-6. Oturumlara dönün

### Orta Düzey Geliştiriciler için (3 saat)
1. ⚡ 1. Oturum: Hızlı kurulum doğrulaması
2. ✅ 2. Oturum: Değerlendirmeli eksiksiz RAG işlem hattı
3. ✅ 3. Oturum: Tam karşılaştırma paketi
4. ✅ 4. Oturum: Model optimizasyonu
5. ✅ 5.-6. Oturumlar: Mimari kalıplarına odaklanın

### İleri Düzey Uygulayıcılar için (2-3 saat)
1. ⚡ 1.-3. Oturumlar: Hızlı gözden geçirme ve doğrulama
2. ✅ 4. Oturum: Derinlemesine optimizasyon
3. ✅ 5. Oturum: Çoklu aracı mimarisi
4. ✅ 6. Oturum: Üretim kalıpları ve ölçeklendirme
5. 🚀 Genişletin: Özel yönlendirme mantığı ve hibrit dağıtımlar oluşturun

---

## Atölye Oturum Paketi (Odaklı 30 Dakikalık Laboratuvarlar)

Yoğunlaştırılmış 6 oturumluk atölye biçimini izliyorsanız bu özel kılavuzları kullanın (her biri yukarıdaki kapsamlı modül belgeleriyle eşleşir ve onları tamamlar):

| Atölye Oturumu | Kılavuz | Temel Odak |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Kurulum, doğrulama, phi ve GPT-OSS-20B'yi çalıştırma, hızlandırma |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | İstem mühendisliği, RAG kalıpları, CSV ve belge temellendirmesi, geçiş |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face entegrasyonu, karşılaştırma, model seçimi |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM ve LLM, WebGPU, Chainlit RAG, ONNX hızlandırma |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Aracı rolleri, bellek, araçlar, düzenleme |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Yönlendirme, zincirleme, Azure'a ölçeklendirme yolu |

Her oturum dosyasında şunlar bulunur: özet, öğrenme hedefleri, 30 dakikalık demo akışı, başlangıç projesi, doğrulama kontrol listesi, sorun giderme ve resmi Foundry Local Python SDK başvuruları.

### Örnek Betikler

Atölye bağımlılıklarını yükleyin (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Foundry Local hizmetini farklı bir (Windows) macOS'tan makine veya VM üzerinde çalıştırıyorsanız uç noktayı dışa aktarın:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Oturum | Betik(ler) | Açıklama |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Hizmeti başlatma ve akışlı sohbet |
| 2 | `samples/session02/rag_pipeline.py` | En temel RAG (bellek içi gömmeler) |
|   | `samples/session02/rag_eval_ragas.py` | ragas metrikleriyle RAG değerlendirmesi |
| 3 | `samples/session03/benchmark_oss_models.py` | Birden çok modelin gecikme ve iş hacmi kıyaslaması |
| 4 | `samples/session04/model_compare.py` | SLM ve LLM karşılaştırması (gecikme ve örnek çıktı) |
| 5 | `samples/session05/agents_orchestrator.py` | İki aracılı araştırma → editoryal iş akışı |
| 6 | `samples/session06/models_router.py` | Niyete dayalı yönlendirme demosu |
|   | `samples/session06/models_pipeline.py` | Çok adımlı plan/yürütme/iyileştirme zinciri |

### Ortam Değişkenleri (Örneklerin Tümünde Ortak)

| Değişken | Amaç | Örnek |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Temel örnekler için varsayılan tek model takma adı | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Karşılaştırma için açıkça belirtilen SLM ve daha büyük model | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Kıyaslanacak takma adların virgülle ayrılmış listesi | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Model başına kıyaslama tekrarları | `3` |
| `BENCH_PROMPT` | Kıyaslamada kullanılan istem | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers gömme modeli | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG iş hattı için test sorgusunu geçersiz kılma | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Aracılar iş hattı sorgusunu geçersiz kılma | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Araştırma aracısı için model takma adı | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Editör aracısı için model takma adı (farklı olabilir) | `gpt-oss-20b` |
| `SHOW_USAGE` | Ne zaman `1`, her tamamlama için token kullanımını yazdırır | `1` |
| `RETRY_ON_FAIL` | Ne zaman `1`, geçici sohbet hatalarında bir kez daha dener | `1` |
| `RETRY_BACKOFF` | Yeniden denemeden önce beklenecek saniye | `1.0` |

Bir değişken ayarlanmamışsa betikler makul varsayılan değerleri kullanır. Tek model demolarında genellikle yalnızca şuna ihtiyacınız olur: `FOUNDRY_LOCAL_ALIAS`.

### Yardımcı Modül

Artık tüm örnekler ortak bir yardımcı kullanıyor `samples/workshop_utils.py` şunları sağlar:

* Önbelleğe alınmış `FoundryLocalManager` + OpenAI istemcisi oluşturma
* `chat_once()` isteğe bağlı yeniden deneme ve kullanım yazdırma özellikli yardımcı
* Basit token kullanım raporlaması (şu ayarla etkinleştirin: `SHOW_USAGE=1`)

Bu, yinelenen kodu azaltır ve yerel modelleri verimli biçimde düzenlemeye yönelik en iyi uygulamaları öne çıkarır.

## İsteğe Bağlı Geliştirmeler (Oturumlar Arası)

| Tema | Geliştirme | Oturumlar | Ortam / Geçiş |
|-------|-------------|----------|--------------|
| Belirlenimlilik | Sabit sıcaklık ve kararlı istem kümeleri | 1–6 | Ayarlayın `temperature=0`, `top_p=1` |
| Token Kullanımının Görünürlüğü | Tutarlı maliyet/verimlilik öğretimi | 1–6 | `SHOW_USAGE=1` |
| İlk Token Akışı | Algılanan gecikme metriği | 1,3,4,6 | `BENCH_STREAM=1` (kıyaslama) |
| Yeniden Deneme Dayanıklılığı | Geçici soğuk başlangıç durumlarını yönetir | Tümü | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Çok Modelli Aracılar | Farklı rollerde uzmanlaşma | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Uyarlanabilir Yönlendirme | Niyet ve maliyet sezgiselleri | 6 | Yönlendiriciyi yükseltme mantığıyla genişletin |
| Vektör Belleği | Uzun vadeli anlamsal hatırlama | 2,5,6 | FAISS'i entegre edin/Chroma gömme dizini |
| İz Dışa Aktarımı | Denetim ve değerlendirme | 2,5,6 | Her adım için JSON satırları ekleyin |
| Kalite Ölçütleri | Nitel izleme | 3–6 | İkincil puanlama istemleri |
| Duman Testleri | Atölye öncesi hızlı doğrulama | Tümü | `python Workshop/tests/smoke.py` |

### Belirlenimci Hızlı Başlangıç

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Aynı girdiler tekrarlandığında token sayılarının tutarlı olmasını bekleyin.

### RAG Değerlendirmesi (Oturum 2)

Kullanın `rag_eval_ragas.py` küçük bir sentetik veri kümesinde yanıt ilgililiğini, sadakati ve bağlam kesinliğini hesaplamak için:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Daha büyük bir soru, bağlam ve gerçek yanıtlar JSONL dosyası sağlayıp bunu bir Hugging Face'e dönüştürerek genişletin `Dataset`.

## CLI Komutlarının Doğruluğu Eki

Atölyede kasıtlı olarak yalnızca belgelenmiş ve şu anda / kararlı Foundry Local CLI komutları kullanılır.

### Başvurulan Kararlı Komutlar

| Kategori | Komut | Amaç |
|----------|---------|---------|
| Temel | `foundry --version` | Yüklü sürümü göster |
| Hizmet | `foundry server start` | Yerel hizmeti başlat (otomatik değilse) |
| Hizmet | `foundry server status` | Hizmet durumunu göster |
| Modeller | `foundry model list` | Kataloğu listele / kullanılabilir modelleri |
| Modeller | `foundry model download <alias>` | Model ağırlıklarını önbelleğe indir |
| Modeller | `foundry run <alias>` | Bir modeli çalıştır; gerekirse CLI modeli indirir |
| Modeller | `foundry model unload <alias>` | Bellekteki bir modeli kaldır |
| Modeller | `foundry complete <model> "<prompt>"` | Tek seferlik bir istem gönder |
| Hizmet | `foundry server stop` | Foundry Local sunucusunu durdur |
| Önbellek | `foundry cache remove <alias>` | Önbelleğe alınmış bir modeli kaldır |
| Önbellek | `foundry cache list` | Önbelleğe alınmış modelleri listele (indirilmiş) modeller |

### Tek Seferlik İstem Biçimi

Kullanımdan kaldırılmış bir alt komut yerine `model chat` şunu kullanın:

```powershell
foundry complete <alias> "Your question here"
```

Bu, tek bir istem/yanıt döngüsünü çalıştırıp ardından çıkar.

### Kaldırılmış / Kaçınılması Gereken Kalıplar

| Kullanımdan Kaldırılmış / Belgelenmemiş | Alternatif / Kılavuz |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Düz metin kullanın `foundry model list` |
| `foundry model list --cached` | Kullanın `foundry cache list` |
| `foundry model stats <model>` | Kıyaslama Python betiğini ve işletim sistemi araçlarını kullanın (Görev Yöneticisi / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Kıyaslama ve Telemetri

- Gecikme, p95, token/sn: `samples/session03/benchmark_oss_models.py`
- İlk token gecikmesi (akış): ayarlayın `BENCH_STREAM=1`
- Kaynak kullanımı: işletim sistemi izleme araçları (Görev Yöneticisi, Etkinlik Monitörü, `nvidia-smi`).

Yeni CLI telemetri komutları üst akışta kararlı hâle geldikçe, oturum Markdown dosyalarına en az düzeyde değişiklikle eklenebilirler.

### Otomatik Lint Denetimi

Otomatik bir lint aracı, Markdown dosyalarının çitle çevrili kod bloklarında kullanımdan kaldırılmış CLI kalıplarının yeniden eklenmesini önler:

Betik: `Workshop/scripts/lint_markdown_cli.py`

Kullanımdan kaldırılmış kalıpların kod çitleri içinde kullanılması engellenir.

Önerilen alternatifler:
| Kullanımdan kaldırılmış | Alternatif |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Kıyaslama betiği + sistem araçları |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Yerel olarak çalıştırın:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` her push ve PR'da çalışır.

İsteğe bağlı pre-commit kancası:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI → SDK'ya Hızlı Geçiş Tablosu

| Görev | CLI Tek Satırlık Komut | SDK (Python) Karşılığı | Notlar |
|------|---------------|-------------------------|-------|
| Bir modeli bir kez çalıştırma (istem) | `foundry complete qwen3-0.6b "Hello"` | Başlat `FoundryLocalManager` ile `Configuration`, kullan `manager.catalog.get_model("qwen3-0.6b")`, indir/yükle, çağır `manager.start_web_service()`, ardından kullan `manager.urls[0] + "/v1"` | SDK 2.5.0 tekil örneği ve isteğe bağlı web hizmeti kalıbı |
| İndir (önbellek) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Modeli SDK kataloğundan bul |
| Kataloğu listele | `foundry model list` | `# use manager for each alias or maintain known list` | CLI toplu olarak listeler; SDK şu anda takma ad başına örnek oluşturur |
| Önbelleğe alınmış modelleri listele | `foundry cache list` | İndirilmiş modelleri incelemek için Foundry Local CLI'yi kullanın | SDK 2.5.0 modelleri katalog üzerinden yönetir |
| Uç nokta URL'sini al | (örtük) | `manager.urls[0] + "/v1"` | İsteğe bağlı web hizmetinin yapılandırılmasını gerektirir |
| Bir modeli ısıt | `foundry run <alias>` ardından ilk istem | `chat_once(alias, messages=[...])` (yardımcı) | Yardımcılar, soğuk başlangıçtaki ilk gecikmeyi ısıtma yoluyla giderir |
| Gecikmeyi ölç | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (veya yeni dışa aktarıcı betiği) | Tutarlı metrikler için betiği tercih edin |
| Durdur / modeli bellekten kaldır | `foundry model unload <alias>` | (Sunulmaz – hizmet sürecini yeniden başlatın / süreci) | Atölye akışında genellikle gerekmez |
| Token kullanımını al | (çıktıyı görüntüle) | `resp.usage.total_tokens` | Arka uç bir kullanım nesnesi döndürüyorsa sağlanır |

## Kıyaslama Markdown Dışa Aktarımı

Betik kullanın `Workshop/scripts/export_benchmark_markdown.py` yeni bir kıyaslama çalıştırmak için (ile aynı mantığı `samples/session03/benchmark_oss_models.py`) uygular ve GitHub'da kullanıma uygun bir Markdown tablosunun yanı sıra ham JSON çıktısı verir.

### Örnek

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Oluşturulan dosyalar:
| Dosya | İçerik |
|------|----------|
| `benchmark_report.md` | Markdown tablosu + yorumlama ipuçları |
| `benchmark_report.json` | Ham metrik dizisi (farkları karşılaştırmak / eğilimleri izlemek) |

Ayarla `BENCH_STREAM=1` destekleniyorsa ilk token gecikmesini dahil etmek için ortamda

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->