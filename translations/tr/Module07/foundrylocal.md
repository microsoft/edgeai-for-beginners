# Windows ve Mac'te Foundry Local

Bu kılavuz, Microsoft Foundry Local'ı Windows ve Mac'e yüklemenize, çalıştırmanıza ve tümleştirmenize yardımcı olur. Tüm adımlar ve komutlar Microsoft Learn belgeleriyle doğrulanmıştır.

- Başlarken: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Mimari: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI Başvurusu: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK'ları Tümleştirme: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF Modellerini Derleme (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Yerel ve Bulut: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Yükleme / Windows'ta Yükseltme

- Yükleme:
```cmd
winget install Microsoft.FoundryLocal
```
- Yükseltme:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Sürüm denetimi:
```cmd
foundry --version
```
     
**Yükleme / Mac**

**macOS**: 
Bir terminal açın ve şu komutu çalıştırın:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI'nin Temelleri (Üç Kategori)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Hizmet:
```cmd
foundry server --help
foundry server status
foundry status
```
- Önbellek:
```cmd
foundry cache --help
foundry cache list
```

Notlar:
- Hizmet, OpenAI uyumlu bir REST API sunar. Uç noktanın bağlantı noktası dinamik olarak atanır; bağlantı noktasını bulmak için `foundry server status` kullanın.
- Kolaylık için SDK'ları kullanın; desteklenen durumlarda uç nokta keşfini otomatik olarak gerçekleştirirler.
- Windows Foundry Local v2.5.0 için small-chat takma adı `qwen3-0.6b` şu değere çözümlenir `qwen3-0.6b-generic-cpu:4`. Takma adı CLI ile, çözümlenen varyant kimliğini ise OpenAI uyumlu isteklerde kullanın. Katalog girdileri ve kullanılabilir varyantlar cihaza, donanıma ve katalog kullanılabilirliğine bağlıdır; hedef makinede `foundry model list` denetleyin.
- Şunlara bakın: [Foundry Local v2.5.0 sürüm notları](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK hızlı başlangıç kılavuzları](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)ve [güncel SDK başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Yerel Uç Noktayı Bulma (Dinamik Bağlantı Noktası)

Foundry Local, hizmet her başlatıldığında dinamik bir bağlantı noktası atar:
```cmd
foundry server status
```
Bildirilen `http://localhost:<PORT>` değerini `base_url` OpenAI uyumlu yollarla birlikte (örneğin, `/v1/chat/completions`).

## 4) OpenAI Python SDK ile Hızlı Test

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Başvurular:
- SDK Tümleştirmesi: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Kendi Modelinizi Getirin (Olive ile Derleyin)

Katalogda bulunmayan bir modele ihtiyacınız varsa, Olive kullanarak Foundry Local için ONNX'e derleyin.

Üst düzey akış (adımlar için belgelere bakın):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Belgeler:
- BYOM derlemesi: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Sorun Giderme

- Hizmet durumunu ve günlükleri denetleyin:
```cmd
foundry server status
foundry status
```
- Önbelleği temizleyin veya taşıyın:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- En son önizleme sürümüne güncelleyin:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) İlgili Windows Geliştirici Deneyimi

- Foundry Local ve Windows ML dahil, Windows'taki yerel ve bulut AI seçenekleri:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local ile VS Code AI Toolkit (kullanın `foundry server status` sohbet uç noktasının URL'sini almak için):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Sonraki Windows Geliştirici](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->