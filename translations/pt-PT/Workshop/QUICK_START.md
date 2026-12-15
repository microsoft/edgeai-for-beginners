# Guia de Início Rápido do Workshop

## Pré-requisitos

### 1. Instalar o Foundry Local

Segue o guia oficial de instalação:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Instalar as dependências de Python

A partir do diretório Workshop:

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

### Sessão 01: Conversa básica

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

### Sessão 02: Avaliação RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Nota**: Requer dependências adicionais instaladas através de `requirements.txt`

### Sessão 03: Avaliação de desempenho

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

**Resultado**: JSON com métricas de latência, débito e tempo até ao primeiro token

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

### Sessão 06: Encaminhador de modelos

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testa a lógica de encaminhamento** com várias intenções (código, resumir, classificação)

### Sessão 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Pipeline complexo com várias etapas** com planeamento, execução e aperfeiçoamento

## Scripts

### Exportar o relatório de avaliação de desempenho

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Resultado**: Tabela Markdown + métricas JSON

### Padrões de CLI para lint de Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Finalidade**: Detetar padrões de CLI obsoletos na documentação

## Testes

### Testes de fumo

```bash
cd Workshop
python -m tests.smoke
```

**Testa**: a funcionalidade básica dos exemplos principais

## Resolução de problemas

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

### Erros de ligação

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
| Variável | Predefinição | Descrição |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Varia | Alias do modelo a utilizar |
| `FOUNDRY_LOCAL_ENDPOINT` | (vazio) | Ligar a um serviço compatível com OpenAI existente |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL opcional de associação do serviço SDK local |
| `SHOW_USAGE` | `0` | Mostrar estatísticas de utilização de tokens |
| `RETRY_ON_FAIL` | `1` | Ativar lógica de repetição |
| `RETRY_BACKOFF` | `1.0` | Atraso inicial entre tentativas (segundos) |

### Específicas da sessão
| Variável | Predefinição | Descrição |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modelo de embeddings |
| `RAG_QUESTION` | Ver exemplo | Pergunta de teste RAG |
| `BENCH_MODELS` | Varia | Modelos separados por vírgulas |
| `BENCH_ROUNDS` | `3` | Iterações da avaliação de desempenho |
| `BENCH_PROMPT` | Ver exemplo | Prompt de avaliação de desempenho |
| `BENCH_STREAM` | `0` | Medir a latência até ao primeiro token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelo do agente principal |
| `AGENT_MODEL_EDITOR` | Principal | Modelo do agente editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Modelo de linguagem pequeno |
| `LLM_ALIAS` | `qwen2.5-7b` | Modelo de linguagem grande |
| `COMPARE_PROMPT` | Ver exemplo | Prompt de comparação |

## Modelos recomendados

### Desenvolvimento e testes
- **qwen3-0.6b** - Ponto de partida pequeno, compatível com CPU
- **phi-4-mini** - Equilíbrio entre qualidade e velocidade
- **qwen2.5-0.5b** - Muito rápido para classificação
- **qwen3-1.7b** - Opção maior do Qwen 3

### Cenários de produção
- **phi-4-mini** - Utilização geral
- **qwen2.5-coder-0.5b** - Geração de código
- **qwen2.5-7b** - Respostas de elevada qualidade

## Documentação do SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Obter ajuda

1. Verificar o estado do serviço: `foundry server status`
2. Ver registos: verificar os registos do serviço Foundry Local
3. Consultar a documentação do SDK: https://github.com/microsoft/Foundry-Local
4. Rever o código de exemplo: todos os exemplos têm docstrings detalhadas

## Passos seguintes

1. Concluir todas as sessões do workshop pela ordem indicada
2. Experimentar modelos diferentes
3. Modificar os exemplos para os seus casos de utilização

---

**Última atualização**: 2025-01-08  
**Versão do Workshop**: Mais recente  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->