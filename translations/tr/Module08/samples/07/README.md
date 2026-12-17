# Foundry Local'ı API Olarak Kullanma Örneği

Bu örnek, katalog modellerini yüklemek ve isteğe bağlı HTTP hizmetini başlatmak için Foundry Local v2 Python SDK'sını kullanır; ardından doğrudan HTTP tümleştirme yöntemlerini gösterir.

## Genel Bakış

Microsoft'un resmî Foundry Local yöntemlerini temel alan bu örnek şunları sunar:
- FoundryLocalManager ile doğrudan REST API tümleştirmesi
- Özel HTTP istemcisi uygulaması
- Model yönetimi ve sistem durumu izleme
- Akışlı ve akışsız yanıtların işlenmesi
- Üretime hazır hata işleme ve yeniden deneme mantığı

## Ön Koşullar

1. **Foundry Local Kurulumu**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python Bağımlılıkları**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Paylaşılan Module08 gereksinimleriyle Python 3.11–3.13 kullanın.

## Mimari

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Temel Özellikler

### 1. **Doğrudan HTTP Tümleştirmesi**
- SDK bağımlılıkları olmadan yalnızca REST API çağrıları
- Özel kimlik doğrulama ve üstbilgiler
- İstek/yanıt işleme üzerinde tam denetim

### 2. **Model Yönetimi**
- Modelleri dinamik olarak yükleme ve kaldırma
- Sistem durumu izleme ve durum denetimleri
- Performans ölçümlerini toplama

### 3. **Üretim Yöntemleri**
- Üstel geri çekilmeli yeniden deneme mekanizmaları
- Hata toleransı için devre kesici
- Kapsamlı günlük kaydı ve izleme

### 4. **Esnek Yanıt İşleme**
- Gerçek zamanlı uygulamalar için akışlı yanıtlar
- Yüksek aktarım hızlı senaryolar için toplu işleme
- Özel yanıt ayrıştırma ve doğrulama

## Kullanım Örnekleri

### Temel API Tümleştirmesi
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Akışlı Tümleştirme
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Sistem Durumu İzleme
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Dosya Yapısı

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local Tümleştirmesi

Bu örnek, Foundry Local v2.5.0 Python SDK'sı yöntemini izler:

1. **SDK Tümleştirmesi**: Başlatır `Configuration` ve kullanır `FoundryLocalManager` tekil örneğini
2. **REST Uç Noktaları**: Doğrudan çağrılar `/v1/chat/completions` ve diğer uç noktalarına
3. **Kimlik Doğrulama**: Yerel hizmetin API anahtarı değerini kullanır `none`
4. **Model Yönetimi**: Model tutamaçları aracılığıyla katalogda arama, indirme, yükleme ve kaldırma
5. **Hata İşleme**: Microsoft tarafından önerilen hata kodları ve yanıtlar

## Başlarken

1. **Bağımlılıkları Yükleme**
   ```bash
   pip install -r requirements.txt
   ```

2. **Temel Örneği Çalıştırma**
   ```bash
   python examples/basic_usage.py
   ```

3. **Akışlı Kullanımı Deneme**
   ```bash
   python examples/streaming.py
   ```

4. **Üretim Kurulumu**
   ```bash
   python examples/production.py
   ```

## Yapılandırma

Özelleştirme için ortam değişkenleri:
- `FOUNDRY_MODEL`: Kullanılacak varsayılan model (varsayılan: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: İstek zaman aşımı, saniye cinsinden (varsayılan: 30)
- `FOUNDRY_RETRIES`: Yeniden deneme sayısı (varsayılan: 3)
- `FOUNDRY_LOG_LEVEL`: Günlük kaydı düzeyi (varsayılan: "INFO")

## En İyi Uygulamalar

1. **Bağlantı Yönetimi**: Daha iyi performans için HTTP bağlantılarını yeniden kullanın
2. **Hata İşleme**: Üstel geri çekilmeli uygun yeniden deneme mantığını uygulayın
3. **Kaynak İzleme**: Model bellek kullanımını ve performansını izleyin
4. **Güvenlik**: Yerel hizmetlerde bile uygun kimlik doğrulama kullanın
5. **Test**: Hem birim hem de tümleştirme testlerine yer verin

## Sorun Giderme

### Yaygın Sorunlar

**Hizmet Yanıt Vermiyor**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Model Yükleme Sorunları**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Bağlantı Hataları**
- Seçilen model takma adının SDK kataloğunda bulunduğunu denetleyin
- Güvenlik duvarı ayarlarını denetleyin
- Uygun kimlik doğrulama üstbilgilerinin bulunduğundan emin olun

## Performans İyileştirme

1. **Bağlantı Havuzu Oluşturma**: Birden fazla istek için oturum nesneleri kullanın
2. **Eşzamansız İşlemler**: Eşzamanlı istekler için asyncio'dan yararlanın
3. **Önbelleğe Alma**: Uygun olduğunda model yanıtlarını önbelleğe alın
4. **İzleme**: Yanıt sürelerini izleyin ve zaman aşımlarını ayarlayın

## Öğrenme Kazanımları

Bu örneği tamamladıktan sonra şunları öğreneceksiniz:
- Foundry Local ile doğrudan REST API tümleştirmesi
- Özel HTTP istemcisi uygulama yöntemleri
- Üretime hazır hata işleme ve izleme
- Microsoft Foundry Local hizmet mimarisi
- Yerel yapay zekâ hizmetleri için performans iyileştirme teknikleri

## Sonraki Adımlar

- Örnek 08'i keşfedin: Windows 11 Sohbet Uygulaması
- Örnek 09'u deneyin: Çok Etmenli Düzenleme
- Örnek 10'u öğrenin: Foundry Local'ı Araçlarla Tümleştirme

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->