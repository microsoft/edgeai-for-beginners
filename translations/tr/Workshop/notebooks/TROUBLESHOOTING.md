# Atölye Not Defterleri &#45; Sorun Giderme Kılavuzu

## İçindekiler

- [Yaygın Sorunlar ve Çözümleri](#common-issues-and-solutions)
- [04&#46; Oturuma Özgü Sorunlar](#session-04-specific-issues)
- [05&#46; Oturuma Özgü Sorunlar](#session-05-specific-issues)
- [06&#46; Oturuma Özgü Sorunlar](#session-06-specific-issues)
- [Donanıma Özgü Sorunlar](#hardware-specific-issues)
- [Tanılama Komutları](#diagnostic-commands)
- [Yardım Alma](#getting-help)

---

## Yaygın Sorunlar ve Çözümleri

### 🔴 CUDA Bellek Yetersiz

**Hata Mesajı:**
```
CUDA failure 2: out of memory
```

**Temel Neden:** GPU&#39;da modeli yüklemek için yeterli VRAM yok&#46;

**Çözümler:**

#### 1&#46; Seçenek&#58; CPU Varyantlarını Kullanın (Önerilen)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### 2&#46; Seçenek&#58; GPU&#39;da Daha Küçük Modeller Kullanın
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### 3&#46; Seçenek&#58; GPU Belleğini Temizleyin
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### 4&#46; Seçenek&#58; GPU Belleğini Artırın (mümkünse)
- Tarayıcı sekmelerini, video düzenleyicileri veya GPU kullanan diğer uygulamaları kapatın
- Windows görsel efektlerini azaltın
- Dahili ve harici GPU&#39;nuz varsa harici GPU&#39;yu kullanın

---

### 🔴 APIConnectionError&#58; Bağlantı Hatası

**Hata Mesajı:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Temel Neden:** Foundry Local hizmeti çalışmıyor veya erişilemiyor&#46;

**Çözümler:**

#### 1&#46; Adım&#58; Hizmet Durumunu Kontrol Edin
```bash
foundry server status
```

#### 2&#46; Adım&#58; Durdurulmuşsa Hizmeti Başlatın
```bash
foundry server start
```

#### 3&#46; Adım&#58; Uç Noktayı Doğrulayın
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 4&#46; Adım&#58; Gerekli Modelleri Yükleyin
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 5&#46; Adım&#58; Not Defteri Çekirdeğini Yeniden Başlatın
Hizmeti başlatıp modelleri yükledikten sonra not defteri çekirdeğini yeniden başlatın ve tüm hücreleri tekrar çalıştırın&#46;

---

### 🔴 Model Katalogda Bulunamadı

**Hata Mesajı:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Temel Neden:** Model Foundry Local&#39;a indirilmemiş veya yüklenmemiş&#46;

**Çözümler:**

#### 1&#46; Seçenek&#58; Modelleri İndirin ve Yükleyin
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 2&#46; Seçenek&#58; Otomatik Seçim Modunu Kullanın
CATALOG&#39;u temel model adlarını kullanacak şekilde güncelleyin (olmadan `-cpu` son eki):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK en uygun varyantı otomatik olarak seçer (CPU, GPU veya NPU) donanımınız için&#46;

---

### 🔴 HttpResponseError&#58; 500 &#45; Model Yüklenemedi

**Hata Mesajı:**
```
HttpResponseError: 500 - Failed loading model
```

**Temel Neden:** Model dosyası bozuk veya donanımla uyumsuz&#46;

**Çözümler:**

#### Modeli Yeniden İndirin
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Farklı Bir Varyant Kullanın
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError&#58; Modül Bulunamadı

**Hata Mesajı:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Temel Neden:** foundry&#45;local&#45;sdk paketi yüklenmemiş&#46;

**Çözümler:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � İlk İstek Yavaş

**Belirti:** İlk tamamlama 30 saniyeden uzun sürüyor, sonraki istekler ise hızlı tamamlanıyor&#46;

**Temel Neden:** Bu normaldir&#58; hizmet, ilk istekte modeli belleğe yükler&#46;

**Çözümler:**

#### Modelleri Önceden Yükleyin
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Hizmeti Çalışır Durumda Tutun
```bash
# Start service manually and leave it running
foundry server start
```

---

## 04&#46; Oturuma Özgü Sorunlar

### Yanlış Bağlantı Noktası Yapılandırması

**Sorun:** Not defteri güncel olmayan veya yanlış bir uç nokta kullanıyor&#46;

**Çözüm:**

1. Foundry Local&#39;ın hangi uç noktayı kullandığını kontrol edin&#58;
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Not defterindeki 10&#46; hücreyi güncelleyin&#58;
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Çekirdeği yeniden başlatın ve 6, 8, 10, 12, 16, 20 ve 22&#46; hücreleri tekrar çalıştırın

---

### Yanlış Model Seçimi

**Sorun:** Not defterinde qwen2&#46;5&#45;1&#46;5b yerine gpt&#45;oss&#45;20b veya qwen2&#46;5&#45;7b görünüyor

**Çözüm:**

1. Not defteri çekirdeğini yeniden başlatın (Eski değişken durumunu temizler)
2. 10&#46; hücreyi tekrar çalıştırın (Model Takma Adlarını Ayarlayın)
3. 12&#46; hücreyi tekrar çalıştırın (Yapılandırmayı Görüntüleyin)
4. **Doğrulayın:** 12&#46; hücrede şunun gösterilmesi gerekir `LLM Model: qwen2.5-1.5b`

---

### Tanılama Hücresi Başarısız

**Sorun:** 16&#46; hücrede &#34;❌ Foundry Local hizmeti bulunamadı!"

**Çözüm:**

1. Hizmetin çalıştığını doğrulayın&#58;
```bash
foundry server status
```

2. Uç noktayı elle test edin&#58;
```bash
curl http://localhost:<port>/v1/models
```

3. curl çalışıyor ama not defteri çalışmıyorsa&#58;
   - Not defteri çekirdeğini yeniden başlatın
   - Hücreleri sırayla tekrar çalıştırın&#58; 6, 8, 10, 12, 14, 16

4. curl başarısız olursa&#58;
   - Hizmeti başlatın&#58; `foundry server start`
   - Modelleri yükleyin&#58; `foundry run phi-4-mini` ve `foundry run qwen2.5-1.5b`

---

### Ön Kontrol Başarısız

**Sorun:** Tanılama başarılı olmasına rağmen 20&#46; hücrede bağlantı hataları görülüyor

**Çözüm:**

1. Modellerin yüklü olduğunu kontrol edin&#58;
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Modeller eksikse&#58;
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Modeller yüklendikten sonra 20&#46; hücreyi tekrar çalıştırın

---

### Karşılaştırma None Değerleriyle Başarısız Oluyor

**Sorun:** 22&#46; hücre tamamlanıyor ancak gecikme None olarak görünüyor

**Çözüm:**

1. Ön kontrolün önce başarıyla tamamlandığını doğrulayın (20&#46; hücre)
2. 22&#46; hücreyi tekrar çalıştırın &#45; modellerin ilk istekte ısınması gerekebilir
3. Her iki modelin de yüklü olduğunu doğrulayın&#58; `foundry model list`

---

## 05&#46; Oturuma Özgü Sorunlar

### Aracı Yanlış Modeli Kullanıyor

**Sorun:** Aracı beklenen modeli kullanmıyor

**Çözüm:**

Yapılandırmayı doğrulayın&#58;
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Modeller yanlışsa çekirdeği yeniden başlatın&#46;

---

### Bellek Bağlamı Taşması

**Sorun:** Aracı yanıtlarının kalitesi zamanla düşüyor

**Çözüm:** Bu zaten otomatik olarak ele alınır; aracılar bellekte yalnızca son 6 mesajı tutar&#46;

---

## 06&#46; Oturuma Özgü Sorunlar

### CPU ve GPU Modeli Karışıklığı

**Sorun:** Varsayılan yapılandırmayı kullanırken CUDA hataları alınıyor

**Çözüm:** Varsayılan yapılandırma artık CPU modellerini kullanıyor&#46; CUDA hataları görüyorsanız&#58;

1. Varsayılan CPU kataloğunu kullandığınızı doğrulayın&#58;
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Çekirdeği yeniden başlatın ve tüm hücreleri tekrar çalıştırın

---

### Niyet Algılama Çalışmıyor

**Sorun:** İstemler yanlış modellere yönlendiriliyor

**Çözüm:**

Niyet algılamayı test edin&#58;
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Örüntülerin ayarlanması gerekiyorsa RULES&#39;u güncelleyin&#46;

---

## Donanıma Özgü Sorunlar

### NVIDIA GPU

**GPU Durumunu Kontrol Edin:**
```bash
nvidia-smi
```

**Yaygın Sorunlar:**
- **Sürücü güncel değil**: NVIDIA sürücülerini güncelleyin
- **CUDA sürüm uyuşmazlığı**: Foundry Local&#39;ı yeniden yükleyin
- **GPU belleği parçalanmış**: Sistemi yeniden başlatın

### Qualcomm NPU

**NPU Durumunu Kontrol Edin:**
```bash
foundry device info
```

**Yaygın Sorunlar:**
- **NPU sürücüleri yüklenmemiş**: Qualcomm NPU sürücülerini yükleyin
- **NPU varyantı kullanılamıyor**: CPU varyantını kullanın
- **Windows sürümü çok eski**: En güncel Windows 11 sürümüne güncelleyin

### Yalnızca CPU&#39;lu Sistemler

**Önerilen Modeller:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Performans İpuçları:**
- En küçük modelleri kullanın
- Azaltın max_tokens
- İlk istek için daha sabırlı olun

---

## Tanılama Komutları

### Her Şeyi Kontrol Edin
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Python&#39;da
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Yardım Alma

### 1&#46; Günlükleri Kontrol Edin
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2&#46; GitHub Sorunları
- Mevcut sorunlarda arama yapın&#58; https://github.com/microsoft/Foundry-Local/issues
- Şunları içeren yeni bir sorun kaydı oluşturun&#58;
  - Hata mesajının (tam metni)
  - Şunun çıktısı `foundry server status`
  - Şunun çıktısı `foundry --version`
  - GPU/NPU bilgisi (nvidia&#45;smi vb&#46;)
  - Yeniden oluşturma adımları

### 3&#46; Belgeler
- **Ana Depo**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI Başvurusu**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Sorun Giderme**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Hızlı Çözüm Kontrol Listesi

Bir şeyler ters gittiğinde şunları sırayla deneyin&#58;

- [ ] Hizmetin çalıştığını kontrol edin&#58; `foundry server status`
- [ ] Hizmeti yeniden başlatın&#58; `foundry server stop && foundry server start`
- [ ] Modelin mevcut olduğunu doğrulayın&#58; `foundry model list | grep phi-4-mini`
- [ ] Gerekli modelleri yükleyin&#58; `foundry run phi-4-mini`
- [ ] GPU belleğini kontrol edin&#58; `nvidia-smi` (NVIDIA kullanıyorsanız)
- [ ] Şu türde, CPU uyumlu bir temel takma ad kullanın&#58; `qwen3-0.6b`; varyantı kataloğun seçmesine izin verin
- [ ] Not defteri çekirdeğini yeniden başlatın
- [ ] Not defteri çıktılarını temizleyin ve tüm hücreleri tekrar çalıştırın
- [ ] SDK&#39;yı yeniden yükleyin&#58; `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Sistemi yeniden başlatın (son çare olarak)

---

## Önleme İpuçları

### En İyi Uygulamalar

1. **Her zaman önce hizmeti kontrol edin:**
   ```bash
   foundry server status
   ```

2. **Varsayılan olarak CPU varyantlarını kullanın:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Not defterlerini çalıştırmadan önce modelleri önceden yükleyin:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Hizmeti çalışır durumda tutun:**
   - Hizmeti gereksiz yere durdurup/başlatmayın
   - Oturumlar arasında arka planda çalışır durumda bırakın

5. **Kaynakları izleyin:**
   - Çalıştırmadan önce GPU belleğini kontrol edin
   - Gereksiz GPU uygulamalarını kapatın
   - Görev Yöneticisi&#39;ni kullanın / nvidia-smi

6. **Düzenli olarak güncelleyin:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Son Güncelleme:** 8 Ekim 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->