# ਸੈਸ਼ਨ 6 ਨਮੂਨਾ: ਟੂਲਾਂ ਵਜੋਂ ਮਾਡਲ

ਇਹ ਨਮੂਨਾ ਇੱਕ ਘੱਟੋ-ਘੱਟ ਰਾਊਟਰ + ਟੂਲ ਰਜਿਸਟਰੀ ਲਾਗੂ ਕਰਦਾ ਹੈ, ਜੋ ਵਰਤੋਂਕਾਰ ਦੇ ਪ੍ਰੌਂਪਟ ਦੇ ਆਧਾਰ ’ਤੇ ਮਾਡਲ ਚੁਣਦਾ ਹੈ ਅਤੇ Foundry Local ਦੇ OpenAI-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ।

## ਫ਼ਾਈਲਾਂ
- `router.py`: ਸਧਾਰਨ ਰਜਿਸਟਰੀ ਅਤੇ ਹੀਉਰਿਸਟਿਕ ਰੂਟਿੰਗ; ਐਂਡਪੌਇੰਟ ਦੀ ਖੋਜ + ਸਿਹਤ ਜਾਂਚ।

## ਚਲਾਓ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## ਨੋਟਸ
- ਰਾਊਟਰ ਹਰੇਕ ਕੌਂਫਿਗਰ ਕੀਤੇ ਕੈਟਾਲੌਗ ਮਾਡਲ ਨੂੰ ਲੋਡ ਕਰਦਾ ਹੈ, ਉਸਦੀ ਵੈਰੀਐਂਟ ID ਲੱਭਦਾ ਹੈ, ਵਿਕਲਪੀ SDK ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਉਹਨਾਂ IDs ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਬੇਨਤੀਆਂ ਨੂੰ ਰੂਟ ਕਰਦਾ ਹੈ।
- ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਰਾਹੀਂ ਕੌਂਫਿਗਰ ਕਰੋ:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## ਹਵਾਲੇ
- Foundry Local (ਸਿੱਖੋ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ਇਨਫ਼ਰੈਂਸ SDKs ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਕਰੋ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->