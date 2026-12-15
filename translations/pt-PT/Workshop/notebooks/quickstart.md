# Cadernos do Workshop - Guia de Início Rápido

## Índice

- [Pré-requisitos](#prerequisites)
- [Configuração Inicial](#initial-setup)
- [Sessão 04: Comparação de Modelos](#session-04-model-comparison)
- [Sessão 05: Orquestrador Multiagente](#session-05-multi-agent-orchestrator)
- [Sessão 06: Encaminhamento de Modelos Baseado na Intenção](#session-06-intent-based-model-routing)
- [Variáveis de Ambiente](#environment-variables)
- [Comandos Comuns](#common-commands)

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

**Verificar a Instalação:**
```bash
foundry --version
```

### 2. Instalar as Dependências do Python

```bash
cd Workshop
pip install -r requirements.txt
```

Ou instale individualmente:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Configuração Inicial

### Iniciar o Serviço Foundry Local

**Necessário antes de executar qualquer caderno:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Resultado esperado:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Transferir e Carregar Modelos

Os cadernos utilizam estes modelos por predefinição:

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

### Verificar a Configuração

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sessão 04: Comparação de Modelos

### Objetivo
Comparar o desempenho entre modelos de linguagem pequenos (SLM) e modelos de linguagem grandes (LLM).

### Configuração Rápida

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Executar o Caderno

1. **Abrir** `session04_model_compare.ipynb` no VS Code ou Jupyter
2. **Reiniciar o kernel** (Kernel → Reiniciar Kernel)
3. **Executar todas as células** pela ordem apresentada

### Configuração Principal

**Modelos Predefinidos:**
- **SLM:** `phi-4-mini` (~4 GB de RAM, mais rápido)
- **LLM:** `qwen2.5-1.5b` (~3 GB, otimizado para memória)

**Variáveis de Ambiente (opcional):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Resultado Esperado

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

**Utilizar modelos diferentes:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Pedido personalizado:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Lista de Verificação

- [ ] A célula 12 apresenta os modelos corretos (phi-4-mini, qwen2.5-1.5b)
- [ ] A célula 12 apresenta o ponto final correto (porta <port>)
- [ ] O diagnóstico da célula 16 é aprovado (✅ O serviço está em execução)
- [ ] A verificação prévia da célula 20 é aprovada (ambos os modelos estão corretos)
- [ ] A comparação da célula 22 é concluída com valores de latência
- [ ] A validação da célula 24 apresenta 🎉 TODAS AS VERIFICAÇÕES FORAM APROVADAS!

### Tempo Estimado
- **Primeira execução:** 5-10 minutos (incluindo a transferência dos modelos)
- **Execuções seguintes:** 1-2 minutos

---

## Sessão 05: Orquestrador Multiagente

### Objetivo
Demonstrar a colaboração entre vários agentes com o SDK do Foundry Local - os agentes trabalham em conjunto para produzir resultados melhorados.

### Configuração Rápida

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Executar o Caderno

1. **Abrir** `session05_agents_orchestrator.ipynb`
2. **Reiniciar o kernel**
3. **Executar todas as células** pela ordem apresentada

### Configuração Principal

**Configuração Predefinida (Mesmo Modelo para Ambos os Agentes):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Configuração Avançada (Modelos Diferentes):**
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

### Resultado Esperado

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

### Tempo Estimado
- **Primeira execução:** 3-5 minutos
- **Execuções seguintes:** 1-2 minutos por pergunta

---

## Sessão 06: Encaminhamento de Modelos Baseado na Intenção

### Objetivo
Encaminhar inteligentemente os pedidos para modelos especializados, com base na intenção detetada.

### Configuração Rápida

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Nota:** A Sessão 06 utiliza modelos de CPU por predefinição para garantir a máxima compatibilidade.

### Executar o Caderno

1. **Abrir** `session06_models_router.ipynb`
2. **Reiniciar o kernel**
3. **Executar todas as células** pela ordem apresentada

### Configuração Principal

**Catálogo Predefinido (Modelos de CPU):**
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

### Deteção de Intenções

O encaminhador utiliza padrões regex para detetar a intenção:

| Intenção | Exemplos de Padrões | Encaminhado Para |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Tudo o resto | qwen3-0.6b |

### Resultado Esperado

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

**Ativar o acompanhamento de tokens:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Mudar para Modelos de GPU

Se tiver 8 GB ou mais de VRAM:

1. Em **Célula #6**, comente o catálogo de CPU
2. Remova o comentário do catálogo de GPU
3. Carregue os modelos de GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Reinicie o kernel e execute novamente o caderno

### Tempo Estimado
- **Primeira execução:** 5-10 minutos (carregamento dos modelos)
- **Execuções seguintes:** 30-60 segundos por teste

---

## Variáveis de Ambiente

### Configuração Global

Defina antes de iniciar o Jupyter/VS Code:

**Windows (Linha de Comandos):**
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

### Configuração no Caderno

Defina no início de qualquer caderno:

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

## Comandos Comuns

### Gestão do Serviço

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

### Gestão de Modelos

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

### Testar Pontos Finais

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

### Comandos de Diagnóstico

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

## Boas Práticas

### Antes de Iniciar Qualquer Caderno

1. **Verifique se o serviço está em execução:**
   ```bash
   foundry server status
   ```

2. **Verifique se os modelos estão carregados:**
   ```bash
   foundry model list
   ```

3. **Reinicie o kernel do caderno** se o executar novamente

4. **Limpe todos os resultados** para uma execução limpa

### Gestão de Recursos

1. **Utilize modelos de CPU por predefinição** para garantir a compatibilidade
2. **Mude para modelos de GPU** apenas se tiver 8 GB ou mais de VRAM
3. **Feche outras aplicações que utilizem a GPU** antes de executar
4. **Mantenha o serviço em execução** entre sessões do caderno
5. **Monitorize a utilização de recursos** com o Gestor de Tarefas / nvidia-smi

### Resolução de Problemas

1. **Verifique sempre primeiro o serviço** antes de depurar o código
2. **Reinicie o kernel** se detetar uma configuração desatualizada
3. **Execute novamente as células de diagnóstico** após quaisquer alterações
4. **Verifique se os nomes dos modelos** correspondem aos que estão carregados
5. **Verifique se a porta do ponto final** corresponde ao estado do serviço

---

## Referência Rápida: Aliases de Modelos

### Modelos Comuns

| Alias | Tamanho | Ideal Para | RAM/VRAM | Variantes |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Conversa geral, sumarização | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Geração de código, refatoração | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Tarefas gerais, eficiente | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rápido, poucos recursos | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Classificação, recursos mínimos | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Nomes das Variantes

- **Nome base** (por exemplo, `phi-4-mini`): Seleciona automaticamente a melhor variante para o seu hardware
- **`-cpu`**: Otimizado para CPU, funciona em qualquer sistema
- **`-cuda-gpu`**: Otimizado para GPU NVIDIA, requer 8 GB ou mais de VRAM
- **`-npu`**: Otimizado para NPU Qualcomm, requer controladores de NPU

**Recomendação:** Utilize os nomes base (sem sufixo) e deixe o Foundry Local selecionar automaticamente a melhor variante.

---

## Indicadores de Sucesso

A configuração está pronta quando vir:

✅ `foundry server status` apresenta "running"
✅ `foundry model list` apresenta os modelos necessários
✅ O serviço está acessível no ponto final correto
✅ A verificação de estado devolve 200 OK
✅ As células de diagnóstico do caderno são aprovadas
✅ Não existem erros de ligação nos resultados

---

## Obter Ajuda

### Documentação
- **Repositório Principal**: https://github.com/microsoft/Foundry-Local
- **SDK do Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referência da CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Resolução de Problemas**: Consulte `troubleshooting.md` neste diretório

### Problemas no GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Última atualização:** 8 de outubro de 2025
**Versão:** Cadernos do Workshop 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->