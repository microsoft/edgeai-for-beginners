# EdgeAI para iniciantes 


![Imagem da capa do curso](../../translated_images/pt-BR/cover.eb18d1b9605d754b.webp)

[![Contribuidores do GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Issues do GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Pull requests do GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Aceitamos PRs](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Forks do GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Siga estas etapas para começar a usar estes recursos:

1. **Faça um fork do repositório**: Clique em [![Forks do GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Clone o repositório**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Participe do Discord do Azure AI Foundry e conheça especialistas e outros desenvolvedores**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Suporte a vários idiomas

#### Traduções mantidas com o [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Tcheco](../cs/README.md) | [Dinamarquês](../da/README.md) | [Holandês](../nl/README.md) | [Estoniano](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polonês](../pl/README.md) | [Português (Brasil)](./README.md) | [Português (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente??**
>
> Este repositório inclui traduções para mais de 50 idiomas, o que aumenta significativamente o tamanho do download. Para clonar sem as traduções, use o sparse checkout:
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
> Assim, você terá tudo de que precisa para concluir o curso com um download muito mais rápido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Se quiser que haja suporte a outros idiomas, eles estão listados [aqui](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introdução

Boas-vindas ao **EdgeAI para iniciantes** — sua jornada completa pelo mundo transformador da Inteligência Artificial na borda. Este curso conecta os poderosos recursos da IA à implantação prática e real em dispositivos de borda, capacitando você a aproveitar todo o potencial da IA diretamente onde os dados são gerados e as decisões precisam ser tomadas.

### O que você vai dominar

Este curso leva você dos conceitos fundamentais às implementações prontas para produção, abordando:
- **Modelos de linguagem pequenos (SLMs)** otimizados para implantação na borda
- **Otimização com foco no hardware** em diversas plataformas
- **Inferência em tempo real** com recursos de proteção da privacidade
- **Implantação em produção** estratégias para aplicações empresariais

### Por que a EdgeAI é importante

A IA na borda representa uma mudança de paradigma que aborda desafios modernos fundamentais:
- **Privacidade e segurança**: Processe dados confidenciais localmente, sem expô-los à nuvem
- **Desempenho em tempo real**: Elimine a latência da rede em aplicações que exigem respostas imediatas
- **Eficiência de custos**: Reduza os custos de largura de banda e de computação em nuvem
- **Operações resilientes**: Mantenha a funcionalidade durante interrupções de rede
- **Conformidade regulatória**: Atenda aos requisitos de soberania de dados

### IA na borda

IA na borda é a execução local de algoritmos de IA e modelos de linguagem em hardware, perto de onde os dados são gerados, sem depender de recursos na nuvem para fazer inferências. Ela reduz a latência, aumenta a privacidade e possibilita decisões em tempo real.

### Princípios fundamentais:
- **Inferência no dispositivo**: Os modelos de IA são executados em dispositivos de borda (celulares, roteadores, microcontroladores, PCs industriais)
- **Capacidade de operar offline**: Funciona sem uma conexão permanente com a internet
- **Baixa latência**: Respostas imediatas, adequadas para sistemas em tempo real
- **Soberania de dados**: Mantém os dados confidenciais localmente, melhorando a segurança e a conformidade

### Modelos de linguagem pequenos (SLMs)

SLMs como Phi-4, Mistral-7B e Gemma são versões otimizadas de LLMs maiores — treinadas ou destiladas para oferecer:
- **Menor uso de memória**: Uso eficiente da memória limitada dos dispositivos de borda
- **Menor demanda computacional**: Otimizados para o desempenho em CPUs e GPUs de borda
- **Inicialização mais rápida**: Inicialização rápida para aplicações responsivas

Eles oferecem recursos avançados de PLN e, ao mesmo tempo, atendem às restrições de:
- **Sistemas embarcados**: Dispositivos IoT e controladores industriais
- **Dispositivos móveis**: Smartphones e tablets com recursos offline
- **Dispositivos IoT**: Sensores e dispositivos inteligentes com recursos limitados
- **Servidores de borda**: Unidades de processamento locais com recursos limitados de GPU
- **Computadores pessoais**: Cenários de implantação em desktops e laptops

## Módulos e navegação do curso

| Módulo | Tópico | Área de foco | Conteúdo principal | Nível | Duração |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introdução à EdgeAI](./introduction.md) | Fundamentos e contexto | Visão geral da EdgeAI • Aplicações do setor • Introdução aos SLMs • Objetivos de aprendizagem | Iniciante | 1 a 2 horas |
| [📚 01](../../Module01) | [Fundamentos da EdgeAI](./Module01/README.md) | Comparação entre IA na nuvem e na borda | Fundamentos da EdgeAI • Estudos de caso reais • Guia de implementação • Implantação na borda | Iniciante | 3 a 4 horas |
| [🧠 02](../../Module02) | [Fundamentos dos modelos SLM](./Module02/README.md) | Famílias de modelos e arquitetura | Família Phi • Família Qwen • Família Gemma • BitNET • μModel • Phi-Silica | Iniciante | 4 a 5 horas |
| [🚀 03](../../Module03) | [Prática de implantação de SLMs](./Module03/README.md) | Implantação local e na nuvem | Aprendizagem avançada • Ambiente local • Implantação na nuvem | Intermediário | 4 a 5 horas |
| [⚙️ 04](../../Module04) | [Kit de ferramentas para otimização de modelos](./Module04/README.md) | Otimização multiplataforma | Introdução • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Síntese do fluxo de trabalho | Intermediário | 5 a 6 horas |
| [🔧 05](../../Module05) | [SLMOps em produção](./Module05/README.md) | Operações em produção | Introdução a SLMOps • Destilação de modelos • Ajuste fino • Implantação em produção | Avançado | 5 a 6 horas |
| [🤖 06](../../Module06) | [Agentes de IA e chamadas de função](./Module06/README.md) | Frameworks de agentes e MCP | Introdução a agentes • Chamadas de função • Model Context Protocol | Avançado | 4 a 5 horas |
| [💻 07](../../Module07) | [Implementação em plataformas](./Module07/README.md) | Exemplos multiplataforma | AI Toolkit • Foundry Local • Desenvolvimento para Windows | Avançado | 3 a 4 horas |
| [🏭 08](../../Module08) | [Kit de ferramentas Foundry Local](./Module08/README.md) | Exemplos prontos para produção | Aplicações de exemplo (veja os detalhes abaixo) | Especialista | Varia; consulte as estimativas de cada seção |

### 🏭 **Módulo 08: Aplicações de exemplo**

- [01: Início rápido de chat com REST](./Module08/samples/01/README.md)
- [02: Integração com o SDK da OpenAI](./Module08/samples/02/README.md)
- [03: Descoberta e avaliação comparativa de modelos](./Module08/samples/03/README.md)
- [04: Aplicação RAG com Chainlit](./Module08/samples/04/README.md)
- [05: Orquestração de vários agentes](./Module08/samples/05/README.md)
- [06: Roteador de modelos como ferramentas](./Module08/samples/06/README.md)
- [07: Cliente de API direto](./Module08/samples/07/README.md)
- [08: Aplicativo de chat para Windows 11](./Module08/samples/08/README.md)
- [09: Sistema avançado multiagente](./Module08/samples/09/README.md)
- [10: Framework Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Workshop: trilha de aprendizagem prática**

Materiais abrangentes para um workshop prático, com implementações prontas para produção:

- **[Guia do workshop](./Workshop/Readme.md)** - Objetivos de aprendizagem, resultados e navegação pelos recursos completos
- **Exemplos em Python** (6 sessões) - Atualizados com práticas recomendadas, tratamento de erros e documentação abrangente
- **Notebooks do Jupyter** (8 interativos) - Tutoriais passo a passo com avaliações comparativas e monitoramento de desempenho
- **Guias das sessões** - Guias detalhados em Markdown para cada sessão do workshop
- **Ferramentas de validação** - Scripts para verificar a qualidade do código e executar testes básicos

**O que você vai criar:**
- Aplicações locais de chat com IA e suporte a respostas em fluxo contínuo
- Pipelines RAG com avaliação de qualidade (RAGAS)
- Ferramentas de comparação e avaliação de vários modelos
- Sistemas de orquestração multiagente
- Roteamento inteligente de modelos com seleção baseada em tarefas

### 🎙️ **Workshop de agentes na prática: o estúdio de podcasts de IA**

Crie do zero um pipeline de produção de podcasts com tecnologia de IA! Este workshop imersivo ensina você a criar um sistema multiagente completo que transforma ideias em episódios profissionais de podcast.

**[🎬 Comece o workshop do estúdio de podcasts de IA](./WorkshopForAgentic/README.md)**

**Sua missão**: Lance o “Future Bytes” — um podcast de tecnologia totalmente baseado em agentes de IA que você mesmo vai criar. Sem dependências da nuvem, sem custos de API — tudo é executado localmente na sua máquina.

**O que torna este projeto único:**
- **🤖 Orquestração multiagente real** - Crie agentes de IA especializados que pesquisam, escrevem e produzem áudio
- **🎯 Pipeline de produção completo** - Da seleção do tema à versão final do podcast em áudio
- **💻 Implantação 100% local** - Usa Ollama e modelos locais (Qwen-3-8B) para ter privacidade e controle totais
- **🎤 Integração de conversão de texto em fala** - Transforme roteiros em conversas naturais com vários interlocutores
- **✋ Fluxos de trabalho com intervenção humana** - Etapas de aprovação garantem a qualidade sem comprometer a automação

**Jornada de aprendizado em três atos:**

| Ato | Foco | Principais habilidades | Duração |
|-----|-------|------------|----------|
| **[Ato 1: conheça seus assistentes de IA](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Crie seu primeiro agente de IA | Integração de ferramentas • Pesquisa na Web • Resolução de problemas • Raciocínio agêntico | 2 a 3 horas |
| **[Ato 2: monte sua equipe de produção](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orquestre vários agentes | Coordenação de equipe • Fluxos de aprovação • Interface DevUI • Supervisão humana | 3 a 4 horas |
| **[Ato 3: dê vida ao seu podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Gere áudio para podcasts | Conversão de texto em fala • Síntese com vários interlocutores • Áudio de longa duração • Automação completa | 2 a 3 horas |

**Tecnologias utilizadas:**
- **Microsoft Agent Framework** - Orquestração e coordenação multiagente
- **Ollama** - Ambiente de execução local para modelos de IA (não requer nuvem)
- **Qwen-3-8B** - Modelo de linguagem de código aberto otimizado para tarefas agênticas
- **APIs de conversão de texto em fala** - Síntese de voz natural para geração de podcasts

**Suporte a hardware:**
- ✅ **Modo CPU** - Funciona em qualquer computador moderno (Recomendados 8 GB ou mais de RAM)
- 🚀 **Aceleração por GPU** - Inferência significativamente mais rápida com GPUs NVIDIA/e AMD
- ⚡ **Suporte a NPU** - Aceleração de próxima geração com unidade de processamento neural

**Ideal para:**
- Desenvolvedores que estão aprendendo sobre sistemas de IA multiagente
- Qualquer pessoa interessada em automação e fluxos de trabalho com IA
- Criadores de conteúdo que estão explorando a produção assistida por IA
- Estudantes que estudam padrões práticos de orquestração de IA

**Comece a criar**: [🎙️ Workshop do Estúdio de Podcast com IA →](./WorkshopForAgentic/README.md)

### 📊 **Resumo da trilha de aprendizado**
- **Trilha para iniciantes**: Módulos 01 a 02, que abordam os fundamentos de Edge AI e as famílias de modelos SLM
- **Trilha intermediária**: Módulos 03 a 04, que abordam a implantação local e na nuvem e a otimização de modelos
- **Trilha avançada**: Módulos 05 a 07, que abordam SLMOps, agentes de IA e implementação de plataformas
- **Trilha especializada**: Módulo 08, com dez exemplos do Foundry Local

## O que você vai criar

### 🎯 Competências essenciais
- **Arquitetura de Edge AI**: Projete sistemas de IA com prioridade local e integração com a nuvem
- **Otimização de modelos**: Quantize e compacte modelos para implantação na borda e, em seguida, avalie a qualidade e o desempenho no dispositivo de destino
- **Implantação multiplataforma**: Sistemas híbridos para Windows, dispositivos móveis, sistemas embarcados e nuvem-borda
- **Operações de produção**: Monitoramento, dimensionamento e manutenção de IA de borda em produção

### 🏗️ Projetos práticos
- **Aplicativos de chat com Foundry Local**: Aplicativo nativo para Windows 11 com alternância entre modelos
- **Sistemas multiagente**: Coordenador com agentes especializados para fluxos de trabalho complexos  
- **Aplicativos RAG**: Processamento local de documentos com pesquisa vetorial
- **Roteadores de modelos**: Seleção inteligente entre modelos com base na análise da tarefa
- **Estruturas de APIs**: Clientes prontos para produção, com transmissão de dados e monitoramento de integridade
- **Ferramentas multiplataforma**: LangChain/Padrões de integração com Semantic Kernel

### 🏢 Aplicações do setor
**Manufatura** • **Saúde** • **Veículos autônomos** • **Cidades inteligentes** • **Aplicativos móveis**

## Início rápido

**Trilha de aprendizado recomendada** (o tempo depende dos módulos, exemplos e exercícios que você escolher):

0. **📖 Introdução** ([Introduction.md](./introduction.md)): Fundamentos de EdgeAI + contexto do setor + estrutura de aprendizado
1. **📚 Fundamentos** (Módulos 01 a 02): Conceitos de EdgeAI + famílias de modelos SLM
2. **⚙️ Otimização** (Módulos 03 a 04): Estruturas de implantação + quantização  
3. **🚀 Produção** (Módulos 05 a 06): SLMOps + agentes de IA + chamada de funções
4. **💻 Implementação** (Módulos 07 a 08): Exemplos de plataforma + kit de ferramentas Foundry Local

Cada módulo inclui teoria, exercícios práticos e exemplos de código prontos para produção.

## Impacto na carreira

**Cargos técnicos**: Arquiteto de soluções de EdgeAI • Engenheiro de ML (de Edge) • Desenvolvedor de IA para IoT • Desenvolvedor de IA para dispositivos móveis

**Setores da indústria**: Manufatura 4.0 • Tecnologia para saúde • Sistemas autônomos • FinTech • Eletrônicos de consumo

**Projetos de portfólio**: Sistemas multiagente • Aplicativos RAG para produção • Implantação multiplataforma • Otimização de desempenho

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

✅ **Aprendizado progressivo**: Teoria → Prática → Implantação em produção  
✅ **Estudos de caso reais**: Microsoft, Japan Airlines e implementações corporativas  
✅ **Exemplos práticos**: 10 exemplos do Foundry Local, 6 sessões de Python do Workshop e 8 notebooks
✅ **Foco em desempenho**: Avalie a qualidade do modelo, a latência e o uso de recursos no dispositivo de destino
✅ **Multiplataforma**: Windows, dispositivos móveis, sistemas embarcados e ambientes híbridos de nuvem e borda  
✅ **Pronto para produção**: Monitoramento, dimensionamento, segurança e estruturas de conformidade

📖 **[Guia de estudos disponível](STUDY_GUIDE.md)**: Trilhas de aprendizado estruturadas e ferramentas de autoavaliação; escolha atividades de acordo com o tempo disponível.

---

**EdgeAI representa o futuro da implantação de IA**: com prioridade local, proteção da privacidade e eficiência. Domine essas habilidades para criar a próxima geração de aplicativos inteligentes.

## Outros cursos

Nossa equipe produz outros cursos! Confira:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para iniciantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para iniciantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para iniciantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para iniciantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI para iniciantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para iniciantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para iniciantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série de IA generativa
[![IA generativa para iniciantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizado essencial
[![ML para iniciantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciência de dados para iniciantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para iniciantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cibersegurança para iniciantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desenvolvimento Web para iniciantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para iniciantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desenvolvimento XR para iniciantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot para programação em par com IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura com Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Como obter ajuda

Se você ficar com dúvidas ou tiver perguntas sobre como criar aplicativos de IA, participe:

[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Se você tiver comentários sobre o produto ou encontrar erros durante o desenvolvimento, acesse:

[![Fórum de desenvolvedores do Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->