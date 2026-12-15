# EdgeAI para principiantes - Workshop

> **Percurso de aprendizagem prático para criar aplicações Edge AI prontas para produção**
>
> Domine a implementação local de IA com o Microsoft Foundry Local, desde a primeira conclusão de chat até à orquestração multiagente, em 6 sessões progressivas.

---

## 🎯 Introdução

Bem-vindo ao **Workshop EdgeAI para principiantes** - o seu guia prático e aplicado para criar aplicações inteligentes que são executadas inteiramente em hardware local. Este workshop transforma conceitos teóricos de Edge AI em competências do mundo real através de exercícios progressivamente mais desafiantes, usando o Microsoft Foundry Local e Small Language Models (SLMs).

### Porquê este workshop?

**A revolução da Edge AI já chegou**

Organizações de todo o mundo estão a passar de uma IA dependente da cloud para a computação de periferia por três motivos fundamentais:

1. **Privacidade e conformidade** - Processe dados sensíveis localmente, sem os transmitir para a cloud (HIPAA, RGPD, regulamentação financeira)
2. **Desempenho** - Elimine a latência da rede (50–500 ms localmente vs. 500–2000 ms de ida e volta pela cloud)
3. **Controlo de custos** - Elimine os custos de API por token e expanda sem despesas de cloud

**Mas a Edge AI é diferente**

Executar IA no local requer novas competências:
- Seleção e otimização de modelos tendo em conta as limitações dos recursos
- Gestão de serviços locais e aceleração por hardware
- Engenharia de prompts para modelos mais pequenos
- Padrões de implementação em produção para dispositivos de periferia

**Este workshop proporciona essas competências**

Ao longo de seis sessões focadas, irá passar de um exemplo básico de chat local para a comparação de modelos, a recuperação e os padrões multiagente. Escolha exercícios opcionais de acordo com a sua configuração e o tempo disponível.

---

## 📚 Objetivos de aprendizagem

Ao concluir este workshop, será capaz de:

### Competências fundamentais
1. **Implementar e gerir serviços de IA locais**
   - Instalar e configurar o Microsoft Foundry Local
   - Selecionar modelos adequados para implementação na periferia
   - Gerir o ciclo de vida dos modelos (transferir, carregar, colocar em cache)
   - Monitorizar a utilização de recursos e otimizar o desempenho

2. **Criar aplicações baseadas em IA**
   - Implementar localmente conclusões de chat compatíveis com OpenAI
   - Criar prompts eficazes para Small Language Models
   - Tratar respostas em fluxo para melhorar a experiência do utilizador
   - Integrar modelos locais em aplicações existentes

3. **Criar sistemas RAG (Geração aumentada por recuperação) (RAG)**
   - Criar pesquisa semântica com embeddings
   - Fundamentar respostas de LLM em conhecimentos específicos do domínio
   - Avaliar a qualidade de RAG com métricas padrão da indústria
   - Passar do protótipo à produção

4. **Otimizar o desempenho dos modelos**
   - Avaliar vários modelos para o seu caso de utilização
   - Medir a latência, o débito e o tempo até ao primeiro token
   - Selecionar modelos ideais com base na velocidade/e na qualidade
   - Comparar compromissos entre SLM e LLM em cenários reais

5. **Orquestrar sistemas multiagente**
   - Conceber agentes especializados para diferentes tarefas
   - Implementar memória dos agentes e gestão do contexto
   - Coordenar agentes em fluxos de trabalho complexos
   - Encaminhar pedidos de forma inteligente entre vários modelos

6. **Implementar soluções prontas para produção**
   - Implementar tratamento de erros e lógica de repetição
   - Monitorizar a utilização de tokens e os recursos do sistema
   - Criar arquiteturas escaláveis com padrões de modelos como ferramentas
   - Planear percursos de migração da periferia para soluções híbridas (periferia + cloud)

---

## 🎓 Resultados de aprendizagem

### O que irá criar

No final deste workshop, terá criado:

| Sessão | Resultado | Competências demonstradas |
|---------|-------------|---------------------|
| **1** | Aplicação de chat com fluxo de respostas | Configuração do serviço, conclusões básicas, experiência de utilização em fluxo |
| **2** | Sistema RAG com avaliação | Embeddings, pesquisa semântica, métricas de qualidade |
| **3** | Conjunto de avaliação multi-modelo | Medição de desempenho, comparação de modelos |
| **4** | Comparador de SLM e LLM | Análise de compromissos, estratégias de otimização |
| **5** | Orquestrador multiagente | Conceção de agentes, gestão de memória, coordenação |
| **6** | Sistema de encaminhamento inteligente | Deteção de intenções, seleção de modelos, escalabilidade |

### Matriz de competências

| Nível de competência | Sessões 1–2 | Sessões 3–4 | Sessões 5–6 |
|-------------|-------------|-------------|-------------|
| **Principiante** | ✅ Configuração e conceitos básicos | ⚠️ Desafiante | ❌ Demasiado avançado |
| **Intermédio** | ✅ Revisão rápida | ✅ Aprendizagem principal | ⚠️ Objetivos ambiciosos |
| **Avançado** | ✅ Percorrer rapidamente | ✅ Aperfeiçoamento | ✅ Padrões de produção |

### Competências prontas para a carreira

**Após este workshop, estará preparado para:**

✅ **Criar aplicações que privilegiam a privacidade**
- Aplicações de saúde que processam informações de saúde protegidas/informações de identificação pessoal localmente
- Serviços financeiros com requisitos de conformidade
- Sistemas governamentais que requerem soberania dos dados

✅ **Otimizar para ambientes de periferia**
- Dispositivos IoT com recursos limitados
- Aplicações móveis concebidas para funcionar offline
- Sistemas em tempo real com baixa latência

✅ **Conceber arquiteturas inteligentes**
- Sistemas multiagente para fluxos de trabalho complexos
- Implementações híbridas na periferia e na cloud
- Infraestrutura de IA com custos otimizados

✅ **Liderar iniciativas de Edge AI**
- Avaliar a viabilidade da Edge AI para projetos
- Selecionar modelos e frameworks adequados
- Arquitetar soluções de IA locais e escaláveis

---

## 🗺️ Estrutura do workshop

### Visão geral das sessões (6 sessões × 30 minutos = 3 horas)

| Sessão | Tema | Foco | Duração |
|---------|-------|-------|----------|
| **1** | Introdução ao Foundry Local | Instalação, validação, primeiras conclusões | 30 min |
| **2** | Criar soluções de IA com RAG | Engenharia de prompts, embeddings, avaliação | 30 min |
| **3** | Modelos de código aberto | Descoberta, avaliação comparativa e seleção de modelos | 30 min |
| **4** | Modelos de ponta | SLM vs. LLM, otimização, frameworks | 30 min |
| **5** | Agentes baseados em IA | Conceção de agentes, orquestração, memória | 30 min |
| **6** | Modelos como ferramentas | Encaminhamento, encadeamento, estratégias de escalabilidade | 30 min |

---

## 🚀 Início rápido

### Pré-requisitos

**Requisitos do sistema:**
- **Sistema operativo**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **RAM**: 8 GB no mínimo; recomenda-se 16 GB ou mais
- **Armazenamento**: 10 GB ou mais de espaço livre para os modelos
- **CPU**: Processador moderno com suporte para AVX2
- **GPU** (opcional): compatível com CUDA ou NPU Qualcomm para aceleração

**Requisitos de software:**
- **Python 3.11+** ([Transferir](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Guia de instalação](#1-install-foundry-local))
- **Git** ([Transferir](https://git-scm.com/downloads))
- **Visual Studio Code** (recomendado) ([Transferir](https://code.visualstudio.com/))

### Configuração em 3 passos

#### 1. Instalar o Foundry Local

**Windows:**
```powershell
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
foundry server status
```

**Inicie o Foundry Local para este exemplo com uma porta explícita**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Verificar se está a funcionar:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Localizar modelos disponíveis**
Para ver que modelos estão disponíveis na sua instância do Foundry Local, pode consultar o ponto final dos modelos:

```bash
# cmd/bash/powershell
foundry model list
```

Utilizar o ponto final Web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Clonar o repositório e instalar as dependências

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

#### 3. Executar o primeiro exemplo

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Sucesso!** Deverá ver uma resposta em fluxo sobre Edge AI.

---

## 📦 Recursos do workshop

### Exemplos em Python

Exemplos práticos progressivos que demonstram cada conceito:

| Sessão | Exemplo | Descrição | Tempo de execução |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Chat básico e em fluxo | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG com embeddings | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Avaliação da qualidade de RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Avaliação comparativa de vários modelos | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Comparação entre SLM e LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sistema multiagente | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Encaminhamento baseado em intenções | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline com várias etapas | ~60 s |

### Notebooks Jupyter

Exploração interativa com explicações e visualizações:

| Sessão | Notebook | Descrição | Dificuldade |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Conceitos básicos de chat e fluxo | ⭐ Principiante |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Criar um sistema RAG | ⭐⭐ Intermédio |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Avaliar a qualidade de RAG | ⭐⭐ Intermédio |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Avaliação comparativa de modelos | ⭐⭐ Intermédio |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Comparação de modelos | ⭐⭐ Intermédio |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orquestração de agentes | ⭐⭐⭐ Avançado |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Encaminhamento por intenções | ⭐⭐⭐ Avançado |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orquestração de pipelines | ⭐⭐⭐ Avançado |

### Documentação

Guias e referências abrangentes:

| Documento | Descrição | Utilizar quando |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Guia de configuração rápida | Começar do zero |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Folha de consulta rápida de comandos e API | Precisar de respostas rápidas |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Padrões e exemplos do SDK | Escrever código |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Guia das variáveis de ambiente | Configurar exemplos |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Problemas comuns e respetivas soluções | Resolver problemas |

---

## 🎓 Recomendações para o percurso de aprendizagem

### Para principiantes (3–4 horas)
1. ✅ Sessão 1: Introdução (focar-se na configuração e no chat básico)
2. ✅ Sessão 2: Conceitos básicos de RAG (ignorar inicialmente a avaliação)
3. ✅ Sessão 3: Avaliação comparativa simples (apenas 2 modelos)
4. ⏭️ Ignorar as sessões 4–6 por agora
5. 🔄 Voltar às sessões 4–6 depois de criar a primeira aplicação

### Para programadores intermédios (3 horas)
1. ⚡ Sessão 1: Validação rápida da configuração
2. ✅ Sessão 2: Pipeline RAG completo com avaliação
3. ✅ Sessão 3: Conjunto completo de avaliação comparativa
4. ✅ Sessão 4: Otimização de modelos
5. ✅ Sessões 5–6: Foco nos padrões de arquitetura

### Para profissionais avançados (2–3 horas)
1. ⚡ Sessões 1–3: Revisão e validação rápidas
2. ✅ Sessão 4: Análise aprofundada da otimização
3. ✅ Sessão 5: Arquitetura multiagente
4. ✅ Sessão 6: Padrões de produção e escalabilidade
5. 🚀 Ir mais longe: criar lógica de encaminhamento personalizada e implementações híbridas

---

## Pacote de sessões do workshop (Laboratórios focados de 30 minutos)

Se estiver a seguir o formato condensado do workshop de 6 sessões, utilize estes guias dedicados (cada um corresponde à documentação mais abrangente dos módulos acima e complementa-a):

| Sessão do workshop | Guia | Foco principal |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Instalar, validar, executar phi e GPT-OSS-20B, aceleração |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Engenharia de prompts, padrões RAG, fundamentação em CSV e documentos, migração |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integração com Hugging Face, avaliação comparativa, seleção de modelos |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs. LLM, WebGPU, RAG com Chainlit, aceleração ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Funções dos agentes, memória, ferramentas, orquestração |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Encaminhamento, encadeamento, percurso de escalabilidade para Azure |

Cada ficheiro de sessão inclui: resumo, objetivos de aprendizagem, fluxo de demonstração de 30 minutos, projeto inicial, lista de verificação de validação, resolução de problemas e referências ao SDK oficial Foundry Local para Python.

### Scripts de exemplo

Instalar as dependências do workshop (Windows):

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

Se executar o serviço Foundry Local numa máquina ou VM (Windows) diferente do macOS, exporte o endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sessão | Script(s) | Descrição |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Inicialização do serviço e chat em fluxo |
| 2 | `samples/session02/rag_pipeline.py` | RAG mínimo (incorporações em memória) |
|   | `samples/session02/rag_eval_ragas.py` | Avaliação de RAG com métricas ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Comparação de latência e débito entre vários modelos |
| 4 | `samples/session04/model_compare.py` | Comparação entre SLM e LLM (latência e exemplo de saída) |
| 5 | `samples/session05/agents_orchestrator.py` | Fluxo de pesquisa com dois agentes → edição |
| 6 | `samples/session06/models_router.py` | Demonstração de encaminhamento baseado na intenção |
|   | `samples/session06/models_pipeline.py` | Plano em várias etapas/executar/cadeia de aperfeiçoamento |

### Variáveis de ambiente (Comuns a todos os exemplos)

| Variável | Finalidade | Exemplo |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Alias predefinido de modelo único para exemplos básicos | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM explícito vs. modelo maior para comparação | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Lista de aliases separados por vírgulas para comparar | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Repetições da comparação de desempenho por modelo | `3` |
| `BENCH_PROMPT` | Pedido usado na comparação de desempenho | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Modelo de incorporação sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Substituir a consulta de teste para o fluxo RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Substituir a consulta para o fluxo de agentes | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias do modelo para o agente de pesquisa | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias do modelo para o agente editor (pode ser diferente) | `gpt-oss-20b` |
| `SHOW_USAGE` | Quando `1`, apresenta o uso de tokens por conclusão | `1` |
| `RETRY_ON_FAIL` | Quando `1`, tenta novamente uma vez em caso de erros transitórios de chat | `1` |
| `RETRY_BACKOFF` | Segundos a aguardar antes de tentar novamente | `1.0` |

Se uma variável não estiver definida, os scripts recorrem a valores predefinidos sensatos. Para demonstrações com um único modelo, normalmente só precisa de `FOUNDRY_LOCAL_ALIAS`.

### Módulo de utilitários

Todos os exemplos partilham agora um auxiliar `samples/workshop_utils.py` que fornece:

* Em cache `FoundryLocalManager` + criação do cliente OpenAI
* `chat_once()` auxiliar com opção de nova tentativa e apresentação do uso
* Relatórios simples do uso de tokens (ativar através de `SHOW_USAGE=1`)

Isto reduz a duplicação e destaca as melhores práticas para uma orquestração eficiente de modelos locais.

## Melhorias opcionais (transversais às sessões)

| Tema | Melhoria | Sessões | Variável de ambiente / Alternância |
|-------|-------------|----------|--------------|
| Determinismo | Temperatura fixa e conjuntos de pedidos estáveis | 1–6 | Definir `temperature=0`, `top_p=1` |
| Visibilidade do uso de tokens | Ensino consistente da relação custo-/eficiência | 1–6 | `SHOW_USAGE=1` |
| Primeiro token em fluxo | Métrica de latência percebida | 1,3,4,6 | `BENCH_STREAM=1` (comparação de desempenho) |
| Resiliência a novas tentativas | Lida com arranques a frio transitórios | Todas | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agentes com vários modelos | Especialização de funções heterogéneas | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Encaminhamento adaptativo | Heurísticas de intenção e custo | 6 | Alargar o router com lógica de escalonamento |
| Memória vetorial | Recuperação semântica a longo prazo | 2,5,6 | Integrar FAISS/Índice de incorporações Chroma |
| Exportação de rastos | Auditoria e avaliação | 2,5,6 | Acrescentar linhas JSON em cada etapa |
| Critérios de qualidade | Acompanhamento qualitativo | 3–6 | Pedidos de avaliação secundária |
| Testes de fumo | Validação rápida antes do workshop | Todas | `python Workshop/tests/smoke.py` |

### Início rápido determinístico

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Espere contagens de tokens estáveis entre entradas idênticas repetidas.

### Avaliação de RAG (Sessão 2)

Utilize `rag_eval_ragas.py` para calcular a relevância da resposta, a fidelidade e a precisão do contexto num pequeno conjunto de dados sintético:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Expanda fornecendo um ficheiro JSONL maior com perguntas, contextos e respostas de referência e, em seguida, converta-o num conjunto de dados Hugging Face `Dataset`.

## Apêndice sobre a precisão dos comandos da CLI

O workshop utiliza deliberadamente apenas comandos da CLI do Foundry Local / estáveis e atualmente documentados.

### Comandos estáveis referenciados

| Categoria | Comando | Finalidade |
|----------|---------|---------|
| Núcleo | `foundry --version` | Apresentar a versão instalada |
| Serviço | `foundry server start` | Iniciar o serviço local (se não arrancar automaticamente) |
| Serviço | `foundry server status` | Apresentar o estado do serviço |
| Modelos | `foundry model list` | Listar o catálogo / modelos disponíveis |
| Modelos | `foundry model download <alias>` | Transferir os pesos do modelo para a cache |
| Modelos | `foundry run <alias>` | Executar um modelo; a CLI transfere-o, se necessário |
| Modelos | `foundry model unload <alias>` | Descarregar um modelo da memória |
| Modelos | `foundry complete <model> "<prompt>"` | Enviar um pedido único |
| Serviço | `foundry server stop` | Parar o servidor Foundry Local |
| Cache | `foundry cache remove <alias>` | Remover um modelo em cache |
| Cache | `foundry cache list` | Listar os modelos em cache (transferidos) modelos |

### Padrão de pedido único

Em vez de um subcomando `model chat` obsoleto, utilize:

```powershell
foundry complete <alias> "Your question here"
```

Isto executa um ciclo único de pedido/e resposta e, em seguida, termina.

### Padrões removidos / a evitar

| Obsoleto / Não documentado | Substituição / Orientações |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Utilize texto simples `foundry model list` |
| `foundry model list --cached` | Utilize `foundry cache list` |
| `foundry model stats <model>` | Utilize o script Python de comparação de desempenho e as ferramentas do sistema operativo (Gestor de Tarefas / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Comparação de desempenho e telemetria

- Latência, p95, tokens/por segundo: `samples/session03/benchmark_oss_models.py`
- Latência até ao primeiro token (em fluxo): defina `BENCH_STREAM=1`
- Utilização de recursos: monitores do sistema operativo (Gestor de Tarefas, Monitor de Atividade, `nvidia-smi`).

À medida que os comandos de telemetria da CLI se estabilizarem a montante, poderão ser integrados com alterações mínimas aos ficheiros Markdown das sessões.

### Verificação automática de lint

Um verificador automático impede a reintrodução de padrões obsoletos da CLI em blocos de código delimitados nos ficheiros Markdown:

Script: `Workshop/scripts/lint_markdown_cli.py`

Os padrões obsoletos são bloqueados dentro dos blocos de código.

Substituições recomendadas:
| Obsoleto | Substituição |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Script de comparação de desempenho + ferramentas do sistema |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Execute localmente:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Ação do GitHub: `.github/workflows/markdown-cli-lint.yml` é executada em cada push e PR.

Hook opcional de pré-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabela de migração rápida da CLI para o SDK

| Tarefa | Comando único da CLI | SDK (Python) equivalente | Notas |
|------|---------------|-------------------------|-------|
| Executar um modelo uma vez (pedido) | `foundry complete qwen3-0.6b "Hello"` | Inicialize `FoundryLocalManager` com `Configuration`, utilize `manager.catalog.get_model("qwen3-0.6b")`, transfira/carregue-o, invoque `manager.start_web_service()`e, em seguida, utilize `manager.urls[0] + "/v1"` | Padrão singleton do SDK 2.5.0 e padrão opcional de serviço Web |
| Transferir (para a cache) modelo | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Obter o modelo do catálogo do SDK |
| Listar o catálogo | `foundry model list` | `# use manager for each alias or maintain known list` | A CLI agrega os resultados; no SDK, a instanciação é atualmente feita por alias |
| Listar modelos em cache | `foundry cache list` | Utilize a CLI do Foundry Local para inspecionar os modelos transferidos | O SDK 2.5.0 gere modelos através do catálogo |
| Obter o URL do endpoint | (implícito) | `manager.urls[0] + "/v1"` | Requer a configuração do serviço Web opcional |
| Pré-aquecer um modelo | `foundry run <alias>` e, em seguida, o primeiro pedido | `chat_once(alias, messages=[...])` (utilitário) | Os utilitários tratam do aquecimento inicial para reduzir a latência de arranque a frio |
| Medir a latência | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (ou um novo script de exportação) | Prefira um script para obter métricas consistentes |
| Parar / descarregar o modelo | `foundry model unload <alias>` | (Não disponibilizado – reiniciar o serviço / processo) | Normalmente, não é necessário no fluxo do workshop |
| Obter o uso de tokens | (ver a saída) | `resp.usage.total_tokens` | Disponível se o backend devolver um objeto de uso |

## Exportação Markdown da comparação de desempenho

Utilize o script `Workshop/scripts/export_benchmark_markdown.py` para executar uma nova comparação de desempenho (com a mesma lógica que `samples/session03/benchmark_oss_models.py`) e gerar uma tabela Markdown compatível com o GitHub, bem como JSON bruto.

### Exemplo

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Ficheiros gerados:
| Ficheiro | Conteúdo |
|------|----------|
| `benchmark_report.md` | Tabela Markdown + sugestões de interpretação |
| `benchmark_report.json` | Matriz de métricas brutas (para comparação de diferenças / acompanhamento de tendências) |

Defina `BENCH_STREAM=1` no ambiente para incluir a latência até ao primeiro token, se suportada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->