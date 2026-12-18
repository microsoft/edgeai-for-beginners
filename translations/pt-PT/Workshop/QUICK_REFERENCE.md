# Exemplos do Workshop - Guia de Referência Rápida

**Última atualização**: 8 de outubro de 2025

---

## 🚀 Início rápido

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Resumo dos exemplos

| Sessão | Exemplo | Objetivo | Duração |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Chat básico + transmissão em fluxo | ~30 s |
| 02 | `rag_pipeline.py` | RAG com embeddings | ~45 s |
| 02 | `rag_eval_ragas.py` | Avaliação de RAG | ~60 s |
| 03 | `benchmark_oss_models.py` | Avaliação comparativa de modelos | ~2 min |
| 04 | `model_compare.py` | SLM vs. LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Sistema multiagente | ~60 s |
| 06 | `models_router.py` | Encaminhamento por intenção | ~45 s |
| 06 | `models_pipeline.py` | Pipeline com várias etapas | ~60 s |

---

## 🛠️ Variáveis de ambiente

### Essenciais
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Específicas da sessão
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Validação e testes

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Resolução de problemas

### Erro de ligação
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Erro de importação
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modelo não encontrado
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Desempenho lento
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Padrões comuns

### Chat básico
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Obter cliente
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Tratamento de erros
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Transmissão em fluxo
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Seleção de modelos

| Modelo | Tamanho | Ideal para | Velocidade |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Classificação rápida | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Geração rápida de código | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Escrita criativa | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Código, refatorização | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Uso geral, resumos | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Uso geral, resumos | ⚡⚡ |
| `qwen2.5-7b` | 7B | Raciocínio complexo | ⚡ |

---

## 🔗 Recursos

- **Documentação do SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referência rápida**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Sugestões

1. **Armazene os clientes em cache**: `workshop_utils` armazena em cache para si
2. **Utilize modelos mais pequenos**: Comece com `qwen3-0.6b` para testar
3. **Ative as estatísticas de utilização**: Defina `SHOW_USAGE=1` para acompanhar os tokens
4. **Processamento em lote**: Processe vários prompts sequencialmente
5. **Reduza max_tokens**: Reduz a latência para respostas rápidas

---

## 🎯 Fluxos de trabalho de exemplo

### Teste tudo
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Avalie comparativamente os modelos
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Pipeline RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Sistema multiagente
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Ajuda rápida**: Execute qualquer exemplo com `--help` a partir do `samples` diretório ou consulte a docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Todos os exemplos foram atualizados em outubro de 2025, seguindo as melhores práticas do Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->