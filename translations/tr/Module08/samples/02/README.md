# Örnek 02: OpenAI SDK Entegrasyonu

Akış yanıtları ve uygun hata işleme desteğiyle Microsoft Foundry Local ve Azure OpenAI arasında gelişmiş OpenAI Python SDK entegrasyonunu gösterir.

## Genel Bakış

Bu örnek şunları gösterir:
- Foundry Local ve Azure OpenAI arasında sorunsuz geçiş
- Daha iyi bir kullanıcı deneyimi için akışlı sohbet tamamlama yanıtları
- FoundryLocalManager SDK'sının doğru kullanımı
- Sağlam hata işleme ve geri dönüş mekanizmaları
- Üretime hazır kod kalıpları

Azure bulut yolu, GA Microsoft Foundry Models v1 API'sini kullanır. Şunu ayarlayın:
yol içermeyen kaynak uç noktasını; örnek şunu ekler: `/openai/v1/` ve
bir `api-version` ayarı gerektirmez.

## Ön Koşullar

- **Foundry Local**: Yüklü (SDK, seçilen modeli yükler ve isteğe bağlı HTTP hizmetini başlatabilir)
- **Python**: Ortak Module08 gereksinimleri ve OpenAI SDK ile 3.11–3.13
- **Azure OpenAI**: Geçerli uç nokta ve API anahtarı (bulut çıkarımı için)

## Kurulum

1. **Python ortamını kurun:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Bağımlılıkları yükleyin:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Yerel model seçin (isteğe bağlı):** ayarlayın `MODEL` bir katalog takma adına; varsayılan değer `qwen3-0.6b`.

Akış örneği, model görünür metin döndürmediğinde veya
çıktı sınırına ulaştığında uyarı verir. Başarılı bir HTTP yanıtı, yanıtın her zaman tamamlandığı anlamına gelmez.
Varsayılan Foundry Local Qwen3 modeliyle hızlı başlangıç, belgelenen
`/no_think` seçeneğini ekler ve kısa demoda görünür metin için yeterli alan olması amacıyla en az 512 çıktı belirteci kullanır
Diğer sağlayıcılar ve model takma adları mevcut ayarlarını korur.

## Kullanım Senaryoları

### Foundry Local (Varsayılan)

**Seçenek 1: FoundryLocalManager Kullanımı (Önerilen)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Kod Mimarisi

### İstemci Fabrikası Kalıbı

Örnek, uygun istemcileri oluşturmak için bir fabrika kalıbı kullanır:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Akış Yanıtları

Örnek, gerçek zamanlı yanıt oluşturma için akışı gösterir:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Ortam Değişkenleri

### Foundry Local Yapılandırması

| Değişken | Açıklama | Varsayılan | Gerekli |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local takma adı veya Azure dağıtım adı | `qwen3-0.6b` | Hayır |

### Azure OpenAI Yapılandırması

| Değişken | Açıklama | Varsayılan | Gerekli |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI kaynak uç noktası | - | Evet |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API anahtarı | - | Evet |
| `MODEL` | Azure dağıtım adı | `your-deployment-name` | Evet |

## Gelişmiş Özellikler

### Otomatik Hizmet Keşfi

Örnek, ortam değişkenlerine göre uygun hizmeti otomatik olarak algılar:

1. **Azure Modu**: Şunlar `AZURE_OPENAI_ENDPOINT` ve `AZURE_OPENAI_API_KEY` ayarlanmışsa
2. **Foundry Local**: Azure kimlik bilgileri yapılandırılmadığında varsayılan olarak kullanılır

### Hata İşleme

- Sorun giderme için anlaşılır hata iletileri
- Sorun giderme için anlaşılır hata iletileri
- Ağ sorunları için uygun istisna işleme
- Gerekli ortam değişkenlerinin doğrulanması

## Performansla İlgili Hususlar

### Yerel ve Bulut Kullanımının Artıları ve Eksileri

**Foundry Local'ın Avantajları:**
- ✅ API maliyeti yok
- ✅ Veri gizliliği (cihazdan hiçbir veri çıkmaz)
- ✅ Desteklenen modellerde düşük gecikme
- ✅ Çevrimdışı çalışır

**Azure OpenAI'ın Avantajları:**
- ✅ En yeni büyük modellere erişim
- ✅ Daha yüksek aktarım hızı
- ✅ Yerel işlem kaynağı gereksinimi yok
- ✅ Kurumsal düzeyde SLA

## Sorun Giderme

### Yaygın Sorunlar

1. **SDK içe aktarma hatası:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure kimlik doğrulama hataları:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model kullanılamıyor:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Durum Denetimleri

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Sonraki Adımlar

- **Örnek 03**: Model keşfi ve kıyaslama
- **Örnek 04**: Chainlit RAG uygulaması oluşturma
- **Örnek 05**: Çok etmenli orkestrasyon
- **Örnek 06**: Araç olarak modeller yönlendirmesi

## Başvurular

- [Azure OpenAI Belgeleri](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API yaşam döngüsü](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK Başvuru Kılavuzu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK Belgeleri](https://github.com/openai/openai-python)
- [Akışlı Tamamlama Yanıtları Kılavuzu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->