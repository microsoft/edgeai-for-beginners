# Oturum 5 Örneği: Çoklu Aracı Düzenleme

Bu örnek, Foundry Local’ın OpenAI uyumlu uç noktasını kullanarak koordinatör + uzmanlar desenini gösterir.

## Çalıştır (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK varsayılan `qwen3-0.6b` modelini indirip yükler, ardından isteğe bağlı HTTP hizmetini başlatır.

## Sorun giderme
- VS Code `import specialists` ifadesini `coordinator.py`içinde çözümlenememiş olarak işaretliyorsa, modül olarak çalıştırdığınızdan ve yorumlayıcının şurayı gösterdiğinden emin olun: `Module08/.venv`:
	- Çalıştır: `python -m samples.05.agents.coordinator`
	- Yorumlayıcıyı seç: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Yorumlayıcıyı Seç)

## Kaynaklar
- Foundry Local (Öğren): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents genel bakışı: https://learn.microsoft.com/azure/ai-services/agents/overview
- İşlev çağırma örneği (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->