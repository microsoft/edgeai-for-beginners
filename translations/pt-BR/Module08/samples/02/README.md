# Exemplo 02: Integração com o SDK da OpenAI

Demonstra a integração avançada com o SDK Python da OpenAI, com suporte ao Microsoft Foundry Local e ao Azure OpenAI, respostas em streaming e tratamento adequado de erros.

## Visão geral

Este exemplo demonstra:
- Alternância perfeita entre o Foundry Local e o Azure OpenAI
- Conclusões de chat em streaming para uma melhor experiência do usuário
- Uso adequado do SDK FoundryLocalManager
- Tratamento robusto de erros e mecanismos de fallback
- Padrões de código prontos para produção

O caminho na nuvem do Azure usa a API Microsoft Foundry Models v1 GA. Defina o
endpoint do recurso sem um caminho; o exemplo acrescenta `/openai/v1/` e não
exige uma `api-version` configuração.

## Pré-requisitos

- **Foundry Local**: Instalado (o SDK carrega o modelo selecionado e pode iniciar o serviço HTTP opcional)
- **Python**: 3.11–3.13 com os requisitos compartilhados do Module08 e o SDK da OpenAI
- **Azure OpenAI**: Endpoint e chave de API válidos (para inferência na nuvem)

## Instalação

1. **Configure o ambiente Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Instale as dependências:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Escolha um modelo local (opcional):** defina `MODEL` como um alias do catálogo; o padrão é `qwen3-0.6b`.

O exemplo de streaming exibe um aviso quando o modelo não retorna texto visível ou atinge seu
limite de saída. Uma resposta HTTP bem-sucedida nem sempre significa que a resposta está completa.
Com o modelo padrão Qwen3 do Foundry Local, o guia de início rápido adiciona a opção documentada
`/no_think` e usa pelo menos 512 tokens de saída para que a demonstração curta tenha espaço
para exibir texto. Outros provedores e aliases de modelo mantêm suas configurações atuais.

## Cenários de uso

### Foundry Local (Padrão)

**Opção 1: usando o FoundryLocalManager (Recomendado)**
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

O exemplo usa um padrão de fábrica para criar os clientes apropriados:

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

### Respostas em streaming

O exemplo demonstra o streaming para gerar respostas em tempo real:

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

| Variável | Descrição | Padrão | Obrigatório |
|----------|-------------|---------|----------|
| `MODEL` | Alias do Foundry Local ou nome da implantação do Azure | `qwen3-0.6b` | Não |

### Configuração do Azure OpenAI

| Variável | Descrição | Padrão | Obrigatório |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Endpoint do recurso do Azure OpenAI | - | Sim |
| `AZURE_OPENAI_API_KEY` | Chave de API do Azure OpenAI | - | Sim |
| `MODEL` | Nome da implantação do Azure | `your-deployment-name` | Sim |

## Recursos avançados

### Detecção automática de serviço

O exemplo detecta automaticamente o serviço apropriado com base nas variáveis de ambiente:

1. **Modo Azure**: Se `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_API_KEY` estiverem definidos
2. **Foundry Local**: Usado por padrão quando as credenciais do Azure não estão configuradas

### Tratamento de erros

- Mensagens de erro claras para solucionar problemas
- Mensagens de erro claras para solucionar problemas
- Tratamento adequado de exceções para problemas de rede
- Validação das variáveis de ambiente obrigatórias

## Considerações sobre desempenho

### Compromissos entre local e nuvem

**Vantagens do Foundry Local:**
- ✅ Sem custos de API
- ✅ Privacidade dos dados (nenhum dado sai do dispositivo)
- ✅ Baixa latência para modelos compatíveis
- ✅ Funciona offline

**Vantagens do Azure OpenAI:**
- ✅ Acesso aos modelos grandes mais recentes
- ✅ Maior capacidade de processamento
- ✅ Não exige recursos computacionais locais
- ✅ SLA de nível empresarial

## Solução de problemas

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

### Verificações de integridade

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Próximas etapas

- **Exemplo 03**: Descoberta e benchmarking de modelos
- **Exemplo 04**: Criação de um aplicativo RAG com Chainlit
- **Exemplo 05**: Orquestração multiagente
- **Exemplo 06**: Roteamento de modelos como ferramentas

## Referências

- [Documentação do Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Ciclo de vida da API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referência do SDK do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Documentação do SDK Python da OpenAI](https://github.com/openai/openai-python)
- [Guia de conclusões em streaming](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->