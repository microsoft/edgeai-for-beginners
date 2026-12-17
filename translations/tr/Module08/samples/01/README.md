# Örnek 01: OpenAI SDK ile Hızlı Sohbet

Yerel yapay zekâ çıkarımı için OpenAI SDK'sının Microsoft Foundry Local ile nasıl kullanılacağını gösteren basit bir sohbet örneği.

## Genel Bakış

Bu örnek şunları gösterir:
- Foundry Local ile OpenAI Python SDK'sını kullanma
- Hem Azure OpenAI hem de yerel Foundry yapılandırmalarını işleme
- Uygun hata işleme ve geri dönüş stratejileri uygulama
- Hizmet yönetimi için FoundryLocalManager'ı kullanma

## Ön Koşullar

- **Foundry Local**: Yüklü ve PATH üzerinde kullanılabilir
- **Python**: 3.11–3.13 (paylaşılan Module08 gereksinimleri)
- **Model**: Foundry Local'da kullanılabilir bir model diğer adı (varsayılan: `qwen3-0.6b`)

## Kurulum

1. **Python ortamını ayarlayın::**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Bağımlılıkları yükleyin::**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Bir model seçin (isteğe bağlı):** olarak ayarlayın `MODEL` bir Foundry Local kataloğu diğer adına. SDK modeli indirir ve yükler.

## Kullanım

### Foundry Local (Varsayılan)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Bulut yolu, genel kullanıma sunulmuş Microsoft Foundry Models v1 API'sini şu adreste kullanır:
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; tarihli bir API sürümü ayarı gerekmez.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Kod Özellikleri

### FoundryLocalManager Entegrasyonu

Örnek, uygun hizmet yönetimi için resmî Foundry Local SDK'sını kullanır:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Hata İşleme

Örnek, model yükleme ve istek hatalarını bildirir. Uç noktası ve anahtarı yapılandırıldığında Azure OpenAI kullanılmaya devam eder.

## Ortam Değişkenleri

| Değişken | Açıklama | Varsayılan | Gerekli |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local diğer adı veya Azure dağıtım adı | `qwen3-0.6b` | Hayır |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI kaynak uç noktası, ... olmadan `/openai/v1/` | - | Azure için |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API anahtarı | - | Azure için |

## Sorun Giderme

### Yaygın Sorunlar

1. **SDK içe aktarma hatası:** sabitlenmiş Module08 gereksinimlerini yükleyin.

2. **Bağlantı reddedildi:**
   - Seçilen katalog diğer adının kullanılabilir olduğunu ve yerel çalışma zamanının yüklü olduğunu doğrulayın.

3. **Model bulunamadı:**
   - Kullanılabilir modelleri listeleyin: `foundry model ls`
   - Diğer adı şununla denetleyin: `manager.catalog.list_models()` ve indirmeyi yeniden deneyin.

### Doğrulama

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Kaynaklar

- [Foundry Local Belgeleri](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK'sı](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI uyumlu API Başvurusu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->