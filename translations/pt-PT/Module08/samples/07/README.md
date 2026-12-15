# Foundry Local como exemplo de API

Este exemplo utiliza o SDK Python v2 do Foundry Local para carregar modelos do catálogo e iniciar o respetivo serviço HTTP opcional, demonstrando em seguida padrões de integração HTTP direta.

## Descrição geral

Com base nos padrões oficiais do Foundry Local da Microsoft, este exemplo fornece:
- Integração direta com a API REST através do FoundryLocalManager
- Implementação de um cliente HTTP personalizado
- Gestão de modelos e monitorização do estado de funcionamento
- Tratamento de respostas em fluxo e sem fluxo
- Tratamento de erros e lógica de repetição prontos para produção

## Pré-requisitos

1. **Instalação do Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Dependências Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Utilize Python 3.11–3.13 com os requisitos partilhados do Module08.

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

## Principais funcionalidades

### 1. **Integração HTTP direta**
- Chamadas REST puras, sem dependências do SDK
- Autenticação e cabeçalhos personalizados
- Controlo total sobre o tratamento dos pedidos/e das respostas

### 2. **Gestão de modelos**
- Carregamento e descarga dinâmica de modelos
- Monitorização do estado de funcionamento e verificações de estado
- Recolha de métricas de desempenho

### 3. **Padrões de produção**
- Mecanismos de repetição com espera exponencial
- Disjuntor para tolerância a falhas
- Registo e monitorização abrangentes

### 4. **Tratamento flexível de respostas**
- Respostas em fluxo para aplicações em tempo real
- Processamento em lote para cenários de elevado débito
- Análise e validação personalizadas de respostas

## Exemplos de utilização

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

### Integração com fluxo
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

### Monitorização do estado de funcionamento
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Estrutura de ficheiros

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

1. **Integração com o SDK**: Inicializa `Configuration` e utiliza o `FoundryLocalManager` singleton
2. **Pontos finais REST**: Chamadas diretas a `/v1/chat/completions` e a outros pontos finais
3. **Autenticação**: Utiliza o valor da chave da API do serviço local `none`
4. **Gestão de modelos**: Pesquisa no catálogo, transferência, carregamento e descarga através de identificadores de modelo
5. **Tratamento de erros**: Códigos e respostas de erro recomendados pela Microsoft

## Como começar

1. **Instalar dependências**
   ```bash
   pip install -r requirements.txt
   ```

2. **Executar o exemplo básico**
   ```bash
   python examples/basic_usage.py
   ```

3. **Experimentar o fluxo**
   ```bash
   python examples/streaming.py
   ```

4. **Configuração para produção**
   ```bash
   python examples/production.py
   ```

## Configuração

Variáveis de ambiente para personalização:
- `FOUNDRY_MODEL`: Modelo predefinido a utilizar (predefinição: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Tempo limite do pedido em segundos (predefinição: 30)
- `FOUNDRY_RETRIES`: Número de tentativas de repetição (predefinição: 3)
- `FOUNDRY_LOG_LEVEL`: Nível de registo (predefinição: "INFO")

## Práticas recomendadas

1. **Gestão de ligações**: Reutilize ligações HTTP para obter um melhor desempenho
2. **Tratamento de erros**: Implemente uma lógica de repetição adequada com espera exponencial
3. **Monitorização de recursos**: Acompanhe a utilização de memória e o desempenho dos modelos
4. **Segurança**: Utilize uma autenticação adequada, mesmo nos serviços locais
5. **Testes**: Inclua testes unitários e de integração

## Resolução de problemas

### Problemas comuns

**O serviço não responde**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemas ao carregar modelos**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Erros de ligação**
- Verifique se o alias do modelo selecionado existe no catálogo do SDK
- Verifique as definições da firewall
- Certifique-se de que os cabeçalhos de autenticação estão corretos

## Otimização do desempenho

1. **Agrupamento de ligações**: Utilize objetos de sessão para vários pedidos
2. **Operações assíncronas**: Utilize asyncio para pedidos simultâneos
3. **Colocação em cache**: Coloque em cache as respostas dos modelos, quando adequado
4. **Monitorização**: Acompanhe os tempos de resposta e ajuste os tempos limite

## Resultados de aprendizagem

Depois de concluir este exemplo, compreenderá:
- Integração direta com a API REST do Foundry Local
- Padrões de implementação de clientes HTTP personalizados
- Tratamento de erros e monitorização prontos para produção
- Arquitetura do serviço Microsoft Foundry Local
- Técnicas de otimização do desempenho para serviços locais de IA

## Passos seguintes

- Explore o Exemplo 08: Aplicação de chat para Windows 11
- Experimente o Exemplo 09: Orquestração multiagente
- Conheça o Exemplo 10: Foundry Local como integração de ferramentas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->