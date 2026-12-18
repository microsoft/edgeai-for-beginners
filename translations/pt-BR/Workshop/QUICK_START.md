# Guia de início rápido do Workshop

## Pré-requisitos

### 1. Instalar o Foundry Local

Siga o guia oficial de instalação:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Instalar as dependências do Python

No diretório Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Executar os exemplos do Workshop

### Sessão 01: Chat básico

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Variáveis de ambiente:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sessão 02: Pipeline RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Variáveis de ambiente:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sessão 02: Avaliação de RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Observação**: Requer dependências adicionais instaladas via `requirements.txt`

### Sessão 03: Benchmarking

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Variáveis de ambiente:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Saída**: JSON com métricas de latência, throughput e primeiro token

### Sessão 04: Comparação de modelos

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Variáveis de ambiente:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sessão 05: Orquestração multiagente

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Variáveis de ambiente:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sessão 06: Roteador de modelos

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testa a lógica de roteamento** com várias intenções (código, resumo, classificação)

### Sessão 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Pipeline complexo com várias etapas** com planejamento, execução e refinamento

## Scripts

### Exportar relatório de benchmark

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Saída**: Tabela Markdown + métricas JSON

### Padrões de CLI para lint do Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Finalidade**: Detectar padrões de CLI obsoletos na documentação

## Testes

### Testes de fumaça

```bash
cd Workshop
python -m tests.smoke
```

**Testa**: a funcionalidade básica dos principais exemplos

## Solução de problemas

### Serviço não está em execução

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Erros de importação de módulos

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Erros de conexão

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modelo não encontrado

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referência de variáveis de ambiente

### Configuração principal
| Variável | Padrão | Descrição |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Varia | Alias do modelo a ser usado |
| `FOUNDRY_LOCAL_ENDPOINT` | (vazio) | Conectar a um serviço compatível com OpenAI existente |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL opcional de vinculação do serviço SDK local |
| `SHOW_USAGE` | `0` | Exibir estatísticas de uso de tokens |
| `RETRY_ON_FAIL` | `1` | Ativar lógica de repetição |
| `RETRY_BACKOFF` | `1.0` | Atraso inicial entre tentativas (segundos) |

### Específicas da sessão
| Variável | Padrão | Descrição |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modelo de incorporação |
| `RAG_QUESTION` | Consulte o exemplo | Pergunta do teste de RAG |
| `BENCH_MODELS` | Varia | Modelos separados por vírgulas |
| `BENCH_ROUNDS` | `3` | Iterações do benchmark |
| `BENCH_PROMPT` | Consulte o exemplo | Prompt do benchmark |
| `BENCH_STREAM` | `0` | Medir a latência do primeiro token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelo do agente principal |
| `AGENT_MODEL_EDITOR` | Principal | Modelo do agente editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Modelo de linguagem pequeno |
| `LLM_ALIAS` | `qwen2.5-7b` | Modelo de linguagem grande |
| `COMPARE_PROMPT` | Consulte o exemplo | Prompt de comparação |

## Modelos recomendados

### Desenvolvimento e testes
- **qwen3-0.6b** - Ponto de partida pequeno, compatível com CPU
- **phi-4-mini** - Equilíbrio entre qualidade e velocidade
- **qwen2.5-0.5b** - Muito rápido para classificação
- **qwen3-1.7b** - Opção maior da família Qwen 3

### Cenários de produção
- **phi-4-mini** - Uso geral
- **qwen2.5-coder-0.5b** - Geração de código
- **qwen2.5-7b** - Respostas de alta qualidade

## Documentação do SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK do Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Obter ajuda

1. Verifique o status do serviço: `foundry server status`
2. Ver logs: confira os logs do serviço Foundry Local
3. Consulte a documentação do SDK: https://github.com/microsoft/Foundry-Local
4. Revise o código de exemplo: todos os exemplos têm docstrings detalhadas

## Próximas etapas

1. Conclua todas as sessões do Workshop na ordem
2. Experimente diferentes modelos
3. Modifique os exemplos para seus casos de uso

---

**Última atualização**: 2025-01-08  
**Versão do Workshop**: Mais recente  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->