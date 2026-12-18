# EdgeAI para principiantes 


![Imagem da capa do curso](../../translated_images/pt-PT/cover.eb18d1b9605d754b.webp)

[![Contribuidores do GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Problemas do GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Pedidos de pull do GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![São bem-vindos os pedidos de pull](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Forks do GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Siga estes passos para começar a utilizar estes recursos:

1. **Criar um fork do repositório**: Clique em [![Forks do GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Clonar o repositório**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Junte-se ao Discord do Azure AI Foundry e conheça especialistas e outros programadores**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Suporte multilingue

#### Traduções mantidas com o [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Dinamarquês](../da/README.md) | [Neerlandês](../nl/README.md) | [Estónio](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Português (Brasil)](../pt-BR/README.md) | [Português (Portugal)](./README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente??**
>
> Este repositório inclui traduções em mais de 50 idiomas, o que aumenta significativamente o tamanho da transferência. Para clonar sem as traduções, utilize o sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Desta forma, obtém tudo o que precisa para concluir o curso, com uma transferência muito mais rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Se pretender outros idiomas, as traduções suportadas estão listadas [aqui](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introdução

Bem-vindo a **EdgeAI para principiantes** – a sua jornada abrangente pelo mundo transformador da Inteligência Artificial na periferia. Este curso estabelece a ligação entre as poderosas capacidades da IA e a sua implementação prática e real em dispositivos periféricos, permitindo-lhe aproveitar o potencial da IA diretamente onde os dados são gerados e as decisões têm de ser tomadas.

### O que irá aprender

Este curso leva-o dos conceitos fundamentais às implementações prontas para produção, abrangendo:
- **Modelos de linguagem pequenos (SLMs)** otimizados para implementação em dispositivos periféricos
- **Otimização com reconhecimento do hardware** em diversas plataformas
- **Inferência em tempo real** com capacidades de proteção da privacidade
- **Implementação em produção** estratégias para aplicações empresariais

### Porque é importante a EdgeAI

A IA na periferia representa uma mudança de paradigma que responde a desafios modernos fundamentais:
- **Privacidade e segurança**: Processe dados sensíveis localmente, sem os expor à cloud
- **Desempenho em tempo real**: Elimine a latência da rede em aplicações sensíveis ao tempo
- **Eficiência de custos**: Reduza os custos de largura de banda e de computação na cloud
- **Operações resilientes**: Mantenha a funcionalidade durante interrupções da rede
- **Conformidade regulamentar**: Cumpra os requisitos de soberania dos dados

### IA na periferia

A IA na periferia consiste em executar algoritmos de IA e modelos de linguagem localmente no hardware, perto do local onde os dados são gerados, sem depender de recursos na cloud para a inferência. Reduz a latência, reforça a privacidade e permite tomar decisões em tempo real.

### Princípios fundamentais:
- **Inferência no dispositivo**: Os modelos de IA são executados em dispositivos periféricos (telemóveis, routers, microcontroladores, PCs industriais)
- **Capacidade de funcionamento offline**: Funciona sem uma ligação permanente à Internet
- **Baixa latência**: Respostas imediatas, adequadas a sistemas em tempo real
- **Soberania dos dados**: Mantém os dados sensíveis localmente, melhorando a segurança e a conformidade

### Modelos de linguagem pequenos (SLMs)

SLMs como o Phi-4, o Mistral-7B e o Gemma são versões otimizadas de LLMs maiores, treinadas ou destiladas para oferecer:
- **Menor utilização de memória**: Utilização eficiente da memória limitada dos dispositivos periféricos
- **Menores necessidades de computação**: Otimização para o desempenho de CPU e GPU na periferia
- **Arranque mais rápido**: Inicialização rápida para aplicações reativas

Permitem tirar partido de poderosas capacidades de PLN, respeitando as limitações de:
- **Sistemas integrados**: Dispositivos IoT e controladores industriais
- **Dispositivos móveis**: Smartphones e tablets com capacidade de funcionamento offline
- **Dispositivos IoT**: Sensores e dispositivos inteligentes com recursos limitados
- **Servidores periféricos**: Unidades de processamento local com recursos de GPU limitados
- **Computadores pessoais**: Cenários de implementação em computadores de secretária e portáteis

## Módulos do curso e navegação

| Módulo | Tópico | Área de enfoque | Conteúdo principal | Nível | Duração |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introdução à EdgeAI](./introduction.md) | Fundamentos e contexto | Visão geral da EdgeAI • Aplicações industriais • Introdução aos SLMs • Objetivos de aprendizagem | Principiante | 1-2 h |
| [📚 01](../../Module01) | [Fundamentos da EdgeAI](./Module01/README.md) | Comparação entre IA na cloud e na periferia | Fundamentos da EdgeAI • Estudos de casos reais • Guia de implementação • Implementação na periferia | Principiante | 3-4 h |
| [🧠 02](../../Module02) | [Fundamentos dos modelos SLM](./Module02/README.md) | Famílias de modelos e arquitetura | Família Phi • Família Qwen • Família Gemma • BitNET • μModel • Phi-Silica | Principiante | 4-5 h |
| [🚀 03](../../Module03) | [Prática de implementação de SLMs](./Module03/README.md) | Implementação local e na cloud | Aprendizagem avançada • Ambiente local • Implementação na cloud | Intermédio | 4-5 h |
| [⚙️ 04](../../Module04) | [Kit de ferramentas de otimização de modelos](./Module04/README.md) | Otimização multiplataforma | Introdução • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Síntese do fluxo de trabalho | Intermédio | 5-6 h |
| [🔧 05](../../Module05) | [SLMOps em produção](./Module05/README.md) | Operações em produção | Introdução ao SLMOps • Destilação de modelos • Afinação • Implementação em produção | Avançado | 5-6 h |
| [🤖 06](../../Module06) | [Agentes de IA e chamada de funções](./Module06/README.md) | Estruturas de agentes e MCP | Introdução aos agentes • Chamada de funções • Model Context Protocol | Avançado | 4-5 h |
| [💻 07](../../Module07) | [Implementação em plataformas](./Module07/README.md) | Exemplos multiplataforma | AI Toolkit • Foundry Local • Desenvolvimento para Windows | Avançado | 3-4 h |
| [🏭 08](../../Module08) | [Kit de ferramentas do Foundry Local](./Module08/README.md) | Exemplos prontos para produção | Aplicações de exemplo (consulte os detalhes abaixo) | Especialista | Variável; consulte as estimativas de cada secção |

### 🏭 **Módulo 08: Aplicações de exemplo**

- [01: Início rápido de chat REST](./Module08/samples/01/README.md)
- [02: Integração do SDK do OpenAI](./Module08/samples/02/README.md)
- [03: Deteção e avaliação comparativa de modelos](./Module08/samples/03/README.md)
- [04: Aplicação RAG com Chainlit](./Module08/samples/04/README.md)
- [05: Orquestração multiagente](./Module08/samples/05/README.md)
- [06: Encaminhador de modelos como ferramentas](./Module08/samples/06/README.md)
- [07: Cliente de API direta](./Module08/samples/07/README.md)
- [08: Aplicação de chat para Windows 11](./Module08/samples/08/README.md)
- [09: Sistema multiagente avançado](./Module08/samples/09/README.md)
- [10: Estrutura Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Workshop: percurso de aprendizagem prático**

Materiais abrangentes para um workshop prático, com implementações prontas para produção:

- **[Guia do workshop](./Workshop/Readme.md)** - Objetivos de aprendizagem, resultados e navegação pelos recursos completos
- **Exemplos em Python** (6 sessões) - Atualizados com boas práticas, tratamento de erros e documentação abrangente
- **Notebooks Jupyter** (8 interativos) - Tutoriais passo a passo com avaliações comparativas e monitorização do desempenho
- **Guias das sessões** - Guias detalhados em Markdown para cada sessão do workshop
- **Ferramentas de validação** - Scripts para verificar a qualidade do código e executar testes básicos

**O que irá criar:**
- Aplicações locais de chat com IA e suporte para transmissão em fluxo
- Pipelines RAG com avaliação da qualidade (RAGAS)
- Ferramentas de avaliação comparativa e comparação de vários modelos
- Sistemas de orquestração multiagente
- Encaminhamento inteligente de modelos com seleção baseada em tarefas

### 🎙️ **Workshop prático sobre agentes: o estúdio de podcasts de IA**

Crie de raiz um pipeline de produção de podcasts com tecnologia de IA! Neste workshop imersivo, irá aprender a criar um sistema multiagente completo que transforma ideias em episódios de podcast profissionais.

**[🎬 Inicie o workshop do estúdio de podcasts de IA](./WorkshopForAgentic/README.md)**

**A sua missão**: Lance «Future Bytes» — um podcast sobre tecnologia totalmente alimentado por agentes de IA que irá criar. Sem dependências da cloud nem custos de API: tudo é executado localmente no seu computador.

**O que torna este workshop único:**
- **🤖 Orquestração multiagente real** - Crie agentes de IA especializados que pesquisam, escrevem e produzem áudio
- **🎯 Pipeline de produção completo** - Desde a seleção do tema até à produção do áudio final do podcast
- **💻 Implementação 100% local** - Utiliza o Ollama e modelos locais (Qwen-3-8B) para garantir privacidade e controlo totais
- **🎤 Integração de conversão de texto em voz** - Transforme guiões em conversas naturais com vários interlocutores
- **✋ Fluxos de trabalho com intervenção humana** - As etapas de aprovação garantem a qualidade sem comprometer a automatização

**Percurso de aprendizagem em três atos:**

| Ato | Foco | Competências principais | Duração |
|-----|-------|------------|----------|
| **[Ato 1: Conheça os seus assistentes de IA](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Crie o seu primeiro agente de IA | Integração de ferramentas • Pesquisa na Web • Resolução de problemas • Raciocínio agêntico | 2–3 horas |
| **[Ato 2: Reúna a sua equipa de produção](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orquestre vários agentes | Coordenação de equipa • Fluxos de aprovação • Interface DevUI • Supervisão humana | 3–4 horas |
| **[Ato 3: Dê vida ao seu podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Gere áudio para podcasts | Conversão de texto em voz • Síntese com vários interlocutores • Áudio de longa duração • Automatização completa | 2–3 horas |

**Tecnologias utilizadas:**
- **Microsoft Agent Framework** - Orquestração e coordenação de vários agentes
- **Ollama** - Ambiente de execução local para modelos de IA (não requer a nuvem)
- **Qwen-3-8B** - Modelo de linguagem de código aberto otimizado para tarefas agênticas
- **APIs de conversão de texto em voz** - Síntese de voz natural para geração de podcasts

**Suporte de hardware:**
- ✅ **Modo de CPU** - Funciona em qualquer computador moderno (Recomenda-se 8 GB ou mais de RAM)
- 🚀 **Aceleração por GPU** - Inferência significativamente mais rápida com GPUs NVIDIA/e AMD
- ⚡ **Suporte para NPU** - Aceleração através de unidades de processamento neural de nova geração

**Ideal para:**
- Programadores que estão a aprender sobre sistemas de IA multiagente
- Qualquer pessoa interessada em automatização e fluxos de trabalho com IA
- Criadores de conteúdos que exploram a produção assistida por IA
- Estudantes que estudam padrões práticos de orquestração de IA

**Comece a criar**: [🎙️ Workshop do Estúdio de Podcasts com IA →](./WorkshopForAgentic/README.md)

### 📊 **Resumo do percurso de aprendizagem**
- **Percurso para principiantes**: Módulos 01–02, sobre os fundamentos da IA de periferia e as famílias de modelos SLM
- **Percurso intermédio**: Módulos 03–04, sobre implementação local e na nuvem e otimização de modelos
- **Percurso avançado**: Módulos 05–07, sobre SLMOps, agentes de IA e implementação de plataformas
- **Percurso para especialistas**: Módulo 08, com dez exemplos de Foundry Local

## O que vai criar

### 🎯 Competências principais
- **Arquitetura de IA de periferia**: Conceba sistemas de IA com prioridade local e integração na nuvem
- **Otimização de modelos**: Quantize e comprima modelos para implementação na periferia e, em seguida, avalie a qualidade e o desempenho no dispositivo de destino
- **Implementação multiplataforma**: Windows, dispositivos móveis, sistemas incorporados e sistemas híbridos de nuvem e periferia
- **Operações em produção**: Monitorização, escalabilidade e manutenção de IA de periferia em produção

### 🏗️ Projetos práticos
- **Aplicações de chat com Foundry Local**: Aplicação nativa do Windows 11 com alternância entre modelos
- **Sistemas multiagente**: Coordenador com agentes especializados para fluxos de trabalho complexos  
- **Aplicações RAG**: Processamento local de documentos com pesquisa vetorial
- **Encaminhadores de modelos**: Seleção inteligente de modelos com base na análise da tarefa
- **Estruturas de APIs**: Clientes prontos para produção, com transmissão em fluxo e monitorização do estado de funcionamento
- **Ferramentas multiplataforma**: LangChain/Padrões de integração com Semantic Kernel

### 🏢 Aplicações industriais
**Indústria transformadora** • **Cuidados de saúde** • **Veículos autónomos** • **Cidades inteligentes** • **Aplicações móveis**

## Início rápido

**Percurso de aprendizagem recomendado** (o tempo depende dos módulos, exemplos e exercícios que escolher):

0. **📖 Introdução** ([Introduction.md](./introduction.md)): Fundamentos de EdgeAI + contexto industrial + estrutura de aprendizagem
1. **📚 Fundamentos** (Módulos 01–02): Conceitos de EdgeAI + famílias de modelos SLM
2. **⚙️ Otimização** (Módulos 03–04): Implementação + estruturas de quantização  
3. **🚀 Produção** (Módulos 05–06): SLMOps + agentes de IA + chamada de funções
4. **💻 Implementação** (Módulos 07–08): Exemplos de plataformas + conjunto de ferramentas Foundry Local

Cada módulo inclui teoria, exercícios práticos e exemplos de código prontos para produção.

## Impacto na carreira

**Funções técnicas**: Arquiteto de soluções de EdgeAI • Engenheiro de aprendizagem automática (Edge) • Programador de IA para IoT • Programador de IA para dispositivos móveis

**Setores de atividade**: Indústria 4.0 • Tecnologia para a saúde • Sistemas autónomos • Tecnologia financeira • Eletrónica de consumo

**Projetos para o portefólio**: Sistemas multiagente • Aplicações RAG de produção • Implementação multiplataforma • Otimização do desempenho

## Estrutura do repositório

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Destaques do curso

✅ **Aprendizagem progressiva**: Teoria → Prática → Implementação em produção  
✅ **Estudos de caso reais**: Implementações da Microsoft, da Japan Airlines e de empresas  
✅ **Exemplos práticos**: 10 exemplos de Foundry Local, 6 sessões de Python do Workshop e 8 blocos de notas
✅ **Foco no desempenho**: Avalie a qualidade dos modelos, a latência e a utilização de recursos no dispositivo de destino
✅ **Multiplataforma**: Windows, dispositivos móveis, sistemas incorporados e sistemas híbridos de nuvem e periferia  
✅ **Pronto para produção**: Estruturas de monitorização, escalabilidade, segurança e conformidade

📖 **[Guia de estudo disponível](STUDY_GUIDE.md)**: Percursos de aprendizagem estruturados e ferramentas de autoavaliação; escolha atividades adequadas ao tempo de que dispõe.

---

**A IA de periferia representa o futuro da implementação de IA**: com prioridade local, proteção da privacidade e eficiência. Domine estas competências para criar a próxima geração de aplicações inteligentes.

## Outros cursos

A nossa equipa produz outros cursos! Explore:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para principiantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para principiantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para principiantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Periferia / MCP / Agentes
[![AZD para principiantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA de periferia para principiantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para principiantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para principiantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série sobre IA generativa
[![IA generativa para principiantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizagem fundamental
[![Aprendizagem automática para principiantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciência de dados para principiantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para principiantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cibersegurança para principiantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desenvolvimento Web para principiantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para principiantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desenvolvimento XR para principiantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot para programação em pares com IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Obter ajuda

Se ficar bloqueado ou tiver dúvidas sobre como criar aplicações de IA, junte-se a:

[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Se tiver comentários sobre o produto ou encontrar erros durante o desenvolvimento, visite:

[![Fórum de programadores do Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->