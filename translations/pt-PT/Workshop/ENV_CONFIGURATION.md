# Guia de configuração do ambiente

## Descrição geral

Os exemplos do Workshop utilizam variáveis de ambiente para configuração, centralizadas no `.env` ficheiro na raiz do repositório. Isto permite uma personalização fácil sem modificar o código.

## Início rápido

### 1. Verificar os pré-requisitos

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Configurar o ambiente

O ficheiro `.env` já está configurado com valores predefinidos adequados. A maioria dos utilizadores não precisará de alterar nada.

**Opcional**: Rever e personalizar as definições:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Aplicar a configuração

**Para scripts Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Para notebooks:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referência das variáveis de ambiente

### Configuração principal

| Variável | Predefinição | Descrição |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Modelo predefinido para os exemplos |
| `FOUNDRY_LOCAL_ENDPOINT` | (vazio) | Ligar a um serviço compatível com OpenAI existente |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL opcional de associação do serviço Web do SDK local |
| `PYTHONPATH` | Caminhos do Workshop | Caminho de pesquisa dos módulos Python |

**Quando definir FOUNDRY_LOCAL_ENDPOINT:**
- Instância remota do Foundry Local
- Utilize HTTPS para anfitriões que não sejam de loopback; o HTTP só é aceite para localhost ou um endereço IP de loopback.

**Exemplo:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Variáveis específicas da sessão

#### Sessão 02: Pipeline RAG
| Variável | Predefinição | Finalidade |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modelo de incorporação |
| `RAG_QUESTION` | Pré-configurado | Pergunta de teste |

#### Sessão 03: Avaliação comparativa
| Variável | Predefinição | Finalidade |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modelos a avaliar |
| `BENCH_ROUNDS` | `3` | Iterações por modelo |
| `BENCH_PROMPT` | Pré-configurado | Pedido de teste |
| `BENCH_STREAM` | `0` | Medir a latência até ao primeiro token |

#### Sessão 04: Comparação de modelos
| Variável | Predefinição | Finalidade |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Modelo de linguagem pequeno |
| `LLM_ALIAS` | `qwen2.5-7b` | Modelo de linguagem grande |
| `COMPARE_PROMPT` | Pré-configurado | Pedido de comparação |
| `COMPARE_RETRIES` | `2` | Tentativas novamente |

#### Sessão 05: Orquestração multiagente
| Variável | Predefinição | Finalidade |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelo do agente investigador |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modelo do agente editor |
| `AGENT_QUESTION` | Pré-configurado | Pergunta de teste |

### Configuração de fiabilidade

| Variável | Predefinição | Finalidade |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Imprimir a utilização de tokens |
| `RETRY_ON_FAIL` | `1` | Ativar a lógica de repetição |
| `RETRY_BACKOFF` | `1.0` | Atraso entre tentativas (segundos) |

## Configurações comuns

### Configuração de desenvolvimento (Iteração rápida)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Configuração de produção (Foco na qualidade)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Configuração de avaliação comparativa
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Especialização multiagente
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Desenvolvimento remoto
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Modelos recomendados

### Por caso de utilização

**Uso geral:**
- `phi-4-mini` - Equilíbrio entre qualidade e velocidade

**Respostas rápidas:**
- `qwen2.5-0.5b` - Muito rápido, adequado para classificação
- `phi-4-mini` - Rápido e com boa qualidade

**Alta qualidade:**
- `qwen2.5-7b` - Melhor qualidade, com maior utilização de recursos
- `phi-4-mini` - Boa qualidade, com menor utilização de recursos

**Geração de código:**
- `qwen2.5-coder-0.5b` - Especializado em código
- `phi-4-mini` - Programação de uso geral

### Por disponibilidade de recursos

**Poucos recursos (< 8 GB de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Recursos médios (8–16 GB de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Muitos recursos (16 GB ou mais de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Configuração avançada

### Pontos finais personalizados

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperatura e amostragem (Substituir no código)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Configuração híbrida do Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Os exemplos da cloud do Azure utilizam a API Foundry Models v1, disponível em geral, em
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; não é necessária nenhuma definição `api-version` com data.
Consulte o [ciclo de vida da API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Resolução de problemas

### As variáveis de ambiente não são carregadas

**Sintomas:**
- Os scripts utilizam modelos incorretos
- Erros de ligação
- Variáveis não reconhecidas

**Soluções:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Problemas de ligação ao serviço

**Sintomas:**
- Erros «Ligação recusada»
- «Serviço indisponível»
- Erros de tempo limite

**Soluções:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modelo não encontrado

**Sintomas:**
- Erros «Modelo não encontrado»
- «Alias não reconhecido»

**Soluções:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Erros de importação

**Sintomas:**
- Erros «Módulo não encontrado»

**Soluções:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Testar a configuração

### Verificar o carregamento do ambiente

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Testar a ligação ao Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Práticas recomendadas de segurança

### 1. Nunca incluir segredos no controlo de versões

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Utilizar ficheiros .env separados

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Renovar as chaves de API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Utilizar uma configuração específica para cada ambiente

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Documentação do SDK

- **Repositório principal**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Documentação da API**: Consulte o repositório do SDK para obter as informações mais recentes

## Recursos adicionais

- `QUICK_START.md` - Guia de introdução
- `Workshop/samples/*/README.md` - Guias específicos de cada exemplo

---

**Última atualização**: 2025-01-08  
**Versão**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->