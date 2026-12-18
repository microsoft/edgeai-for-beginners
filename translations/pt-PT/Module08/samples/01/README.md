# Exemplo 01: Conversa rápida com o SDK OpenAI

Um exemplo simples de conversa que demonstra como utilizar o SDK OpenAI com o Microsoft Foundry Local para inferência de IA local.

## Descrição geral

Este exemplo mostra como:
- Utilizar o SDK OpenAI para Python com o Foundry Local
- Tratar configurações do Azure OpenAI e do Foundry local
- Implementar um tratamento de erros adequado e estratégias de contingência
- Utilizar o FoundryLocalManager para a gestão do serviço

## Pré-requisitos

- **Foundry Local**: Instalado e disponível no PATH
- **Python**: 3.11–3.13 (requisitos partilhados do Module08)
- **Modelo**: Um alias de modelo disponível no Foundry Local (predefinição: `qwen3-0.6b`)

## Instalação

1. **Configurar o ambiente Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Instalar as dependências:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Escolher um modelo (opcional):** defina `MODEL` como um alias do catálogo do Foundry Local. O SDK transfere e carrega-o.

## Utilização

### Foundry Local (Predefinição)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

O percurso na cloud utiliza a API v1 dos Microsoft Foundry Models, geralmente disponível, em
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; não é necessária uma definição de versão da API com data.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Funcionalidades do código

### Integração com FoundryLocalManager

O exemplo utiliza o SDK oficial do Foundry Local para uma gestão adequada do serviço:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Tratamento de erros

O exemplo comunica erros ao carregar o modelo e erros nos pedidos. O Azure OpenAI continua disponível quando o respetivo ponto de ligação e chave estão configurados.

## Variáveis de ambiente

| Variável | Descrição | Predefinição | Obrigatório |
|----------|-------------|---------|----------|
| `MODEL` | Alias do Foundry Local ou nome da implementação do Azure | `qwen3-0.6b` | Não |
| `AZURE_OPENAI_ENDPOINT` | Ponto de ligação do recurso Azure OpenAI, sem `/openai/v1/` | - | Para o Azure |
| `AZURE_OPENAI_API_KEY` | Chave da API do Azure OpenAI | - | Para o Azure |

## Resolução de problemas

### Problemas comuns

1. **Erro de importação do SDK:** instale os requisitos fixados do Module08.

2. **Ligação recusada:**
   - Confirme se o alias do catálogo selecionado está disponível e se o runtime local está instalado.

3. **Modelo não encontrado:**
   - Listar modelos disponíveis: `foundry model ls`
   - Verifique o alias com `manager.catalog.list_models()` e tente novamente a transferência.

### Verificação

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referências

- [Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [SDK OpenAI para Python](https://github.com/openai/openai-python)
- [GitHub do Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Referência da API compatível com OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->