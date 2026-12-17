# Oturum 6 Örneği: Araç Olarak Modeller

Bu örnek, kullanıcı istemine göre bir model seçen ve Foundry Local’ın OpenAI uyumlu uç noktasını çağıran minimal bir yönlendirici + araç kayıt sistemi uygular.

## Dosyalar
- `router.py`: basit kayıt sistemi ve sezgisel yönlendirme; uç nokta keşfi + sistem durumu denetimi.

## Çalıştırma (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Notlar
- Yönlendirici, yapılandırılmış her katalog modelini yükler, varyant kimliğini çözümler, isteğe bağlı SDK web hizmetini başlatır ve istekleri bu kimlikleri kullanarak yönlendirir.
- Ortam değişkenleriyle yapılandırın:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Kaynaklar
- Foundry Local (Öğrenin): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Çıkarım SDK’larıyla entegre edin: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->