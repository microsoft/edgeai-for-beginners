# Windows மற்றும் Mac-இல் Foundry Local

Windows மற்றும் Mac-இல் Microsoft Foundry Local-ஐ நிறுவவும், இயக்கவும், ஒருங்கிணைக்கவும் இந்த வழிகாட்டி உதவுகிறது. அனைத்து படிகளும் கட்டளைகளும் Microsoft Learn ஆவணங்களின் அடிப்படையில் சரிபார்க்கப்பட்டவை.

- தொடங்குதல்: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- கட்டமைப்பு: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI குறிப்பு: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK-களை ஒருங்கிணைத்தல்: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF மாடல்களைத் தொகுத்தல் (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: உள்ளகமா அல்லது மேகமா: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) நிறுவுதல் / Windows-இல் மேம்படுத்துதல்

- நிறுவுதல்:
```cmd
winget install Microsoft.FoundryLocal
```
- மேம்படுத்துதல்:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- பதிப்பைச் சரிபார்த்தல்:
```cmd
foundry --version
```
     
**நிறுவுதல் / Mac**

**MacOS**: 
முனையத்தைத் திறந்து பின்வரும் கட்டளையை இயக்கவும்:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI அடிப்படைகள் (மூன்று வகைகள்)

- மாடல்:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- சேவை:
```cmd
foundry server --help
foundry server status
foundry status
```
- தற்காலிகச் சேமிப்பு:
```cmd
foundry cache --help
foundry cache list
```

குறிப்புகள்:
- இந்தச் சேவை OpenAI-உடன் இணக்கமான REST API-ஐ வழங்குகிறது. முனைப்புள்ளியின் போர்ட் மாறும் வகையில் ஒதுக்கப்படும்; அதைக் கண்டறிய `foundry server status` பயன்படுத்தவும்.
- வசதிக்காக SDK-களைப் பயன்படுத்தவும்; ஆதரிக்கப்படும் இடங்களில் அவை முனைப்புள்ளியைக் கண்டறிவதைத் தானாகவே கையாளும்.
- Windows-க்கான Foundry Local v2.5.0-இல், small-chat மாற்றுப்பெயர் `qwen3-0.6b` எனத் தீர்மானிக்கப்படுகிறது `qwen3-0.6b-generic-cpu:4`. CLI-யுடன் அந்த மாற்றுப்பெயரையும், OpenAI-உடன் இணக்கமான கோரிக்கைகளில் தீர்மானிக்கப்பட்ட மாறுபாட்டு ID-யையும் பயன்படுத்தவும். பட்டியல் உள்ளீடுகளும் பயன்படுத்தக்கூடிய மாறுபாடுகளும் சாதனம், வன்பொருள், பட்டியல் கிடைப்புத் தன்மை ஆகியவற்றைப் பொறுத்தது; இலக்கு கணினியில் `foundry model list` சரிபார்க்கவும்.
- பார்க்கவும்: [Foundry Local v2.5.0 வெளியீட்டுக் குறிப்புகள்](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK விரைவு தொடக்க வழிகாட்டிகள்](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), மற்றும் [தற்போதைய SDK குறிப்பு](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) உள்ளக முனைப்புள்ளியைக் கண்டறிதல் (மாறும் போர்ட்)

சேவை தொடங்கும் ஒவ்வொரு முறையும் Foundry Local ஒரு மாறும் போர்ட்டை ஒதுக்குகிறது:
```cmd
foundry server status
```
அறிவிக்கப்பட்டுள்ள `http://localhost:<PORT>` உங்களுடைய `base_url` OpenAI-உடன் இணக்கமான பாதைகளைக் கொண்ட (எடுத்துக்காட்டாக, `/v1/chat/completions`).

## 4) OpenAI Python SDK வழியாக விரைவுச் சோதனை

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
குறிப்புகள்:
- SDK ஒருங்கிணைப்பு: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) உங்கள் சொந்த மாடலைக் கொண்டு வருதல் (Olive மூலம் தொகுத்தல்)

பட்டியலில் இல்லாத மாடல் உங்களுக்குத் தேவைப்பட்டால், Olive-ஐப் பயன்படுத்தி அதை Foundry Local-க்கான ONNX வடிவில் தொகுக்கவும்.

உயர்நிலைச் செயல்முறை (படிகளுக்கு ஆவணங்களைப் பார்க்கவும்):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
ஆவணங்கள்:
- BYOM தொகுப்பு: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) சிக்கல் தீர்த்தல்

- சேவை நிலை மற்றும் பதிவுகளைச் சரிபார்க்கவும்:
```cmd
foundry server status
foundry status
```
- தற்காலிகச் சேமிப்பை அழிக்கவும் அல்லது நகர்த்தவும்:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- சமீபத்திய முன்னோட்டப் பதிப்புக்குப் புதுப்பிக்கவும்:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) தொடர்புடைய Windows டெவலப்பர் அனுபவம்

- Foundry Local மற்றும் Windows ML உட்பட, Windows-இல் உள்ளக அல்லது மேக AI விருப்பங்கள்:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local உடனான VS Code AI Toolkit (பயன்படுத்தவும் `foundry server status` அரட்டை முனைப்புள்ளி URL-ஐப் பெற):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[அடுத்த Windows டெவலப்பர்](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->