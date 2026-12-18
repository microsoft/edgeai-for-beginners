# ਸੈਸ਼ਨ 5 ਨਮੂਨਾ: ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ

ਇਹ ਨਮੂਨਾ Foundry Local ਦੇ OpenAI-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੋਆਰਡੀਨੇਟਰ + ਮਾਹਿਰਾਂ ਦੇ ਪੈਟਰਨ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ।

## ਚਲਾਓ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK ਡਿਫੌਲਟ `qwen3-0.6b` ਮਾਡਲ ਨੂੰ ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ ਅਤੇ ਲੋਡ ਕਰਦਾ ਹੈ, ਫਿਰ ਆਪਣੀ ਵਿਕਲਪਿਕ HTTP ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ
- ਜੇਕਰ VS Code `import specialists` ਨੂੰ ਅਣ-ਹੱਲਿਆ ਦਰਸਾਉਂਦਾ ਹੈ `coordinator.py`ਵਿੱਚ, ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ ਮੋਡੀਊਲ ਵਜੋਂ ਚਲਾਉਂਦੇ ਹੋ ਅਤੇ ਇੰਟਰਪ੍ਰੀਟਰ ਇਸ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੈ `Module08/.venv`:
	- ਚਲਾਓ: `python -m samples.05.agents.coordinator`
	- ਇੰਟਰਪ੍ਰੀਟਰ ਚੁਣੋ: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## ਹਵਾਲੇ
- Foundry Local (ਸਿੱਖੋ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents ਬਾਰੇ ਜਾਣਕਾਰੀ: https://learn.microsoft.com/azure/ai-services/agents/overview
- ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਦਾ ਨਮੂਨਾ (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->