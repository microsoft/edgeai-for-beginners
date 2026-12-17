# Örnek 04: Chainlit ile Üretim Ortamına Hazır Sohbet Uygulamaları

Microsoft Foundry Local kullanarak üretim ortamına hazır sohbet uygulamaları oluşturmanın birden çok yolunu gösteren kapsamlı bir örnek. Modern web arayüzleri, akış yanıtları ve en yeni tarayıcı teknolojilerini içerir.

## İçerik

- **🚀 Chainlit Sohbet Uygulaması** (`app.py`): Akış desteğine sahip, üretim ortamına hazır sohbet uygulaması
- **🌐 WebGPU Demosu** (`webgpu-demo/`): Donanım hızlandırmalı, tarayıcı tabanlı yapay zekâ çıkarımı
- **🎨 Open WebUI Entegrasyonu** (`open-webui-guide.md`): ChatGPT benzeri profesyonel arayüz
- **📚 Eğitim Not Defteri** (`chainlit_app.ipynb`): Etkileşimli öğrenme materyalleri

## Hızlı Başlangıç

### 1. Chainlit Sohbet Uygulaması

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Şu adreste açılır: `http://localhost:8080`

### 2. WebGPU Tarayıcı Demosu

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Şu adreste açılır: `http://localhost:5173`

### 3. Open WebUI Kurulumu

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Şu adreste açılır: `http://localhost:3000`

## Mimari Kalıplar

### Yerel ve Bulut Karar Matrisi

| Senaryo | Öneri | Gerekçe |
|----------|----------------|--------|
| **Gizliliğe Duyarlı Veriler** | 🏠 Yerel (Foundry) | Veriler cihazdan asla çıkmaz |
| **Karmaşık Akıl Yürütme** | ☁️ Bulut (Azure OpenAI) | Daha büyük modellere erişim |
| **Gerçek Zamanlı Sohbet** | 🏠 Yerel (Foundry) | Daha düşük gecikme, daha hızlı yanıtlar |
| **Belge Analizi** | 🔄 Hibrit | Çıkarım için yerel, analiz için bulut |
| **Kod Üretimi** | 🏠 Yerel (Foundry) | Gizlilik + özelleşmiş modeller |
| **Araştırma Görevleri** | ☁️ Bulut (Azure OpenAI) | Geniş bir bilgi tabanı gerekir |

### Teknoloji Karşılaştırması

| Teknoloji | Kullanım Alanı | Artıları | Eksileri |
|------------|----------|------|------|
| **Chainlit** | Python geliştiricileri, hızlı prototipleme | Kolay kurulum, akış desteği | Yalnızca Python |
| **WebGPU** | Maksimum gizlilik, çevrimdışı senaryolar | Tarayıcıya yerel, sunucu gerekmez | Model boyutu sınırlı |
| **Open WebUI** | Üretim ortamına dağıtım, ekipler | Profesyonel arayüz, kullanıcı yönetimi | Docker gerekir |

## Ön Koşullar

- **Foundry Local**: Yüklü ve çalışır durumda ([İndir](https://aka.ms/foundry-local-installer))
- **Python**: Sanal ortamla birlikte 3.11–3.13
- **Chainlit**: 2.12.0, şu kaynaktan yüklenmiş `Module08/requirements.txt`
- **Model**: Şu örnekteki gibi uyumlu bir yerel model: `qwen3-0.6b`
- **Tarayıcı**: Chrome/Demolar için WebGPU destekli Edge
- **Docker**: Open WebUI için (isteğe bağlı)

## Yükleme ve Kurulum

### 1. Python Ortamı Kurulumu

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local Kurulumu

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Örnek Uygulamalar

### Chainlit Sohbet Uygulaması

**Özellikler:**
- 🚀 **Gerçek Zamanlı Akış**: Belirteçler oluşturuldukça görünür
- 🛡️ **Sağlam Hata İşleme**: Sorunsuz bozulma ve kurtarma
- 🎨 **Modern Kullanıcı Arayüzü**: Kullanıma hazır profesyonel sohbet arayüzü
- 🔧 **Esnek Yapılandırma**: Ortam değişkenleri ve otomatik algılama
- 📱 **Duyarlı Tasarım**: Masaüstü ve mobil cihazlarda çalışır

**Hızlı Başlangıç:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU Tarayıcı Demosu

**Özellikler:**
- 🌐 **Tarayıcıya Yerel Yapay Zekâ**: Sunucu gerekmez, tamamen tarayıcıda çalışır
- ⚡ **WebGPU Hızlandırması**: Kullanılabilir olduğunda donanım hızlandırması
- 🔒 **Maksimum Gizlilik**: Veriler cihazınızdan asla çıkmaz
- 🎯 **Kurulum Gerektirmez**: Uyumlu tüm tarayıcılarda çalışır
- 🔄 **Sorunsuz Geri Dönüş**: WebGPU kullanılamıyorsa CPU'ya geçer

**Çalıştırma:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI Entegrasyonu

**Özellikler:**
- 🎨 **ChatGPT Benzeri Arayüz**: Profesyonel ve tanıdık arayüz
- 👥 **Çok Kullanıcılı Destek**: Kullanıcı hesapları ve konuşma geçmişi
- 📁 **Dosya İşleme**: Belgeleri yükleyin ve analiz edin
- 🔄 **Model Değiştirme**: Farklı modeller arasında kolayca geçiş yapın
- 🐳 **Docker Dağıtımı**: Üretime hazır kapsayıcı tabanlı kurulum

**Hızlı Kurulum:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Yapılandırma Başvurusu

### Ortam Değişkenleri

| Değişken | Açıklama | Varsayılan | Örnek |
|----------|-------------|---------|----------|
| `MODEL` | Kullanılacak model takma adı | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local uç noktası | Otomatik algılanır | `http://localhost:<port>` |
| `API_KEY` | API anahtarı (yerel kullanımda isteğe bağlı) | `""` | `your-api-key` |

## Sorun Giderme

### Sık Karşılaşılan Sorunlar

**Chainlit Uygulaması:**

1. **Hizmet kullanılamıyor:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Bağlantı noktası çakışmaları:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python ortamı sorunları:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU Demosu:**

1. **WebGPU desteklenmiyor:**
   - Chrome'u veya/Edge 113+ sürümünü güncelleyin
   - WebGPU'yu etkinleştirin: `chrome://flags/#enable-unsafe-webgpu`
   - GPU durumunu kontrol edin: `chrome://gpu`
   - Demo otomatik olarak CPU'ya geçer

2. **Model yükleme hataları:**
   - Modeli indirmek için internet bağlantınız olduğundan emin olun
   - CORS hataları için tarayıcı konsolunu kontrol edin
   - HTTP üzerinden sunduğunuzu doğrulayın (file: üzerinden değil//)

**Open WebUI:**

1. **Bağlantı reddedildi:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modeller görünmüyor:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Doğrulama Kontrol Listesi

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Gelişmiş Kullanım

### Performans İyileştirme

**Chainlit:**
- Algılanan performansı artırmak için akış özelliğini kullanın
- Yüksek eşzamanlılık için bağlantı havuzlaması uygulayın
- Tekrarlanan sorgular için model yanıtlarını önbelleğe alın
- Uzun konuşma geçmişlerinde bellek kullanımını izleyin

**WebGPU:**
- Maksimum gizlilik ve hız için WebGPU kullanın
- Daha küçük modeller için model nicelemesi uygulayın
- Arka plan işlemleri için Web Workers kullanın
- Derlenmiş modelleri tarayıcı depolama alanında önbelleğe alın

**Open WebUI:**
- Konuşma geçmişi için kalıcı birimler kullanın
- Docker kapsayıcısı için kaynak sınırlarını yapılandırın
- Kullanıcı verileri için yedekleme stratejileri uygulayın
- SSL sonlandırması için ters proxy kurun

### Entegrasyon Kalıpları

**Hibrit Yerel/Bulut:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Çok Modlu İşlem Hattı:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Üretim Ortamına Dağıtım

### Güvenlikle İlgili Hususlar

- **API Anahtarları**: Ortam değişkenlerini kullanın, asla doğrudan koda yazmayın
- **Ağ**: Üretimde HTTPS kullanın; ekibin erişimi için VPN kullanmayı değerlendirin
- **Erişim Denetimi**: Open WebUI için kimlik doğrulama uygulayın
- **Veri Gizliliği**: Hangi verilerin yerelde kaldığını, hangilerinin buluta gittiğini denetleyin
- **Güncellemeler**: Foundry Local ve kapsayıcıları güncel tutun

### İzleme ve Bakım

- **Sistem Durumu Denetimleri**: Uç noktaları izlemeyi uygulayın
- **Günlük Kaydı**: Tüm bileşenlerden gelen günlükleri merkezileştirin
- **Ölçümler**: Yanıt sürelerini, hata oranlarını ve kaynak kullanımını izleyin
- **Yedekleme**: Konuşma verilerinin ve yapılandırmaların düzenli yedeklemesi

## Başvurular ve Kaynaklar

### Belgeler
- [Chainlit Belgeleri](https://docs.chainlit.io/) - Eksiksiz çerçeve kılavuzu
- [Foundry Local Belgeleri](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Resmî Microsoft belgeleri
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU entegrasyonu
- [Open WebUI Belgeleri](https://docs.openwebui.com/) - Gelişmiş yapılandırma

### Örnek Dosyalar
- [`app.py`](../../../../../Module08/samples/04/app.py) - Üretim ortamına hazır Chainlit uygulaması
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Eğitim amaçlı not defteri
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Tarayıcı tabanlı yapay zekâ çıkarımı
- [`open-webui-guide.md`](./open-webui-guide.md) - Eksiksiz Open WebUI kurulumu

### İlgili Örnekler
- [Oturum 4 Belgeleri](../../04.CuttingEdgeModels.md) - Eksiksiz oturum kılavuzu
- [Foundry Local Örnekleri](https://github.com/microsoft/foundry-local/tree/main/samples) - Resmî örnekler

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->