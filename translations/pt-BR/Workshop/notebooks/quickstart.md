# Notebooks do Workshop - Guia de Início Rápido

## Índice

- [Pré-requisitos](#prerequisites)
- [Configuração inicial](#initial-setup)
- [Sessão 04: Comparação de modelos](#session-04-model-comparison)
- [Sessão 05: Orquestrador multiagente](#session-05-multi-agent-orchestrator)
- [Sessão 06: Roteamento de modelos baseado em intenção](#session-06-intent-based-model-routing)
- [Variáveis de ambiente](#environment-variables)
- [Comandos comuns](#common-commands)

---

## Pré-requisitos

### 1. Instalar o Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificar a instalação:**
```bash
foundry --version
```

### 2. Instalar as dependências do Python

```bash
cd Workshop
pip install -r requirements.txt
```

Ou instale individualmente:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Configuração inicial

### Iniciar o serviço do Foundry Local

**Obrigatório antes de executar qualquer notebook:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Saída esperada:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Baixar e carregar modelos

Os notebooks usam estes modelos por padrão:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Verificar a configuração

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sessão 04: Comparação de modelos

### Objetivo
Comparar o desempenho entre modelos de linguagem pequenos (SLM) e modelos de linguagem grandes (LLM).

### Configuração rápida

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Executar o notebook

1. **Abra** `session04_model_compare.ipynb` no VS Code ou Jupyter
2. **Reinicie o kernel** (Kernel → Restart Kernel)
3. **Execute todas as células** na ordem

### Configuração principal

**Modelos padrão:**
- **SLM:** `phi-4-mini` (~4 GB de RAM, mais rápido)
- **LLM:** `qwen2.5-1.5b` (~3 GB de RAM, otimizado para memória)

**Variáveis de ambiente (opcional):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Saída esperada

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Personalização

**Usar modelos diferentes:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Prompt personalizado:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Lista de verificação

- [ ] A célula 12 mostra os modelos corretos (phi-4-mini, qwen2.5-1.5b)
- [ ] A célula 12 mostra o endpoint correto (porta <port>)
- [ ] O diagnóstico da célula 16 é aprovado (✅ O serviço está em execução)
- [ ] A verificação prévia da célula 20 é aprovada (ambos os modelos estão OK)
- [ ] A comparação da célula 22 é concluída com valores de latência
- [ ] A validação da célula 24 mostra 🎉 TODOS OS TESTES FORAM APROVADOS!

### Tempo estimado
- **Primeira execução:** 5 a 10 minutos (incluindo o download dos modelos)
- **Execuções seguintes:** 1 a 2 minutos

---

## Sessão 05: Orquestrador multiagente

### Objetivo
Demonstrar a colaboração entre vários agentes usando o Foundry Local SDK: os agentes trabalham juntos para produzir resultados refinados.

### Configuração rápida

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Executar o notebook

1. **Abra** `session05_agents_orchestrator.ipynb`
2. **Reinicie o kernel**
3. **Execute todas as células** na ordem

### Configuração principal

**Configuração padrão (Mesmo modelo para ambos os agentes):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Configuração avançada (Modelos diferentes):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arquitetura

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Saída esperada

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Extensões

**Adicionar mais agentes:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Testes em lote:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tempo estimado
- **Primeira execução:** 3 a 5 minutos
- **Execuções seguintes:** 1 a 2 minutos por pergunta

---

## Sessão 06: Roteamento de modelos baseado em intenção

### Objetivo
Encaminhar prompts de forma inteligente para modelos especializados com base na intenção detectada.

### Configuração rápida

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Observação:** A Sessão 06 usa modelos de CPU por padrão para garantir a máxima compatibilidade.

### Executar o notebook

1. **Abra** `session06_models_router.ipynb`
2. **Reinicie o kernel**
3. **Execute todas as células** na ordem

### Configuração principal

**Catálogo padrão (Modelos de CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternativa (Modelos de GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Detecção de intenção

O roteador usa padrões regex para detectar a intenção:

| Intenção | Exemplos de padrões | Direcionado para |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Qualquer outra coisa | qwen3-0.6b |

### Saída esperada

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Personalização

**Adicionar intenção personalizada:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Habilitar o rastreamento de tokens:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Alternar para modelos de GPU

Se você tiver 8 GB ou mais de VRAM:

1. Em **Célula #6**, comente o catálogo de CPU
2. Remova o comentário do catálogo de GPU
3. Carregue os modelos de GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Reinicie o kernel e execute o notebook novamente

### Tempo estimado
- **Primeira execução:** 5 a 10 minutos (carregamento dos modelos)
- **Execuções seguintes:** 30 a 60 segundos por teste

---

## Variáveis de ambiente

### Configuração global

Defina antes de iniciar o Jupyter/VS Code:

**Windows (Prompt de Comando):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Configuração no notebook

Defina no início de qualquer notebook:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Comandos comuns

### Gerenciamento do serviço

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Gerenciamento de modelos

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Testar endpoints

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Comandos de diagnóstico

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Práticas recomendadas

### Antes de iniciar qualquer notebook

1. **Verifique se o serviço está em execução:**
   ```bash
   foundry server status
   ```

2. **Verifique se os modelos foram carregados:**
   ```bash
   foundry model list
   ```

3. **Reinicie o kernel do notebook** se for executar novamente

4. **Limpe todas as saídas** para uma execução limpa

### Gerenciamento de recursos

1. **Use modelos de CPU por padrão** para garantir a compatibilidade
2. **Alterne para modelos de GPU** somente se você tiver 8 GB ou mais de VRAM
3. **Feche outros aplicativos que usam a GPU** antes de executar
4. **Mantenha o serviço em execução** entre as sessões do notebook
5. **Monitore o uso de recursos** com o Gerenciador de Tarefas / nvidia-smi

### Solução de problemas

1. **Sempre verifique primeiro o serviço** antes de depurar o código
2. **Reinicie o kernel** se encontrar configurações desatualizadas
3. **Execute novamente as células de diagnóstico** após qualquer alteração
4. **Verifique se os nomes dos modelos** correspondem aos que foram carregados
5. **Verifique se a porta do endpoint** corresponde ao status do serviço

---

## Referência rápida: aliases de modelos

### Modelos comuns

| Alias | Tamanho | Ideal para | RAM/VRAM | Variantes |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Chat geral, sumarização | 4 a 6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Geração e refatoração de código | 3 a 5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Tarefas gerais, eficiente | 3 a 4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rápido, baixo consumo de recursos | 2 a 3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Classificação, consumo mínimo de recursos | 1 a 2 GB | `-cpu`, `-cuda-gpu` |

### Nomenclatura das variantes

- **Nome base** (por exemplo, `phi-4-mini`): seleciona automaticamente a melhor variante para o seu hardware
- **`-cpu`**: Otimizado para CPU, funciona em qualquer lugar
- **`-cuda-gpu`**: Otimizado para GPUs NVIDIA, requer 8 GB ou mais de VRAM
- **`-npu`**: Otimizado para NPU Qualcomm, requer drivers de NPU

**Recomendação:** Use os nomes base (sem sufixo) e deixe o Foundry Local selecionar automaticamente a melhor variante.

---

## Indicadores de sucesso

Você está pronto quando vir:

✅ `foundry server status` mostra "running"
✅ `foundry model list` mostra os modelos necessários
✅ Serviço acessível no endpoint correto
✅ A verificação de integridade retorna 200 OK
✅ As células de diagnóstico do notebook são aprovadas
✅ Nenhum erro de conexão na saída

---

## Obter ajuda

### Documentação
- **Repositório principal**: https://github.com/microsoft/Foundry-Local
- **SDK do Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referência da CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Solução de problemas**: Consulte `troubleshooting.md` neste diretório

### Problemas no GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Última atualização:** 8 de outubro de 2025
**Versão:** Notebooks do Workshop 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->