# ਮੋਡੀਊਲ 08: Microsoft Foundry Local ਨਾਲ ਅਭਿਆਸ — ਪੂਰੀ ਡਿਵੈਲਪਰ ਟੂਲਕਿੱਟ

## ਜਾਣ-ਪਛਾਣ

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) ਐਜ AI ਵਿਕਾਸ ਦੀ ਅਗਲੀ ਪੀੜ੍ਹੀ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ। ਇਹ ਡਿਵੈਲਪਰਾਂ ਨੂੰ Azure AI Foundry ਨਾਲ ਨਿਰਵਿਘਨ ਏਕੀਕਰਨ ਕਾਇਮ ਰੱਖਦਿਆਂ, AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਨੂੰ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਬਣਾਉਣ, ਤੈਨਾਤ ਕਰਨ ਅਤੇ ਵਧਾਉਣ ਲਈ ਸ਼ਕਤੀਸ਼ਾਲੀ ਟੂਲ ਦਿੰਦਾ ਹੈ। ਇਸ ਮੋਡੀਊਲ ਵਿੱਚ Foundry Local ਦੀ ਸਥਾਪਨਾ ਤੋਂ ਲੈ ਕੇ ਉੱਨਤ ਏਜੰਟ ਵਿਕਾਸ ਤੱਕ ਦੀ ਪੂਰੀ ਜਾਣਕਾਰੀ ਦਿੱਤੀ ਗਈ ਹੈ।

**ਮੁੱਖ ਤਕਨੀਕਾਂ:**
- Microsoft Foundry Local CLI ਅਤੇ SDK
- Azure AI Foundry ਏਕੀਕਰਨ
- ਡਿਵਾਈਸ ਉੱਤੇ ਮਾਡਲ ਇਨਫ਼ਰੈਂਸ
- ਸਥਾਨਕ ਮਾਡਲ ਕੈਸ਼ਿੰਗ ਅਤੇ ਅਨੁਕੂਲਨ
- ਏਜੰਟ-ਅਧਾਰਿਤ ਆਰਕੀਟੈਕਚਰ

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਮੋਡੀਊਲ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:

- **Foundry Local ਵਿੱਚ ਮਾਹਰ ਬਣੋ**: Windows 11 ਵਿਕਾਸ ਲਈ ਸਥਾਪਿਤ ਕਰੋ, ਸੰਰਚਿਤ ਕਰੋ ਅਤੇ ਅਨੁਕੂਲ ਬਣਾਓ
- **ਵੱਖ-ਵੱਖ ਮਾਡਲ ਤੈਨਾਤ ਕਰੋ**: CLI ਕਮਾਂਡਾਂ ਨਾਲ phi, qwen, deepseek ਅਤੇ GPT ਮਾਡਲ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਚਲਾਓ
- **ਉਤਪਾਦਨ-ਯੋਗ ਹੱਲ ਬਣਾਓ**: ਉੱਨਤ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ ਅਤੇ ਡਾਟਾ ਏਕੀਕਰਨ ਨਾਲ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ
- **ਓਪਨ-ਸੋਰਸ ਈਕੋਸਿਸਟਮ ਦਾ ਲਾਭ ਲਵੋ**: Hugging Face ਮਾਡਲਾਂ ਅਤੇ ਕਮਿਊਨਿਟੀ ਦੇ ਯੋਗਦਾਨਾਂ ਨੂੰ ਏਕੀਕ੍ਰਿਤ ਕਰੋ
- **AI ਏਜੰਟ ਵਿਕਸਿਤ ਕਰੋ**: ਗ੍ਰਾਊਂਡਿੰਗ ਅਤੇ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਸਮਰੱਥਾਵਾਂ ਵਾਲੇ ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਬਣਾਓ
- **ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪੈਟਰਨ ਲਾਗੂ ਕਰੋ**: ਉਤਪਾਦਨ ਤੈਨਾਤੀ ਲਈ ਮੋਡੀਊਲਰ, ਸਕੇਲੇਬਲ AI ਹੱਲ ਬਣਾਓ

## ਸੈਸ਼ਨ ਦੀ ਬਣਤਰ

### [1: Foundry Local ਨਾਲ ਸ਼ੁਰੂਆਤ](./01.FoundryLocalSetup.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: ਸਥਾਪਨਾ, CLI ਸੈੱਟਅੱਪ, ਮਾਡਲ ਤੈਨਾਤੀ ਅਤੇ ਹਾਰਡਵੇਅਰ ਅਨੁਕੂਲਨ

**ਮੁੱਖ ਵਿਸ਼ੇ**: ਪੂਰੀ ਸਥਾਪਨਾ • CLI ਕਮਾਂਡਾਂ • ਮਾਡਲ ਕੈਸ਼ਿੰਗ • ਹਾਰਡਵੇਅਰ ਐਕਸਲਰੇਸ਼ਨ • ਕਈ ਮਾਡਲਾਂ ਦੀ ਤੈਨਾਤੀ

**ਨਮੂਨਾ**: [REST Chat ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](./samples/01/README.md) • [OpenAI SDK ਏਕੀਕਰਨ](./samples/02/README.md) • [ਮਾਡਲ ਖੋਜ ਅਤੇ ਬੈਂਚਮਾਰਕਿੰਗ](./samples/03/README.md)

**ਮਿਆਦ**: 2-3 ਘੰਟੇ | **ਪੱਧਰ**: ਸ਼ੁਰੂਆਤੀ

---

### [2: Azure AI Foundry ਨਾਲ AI ਹੱਲ ਬਣਾਓ](./02.AzureAIFoundryIntegration.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: ਉੱਨਤ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ, ਡਾਟਾ ਏਕੀਕਰਨ ਅਤੇ ਕਲਾਉਡ ਕਨੈਕਟੀਵਿਟੀ

**ਮੁੱਖ ਵਿਸ਼ੇ**: ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ • ਡਾਟਾ ਏਕੀਕਰਨ • Azure ਵਰਕਫਲੋ • ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ • ਨਿਗਰਾਨੀ

**ਨਮੂਨਾ**: [Chainlit RAG ਐਪਲੀਕੇਸ਼ਨ](./samples/04/README.md)

**ਮਿਆਦ**: 2-3 ਘੰਟੇ | **ਪੱਧਰ**: ਦਰਮਿਆਨਾ

---

### [3: Foundry Local ਵਿੱਚ ਓਪਨ-ਸੋਰਸ ਮਾਡਲ](./03.OpenSourceModels.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: Hugging Face ਏਕੀਕਰਨ, BYOM ਰਣਨੀਤੀਆਂ ਅਤੇ ਕਮਿਊਨਿਟੀ ਮਾਡਲ

**ਮੁੱਖ ਵਿਸ਼ੇ**: Hugging Face ਏਕੀਕਰਨ • ਆਪਣਾ ਮਾਡਲ ਲਿਆਓ • Model Mondays ਦੀਆਂ ਜਾਣਕਾਰੀਆਂ • ਕਮਿਊਨਿਟੀ ਯੋਗਦਾਨ • ਮਾਡਲ ਚੋਣ

**ਨਮੂਨਾ**: [ਮਲਟੀ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ](./samples/05/README.md)

**ਮਿਆਦ**: 2-3 ਘੰਟੇ | **ਪੱਧਰ**: ਦਰਮਿਆਨਾ

---

### [4: ਅਤਿ-ਆਧੁਨਿਕ ਮਾਡਲਾਂ ਦੀ ਪੜਚੋਲ](./04.CuttingEdgeModels.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: LLM ਬਨਾਮ SLM, EdgeAI ਲਾਗੂਕਰਨ ਅਤੇ ਉੱਨਤ ਡੈਮੋ

**ਮੁੱਖ ਵਿਸ਼ੇ**: ਮਾਡਲ ਤੁਲਨਾ • ਐਜ ਬਨਾਮ ਕਲਾਉਡ ਇਨਫ਼ਰੈਂਸ • Phi + ONNX Runtime • Chainlit RAG ਐਪ • WebGPU ਅਨੁਕੂਲਨ

**ਨਮੂਨਾ**: [Models-as-Tools ਰਾਊਟਰ](./samples/06/README.md)

**ਮਿਆਦ**: 3-4 ਘੰਟੇ | **ਪੱਧਰ**: ਉੱਨਤ

---

### [5: AI-ਸੰਚਾਲਿਤ ਏਜੰਟ ਤੇਜ਼ੀ ਨਾਲ ਬਣਾਓ](./05.AIPoweredAgents.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ, ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ, ਗ੍ਰਾਊਂਡਿੰਗ ਅਤੇ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ

**ਮੁੱਖ ਵਿਸ਼ੇ**: ਏਜੰਟ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ • ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ • ਗ੍ਰਾਊਂਡਿੰਗ ਤਕਨੀਕਾਂ • ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ • ਉਤਪਾਦਨ ਤੈਨਾਤੀ

**ਨਮੂਨਾ**: [ਮਲਟੀ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ](./samples/05/README.md) • [ਉੱਨਤ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ](./samples/09/README.md)

**ਮਿਆਦ**: 3-4 ਘੰਟੇ | **ਪੱਧਰ**: ਉੱਨਤ

---

### [6: Foundry Local — ਟੂਲ ਵਜੋਂ ਮਾਡਲ](./06.ModelsAsTools.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: ਮੋਡੀਊਲਰ AI ਹੱਲ, ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸਕੇਲਿੰਗ ਅਤੇ ਉਤਪਾਦਨ ਪੈਟਰਨ

**ਮੁੱਖ ਵਿਸ਼ੇ**: ਟੂਲ ਵਜੋਂ ਮਾਡਲ • ਡਿਵਾਈਸ ਉੱਤੇ ਤੈਨਾਤੀ • SDK/API ਏਕੀਕਰਨ • ਐਂਟਰਪ੍ਰਾਈਜ਼ ਆਰਕੀਟੈਕਚਰ • ਸਕੇਲਿੰਗ ਰਣਨੀਤੀਆਂ

**ਨਮੂਨਾ**: [Models-as-Tools ਰਾਊਟਰ](./samples/06/README.md) • [Foundry Tools ਫਰੇਮਵਰਕ](./samples/10/README.md)

**ਮਿਆਦ**: 3-4 ਘੰਟੇ | **ਪੱਧਰ**: ਮਾਹਰ

---

### [7: ਸਿੱਧੇ API ਏਕੀਕਰਨ ਦੇ ਪੈਟਰਨ](./samples/07/README.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: ਵੱਧ ਤੋਂ ਵੱਧ ਨਿਯੰਤਰਣ ਲਈ SDK ਨਿਰਭਰਤਾਵਾਂ ਤੋਂ ਬਿਨਾਂ ਸਿੱਧਾ REST API ਏਕੀਕਰਨ

**ਮੁੱਖ ਵਿਸ਼ੇ**: HTTP ਕਲਾਇੰਟ ਲਾਗੂਕਰਨ • ਕਸਟਮ ਪ੍ਰਮਾਣੀਕਰਨ • ਮਾਡਲ ਸਿਹਤ ਨਿਗਰਾਨੀ • ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ • ਉਤਪਾਦਨ ਵਿੱਚ ਗਲਤੀ ਸੰਭਾਲ

**ਨਮੂਨਾ**: [ਸਿੱਧਾ API ਕਲਾਇੰਟ](./samples/07/README.md)

**ਮਿਆਦ**: 2-3 ਘੰਟੇ | **ਪੱਧਰ**: ਦਰਮਿਆਨਾ

---

### [8: Windows 11 ਦੀ ਮੂਲ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ](./samples/08/README.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: Foundry Local ਏਕੀਕਰਨ ਨਾਲ ਆਧੁਨਿਕ ਮੂਲ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ

**ਮੁੱਖ ਵਿਸ਼ੇ**: Electron ਵਿਕਾਸ • Fluent Design System • Windows ਦਾ ਮੂਲ ਏਕੀਕਰਨ • ਰੀਅਲ-ਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ • ਚੈਟ ਇੰਟਰਫੇਸ ਡਿਜ਼ਾਈਨ

**ਨਮੂਨਾ**: [Windows 11 ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ](./samples/08/README.md)

**ਮਿਆਦ**: 3-4 ਘੰਟੇ | **ਪੱਧਰ**: ਉੱਨਤ

---

### [9: ਉੱਨਤ ਮਲਟੀ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ](./samples/09/README.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: ਸੂਝਵਾਨ ਏਜੰਟ ਤਾਲਮੇਲ, ਵਿਸ਼ੇਸ਼ ਕਾਰਜ ਸੌਂਪਣਾ ਅਤੇ ਸਹਿਯੋਗੀ AI ਵਰਕਫਲੋ

**ਮੁੱਖ ਵਿਸ਼ੇ**: ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਤਾਲਮੇਲ • ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਪੈਟਰਨ • ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਸੰਚਾਰ • ਵਰਕਫਲੋ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ • ਗੁਣਵੱਤਾ ਭਰੋਸਾ ਵਿਧੀਆਂ

**ਨਮੂਨਾ**: [ਉੱਨਤ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ](./samples/09/README.md)

**ਮਿਆਦ**: 4-5 ਘੰਟੇ | **ਪੱਧਰ**: ਮਾਹਰ

---

### [10: ਟੂਲਜ਼ ਫਰੇਮਵਰਕ ਵਜੋਂ Foundry Local](./samples/10/README.md)
**ਧਿਆਨ-ਕੇਂਦਰ**: ਮੌਜੂਦਾ ਐਪਲੀਕੇਸ਼ਨਾਂ ਅਤੇ ਫਰੇਮਵਰਕਾਂ ਵਿੱਚ Foundry Local ਨੂੰ ਏਕੀਕ੍ਰਿਤ ਕਰਨ ਲਈ ਟੂਲ-ਪਹਿਲਾਂ ਆਰਕੀਟੈਕਚਰ

**ਮੁੱਖ ਵਿਸ਼ੇ**: LangChain ਏਕੀਕਰਨ • Semantic Kernel ਫੰਕਸ਼ਨ • REST API ਫਰੇਮਵਰਕ • CLI ਟੂਲ • Jupyter ਏਕੀਕਰਨ • ਉਤਪਾਦਨ ਤੈਨਾਤੀ ਪੈਟਰਨ

**ਨਮੂਨਾ**: [Foundry Tools ਫਰੇਮਵਰਕ](./samples/10/README.md)

**ਮਿਆਦ**: 4-5 ਘੰਟੇ | **ਪੱਧਰ**: ਮਾਹਰ

## ਪੂਰਵ-ਲੋੜਾਂ

Foundry Local ਮੂਲ ਰੂਪ ਵਿੱਚ ਇੱਕ ਡਾਇਨਾਮਿਕ ਪੋਰਟ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ। v2 ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲੇ Python ਨਮੂਨੇ
SDK ਵਿਕਲਪਿਕ HTTP ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ ਅਤੇ ਇਸਦਾ URL ਇੱਥੋਂ ਪੜ੍ਹਦੇ ਹਨ `manager.urls`; ਬਾਹਰੀ
ਕਲਾਇੰਟਾਂ ਨੂੰ ਦਿਖਾਈ ਗਈ ਪੋਰਟ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ `foundry server status`.

### ਸਿਸਟਮ ਲੋੜਾਂ
- **ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ**: Windows 11 (22H2 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ)
- **ਮੈਮੋਰੀ**: 16GB RAM (ਵੱਡੇ ਮਾਡਲਾਂ ਲਈ 32GB ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ)
- **ਸਟੋਰੇਜ**: ਮਾਡਲ ਕੈਸ਼ਿੰਗ ਲਈ 50GB ਖਾਲੀ ਥਾਂ
- **ਹਾਰਡਵੇਅਰ**: NPU-ਸਮਰੱਥ ਡਿਵਾਈਸ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ (Copilot+ PC), GPU ਵਿਕਲਪਿਕ
- **ਨੈੱਟਵਰਕ**: ਮਾਡਲਾਂ ਨੂੰ ਪਹਿਲੀ ਵਾਰ ਡਾਊਨਲੋਡ ਕਰਨ ਲਈ ਤੇਜ਼ ਇੰਟਰਨੈੱਟ

### ਵਿਕਾਸ ਵਾਤਾਵਰਣ
- AI Toolkit ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ Visual Studio Code
- Python 3.11–3.13 ਅਤੇ pip (ਸਾਂਝੀਆਂ Module08 ਲੋੜਾਂ ਨਾਲ ਅਨੁਕੂਲ)
- ਵਰਜਨ ਕੰਟਰੋਲ ਲਈ Git
- PowerShell ਜਾਂ Command Prompt
- Azure CLI (ਕਲਾਉਡ ਏਕੀਕਰਨ ਲਈ ਵਿਕਲਪਿਕ)

### ਗਿਆਨ ਸੰਬੰਧੀ ਪੂਰਵ-ਲੋੜਾਂ
- AI ਦੀ ਮੁੱਢਲੀ ਸਮਝ/ML ਦੇ ਸੰਕਲਪ
- ਕਮਾਂਡ ਲਾਈਨ ਨਾਲ ਜਾਣ-ਪਛਾਣ
- Python ਪ੍ਰੋਗਰਾਮਿੰਗ ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ
- REST API ਦੇ ਸੰਕਲਪ
- ਪ੍ਰੌਂਪਟਿੰਗ ਅਤੇ ਮਾਡਲ ਇਨਫ਼ਰੈਂਸ ਦਾ ਮੁੱਢਲਾ ਗਿਆਨ

## ਮੋਡੀਊਲ ਸਮਾਂ-ਰੇਖਾ

**ਸੈਕਸ਼ਨਾਂ ਦਾ ਅਨੁਮਾਨਿਤ ਕੁੱਲ ਸਮਾਂ**: ਸਾਰੇ ਦਸ ਸੈਕਸ਼ਨਾਂ ਦੇ ਅਨੁਮਾਨਿਤ ਸਮੇਂ ਜੋੜਨ ’ਤੇ 28-38 ਘੰਟੇ। ਕਈ ਸੈਕਸ਼ਨਾਂ ਵਿੱਚ ਇੱਕੋ ਨਮੂਨੇ ਮੁੜ ਵਰਤੇ ਜਾਂਦੇ ਹਨ, ਇਸ ਲਈ ਇਹ ਜੋੜ ਹਰ ਵਿਲੱਖਣ ਨਮੂਨੇ ਨੂੰ ਇੱਕ ਵਾਰ ਪੂਰਾ ਕਰਨ ਲਈ ਲੋੜੀਂਦੇ ਸਮੇਂ ਨੂੰ ਨਹੀਂ ਦਰਸਾਉਂਦਾ।

| ਸੈਸ਼ਨ | ਧਿਆਨ ਦਾ ਖੇਤਰ | ਨਮੂਨੇ | ਸਮਾਂ | ਜਟਿਲਤਾ |
|---------|------------|---------|------|------------|
|  1 | ਸੈੱਟਅੱਪ ਅਤੇ ਬੁਨਿਆਦਾਂ | 01, 02, 03 | 2-3 ਘੰਟੇ | ਸ਼ੁਰੂਆਤੀ |
|  2 | AI ਹੱਲ | 04 | 2-3 ਘੰਟੇ | ਦਰਮਿਆਨਾ |
|  3 | ਓਪਨ ਸੋਰਸ | 05 | 2-3 ਘੰਟੇ | ਦਰਮਿਆਨਾ |
|  4 | ਉੱਨਤ ਮਾਡਲ | 06 | 3-4 ਘੰਟੇ | ਉੱਨਤ |
|  5 | AI ਏਜੰਟ | 05, 09 | 3-4 ਘੰਟੇ | ਉੱਨਤ |
|  6 | ਐਂਟਰਪ੍ਰਾਈਜ਼ ਟੂਲ | 06, 10 | 3-4 ਘੰਟੇ | ਮਾਹਰ |
|  7 | ਸਿੱਧਾ API ਏਕੀਕਰਨ | 07 | 2-3 ਘੰਟੇ | ਦਰਮਿਆਨਾ |
|  8 | Windows 11 ਚੈਟ ਐਪ | 08 | 3-4 ਘੰਟੇ | ਉੱਨਤ |
|  9 | ਉੱਨਤ ਮਲਟੀ-ਏਜੰਟ | 09 | 4-5 ਘੰਟੇ | ਮਾਹਰ |
| 10 | ਟੂਲਜ਼ ਫਰੇਮਵਰਕ | 10 | 4-5 ਘੰਟੇ | ਮਾਹਰ |

## ਮੁੱਖ ਸਰੋਤ

**ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - ਸਰੋਤ ਕੋਡ ਅਤੇ ਅਧਿਕਾਰਤ ਨਮੂਨੇ
- [Azure AI Foundry ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - ਪੂਰੀ ਸੈੱਟਅੱਪ ਅਤੇ ਵਰਤੋਂ ਗਾਈਡ
- [Model Mondays ਲੜੀ](https://aka.ms/model-mondays) - ਹਫ਼ਤਾਵਾਰੀ ਮਾਡਲ ਜਾਣ-ਪਛਾਣ ਅਤੇ ਟਿਊਟੋਰਿਅਲ

**ਕਮਿਊਨਿਟੀ ਅਤੇ ਸਹਾਇਤਾ:**
- [Foundry Local ਚਰਚਾਵਾਂ](https://github.com/microsoft/Foundry-Local/discussions) - ਕਮਿਊਨਿਟੀ ਸਵਾਲ-ਜਵਾਬ ਅਤੇ ਵਿਸ਼ੇਸ਼ਤਾ ਬੇਨਤੀਆਂ
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - ਤਾਜ਼ਾ ਖ਼ਬਰਾਂ ਅਤੇ ਸਰਵੋਤਮ ਅਭਿਆਸ

## ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

ਇਸ ਮੋਡੀਊਲ ਨੂੰ ਪੂਰਾ ਕਰਨ ’ਤੇ, ਤੁਸੀਂ ਇਹ ਕਰਨ ਦੇ ਯੋਗ ਹੋਵੋਗੇ:

### ਤਕਨੀਕੀ ਮੁਹਾਰਤ
- **ਤੈਨਾਤ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰੋ**: ਵਿਕਾਸ ਅਤੇ ਉਤਪਾਦਨ ਵਾਤਾਵਰਣਾਂ ਵਿੱਚ Foundry Local ਦੀਆਂ ਸਥਾਪਨਾਵਾਂ
- **ਮਾਡਲ ਏਕੀਕ੍ਰਿਤ ਕਰੋ**: Microsoft, Hugging Face ਅਤੇ ਕਮਿਊਨਿਟੀ ਸਰੋਤਾਂ ਦੇ ਵੱਖ-ਵੱਖ ਮਾਡਲ ਪਰਿਵਾਰਾਂ ਨਾਲ ਨਿਰਵਿਘਨ ਕੰਮ ਕਰੋ
- **ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ**: ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਅਨੁਕੂਲਨਾਂ ਨਾਲ ਉਤਪਾਦਨ-ਤਿਆਰ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ
- **ਏਜੰਟ ਵਿਕਸਿਤ ਕਰੋ**: ਗ੍ਰਾਊਂਡਿੰਗ, ਤਰਕ-ਵਿਚਾਰ ਅਤੇ ਟੂਲ ਏਕੀਕਰਨ ਵਾਲੇ ਸੂਝਵਾਨ AI ਏਜੰਟ ਲਾਗੂ ਕਰੋ

### ਰਣਨੀਤਕ ਸਮਝ
- **ਆਰਕੀਟੈਕਚਰ ਸੰਬੰਧੀ ਫ਼ੈਸਲੇ**: ਸਥਾਨਕ ਅਤੇ ਕਲਾਉਡ ਤੈਨਾਤੀ ਵਿਚਕਾਰ ਸੋਚ-ਸਮਝ ਕੇ ਚੋਣ ਕਰੋ
- **ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ**: ਵੱਖ-ਵੱਖ ਹਾਰਡਵੇਅਰ ਸੰਰਚਨਾਵਾਂ ਵਿੱਚ ਇਨਫ਼ਰੈਂਸ ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲ ਬਣਾਓ
- **ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸਕੇਲਿੰਗ**: ਅਜਿਹੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਡਿਜ਼ਾਈਨ ਕਰੋ ਜੋ ਸਥਾਨਕ ਪ੍ਰੋਟੋਟਾਈਪਾਂ ਤੋਂ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਤੈਨਾਤੀਆਂ ਤੱਕ ਵਧ ਸਕਣ
- **ਗੋਪਨੀਯਤਾ ਅਤੇ ਸੁਰੱਖਿਆ**: ਸਥਾਨਕ ਇਨਫ਼ਰੈਂਸ ਨਾਲ ਗੋਪਨੀਯਤਾ-ਸੁਰੱਖਿਅਤ AI ਹੱਲ ਲਾਗੂ ਕਰੋ

### ਨਵੀਨਤਾ ਸਮਰੱਥਾਵਾਂ
- **ਤੇਜ਼ ਪ੍ਰੋਟੋਟਾਈਪਿੰਗ**: ਸਾਰੇ 10 ਨਮੂਨਾ ਪੈਟਰਨਾਂ ਵਿੱਚ AI ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਵਿਚਾਰ ਤੇਜ਼ੀ ਨਾਲ ਬਣਾਓ ਅਤੇ ਪਰਖੋ
- **ਕਮਿਊਨਿਟੀ ਏਕੀਕਰਨ**: ਓਪਨ-ਸੋਰਸ ਮਾਡਲਾਂ ਦਾ ਲਾਭ ਲਵੋ ਅਤੇ ਈਕੋਸਿਸਟਮ ਵਿੱਚ ਯੋਗਦਾਨ ਪਾਓ
- **ਉੱਨਤ ਪੈਟਰਨ**: RAG, ਏਜੰਟਾਂ ਅਤੇ ਟੂਲ ਏਕੀਕਰਨ ਸਮੇਤ ਅਤਿ-ਆਧੁਨਿਕ AI ਪੈਟਰਨ ਲਾਗੂ ਕਰੋ
- **ਫਰੇਮਵਰਕ ਵਿੱਚ ਮੁਹਾਰਤ**: LangChain, Semantic Kernel, Chainlit ਅਤੇ Electron ਨਾਲ ਮਾਹਰ-ਪੱਧਰੀ ਏਕੀਕਰਨ
- **ਉਤਪਾਦਨ ਤੈਨਾਤੀ**: ਸਥਾਨਕ ਪ੍ਰੋਟੋਟਾਈਪਾਂ ਤੋਂ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸਿਸਟਮਾਂ ਤੱਕ ਸਕੇਲੇਬਲ AI ਹੱਲ ਤੈਨਾਤ ਕਰੋ
- **ਭਵਿੱਖ-ਤਿਆਰ ਵਿਕਾਸ**: ਉਭਰਦੀਆਂ AI ਤਕਨੀਕਾਂ ਅਤੇ ਪੈਟਰਨਾਂ ਲਈ ਤਿਆਰ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ

## ਸ਼ੁਰੂਆਤ ਕਰੋ

1. **ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ**: ਯਕੀਨੀ ਬਣਾਓ ਕਿ Windows 11 ਅਤੇ ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ ਹਾਰਡਵੇਅਰ ਮੌਜੂਦ ਹੈ (ਪੂਰਵ-ਲੋੜਾਂ ਵੇਖੋ)
2. **Foundry Local ਸਥਾਪਿਤ ਕਰੋ**: ਪੂਰੀ ਸਥਾਪਨਾ ਅਤੇ ਸੰਰਚਨਾ ਲਈ ਸੈਸ਼ਨ 1 ਦੀ ਪਾਲਣਾ ਕਰੋ
3. **ਨਮੂਨਾ 01 ਚਲਾਓ**: ਸੈੱਟਅੱਪ ਦੀ ਪੁਸ਼ਟੀ ਲਈ ਬੁਨਿਆਦੀ REST API ਏਕੀਕਰਨ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ
4. **ਨਮੂਨਿਆਂ ਰਾਹੀਂ ਅੱਗੇ ਵਧੋ**: ਪੂਰੀ ਮੁਹਾਰਤ ਲਈ ਨਮੂਨੇ 01-10 ਪੂਰੇ ਕਰੋ

## ਸਫ਼ਲਤਾ ਦੇ ਮਾਪਦੰਡ

ਸਾਰੇ 10 ਵਿਸਤ੍ਰਿਤ ਨਮੂਨਿਆਂ ਵਿੱਚ ਆਪਣੀ ਪ੍ਰਗਤੀ ਉੱਤੇ ਨਜ਼ਰ ਰੱਖੋ:

### ਬੁਨਿਆਦੀ ਪੱਧਰ (ਨਮੂਨੇ 01-03)
- [ ] Foundry Local ਨੂੰ ਸਫ਼ਲਤਾਪੂਰਵਕ ਸਥਾਪਿਤ ਅਤੇ ਸੰਰਚਿਤ ਕਰੋ
- [ ] REST API ਏਕੀਕਰਨ ਪੂਰਾ ਕਰੋ (ਨਮੂਨਾ 01)
- [ ] OpenAI SDK ਅਨੁਕੂਲਤਾ ਲਾਗੂ ਕਰੋ (ਨਮੂਨਾ 02)
- [ ] ਮਾਡਲ ਖੋਜ ਅਤੇ ਬੈਂਚਮਾਰਕਿੰਗ ਕਰੋ (ਨਮੂਨਾ 03)

### ਐਪਲੀਕੇਸ਼ਨ ਪੱਧਰ (ਨਮੂਨੇ 04-06)
- [ ] ਘੱਟੋ-ਘੱਟ 4 ਵੱਖ-ਵੱਖ ਮਾਡਲ ਪਰਿਵਾਰ ਤੈਨਾਤ ਕਰੋ ਅਤੇ ਚਲਾਓ
- [ ] ਕਾਰਜਸ਼ੀਲ RAG ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਓ (ਨਮੂਨਾ 04)
- [ ] ਮਲਟੀ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਸਿਸਟਮ ਬਣਾਓ (ਨਮੂਨਾ 05)
- [ ] ਬੁੱਧੀਮਾਨ ਮਾਡਲ ਰਾਊਟਿੰਗ ਲਾਗੂ ਕਰੋ (ਨਮੂਨਾ 06)

### ਉੱਨਤ ਏਕੀਕਰਨ ਪੱਧਰ (ਨਮੂਨੇ 07-10)
- [ ] ਉਤਪਾਦਨ-ਤਿਆਰ API ਕਲਾਇੰਟ ਬਣਾਓ (ਨਮੂਨਾ 07)
- [ ] Windows 11 ਦੀ ਮੂਲ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਵਿਕਸਿਤ ਕਰੋ (ਨਮੂਨਾ 08)
- [ ] ਉੱਨਤ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ ਲਾਗੂ ਕਰੋ (ਨਮੂਨਾ 09)
- [ ] ਵਿਆਪਕ ਟੂਲਜ਼ ਫਰੇਮਵਰਕ ਬਣਾਓ (ਨਮੂਨਾ 10)

### ਮੁਹਾਰਤ ਦੇ ਸੰਕੇਤ
- [ ] ਸਾਰੇ 10 ਨਮੂਨੇ ਬਿਨਾਂ ਗਲਤੀ ਦੇ ਸਫ਼ਲਤਾਪੂਰਵਕ ਚਲਾਓ
- [ ] ਖਾਸ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਲਈ ਘੱਟੋ-ਘੱਟ 3 ਨਮੂਨਿਆਂ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰੋ
- [ ] ਉਤਪਾਦਨ-ਵਰਗੇ ਵਾਤਾਵਰਣਾਂ ਵਿੱਚ 2 ਜਾਂ ਵੱਧ ਨਮੂਨੇ ਤੈਨਾਤ ਕਰੋ
- [ ] ਨਮੂਨਾ ਕੋਡ ਵਿੱਚ ਸੁਧਾਰ ਜਾਂ ਵਿਸਥਾਰ ਦਾ ਯੋਗਦਾਨ ਪਾਓ
- [ ] Foundry Local ਪੈਟਰਨਾਂ ਨੂੰ ਆਪਣੇ ਨਿੱਜੀ/ਅਤੇ ਪੇਸ਼ੇਵਰ ਪ੍ਰੋਜੈਕਟਾਂ ਵਿੱਚ ਏਕੀਕ੍ਰਿਤ ਕਰੋ

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ — ਸਾਰੇ 10 ਨਮੂਨੇ

### ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ (ਸਾਰੇ ਨਮੂਨਿਆਂ ਲਈ ਲੋੜੀਂਦਾ)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### ਮੁੱਖ ਬੁਨਿਆਦੀ ਨਮੂਨੇ (01-06)

**ਨਮੂਨਾ 01: REST Chat ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**ਨਮੂਨਾ 02: OpenAI SDK ਏਕੀਕਰਨ**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**ਨਮੂਨਾ 03: ਮਾਡਲ ਖੋਜ ਅਤੇ ਬੈਂਚਮਾਰਕਿੰਗ**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**ਨਮੂਨਾ 04: Chainlit RAG ਐਪਲੀਕੇਸ਼ਨ**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**ਨਮੂਨਾ 05: ਮਲਟੀ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**ਨਮੂਨਾ 06: Models-as-Tools ਰਾਊਟਰ**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### ਉੱਨਤ ਏਕੀਕਰਨ ਨਮੂਨੇ (07-10)

**ਨਮੂਨਾ 07: ਸਿੱਧਾ API ਕਲਾਇੰਟ**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**ਨਮੂਨਾ 08: Windows 11 ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**ਨਮੂਨਾ 09: ਉੱਨਤ ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**ਨਮੂਨਾ 10: Foundry Tools Framework**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### ਆਮ ਸਮੱਸਿਆਵਾਂ ਦਾ ਨਿਪਟਾਰਾ

**Foundry Local ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਗੜਬੜਾਂ**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**ਮਾਡਲ ਲੋਡ ਕਰਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**ਨਿਰਭਰਤਾ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## ਸਾਰ

ਇਹ ਮੋਡੀਊਲ ਐਜ AI ਵਿਕਾਸ ਦੇ ਸਭ ਤੋਂ ਅੱਗੇ ਦਾ ਪ੍ਰਤੀਨਿਧਿਤਵ ਕਰਦਾ ਹੈ, ਜੋ Microsoft ਦੇ ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪੱਧਰ ਦੇ ਟੂਲਾਂ ਨੂੰ ਓਪਨ-ਸੋਰਸ ਇਕੋਸਿਸਟਮ ਦੀ ਲਚਕਤਾ ਅਤੇ ਨਵੀਨਤਾ ਨਾਲ ਜੋੜਦਾ ਹੈ। ਸਾਰੇ 10 ਵਿਆਪਕ ਨਮੂਨਿਆਂ ਰਾਹੀਂ Foundry Local ਵਿੱਚ ਮੁਹਾਰਤ ਹਾਸਲ ਕਰਕੇ, ਤੁਸੀਂ AI ਐਪਲੀਕੇਸ਼ਨ ਵਿਕਾਸ ਦੇ ਮੋਹਰੀ ਸਥਾਨ 'ਤੇ ਹੋਵੋਗੇ।

**ਪੂਰਾ ਸਿੱਖਣ ਮਾਰਗ:**
- **ਬੁਨਿਆਦ** (ਨਮੂਨੇ 01-03): API ਏਕੀਕਰਨ ਅਤੇ ਮਾਡਲ ਪ੍ਰਬੰਧਨ
- **ਐਪਲੀਕੇਸ਼ਨਾਂ** (ਨਮੂਨੇ 04-06): RAG, ਏਜੰਟ ਅਤੇ ਬੁੱਧੀਮਾਨ ਰੂਟਿੰਗ 
- **ਉੱਨਤ** (ਨਮੂਨੇ 07-10): ਉਤਪਾਦਨ ਫਰੇਮਵਰਕ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਏਕੀਕਰਨ

Azure OpenAI ਏਕੀਕਰਨ ਲਈ (ਸੈਸ਼ਨ 2), ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਅਤੇ API ਵਰਜਨ ਸੈਟਿੰਗਾਂ ਲਈ ਹਰੇਕ ਨਮੂਨੇ ਦੀ README ਫਾਈਲ ਵੇਖੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->