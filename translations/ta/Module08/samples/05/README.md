# அமர்வு 5 மாதிரி: பல-முகவர் ஒருங்கிணைப்பு

Foundry Local-இன் OpenAI-உடன் இணக்கமான முனைப்புள்ளியைப் பயன்படுத்தி ஒருங்கிணைப்பாளர் + நிபுணர்கள் வடிவத்தை இந்த மாதிரி விளக்குகிறது.

## இயக்குதல் (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK இயல்புநிலை `qwen3-0.6b` மாதிரியைப் பதிவிறக்கி ஏற்றுகிறது, பின்னர் அதன் விருப்ப HTTP சேவையைத் தொடங்குகிறது.

## சிக்கல் தீர்த்தல்
- VS Code-இல் `import specialists` தீர்க்கப்படாததாகக் காட்டினால் `coordinator.py`இல், தொகுதியாக இயக்கவும்; மொழிபெயர்ப்பி கீழ்க்கண்ட பாதையைப் பயன்படுத்துவதை உறுதிசெய்யவும் `Module08/.venv`:
	- இயக்கு: `python -m samples.05.agents.coordinator`
	- மொழிபெயர்ப்பியைத் தேர்ந்தெடு: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## குறிப்புகள்
- Foundry Local (கற்றுக்கொள்ள): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents மேலோட்டம்: https://learn.microsoft.com/azure/ai-services/agents/overview
- செயல்பாட்டு அழைப்பு மாதிரி (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->