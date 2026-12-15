# Exemplo 01: bate-papo rápido via OpenAI SDK

Um exemplo simples de bate-papo que demonstra como usar o OpenAI SDK com o Microsoft Foundry Local para inferência de IA local.

## Visão geral

Este exemplo mostra como:
- Usar o OpenAI Python SDK com o Foundry Local
- Lidar com configurações do Azure OpenAI e do Foundry Local
- Implementar tratamento de erros adequado e estratégias de fallback
- Usar o FoundryLocalManager para gerenciar o serviço

## Pré-requisitos

- **Foundry Local**: Instalado e disponível no PATH
- **Python**: 3.11–3.13 (requisitos compartilhados do Module08)
- **Modelo**: Um alias de modelo disponível no Foundry Local (padrão: `qwen3-0.6b`)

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

3. **Escolher um modelo (opcional):** defina `MODEL` como um alias do catálogo do Foundry Local. O SDK baixa e carrega o modelo.

## Uso

### Foundry Local (Padrão)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

O caminho na nuvem usa a API v1 dos Microsoft Foundry Models, disponível para uso geral, em
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; não é necessária uma configuração de versão de API com data.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Recursos do código

### Integração com FoundryLocalManager

O exemplo usa o SDK oficial do Foundry Local para gerenciar o serviço adequadamente:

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

O exemplo informa erros de carregamento de modelos e de solicitações. O Azure OpenAI continua disponível quando o endpoint e a chave estão configurados.

## Variáveis de ambiente

| Variável | Descrição | Padrão | Obrigatório |
|----------|-------------|---------|----------|
| `MODEL` | Alias do Foundry Local ou nome da implantação do Azure | `qwen3-0.6b` | Não |
| `AZURE_OPENAI_ENDPOINT` | Endpoint do recurso do Azure OpenAI, sem `/openai/v1/` | - | Para Azure |
| `AZURE_OPENAI_API_KEY` | Chave da API do Azure OpenAI | - | Para Azure |

## Solução de problemas

### Problemas comuns

1. **Erro de importação do SDK:** instale os requisitos fixados do Module08.

2. **Conexão recusada:**
   - Confirme se o alias de catálogo selecionado está disponível e se o runtime local está instalado.

3. **Modelo não encontrado:**
   - Liste os modelos disponíveis: `foundry model ls`
   - Verifique o alias com `manager.catalog.list_models()` e tente baixar novamente.

### Verificação

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referências

- [Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub do Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Referência da API compatível com OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->