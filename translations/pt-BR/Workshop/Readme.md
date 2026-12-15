# EdgeAI para iniciantes - Workshop

> **Trilha de aprendizado prático para criar aplicações de IA de borda prontas para produção**
>
> Domine a implantação local de IA com o Microsoft Foundry Local, da primeira conclusão de chat à orquestração multiagente, em 6 sessões progressivas.

---

## 🎯 Introdução

Boas-vindas ao **Workshop EdgeAI para iniciantes** - seu guia prático para criar aplicações inteligentes que rodam inteiramente em hardware local. Este workshop transforma conceitos teóricos de IA de borda em habilidades práticas por meio de exercícios de dificuldade progressiva com o Microsoft Foundry Local e modelos de linguagem pequenos (SLMs).

### Por que este workshop?

**A revolução da IA de borda chegou**

Organizações de todo o mundo estão migrando da IA dependente da nuvem para a computação de borda por três motivos fundamentais:

1. **Privacidade e conformidade** - Processe dados sensíveis localmente, sem transmiti-los para a nuvem (HIPAA, GDPR, regulamentações financeiras)
2. **Desempenho** - Elimine a latência de rede (50 a 500 ms localmente contra 500 a 2.000 ms no percurso de ida e volta à nuvem)
3. **Controle de custos** - Elimine os custos de API por token e escale sem despesas com a nuvem

**Mas a IA de borda é diferente**

Executar IA em infraestrutura local exige novas habilidades:
- Seleção e otimização de modelos para recursos limitados
- Gerenciamento de serviços locais e aceleração por hardware
- Engenharia de prompts para modelos menores
- Padrões de implantação em produção para dispositivos de borda

**Este workshop desenvolve essas habilidades**

Ao longo de seis sessões direcionadas, você avançará de um exemplo básico de chat local para comparação de modelos, recuperação de informações e padrões multiagente. Escolha exercícios opcionais de acordo com sua configuração e o tempo disponível.

---

## 📚 Objetivos de aprendizado

Ao concluir este workshop, você será capaz de:

### Competências essenciais
1. **Implantar e gerenciar serviços locais de IA**
   - Instalar e configurar o Microsoft Foundry Local
   - Selecionar modelos adequados para implantação na borda
   - Gerenciar o ciclo de vida dos modelos (download, carregamento, cache)
   - Monitorar o uso de recursos e otimizar o desempenho

2. **Criar aplicações com IA**
   - Implementar conclusões de chat compatíveis com OpenAI localmente
   - Criar prompts eficazes para modelos de linguagem pequenos
   - Lidar com respostas em streaming para melhorar a experiência do usuário
   - Integrar modelos locais a aplicações existentes

3. **Criar sistemas RAG (geração aumentada por recuperação) funcionais**
   - Criar busca semântica com embeddings
   - Fundamentar respostas de LLMs em conhecimento específico do domínio
   - Avaliar a qualidade do RAG com métricas padrão do setor
   - Escalar do protótipo à produção

4. **Otimizar o desempenho dos modelos**
   - Comparar o desempenho de vários modelos para seu caso de uso
   - Medir latência, taxa de processamento e tempo até o primeiro token
   - Selecionar os modelos ideais com base no equilíbrio entre velocidade/e qualidade
   - Comparar as vantagens e desvantagens de SLMs e LLMs em cenários reais

5. **Orquestrar sistemas multiagente**
   - Projetar agentes especializados para diferentes tarefas
   - Implementar o gerenciamento de memória e contexto dos agentes
   - Coordenar agentes em fluxos de trabalho complexos
   - Encaminhar solicitações de forma inteligente entre vários modelos

6. **Implantar soluções prontas para produção**
   - Implementar tratamento de erros e lógica de novas tentativas
   - Monitorar o uso de tokens e os recursos do sistema
   - Criar arquiteturas escaláveis com padrões de modelos como ferramentas
   - Planejar caminhos de migração da borda para ambientes híbridos (borda + nuvem)

---

## 🎓 Resultados de aprendizado

### O que você vai criar

Ao final deste workshop, você terá criado:

| Sessão | Resultado | Habilidades demonstradas |
|---------|-------------|---------------------|
| **1** | Aplicação de chat com streaming | Configuração de serviço, conclusões básicas, experiência de streaming |
| **2** | Sistema RAG com avaliação | Embeddings, busca semântica, métricas de qualidade |
| **3** | Suíte de benchmarking de vários modelos | Medição de desempenho, comparação de modelos |
| **4** | Comparador de SLMs e LLMs | Análise de vantagens e desvantagens, estratégias de otimização |
| **5** | Orquestrador multiagente | Projeto de agentes, gerenciamento de memória, coordenação |
| **6** | Sistema de roteamento inteligente | Detecção de intenção, seleção de modelos, escalabilidade |

### Matriz de competências

| Nível de habilidade | Sessões 1-2 | Sessões 3-4 | Sessões 5-6 |
|-------------|-------------|-------------|-------------|
| **Iniciante** | ✅ Configuração e fundamentos | ⚠️ Desafiador | ❌ Avançado demais |
| **Intermediário** | ✅ Revisão rápida | ✅ Aprendizado principal | ⚠️ Objetivos desafiadores |
| **Avançado** | ✅ Progresso rápido | ✅ Aprimoramento | ✅ Padrões de produção |

### Habilidades para o mercado de trabalho

**Após este workshop, você estará preparado para:**

✅ **Criar aplicações que priorizam a privacidade**
- Aplicações de saúde que processam PHI/PII localmente
- Serviços financeiros com requisitos de conformidade
- Sistemas governamentais com necessidades de soberania de dados

✅ **Otimizar para ambientes de borda**
- Dispositivos IoT com recursos limitados
- Aplicações móveis que priorizam o uso offline
- Sistemas em tempo real de baixa latência

✅ **Projetar arquiteturas inteligentes**
- Sistemas multiagente para fluxos de trabalho complexos
- Implantações híbridas de borda e nuvem
- Infraestrutura de IA com custos otimizados

✅ **Liderar iniciativas de IA de borda**
- Avaliar a viabilidade da IA de borda em projetos
- Selecionar modelos e frameworks adequados
- Projetar soluções escaláveis de IA local

---

## 🗺️ Estrutura do workshop

### Visão geral das sessões (6 sessões × 30 minutos = 3 horas)

| Sessão | Tema | Foco | Duração |
|---------|-------|-------|----------|
| **1** | Primeiros passos com o Foundry Local | Instalação, validação, primeiras conclusões | 30 min |
| **2** | Criando soluções de IA com RAG | Engenharia de prompts, embeddings, avaliação | 30 min |
| **3** | Modelos de código aberto | Descoberta, benchmarking e seleção de modelos | 30 min |
| **4** | Modelos de ponta | SLM vs. LLM, otimização, frameworks | 30 min |
| **5** | Agentes com IA | Projeto de agentes, orquestração, memória | 30 min |
| **6** | Modelos como ferramentas | Estratégias de roteamento, encadeamento e escalabilidade | 30 min |

---

## 🚀 Início rápido

### Pré-requisitos

**Requisitos do sistema:**
- **Sistema operacional**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **RAM**: Mínimo de 8 GB, recomendado 16 GB ou mais
- **Armazenamento**: 10 GB ou mais de espaço livre para modelos
- **CPU**: Processador moderno com suporte a AVX2
- **GPU** (opcional): GPU compatível com CUDA ou NPU Qualcomm para aceleração

**Requisitos de software:**
- **Python 3.11+** ([Download](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Guia de instalação](#1-install-foundry-local))
- **Git** ([Download](https://git-scm.com/downloads))
- **Visual Studio Code** (recomendado) ([Download](https://code.visualstudio.com/))

### Configuração em 3 etapas

#### 1. Instale o Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifique a instalação:**
```bash
foundry --version
foundry server status
```

**Inicie o Foundry Local para este exemplo com uma porta explícita**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Verifique se está funcionando:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Como encontrar modelos disponíveis**
Para ver quais modelos estão disponíveis na sua instância do Foundry Local, consulte o endpoint de modelos:

```bash
# cmd/bash/powershell
foundry model list
```

Usando o endpoint web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Clone o repositório e instale as dependências

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Execute seu primeiro exemplo

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Sucesso!** Você deverá ver uma resposta em streaming sobre IA de borda.

---

## 📦 Recursos do workshop

### Exemplos em Python

Exemplos práticos e progressivos que demonstram cada conceito:

| Sessão | Exemplo | Descrição | Tempo de execução |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Chat básico e com streaming | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG com embeddings | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Avaliação da qualidade do RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Benchmarking de vários modelos | ~2-3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Comparação entre SLM e LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sistema multiagente | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Roteamento baseado em intenção | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline de várias etapas | ~60 s |

### Notebooks Jupyter

Exploração interativa com explicações e visualizações:

| Sessão | Notebook | Descrição | Dificuldade |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Fundamentos de chat e streaming | ⭐ Iniciante |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Criar sistema RAG | ⭐⭐ Intermediário |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Avaliar a qualidade do RAG | ⭐⭐ Intermediário |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Benchmarking de modelos | ⭐⭐ Intermediário |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Comparação de modelos | ⭐⭐ Intermediário |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orquestração de agentes | ⭐⭐⭐ Avançado |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Roteamento por intenção | ⭐⭐⭐ Avançado |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orquestração de pipeline | ⭐⭐⭐ Avançado |

### Documentação

Guias e referências abrangentes:

| Documento | Descrição | Quando usar |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Guia de configuração rápida | Ao começar do zero |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Guia de consulta rápida de comandos e API | Quando precisar de respostas rápidas |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Padrões e exemplos de SDK | Ao escrever código |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Guia de variáveis de ambiente | Ao configurar exemplos |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Problemas comuns e soluções | Ao depurar problemas |

---

## 🎓 Recomendações de trilhas de aprendizado

### Para iniciantes (3-4 horas)
1. ✅ Sessão 1: Primeiros passos (foco na configuração e no chat básico)
2. ✅ Sessão 2: Fundamentos de RAG (ignore a avaliação inicialmente)
3. ✅ Sessão 3: Benchmarking simples (apenas 2 modelos)
4. ⏭️ Pule as sessões 4-6 por enquanto
5. 🔄 Volte às sessões 4-6 depois de criar sua primeira aplicação

### Para desenvolvedores intermediários (3 horas)
1. ⚡ Sessão 1: Validação rápida da configuração
2. ✅ Sessão 2: Pipeline RAG completo com avaliação
3. ✅ Sessão 3: Suíte completa de benchmarking
4. ✅ Sessão 4: Otimização de modelos
5. ✅ Sessões 5-6: Foco em padrões de arquitetura

### Para profissionais avançados (2-3 horas)
1. ⚡ Sessões 1-3: Revisão e validação rápidas
2. ✅ Sessão 4: Aprofundamento em otimização
3. ✅ Sessão 5: Arquitetura multiagente
4. ✅ Sessão 6: Padrões de produção e escalabilidade
5. 🚀 Vá além: crie lógica de roteamento personalizada e implantações híbridas

---

## Pacote de sessões do workshop (Laboratórios direcionados de 30 minutos)

Se você estiver seguindo o formato condensado de 6 sessões do workshop, use estes guias específicos (cada um corresponde à documentação mais abrangente do módulo acima e a complementa):

| Sessão do workshop | Guia | Foco principal |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Instalação, validação, execução de phi e GPT-OSS-20B, aceleração |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Engenharia de prompts, padrões RAG, fundamentação em CSV e documentos, migração |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integração com Hugging Face, benchmarking, seleção de modelos |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs. LLM, WebGPU, RAG com Chainlit, aceleração com ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Funções dos agentes, memória, ferramentas, orquestração |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Roteamento, encadeamento, caminho de escalabilidade para o Azure |

Cada arquivo de sessão inclui: resumo, objetivos de aprendizagem, fluxo de demonstração de 30 minutos, projeto inicial, lista de verificação de validação, solução de problemas e referências ao SDK oficial do Foundry Local para Python.

### Scripts de exemplo

Instale as dependências do workshop (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Se estiver executando o serviço do Foundry Local em uma máquina ou VM (Windows) diferente do macOS, exporte o endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sessão | Script(s) | Descrição |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Inicialização do serviço e chat com streaming |
| 2 | `samples/session02/rag_pipeline.py` | RAG mínimo (embeddings em memória) |
|   | `samples/session02/rag_eval_ragas.py` | Avaliação de RAG com métricas ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Benchmark de latência e throughput de vários modelos |
| 4 | `samples/session04/model_compare.py` | Comparação entre SLM e LLM (latência e saída de exemplo) |
| 5 | `samples/session05/agents_orchestrator.py` | Pipeline de pesquisa com dois agentes → editorial |
| 6 | `samples/session06/models_router.py` | Demonstração de roteamento com base em intenção |
|   | `samples/session06/models_pipeline.py` | Plano de várias etapas/execução/cadeia de refinamento |

### Variáveis de ambiente (Comuns a todas as amostras)

| Variável | Finalidade | Exemplo |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Alias de modelo único padrão para amostras básicas | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM explícito versus modelo maior para comparação | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Lista separada por vírgulas de aliases para benchmark | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Repetições do benchmark por modelo | `3` |
| `BENCH_PROMPT` | Prompt usado no benchmark | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Modelo de embeddings sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Substituir a consulta de teste do pipeline RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Substituir a consulta do pipeline de agentes | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias do modelo para o agente de pesquisa | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias do modelo para o agente editor (podem ser diferentes) | `gpt-oss-20b` |
| `SHOW_USAGE` | Quando `1`, imprime o uso de tokens por conclusão | `1` |
| `RETRY_ON_FAIL` | Quando `1`, tenta novamente uma vez em caso de erros transitórios de chat | `1` |
| `RETRY_BACKOFF` | Segundos de espera antes de tentar novamente | `1.0` |

Se uma variável não estiver definida, os scripts recorrem a padrões razoáveis. Para demonstrações com um único modelo, normalmente você só precisa de `FOUNDRY_LOCAL_ALIAS`.

### Módulo utilitário

Agora todas as amostras compartilham um auxiliar `samples/workshop_utils.py` que fornece:

* Em cache `FoundryLocalManager` + criação do cliente OpenAI
* `chat_once()` auxiliar com nova tentativa opcional e impressão do uso
* Relatório simples de uso de tokens (ativar com `SHOW_USAGE=1`)

Isso reduz a duplicação e destaca as práticas recomendadas para uma orquestração eficiente de modelos locais.

## Aprimoramentos opcionais (Entre sessões)

| Tema | Aprimoramento | Sessões | Variável de ambiente / Alternância |
|-------|-------------|----------|--------------|
| Determinismo | Temperatura fixa + conjuntos de prompts estáveis | 1–6 | Definir `temperature=0`, `top_p=1` |
| Visibilidade do uso de tokens | Ensino consistente de custos/e eficiência | 1–6 | `SHOW_USAGE=1` |
| Streaming do primeiro token | Métrica de latência percebida | 1,3,4,6 | `BENCH_STREAM=1` (benchmark) |
| Resiliência a novas tentativas | Lida com inicializações a frio transitórias | Todas | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agentes com vários modelos | Especialização heterogênea por função | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Roteamento adaptativo | Heurísticas de intenção + custo | 6 | Estender o roteador com lógica de escalonamento |
| Memória vetorial | Recuperação semântica de longo prazo | 2,5,6 | Integrar FAISS/Índice de embeddings do Chroma |
| Exportação de rastreamento | Auditoria e avaliação | 2,5,6 | Acrescentar linhas JSON por etapa |
| Rubricas de qualidade | Acompanhamento qualitativo | 3–6 | Prompts de pontuação secundária |
| Testes básicos | Validação rápida antes do workshop | Todas | `python Workshop/tests/smoke.py` |

### Início rápido determinístico

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Espere contagens estáveis de tokens entre entradas idênticas repetidas.

### Avaliação de RAG (Sessão 2)

Use `rag_eval_ragas.py` para calcular a relevância da resposta, a fidelidade e a precisão do contexto em um pequeno conjunto de dados sintético:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Amplie fornecendo um arquivo JSONL maior de perguntas, contextos e respostas de referência e, em seguida, convertendo-o para um conjunto de dados do Hugging Face `Dataset`.

## Apêndice: precisão dos comandos CLI

O workshop usa deliberadamente apenas comandos CLI do Foundry Local estáveis / e documentados atualmente.

### Comandos estáveis mencionados

| Categoria | Comando | Finalidade |
|----------|---------|---------|
| Principal | `foundry --version` | Mostrar a versão instalada |
| Serviço | `foundry server start` | Iniciar o serviço local (se não for iniciado automaticamente) |
| Serviço | `foundry server status` | Mostrar o status do serviço |
| Modelos | `foundry model list` | Listar o catálogo / modelos disponíveis |
| Modelos | `foundry model download <alias>` | Baixar os pesos do modelo para o cache |
| Modelos | `foundry run <alias>` | Executar um modelo; a CLI o baixa se necessário |
| Modelos | `foundry model unload <alias>` | Descarregar um modelo da memória |
| Modelos | `foundry complete <model> "<prompt>"` | Enviar um prompt de execução única |
| Serviço | `foundry server stop` | Parar o servidor do Foundry Local |
| Cache | `foundry cache remove <alias>` | Remover um modelo do cache |
| Cache | `foundry cache list` | Listar modelos baixados (baixados) modelos |

### Padrão de prompt de execução única

Em vez de um subcomando `model chat` obsoleto, use:

```powershell
foundry complete <alias> "Your question here"
```

Isso executa um ciclo de resposta a um único prompt/e depois é encerrado.

### Padrões removidos / Padrões a evitar

| Obsoleto / Não documentado | Substituição / Orientação |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Use texto simples `foundry model list` |
| `foundry model list --cached` | Use `foundry cache list` |
| `foundry model stats <model>` | Use o script de benchmark em Python + ferramentas do sistema operacional (Gerenciador de Tarefas / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Benchmark e telemetria

- Latência, p95, tokens/seg: `samples/session03/benchmark_oss_models.py`
- Latência do primeiro token (streaming): defina `BENCH_STREAM=1`
- Uso de recursos: monitores do sistema operacional (Gerenciador de Tarefas, Monitor de Atividade, `nvidia-smi`).

À medida que novos comandos de telemetria da CLI se estabilizarem no projeto upstream, eles poderão ser incorporados com alterações mínimas nos arquivos Markdown das sessões.

### Proteção automatizada contra padrões obsoletos

Um linter automatizado impede a reintrodução de padrões obsoletos da CLI dentro de blocos de código cercados em arquivos Markdown:

Script: `Workshop/scripts/lint_markdown_cli.py`

Padrões obsoletos são bloqueados dentro de blocos de código cercados.

Substituições recomendadas:
| Obsoleto | Substituição |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Script de benchmark + ferramentas do sistema |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Execute localmente:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Ação do GitHub: `.github/workflows/markdown-cli-lint.yml` é executada em cada push e PR.

Hook pre-commit opcional:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabela rápida de migração da CLI para o SDK

| Tarefa | Comando CLI de uma linha | Equivalente no SDK (Python) Equivalente | Observações |
|------|---------------|-------------------------|-------|
| Executar um modelo uma vez (prompt) | `foundry complete qwen3-0.6b "Hello"` | Inicialize `FoundryLocalManager` com `Configuration`, use `manager.catalog.get_model("qwen3-0.6b")`, baixe/carregue-o, chame `manager.start_web_service()`e depois use `manager.urls[0] + "/v1"` | Padrão de serviço Web opcional e singleton do SDK 2.5.0 |
| Baixar (cache) modelo | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Resolver o modelo no catálogo do SDK |
| Listar catálogo | `foundry model list` | `# use manager for each alias or maintain known list` | A CLI agrega; atualmente, o SDK instancia cada alias individualmente |
| Listar modelos em cache | `foundry cache list` | Use a CLI do Foundry Local para inspecionar os modelos baixados | O SDK 2.5.0 gerencia modelos pelo catálogo |
| Obter URL do endpoint | (implícito) | `manager.urls[0] + "/v1"` | Requer a configuração do serviço Web opcional |
| Preparar um modelo | `foundry run <alias>` e depois o primeiro prompt | `chat_once(alias, messages=[...])` (utilitário) | Os utilitários lidam com o aquecimento inicial da latência de inicialização a frio |
| Medir latência | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (ou novo script exportador) | Prefira o script para obter métricas consistentes |
| Parar / descarregar modelo | `foundry model unload <alias>` | (Não disponível – reinicie o processo do serviço / processo) | Normalmente, não é necessário no fluxo do workshop |
| Recuperar o uso de tokens | (ver saída) | `resp.usage.total_tokens` | Fornecido se o backend retornar um objeto de uso |

## Exportação de benchmark para Markdown

Use o script `Workshop/scripts/export_benchmark_markdown.py` para executar um novo benchmark (com a mesma lógica de `samples/session03/benchmark_oss_models.py`) e gerar uma tabela Markdown compatível com o GitHub, além do JSON bruto.

### Exemplo

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Arquivos gerados:
| Arquivo | Conteúdo |
|------|----------|
| `benchmark_report.md` | Tabela Markdown + dicas de interpretação |
| `benchmark_report.json` | Matriz de métricas brutas (para comparar diferenças / acompanhar tendências) |

Defina `BENCH_STREAM=1` no ambiente para incluir a latência do primeiro token, se houver suporte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->