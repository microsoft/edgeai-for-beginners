# அமர்வு 6 மாதிரி: கருவிகளாக மாதிரிகள்

இந்த மாதிரி, பயனர் அறிவுறுத்தலின் அடிப்படையில் ஒரு மாதிரியைத் தேர்ந்தெடுத்து, Foundry Local-இன் OpenAI-இணக்கமான endpoint-ஐ அழைக்கும் குறைந்தபட்ச router + tool registry-ஐச் செயல்படுத்துகிறது.

## கோப்புகள்
- `router.py`: எளிய registry மற்றும் heuristic வழிமாற்றம்; endpoint கண்டறிதல் + ஆரோக்கியச் சரிபார்ப்பு.

## இயக்குதல் (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## குறிப்புகள்
- router, உள்ளமைக்கப்பட்ட ஒவ்வொரு catalog மாதிரியையும் ஏற்றி, அதன் variant ID-ஐக் கண்டறிந்து, விருப்பமான SDK வலைச் சேவையைத் தொடங்கி, அந்த ID-களைப் பயன்படுத்தி கோரிக்கைகளை வழிமாற்றுகிறது.
- சூழல் மாறிகள் மூலம் உள்ளமைக்கவும்:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## குறிப்புகள்
- Foundry Local (கற்றுக்கொள்ளுங்கள்): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- inference SDK-களுடன் ஒருங்கிணைக்கவும்: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->