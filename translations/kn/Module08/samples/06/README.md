# ಸೆಷನ್ 6 ಮಾದರಿಗಳು: ಸಾಧನಗಳಾಗಿ

ಈ ಮಾದರಿ ಬಳಕೆದಾರ ಪ್ರಾಂಪ್ಟ್ ಆಧಾರಿತವಾಗಿ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವ ಮತ್ತು Foundry Local ನ OpenAI-ಸಮ್ಮತ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಕರೆ ಮಾಡುವ ಕನಿಷ್ಠ ರೌಟರ್ + ಸಾಧನ ರಿಜಿಸ್ಟ್ರಿಯನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುತ್ತದೆ.

## ಫೈಲ್‌ಗಳು
- `router.py`: ಸರಳ ರಿಜಿಸ್ಟ್ರಿ ಮತ್ತು ಹ್ಯೂರಿಸ್ಟಿಕ್ ರೌಟಿಂಗ್; ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ವೇಷಣೆ + ಆರೋಗ್ಯ ಪರಿಶೀಲನೆ.

## ರನ್ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## ಟಿಪ್ಪಣಿಗಳು
- ರೂಟರ್ ಪ್ರತಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಕ್ಯಾಟಲಾಗ್ ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡುತ್ತದೆ, ಅದರ variant ID ಅನ್ನು ಪತ್ತೆಹಚ್ಚುತ್ತದೆ, ಐಚ್ಛಿಕ SDK ವೆಬ್ ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಆ IDಗಳನ್ನು ಬಳಸಿಕೊಂಡು ವಿನಂತಿಗಳನ್ನು ರೂಟ್ ಮಾಡುತ್ತದೆ.
- ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳ ಮೂಲಕ ಕಾನ್ಫಿಗರ್ ಮಾಡಿ:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## ಉಲ್ಲೇಖಗಳು
- Foundry Local (ಕಲಿಯಿರಿ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ಇನ್ಫರೆನ್ಸ್ SDK ಗಳೊಂದಿಗೆ ಏಕೀಕರಣ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->