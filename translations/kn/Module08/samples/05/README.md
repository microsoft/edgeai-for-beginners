# ಸೆಷನ್ 5 ಮಾದರಿ: ಬಹು-ಏಜೆಂಟ್ ಸಂಯೋಜನೆ

ಈ ಮಾದರಿ ಫೌಂಡ್ರಿ ಲೋಕಲ್‌ನ OpenAI-ಸಮ್ಮತ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸಿ ಸಂಯೋಜಕ + ತಜ್ಞರ ಮಾದರಿಯನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ.

## ರನ್ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK ಡೀಫಾಲ್ಟ್ `qwen3-0.6b` ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಲೋಡ್ ಮಾಡುತ್ತದೆ, ನಂತರ ಅದರ ಐಚ್ಛಿಕ HTTP ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

## ಸಮಸ್ಯೆ ಪರಿಹಾರ
- VS ಕೋಡ್ `coordinator.py` ನಲ್ಲಿ `import specialists` ಅನ್ನು ಪರಿಹರಿಸಲಾಗದಂತೆ ಗುರುತಿಸಿದರೆ, ನೀವು ಮಾಯಾಜಾಲವಾಗಿ (module) ರನ್ ಮಾಡುತ್ತಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿ ಮತ್ತು ವ್ಯಾಖ್ಯಾತಕ (interpreter) `Module08/.venv` ಕಡೆ ಸೂಚಿಸುತ್ತಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ:
	- ರನ್ ಮಾಡಿ: `python -m samples.05.agents.coordinator`
	- ವ್ಯಾಖ್ಯಾತಕ ಆಯ್ಕೆಮಾಡಿ: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## ಉಲ್ಲೇಖಗಳು
- ಫೌಂಡ್ರಿ ಲೋಕಲ್ (ಕಲಿಯಿರಿ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ಅಜೂರ್ AI ಏಜೆಂಟ್ಸ್ ಅವಲೋಕನ: https://learn.microsoft.com/azure/ai-services/agents/overview
- ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಮಾದರಿ (ಫೌಂಡ್ರಿ ಲೋಕಲ್): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->