# Cadernos do Workshop

> **Cadernos Jupyter interativos para aprendizagem prática de IA de periferia**
>
> Tutoriais progressivos e ao seu ritmo que vão desde conclusões básicas de conversas até sistemas multiagente avançados, utilizando o Microsoft Foundry Local e modelos de linguagem pequenos.

---

## 📖 Introdução

Bem-vindo à coleção de **Cadernos do Workshop de IA de Periferia para Principiantes** . Estes cadernos Jupyter interativos proporcionam uma experiência de aprendizagem prática, na qual escreverá, executará e experimentará código de IA de periferia em tempo real.

### Porquê utilizar cadernos Jupyter?

Ao contrário dos tutoriais tradicionais, estes cadernos oferecem:

- **Aprendizagem interativa**: Execute células de código e veja resultados imediatos
- **Experimentação**: Modifique parâmetros e observe as alterações em tempo real
- **Documentação**: Explicações em linha e células Markdown orientam-no através dos conceitos
- **Reprodutibilidade**: Exemplos funcionais completos que pode consultar e reutilizar
- **Visualização**: Consulte métricas de desempenho, incorporações e resultados em linha

### O que torna estes cadernos especiais?

Cada caderno foi concebido de acordo com **as melhores práticas prontas para produção**:

✅ **Tratamento abrangente de erros** - Degradação controlada e mensagens de erro informativas  
✅ **Indicações de tipo e documentação** - Assinaturas de funções e docstrings claras  
✅ **Monitorização do desempenho** - Acompanhamento da utilização de tokens e medição da latência  
✅ **Conceção modular** - Padrões reutilizáveis que pode adaptar aos seus projetos  
✅ **Complexidade progressiva** - Desenvolve sistematicamente os conhecimentos das sessões anteriores

---

## 🎯 Objetivos de aprendizagem

### Competências essenciais que irá desenvolver

Ao trabalhar com estes cadernos, irá dominar:

1. **Gestão de serviços de IA locais**
   - Configurar e gerir serviços do Microsoft Foundry Local
   - Selecionar e carregar modelos adequados ao seu hardware
   - Monitorizar a utilização de recursos e otimizar o desempenho
   - Gerir a deteção de serviços e a verificação do estado

2. **Desenvolvimento de aplicações de IA**
   - Implementar localmente conclusões de conversas compatíveis com a OpenAI
   - Criar interfaces de transmissão em fluxo para melhorar a experiência do utilizador
   - Conceber prompts eficazes para modelos de linguagem pequenos
   - Integrar modelos locais em aplicações

3. **Geração aumentada por recuperação (RAG)**
   - Criar pesquisa semântica com incorporações vetoriais
   - Fundamentar respostas dos LLM em documentos específicos do domínio
   - Avaliar a qualidade da RAG com métricas RAGAS
   - Passar do protótipo à produção

4. **Otimização do desempenho**
   - Avaliar sistematicamente vários modelos
   - Medir a latência, o débito e o tempo até ao primeiro token
   - Comparar modelos de linguagem pequenos com modelos de linguagem grandes
   - Selecionar os modelos ideais com base no desempenho/e nos compromissos de qualidade

5. **Orquestração multiagente**
   - Conceber agentes especializados para diferentes tarefas
   - Implementar memória dos agentes e gestão do contexto
   - Coordenar vários agentes em fluxos de trabalho complexos
   - Criar padrões de coordenação para a colaboração entre agentes

6. **Encaminhamento inteligente de modelos**
   - Implementar deteção de intenções e correspondência de padrões
   - Encaminhar automaticamente as consultas para os modelos adequados
   - Criar pipelines com várias etapas (planear → executar → aperfeiçoar)
   - Conceber arquiteturas escaláveis de modelos como ferramentas

---

## 🎓 Resultados de aprendizagem

### O que irá criar

| Caderno | Resultado | Competências demonstradas | Dificuldade |
|----------|-------------|---------------------|------------|
| **Sessão 01** | Aplicação de conversação com transmissão em fluxo | Configuração do serviço, conclusões básicas, experiência de utilização da transmissão em fluxo | ⭐ Principiante |
| **Sessão 02 (RAG)** | Pipeline RAG com avaliação | Incorporações, pesquisa semântica, métricas de qualidade | ⭐⭐ Intermédio |
| **Sessão 02 (Avaliação)** | Avaliador da qualidade da RAG | Métricas RAGAS, avaliação sistemática | ⭐⭐ Intermédio |
| **Sessão 03** | Avaliação comparativa de vários modelos | Medição do desempenho, comparação de modelos | ⭐⭐ Intermédio |
| **Sessão 04** | Comparador de SLM e LLM | Análise de compromissos, estratégias de otimização | ⭐⭐⭐ Avançado |
| **Sessão 05** | Orquestrador multiagente | Conceção de agentes, memória, coordenação | ⭐⭐⭐ Avançado |
| **Sessão 06 (Encaminhador)** | Sistema de encaminhamento inteligente | Deteção de intenções, seleção de modelos | ⭐⭐⭐ Avançado |
| **Sessão 06 (Pipeline)** | Pipeline com várias etapas | Planear/executar/aperfeiçoar fluxos de trabalho | ⭐⭐⭐ Avançado |

### Progressão de competências

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Programa do workshop

### 🚀 Workshop de meio dia (3,5 horas)

**Ideal para: sessões de formação de equipas, hackathons, workshops em conferências**

| Hora | Duração | Sessão | Tópicos | Atividades |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Configuração e introdução | Configuração do ambiente, instalação do Foundry Local | Instalar dependências, verificar a configuração |
| **0:30** | 30 min | Sessão 01 | Conclusões básicas de conversas, transmissão em fluxo | Executar o caderno, modificar prompts |
| **1:00** | 45 min | Sessão 02 | Pipeline RAG, incorporações, avaliação | Criar um sistema RAG, testar consultas |
| **1:45** | 15 min | Pausa | ☕ Café e perguntas | — |
| **2:00** | 30 min | Sessão 03 | Avaliação comparativa de vários modelos | Comparar 3 ou mais modelos |
| **2:30** | 30 min | Sessão 04 | Compromissos entre SLM e LLM | Analisar o desempenho/e a qualidade |
| **3:00** | 30 min | Sessões 05-06 | Sistemas multiagente e encaminhamento | Explorar padrões avançados |

**Resultado**: Os participantes saem com 6 aplicações de IA de periferia funcionais e padrões de código prontos para produção.

---

### 🎓 Workshop de dia inteiro (6 horas)

**Ideal para: formação aprofundada, cursos intensivos, cursos universitários**

| Hora | Duração | Sessão | Tópicos | Atividades |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Configuração e teoria | Configuração do ambiente, fundamentos da IA de periferia | Instalar, verificar, debater casos de utilização |
| **0:45** | 45 min | Sessão 01 | Análise aprofundada das conclusões de conversas | Implementar conversação básica e em transmissão em fluxo |
| **1:30** | 30 min | Pausa | ☕ Café e convívio | — |
| **2:00** | 60 min | Sessão 02 (Ambas) | Pipeline RAG e avaliação RAGAS | Criar um sistema RAG completo |
| **3:00** | 30 min | Laboratório prático 1 | RAG personalizada para o seu domínio | Aplicar aos seus próprios documentos |
| **3:30** | 30 min | Almoço | 🍽️ | — |
| **4:00** | 45 min | Sessão 03 | Metodologia de avaliação comparativa | Comparação sistemática de modelos |
| **4:45** | 45 min | Sessão 04 | Estratégias de otimização | Análise de SLM e LLM |
| **5:30** | 60 min | Sessões 05-06 | Orquestração avançada | Sistemas multiagente, encaminhamento |
| **6:30** | 30 min | Laboratório prático 2 | Criar um sistema de agentes personalizado | Conceber o seu próprio orquestrador |

**Resultado**: Compreensão aprofundada dos padrões de IA de periferia e 2 projetos personalizados.

---

### 📚 Aprendizagem ao seu ritmo (2 semanas)

**Ideal para: aprendentes individuais, cursos online, estudo autónomo**

#### Semana 1: Fundamentos (6 horas)

| Dia | Foco | Duração | Cadernos | Trabalho de casa |
|-----|-------|----------|-----------|----------|
| **Segunda-feira** | Configuração e conceitos básicos | 1,5 horas | Sessão 01 | Modificar prompts, testar a transmissão em fluxo |
| **Quarta-feira** | Fundamentos da RAG | 2 horas | Sessão 02 (ambas) | Adicionar os seus próprios documentos |
| **Sexta-feira** | Avaliação comparativa | 1,5 horas | Sessão 03 | Comparar modelos adicionais |
| **Sábado** | Revisão e prática | 1 hora | Toda a semana 1 | Concluir exercícios, depurar |

#### Semana 2: Avançado (5 horas)

| Dia | Foco | Duração | Cadernos | Trabalho de casa |
|-----|-------|----------|-----------|----------|
| **Segunda-feira** | Otimização | 1,5 horas | Sessão 04 | Documentar os compromissos |
| **Quarta-feira** | Sistemas multiagente | 2 horas | Sessão 05 | Conceber agentes personalizados |
| **Sexta-feira** | Encaminhamento inteligente | 1,5 horas | Sessão 06 (ambos) | Criar lógica de encaminhamento |
| **Sábado** | Projeto final | 2 horas | Integração | Combinar vários padrões |

**Resultado**: Domínio dos padrões de IA de periferia e projeto para o portefólio.

---

## 📔 Descrições dos cadernos

### 📘 Sessão 01: Configuração inicial da conversação
**Ficheiro**: `session01_chat_bootstrap.ipynb`  
**Duração**: 20-30 minutos  
**Pré-requisitos**: Nenhum  
**Dificuldade**: ⭐ Principiante

**O que irá aprender**:
- Instalar e configurar o SDK do Foundry Local para Python
- Utilizar `FoundryLocalManager` para a deteção automática do serviço
- Implementar conclusões básicas de conversas com uma API compatível com a OpenAI
- Criar respostas em transmissão em fluxo para melhorar a experiência do utilizador
- Gerir erros e indisponibilidade do serviço de forma controlada

**Conceitos-chave**: Gestão de serviços, conclusões de conversas, transmissão em fluxo, tratamento de erros

**O que irá criar**: Aplicação de conversação interativa com suporte para transmissão em fluxo

---

### 📗 Sessão 02: Pipeline RAG
**Ficheiro**: `session02_rag_pipeline.ipynb`  
**Duração**: 30-45 minutos  
**Pré-requisitos**: Sessão 01  
**Dificuldade**: ⭐⭐ Intermédio

**O que irá aprender**:
- Implementar geração aumentada por recuperação (RAG) padrão
- Criar incorporações vetoriais com sentence-transformers
- Criar pesquisa semântica com similaridade do cosseno
- Fundamentar respostas dos LLM em documentos do domínio
- Gerir dependências opcionais com verificações de importação

**Conceitos-chave**: Arquitetura RAG, incorporações, pesquisa semântica, similaridade vetorial

**O que irá criar**: Sistema de perguntas e respostas fundamentado em documentos

---

### 📗 Sessão 02: Avaliação RAG com RAGAS
**Ficheiro**: `session02_rag_eval_ragas.ipynb`  
**Duração**: 30-45 minutos  
**Pré-requisitos**: Sessão 02: Pipeline RAG  
**Dificuldade**: ⭐⭐ Intermédio

**O que irá aprender**:
- Avaliar a qualidade da RAG com métricas padrão do setor
- Medir a relevância do contexto e das respostas, bem como a fidelidade
- Utilizar a framework RAGAS para uma avaliação sistemática
- Identificar e corrigir problemas de qualidade da RAG
- Criar conjuntos de dados de avaliação para o seu domínio

**Conceitos-chave**: Avaliação RAG, métricas RAGAS, medição da qualidade, testes sistemáticos

**O que irá criar**: Framework de avaliação da qualidade da RAG

---

### 📙 Sessão 03: Avaliar comparativamente modelos OSS
**Ficheiro**: `session03_benchmark_oss_models.ipynb`  
**Duração**: 30-45 minutos  
**Pré-requisitos**: Sessão 01  
**Dificuldade**: ⭐⭐ Intermédio

**O que irá aprender**:
- Avaliar sistematicamente vários modelos
- Medir a latência, o débito e o tempo até ao primeiro token
- Implementar degradação controlada em caso de falha dos modelos
- Comparar o desempenho entre famílias de modelos
- Visualizar e analisar resultados de avaliações comparativas

**Conceitos-chave**: Avaliação comparativa do desempenho, medição da latência, comparação de modelos, análise estatística

**O que irá criar**: Conjunto de ferramentas para avaliação comparativa de vários modelos

---

### 📙 Sessão 04: Comparação de modelos (SLM vs LLM)
**Ficheiro**: `session04_model_compare.ipynb`  
**Duração**: 30-45 minutos  
**Pré-requisitos**: Sessões 01, 03  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que irá aprender**:
- Comparar modelos de linguagem pequenos com modelos de linguagem grandes
- Analisar os compromissos entre desempenho e qualidade
- Medir métricas de adequação a dispositivos de periferia
- Selecionar os modelos ideais tendo em conta as restrições de implementação
- Documentar os critérios de decisão para a seleção de modelos

**Conceitos-chave**: Seleção de modelos, análise de compromissos, estratégias de otimização, planeamento da implementação

**O que irá criar**: Framework de comparação entre SLM e LLM

---

### 📕 Sessão 05: Orquestrador multiagente
**Ficheiro**: `session05_agents_orchestrator.ipynb`  
**Duração**: 45-60 minutos  
**Pré-requisitos**: Sessões 01-02  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que irá aprender**:
- Conceber agentes especializados para diferentes tarefas
- Implementar memória dos agentes e gestão do contexto
- Criar padrões de coordenação para a colaboração entre agentes
- Gerir a comunicação e a transferência de tarefas entre agentes
- Monitorizar o desempenho de sistemas multiagente

**Conceitos-chave**: Arquitetura de agentes, padrões de coordenação, gestão da memória, orquestração de agentes

**O que irá criar**: Sistema multiagente com coordenador e agentes especializados

---

### 📕 Sessão 06: Encaminhador de modelos
**Ficheiro**: `session06_models_router.ipynb`  
**Duração**: 30-45 minutos  
**Pré-requisitos**: Sessões 01, 03  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que irá aprender**:
- Implementar deteção de intenções e correspondência de padrões
- Criar encaminhamento de modelos baseado em palavras-chave
- Encaminhar automaticamente as consultas para os modelos adequados
- Configurar registos de vários modelos
- Monitorizar decisões de encaminhamento e desempenho

**Conceitos-chave**: Deteção de intenções, encaminhamento de modelos, correspondência de padrões, seleção inteligente

**O que irá criar**: Sistema inteligente de encaminhamento de modelos

---

### 📕 Sessão 06: Pipeline com várias etapas
**Ficheiro**: `session06_models_pipeline.ipynb`  
**Duração**: 30-45 minutos  
**Pré-requisitos**: Sessões 01 e 06: Encaminhador  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que irá aprender**:
- Criar pipelines de IA com várias etapas (planear → executar → aperfeiçoar)
- Integrar o encaminhador para uma seleção inteligente de modelos
- Implementar o tratamento e a recuperação de erros do pipeline
- Monitorizar o desempenho e as etapas do pipeline
- Conceber arquiteturas escaláveis de modelos como ferramentas

**Conceitos-chave**: Arquitetura de pipelines, processamento em várias etapas, recuperação de erros, padrões de escalabilidade

**O que irá criar**: Pipeline inteligente com várias etapas e encaminhamento

---

## 🚀 Começar

### Pré-requisitos

**Requisitos do sistema**:
- **SO**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **RAM**: 8 GB no mínimo, 16 GB+ recomendado
- **Armazenamento**: 10 GB+ de espaço livre para modelos
- **Hardware**: CPU com AVX2; GPU (CUDA, Qualcomm NPU) opcional

**Requisitos de software**:
- **Python 3.11+** com pip
- **Jupyter Notebook** ou **VS Code** com a extensão Jupyter
- **Microsoft Foundry Local** instalado e configurado
- **Git** (para clonar o repositório)

### Passos de instalação

#### 1. Instalar o Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificar a instalação**:
```bash
foundry --version
```

#### 2. Configurar o ambiente Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Iniciar o Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Iniciar o Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Verificação rápida

Execute isto numa célula Python para verificar a configuração:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Resultado esperado**: Uma resposta de saudação do modelo local.

---

## 📝 Boas práticas para o workshop

### Para formadores

**Antes do workshop**:
- ✅ Envie as instruções de instalação com 1 semana de antecedência
- ✅ Teste todos os notebooks no hardware de destino
- ✅ Prepare um guia de resolução de problemas para questões comuns
- ✅ Tenha modelos de reserva preparados (phi-3.5-mini se o phi-4-mini não funcionar)
- ✅ Crie um canal de chat partilhado para perguntas

**Durante o workshop**:
- ✅ Comece com uma verificação rápida do ambiente (5 minutos)
- ✅ Partilhe imediatamente recursos de resolução de problemas
- ✅ Incentive a experimentação e as modificações
- ✅ Planeie estrategicamente as pausas (após cada 2 sessões)
- ✅ Disponibilize assistentes de ensino para apoio individual

**Após o workshop**:
- ✅ Partilhe os notebooks funcionais completos e as soluções
- ✅ Forneça ligações para recursos adicionais
- ✅ Crie um inquérito de feedback para melhorar
- ✅ Disponibilize horas de atendimento para perguntas posteriores

### Para participantes

**Tire o máximo partido da aprendizagem**:
- ✅ Conclua a configuração antes do início do workshop
- ✅ Execute cada célula de código (não se limite a ler)
- ✅ Experimente diferentes parâmetros e instruções
- ✅ Tome notas sobre ideias e aspetos a ter em conta
- ✅ Faça perguntas quando ficar bloqueado (é provável que outras pessoas tenham a mesma pergunta)

**Erros comuns a evitar**:
- ❌ Saltar a ordem de execução das células (execute-as sequencialmente)
- ❌ Não ler atentamente as mensagens de erro
- ❌ Avançar à pressa sem compreender
- ❌ Ignorar as explicações em Markdown
- ❌ Não guardar os notebooks modificados

**Sugestões para depuração**:
1. **Serviço não está em execução**: Verifique `foundry server status`
2. **Erros de importação**: Confirme que o ambiente virtual está ativado
3. **Modelo não encontrado**: Execute `foundry model list` para listar os modelos carregados
4. **Desempenho lento**: Verifique a utilização da RAM e feche outras aplicações
5. **Resultados inesperados**: Reinicie o kernel e execute todas as células desde o início

---

## 🔗 Recursos adicionais

### Materiais do workshop

- **[Guia principal do workshop](../Readme.md)** - Visão geral, objetivos de aprendizagem, resultados profissionais
- **[Exemplos de Python](../../../../Workshop/samples)** - Scripts Python correspondentes a cada sessão
- **[Guias das sessões](../../../../Workshop)** - Guias detalhados em Markdown (Session01-06)
- **[Scripts](../../../../Workshop/scripts)** - Utilitários de validação e teste
- **[Resolução de problemas](./TROUBLESHOOTING.md)** - Problemas comuns e soluções
- **[Início rápido](./quickstart.md)** - Guia rápido para começar

### Documentação

- **[Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Documentação oficial da Microsoft
- **[SDK Python da OpenAI](https://github.com/openai/openai-python)** - Referência do SDK da OpenAI
- **[Sentence Transformers](https://www.sbert.net/)** - Documentação dos modelos de incorporação
- **[Framework RAGAS](https://docs.ragas.io/)** - Métricas de avaliação de RAG

### Comunidade

- **[Debates no GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Faça perguntas, partilhe projetos
- **[Discord do Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Apoio da comunidade em tempo real
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Perguntas e respostas técnicas

---

## 🎯 Recomendações de percursos de aprendizagem

### Percurso para principiantes (Comece aqui)

1. **Sessão 01** - Configuração inicial do chat
2. **Sessão 02** - Pipeline RAG
3. **Sessão 03** - Comparação de modelos

**Duração**: ~2 horas | **Foco**: Padrões fundamentais

---

### Percurso intermédio

1. Conclua o percurso para principiantes
2. **Sessão 02** - Avaliação de RAG
3. **Sessão 04** - Comparação de modelos

**Duração**: ~4 horas | **Foco**: Qualidade e otimização

---

### Percurso avançado (Workshop completo)

1. Conclua o percurso intermédio
2. **Sessão 05** - Orquestrador multiagente
3. **Sessão 06** - Encaminhador de modelos
4. **Sessão 06** - Pipeline com vários passos

**Duração**: ~6 horas | **Foco**: Padrões para produção

---

### Percurso de projeto personalizado

1. Conclua o percurso para principiantes (Sessões 01-03)
2. Escolha UMA sessão avançada de acordo com o seu objetivo:
   - **Criar uma aplicação RAG?** → Avaliação da Sessão 02
   - **Otimizar o desempenho?** → Comparação da Sessão 04
   - **Fluxos de trabalho complexos?** → Orquestrador da Sessão 05
   - **Arquitetura escalável?** → Encaminhador + Pipeline da Sessão 06

**Duração**: ~3 horas | **Foco**: Competências específicas do projeto

---

## 📊 Indicadores de sucesso

Acompanhe o seu progresso através destes marcos:

- [ ] **Configuração concluída** - Foundry Local em execução, todas as dependências instaladas
- [ ] **Primeiro chat** - Sessão 01 concluída, chat em streaming funcional
- [ ] **RAG criado** - Sessão 02 concluída, sistema de perguntas e respostas sobre documentos funcional
- [ ] **Modelos avaliados** - Sessão 03 concluída, dados de desempenho recolhidos
- [ ] **Compromissos analisados** - Sessão 04 concluída, critérios de seleção de modelos documentados
- [ ] **Agentes orquestrados** - Sessão 05 concluída, sistema multiagente funcional
- [ ] **Encaminhamento implementado** - Sessão 06 concluída, seleção inteligente de modelos funcional
- [ ] **Projeto personalizado** - Aplicou os padrões do workshop ao seu próprio caso de utilização

---

## 🤝 Contribuições

Encontrou um problema ou tem uma sugestão? As contribuições são bem-vindas!

- **Comunicar problemas**: [Problemas do GitHub](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Sugerir melhorias**: [Debates no GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Submeter PRs**: Siga as [Diretrizes de contribuição](../../AGENTS.md)

---

## 📄 Licença

Este workshop faz parte do repositório [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) e está licenciado ao abrigo da [Licença MIT](../../../../LICENSE).

---

**Preparado para criar aplicações Edge AI prontas para produção?**  
**Comece pela [Sessão 01: Configuração inicial do chat](./session01_chat_bootstrap.ipynb) →**

---

*Última atualização: 8 de outubro de 2025 | Versão do workshop: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->