# Foundry Local como exemplo de API

Este exemplo usa o SDK Python v2 do Foundry Local para carregar modelos do catálogo e iniciar seu serviço HTTP opcional; em seguida, demonstra padrões de integração HTTP direta.

## Visão geral

Com base nos padrões oficiais do Foundry Local da Microsoft, este exemplo oferece:
- Integração direta com a API REST usando FoundryLocalManager
- Implementação personalizada de cliente HTTP
- Gerenciamento de modelos e monitoramento de integridade
- Tratamento de respostas em streaming e sem streaming
- Tratamento de erros e lógica de repetição prontos para produção

## Pré-requisitos

1. **Instalação do Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Dependências do Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Use Python 3.11–3.13 com os requisitos compartilhados de Module08.

## Arquitetura

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Principais recursos

### 1. **Integração HTTP direta**
- Chamadas REST puras, sem dependências do SDK
- Autenticação e cabeçalhos personalizados
- Controle total sobre as solicitações/e o tratamento das respostas

### 2. **Gerenciamento de modelos**
- Carregamento e descarregamento dinâmicos de modelos
- Monitoramento de integridade e verificações de status
- Coleta de métricas de desempenho

### 3. **Padrões de produção**
- Mecanismos de repetição com backoff exponencial
- Disjuntor para tolerância a falhas
- Registro em log e monitoramento abrangentes

### 4. **Tratamento flexível de respostas**
- Respostas em streaming para aplicações em tempo real
- Processamento em lote para cenários de alto volume
- Análise e validação personalizadas de respostas

## Exemplos de uso

### Integração básica com a API
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Integração com streaming
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Monitoramento de integridade
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Estrutura de arquivos

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Integração com o Microsoft Foundry Local

Este exemplo segue o padrão do SDK Python v2.5.0 do Foundry Local:

1. **Integração com o SDK**: Inicializa `Configuration` e usa o `FoundryLocalManager` singleton
2. **Endpoints REST**: Chamadas diretas para `/v1/chat/completions` e outros endpoints
3. **Autenticação**: Usa o valor da chave da API do serviço local `none`
4. **Gerenciamento de modelos**: Consulta do catálogo, download, carregamento e descarregamento por meio de identificadores de modelo
5. **Tratamento de erros**: Códigos de erro e respostas recomendados pela Microsoft

## Primeiros passos

1. **Instalar dependências**
   ```bash
   pip install -r requirements.txt
   ```

2. **Executar o exemplo básico**
   ```bash
   python examples/basic_usage.py
   ```

3. **Experimentar o streaming**
   ```bash
   python examples/streaming.py
   ```

4. **Configuração para produção**
   ```bash
   python examples/production.py
   ```

## Configuração

Variáveis de ambiente para personalização:
- `FOUNDRY_MODEL`: Modelo padrão a ser usado (padrão: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Tempo limite da solicitação em segundos (padrão: 30)
- `FOUNDRY_RETRIES`: Número de tentativas (padrão: 3)
- `FOUNDRY_LOG_LEVEL`: Nível de registro em log (padrão: "INFO")

## Práticas recomendadas

1. **Gerenciamento de conexões**: Reutilize conexões HTTP para obter melhor desempenho
2. **Tratamento de erros**: Implemente uma lógica adequada de repetição com backoff exponencial
3. **Monitoramento de recursos**: Acompanhe o uso de memória dos modelos e o desempenho
4. **Segurança**: Use autenticação adequada, mesmo para serviços locais
5. **Testes**: Inclua testes unitários e de integração

## Solução de problemas

### Problemas comuns

**Serviço não responde**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemas ao carregar modelos**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Erros de conexão**
- Verifique se o alias do modelo selecionado existe no catálogo do SDK
- Verifique as configurações do firewall
- Verifique se os cabeçalhos de autenticação estão corretos

## Otimização de desempenho

1. **Pool de conexões**: Use objetos de sessão para várias solicitações
2. **Operações assíncronas**: Use asyncio para solicitações concorrentes
3. **Cache**: Armazene em cache as respostas do modelo quando apropriado
4. **Monitoramento**: Acompanhe os tempos de resposta e ajuste os tempos limite

## Aprendizados

Após concluir este exemplo, você entenderá:
- Integração direta com a API REST do Foundry Local
- Padrões de implementação personalizada de cliente HTTP
- Tratamento de erros e monitoramento prontos para produção
- Arquitetura do serviço Microsoft Foundry Local
- Técnicas de otimização de desempenho para serviços locais de IA

## Próximas etapas

- Explore o Exemplo 08: Aplicativo de chat do Windows 11
- Experimente o Exemplo 09: Orquestração multiagente
- Conheça o Exemplo 10: Integração do Foundry Local como ferramentas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->