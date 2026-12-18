# Exemplo 02: Integração com o SDK da OpenAI

Demonstra uma integração avançada com o SDK Python da OpenAI, com suporte para Microsoft Foundry Local e Azure OpenAI, respostas em fluxo e tratamento adequado de erros.

## Visão geral

Este exemplo demonstra:
- Alternância simples entre Foundry Local e Azure OpenAI
- Conclusões de chat em fluxo para uma melhor experiência do utilizador
- Utilização adequada do SDK FoundryLocalManager
- Tratamento robusto de erros e mecanismos de contingência
- Padrões de código prontos para produção

O percurso na cloud do Azure utiliza a API v1 GA do Microsoft Foundry Models. Defina o
endpoint do recurso sem um caminho; o exemplo acrescenta `/openai/v1/` e não
requer uma `api-version` definição.

## Pré-requisitos

- **Foundry Local**: Instalado (o SDK carrega o modelo selecionado e pode iniciar o serviço HTTP opcional)
- **Python**: 3.11–3.13 com os requisitos partilhados do Module08 e o SDK da OpenAI
- **Azure OpenAI**: Ponto final e chave de API válidos (para inferência na cloud)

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

3. **Escolher um modelo local (opcional):** definido `MODEL` para um alias do catálogo; o valor predefinido é `qwen3-0.6b`.

O exemplo de fluxo apresenta um aviso quando o modelo não devolve texto visível ou atinge o seu limite de saída. Uma resposta HTTP bem-sucedida nem sempre significa que a resposta está completa.
No modelo Qwen3 predefinido do Foundry Local, o início rápido acrescenta o
documentado
`/no_think` e utiliza, no mínimo, 512 tokens de saída, para que a demonstração breve tenha espaço suficiente para apresentar texto visível. Os outros fornecedores e aliases de modelo mantêm as respetivas definições existentes.
Cenários de utilização

## Local e na cloud

### Foundry Local (Predefinido)

**Opção 1: Utilizar o FoundryLocalManager (Recomendado)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Arquitetura do código

### Padrão de fábrica de clientes

O exemplo utiliza um padrão de fábrica para criar os clientes adequados:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Respostas em fluxo

O exemplo demonstra a utilização de fluxo para gerar respostas em tempo real:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Variáveis de ambiente

### Configuração do Foundry Local

| Variável | Descrição | Predefinição | Obrigatório |
|----------|-------------|---------|----------|
| `MODEL` | Alias do Foundry Local ou nome da implementação do Azure | `qwen3-0.6b` | Não |

### Configuração do Azure OpenAI

| Variável | Descrição | Predefinição | Obrigatório |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Ponto final do recurso do Azure OpenAI | - | Sim |
| `AZURE_OPENAI_API_KEY` | Chave de API do Azure OpenAI | - | Sim |
| `MODEL` | Nome da implementação do Azure | `your-deployment-name` | Sim |

## Funcionalidades avançadas

### Deteção automática do serviço

O exemplo deteta automaticamente o serviço adequado com base nas variáveis de ambiente:

1. **Modo Azure**: Se `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_API_KEY` estiverem definidos
2. **Foundry Local**: Utilizado por predefinição quando não estão configuradas credenciais do Azure

### Tratamento de erros

- Mensagens de erro claras para facilitar a resolução de problemas
- Mensagens de erro claras para facilitar a resolução de problemas
- Tratamento adequado de exceções relacionadas com problemas de rede
- Validação das variáveis de ambiente obrigatórias

## Considerações sobre o desempenho

### Compromissos entre execução local e na cloud

**Vantagens do Foundry Local:**
- ✅ Sem custos de API
- ✅ Privacidade dos dados (nenhum dado sai do dispositivo)
- ✅ Baixa latência para os modelos suportados
- ✅ Funciona sem ligação à Internet

**Vantagens do Azure OpenAI:**
- ✅ Acesso aos modelos de grande dimensão mais recentes
- ✅ Maior débito
- ✅ Sem necessidade de recursos de computação locais
- ✅ SLA de nível empresarial

## Resolução de problemas

### Problemas comuns

1. **Erro de importação do SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Erros de autenticação do Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modelo indisponível:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Verificações de estado

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Passos seguintes

- **Exemplo 03**: Descoberta e avaliação comparativa de modelos
- **Exemplo 04**: Criar uma aplicação RAG com Chainlit
- **Exemplo 05**: Orquestração multiagente
- **Exemplo 06**: Encaminhamento de modelos como ferramentas

## Referências

- [Documentação do Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Ciclo de vida da API v1 do Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referência do SDK do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Documentação do SDK Python da OpenAI](https://github.com/openai/openai-python)
- [Guia de conclusões em fluxo](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->