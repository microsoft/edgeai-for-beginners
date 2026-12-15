# Módulo 08: Utilização prática do Microsoft Foundry Local - Kit de ferramentas completo para programadores

## Descrição geral

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) representa a próxima geração do desenvolvimento de IA na periferia, disponibilizando aos programadores ferramentas poderosas para criar, implementar e dimensionar aplicações de IA localmente, mantendo uma integração perfeita com o Azure AI Foundry. Este módulo aborda de forma abrangente o Foundry Local, desde a instalação até ao desenvolvimento avançado de agentes.

**Tecnologias principais:**
- CLI e SDK do Microsoft Foundry Local
- Integração com o Azure AI Foundry
- Inferência de modelos no dispositivo
- Colocação em cache e otimização de modelos locais
- Arquiteturas baseadas em agentes

## Objetivos de aprendizagem

Ao concluir este módulo, irá conseguir:

- **Dominar o Foundry Local**: Instalar, configurar e otimizar para o desenvolvimento no Windows 11
- **Implementar diversos modelos**: Executar localmente modelos phi, qwen, deepseek e GPT através de comandos CLI
- **Criar soluções de produção**: Criar aplicações de IA com engenharia avançada de prompts e integração de dados
- **Tirar partido do ecossistema de código aberto**: Integrar modelos do Hugging Face e contributos da comunidade
- **Desenvolver agentes de IA**: Criar agentes inteligentes com capacidades de fundamentação e orquestração
- **Implementar padrões empresariais**: Criar soluções de IA modulares e escaláveis para implementação em produção

## Estrutura das sessões

### [1: Introdução ao Foundry Local](./01.FoundryLocalSetup.md)
**Foco**: Instalação, configuração da CLI, implementação de modelos e otimização do hardware

**Tópicos principais**: Instalação completa • Comandos CLI • Colocação de modelos em cache • Aceleração de hardware • Implementação de vários modelos

**Exemplo**: [Início rápido do chat REST](./samples/01/README.md) • [Integração do SDK do OpenAI](./samples/02/README.md) • [Deteção e avaliação comparativa de modelos](./samples/03/README.md)

**Duração**: 2-3 horas | **Nível**: Iniciante

---

### [2: Criar soluções de IA com o Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Foco**: Engenharia avançada de prompts, integração de dados e conectividade à cloud

**Tópicos principais**: Engenharia de prompts • Integração de dados • Fluxos de trabalho do Azure • Otimização do desempenho • Monitorização

**Exemplo**: [Aplicação RAG com Chainlit](./samples/04/README.md)

**Duração**: 2-3 horas | **Nível**: Intermédio

---

### [3: Modelos de código aberto com o Foundry Local](./03.OpenSourceModels.md)
**Foco**: Integração com o Hugging Face, estratégias BYOM e modelos da comunidade

**Tópicos principais**: Integração com o Hugging Face • Traga o seu próprio modelo • Destaques do Model Mondays • Contributos da comunidade • Seleção de modelos

**Exemplo**: [Orquestração multiagente](./samples/05/README.md)

**Duração**: 2-3 horas | **Nível**: Intermédio

---

### [4: Explorar modelos de ponta](./04.CuttingEdgeModels.md)
**Foco**: LLM vs. SLM, implementação de EdgeAI e demonstrações avançadas

**Tópicos principais**: Comparação de modelos • Inferência na periferia vs. na cloud • Phi + ONNX Runtime • Aplicação RAG com Chainlit • Otimização do WebGPU

**Exemplo**: [Encaminhador de modelos como ferramentas](./samples/06/README.md)

**Duração**: 3-4 horas | **Nível**: Avançado

---

### [5: Criar rapidamente agentes com IA](./05.AIPoweredAgents.md)
**Foco**: Arquiteturas de agentes, prompts de sistema, fundamentação e orquestração

**Tópicos principais**: Padrões de conceção de agentes • Engenharia de prompts de sistema • Técnicas de fundamentação • Sistemas multiagente • Implementação em produção

**Exemplo**: [Orquestração multiagente](./samples/05/README.md) • [Sistema multiagente avançado](./samples/09/README.md)

**Duração**: 3-4 horas | **Nível**: Avançado

---

### [6: Foundry Local - Modelos como ferramentas](./06.ModelsAsTools.md)
**Foco**: Soluções de IA modulares, escalabilidade empresarial e padrões de produção

**Tópicos principais**: Modelos como ferramentas • Implementação no dispositivo • SDK/Integração da API • Arquiteturas empresariais • Estratégias de escalabilidade

**Exemplo**: [Encaminhador de modelos como ferramentas](./samples/06/README.md) • [Estrutura de ferramentas do Foundry](./samples/10/README.md)

**Duração**: 3-4 horas | **Nível**: Especialista

---

### [7: Padrões de integração direta da API](./samples/07/README.md)
**Foco**: Integração direta através da API REST, sem dependências do SDK, para um controlo máximo

**Tópicos principais**: Implementação de cliente HTTP • Autenticação personalizada • Monitorização do estado de funcionamento dos modelos • Respostas em fluxo contínuo • Tratamento de erros em produção

**Exemplo**: [Cliente direto da API](./samples/07/README.md)

**Duração**: 2-3 horas | **Nível**: Intermédio

---

### [8: Aplicação de chat nativa para Windows 11](./samples/08/README.md)
**Foco**: Criação de aplicações de chat nativas modernas com integração do Foundry Local

**Tópicos principais**: Desenvolvimento com Electron • Fluent Design System • Integração nativa com o Windows • Fluxo contínuo em tempo real • Conceção da interface de chat

**Exemplo**: [Aplicação de chat para Windows 11](./samples/08/README.md)

**Duração**: 3-4 horas | **Nível**: Avançado

---

### [9: Orquestração multiagente avançada](./samples/09/README.md)
**Foco**: Coordenação sofisticada de agentes, delegação de tarefas especializadas e fluxos de trabalho colaborativos de IA

**Tópicos principais**: Coordenação inteligente de agentes • Padrões de chamadas de funções • Comunicação entre agentes • Orquestração de fluxos de trabalho • Mecanismos de garantia de qualidade

**Exemplo**: [Sistema multiagente avançado](./samples/09/README.md)

**Duração**: 4-5 horas | **Nível**: Especialista

---

### [10: Foundry Local como estrutura de ferramentas](./samples/10/README.md)
**Foco**: Arquitetura centrada em ferramentas para integrar o Foundry Local em aplicações e estruturas existentes

**Tópicos principais**: Integração com o LangChain • Funções do Semantic Kernel • Estruturas de API REST • Ferramentas CLI • Integração com Jupyter • Padrões de implementação em produção

**Exemplo**: [Estrutura de ferramentas do Foundry](./samples/10/README.md)

**Duração**: 4-5 horas | **Nível**: Especialista

## Pré-requisitos

Por predefinição, o Foundry Local atribui uma porta dinâmica. Os exemplos Python que utilizam o v2
SDK iniciam o serviço HTTP opcional e leem o respetivo URL a partir de `manager.urls`; os clientes externos
poderão precisar da porta indicada por `foundry server status`.

### Requisitos do sistema
- **Sistema operativo**: Windows 11 (22H2 ou posterior)
- **Memória**: 16 GB de RAM (32 GB recomendados para modelos maiores)
- **Armazenamento**: 50 GB de espaço livre para colocar modelos em cache
- **Hardware**: Recomenda-se um dispositivo com NPU (Copilot+ PC), GPU opcional
- **Rede**: Ligação à Internet de alta velocidade para transferir os modelos inicialmente

### Ambiente de desenvolvimento
- Visual Studio Code com a extensão AI Toolkit
- Python 3.11–3.13 e pip (compatíveis com os requisitos partilhados do Module08)
- Git para controlo de versões
- PowerShell ou Linha de Comandos
- CLI do Azure (opcional para integração na cloud)

### Conhecimentos necessários
- Conhecimentos básicos de IA/e de conceitos de ML
- Familiaridade com a linha de comandos
- Noções básicas de programação em Python
- Conceitos de API REST
- Conhecimentos básicos de prompts e inferência de modelos

## Cronograma do módulo

**Estimativa total das secções**: 28-38 horas, somando as estimativas das dez secções. Várias secções reutilizam os mesmos exemplos, pelo que esta soma não representa o tempo necessário para concluir cada exemplo único apenas uma vez.

| Sessão | Área de foco | Exemplos | Tempo | Complexidade |
|---------|------------|---------|------|------------|
|  1 | Configuração e conceitos básicos | 01, 02, 03 | 2-3 horas | Iniciante |
|  2 | Soluções de IA | 04 | 2-3 horas | Intermédio |
|  3 | Código aberto | 05 | 2-3 horas | Intermédio |
|  4 | Modelos avançados | 06 | 3-4 horas | Avançado |
|  5 | Agentes de IA | 05, 09 | 3-4 horas | Avançado |
|  6 | Ferramentas empresariais | 06, 10 | 3-4 horas | Especialista |
|  7 | Integração direta da API | 07 | 2-3 horas | Intermédio |
|  8 | Aplicação de chat para Windows 11 | 08 | 3-4 horas | Avançado |
|  9 | Multiagente avançado | 09 | 4-5 horas | Especialista |
| 10 | Estrutura de ferramentas | 10 | 4-5 horas | Especialista |

## Recursos principais

**Documentação oficial:**
- [GitHub do Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Código-fonte e exemplos oficiais
- [Documentação do Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Guia completo de configuração e utilização
- [Série Model Mondays](https://aka.ms/model-mondays) - Destaques semanais sobre modelos e tutoriais

**Comunidade e suporte:**
- [Discussões sobre o Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Perguntas e respostas da comunidade e pedidos de funcionalidades
- [Comunidade de programadores de IA da Microsoft](https://techcommunity.microsoft.com/category/artificialintelligence) - Notícias recentes e boas práticas

## Resultados de aprendizagem

Ao concluir este módulo, estará apto a:

### Domínio técnico
- **Implementar e gerir**: instalações do Foundry Local em ambientes de desenvolvimento e produção
- **Integrar modelos**: Trabalhar facilmente com diversas famílias de modelos da Microsoft, do Hugging Face e da comunidade
- **Criar aplicações**: Criar aplicações de IA prontas para produção, com funcionalidades avançadas e otimizações
- **Desenvolver agentes**: Implementar agentes de IA sofisticados com fundamentação, raciocínio e integração de ferramentas

### Compreensão estratégica
- **Decisões de arquitetura**: Tomar decisões informadas entre a implementação local e na cloud
- **Otimização do desempenho**: Otimizar o desempenho da inferência em diferentes configurações de hardware
- **Escalabilidade empresarial**: Conceber aplicações que cresçam desde protótipos locais até implementações empresariais
- **Privacidade e segurança**: Implementar soluções de IA que preservem a privacidade através de inferência local

### Capacidades de inovação
- **Prototipagem rápida**: Criar e testar rapidamente conceitos de aplicações de IA nos 10 padrões de exemplo
- **Integração na comunidade**: Tirar partido de modelos de código aberto e contribuir para o ecossistema
- **Padrões avançados**: Implementar padrões de IA de ponta, incluindo RAG, agentes e integração de ferramentas
- **Domínio de estruturas**: Integração de nível especializado com LangChain, Semantic Kernel, Chainlit e Electron
- **Implementação em produção**: Implementar soluções de IA escaláveis, desde protótipos locais até sistemas empresariais
- **Desenvolvimento preparado para o futuro**: Criar aplicações preparadas para tecnologias e padrões emergentes de IA

## Como começar

1. **Configuração do ambiente**: Certifique-se de que dispõe do Windows 11 e do hardware recomendado (consulte Pré-requisitos)
2. **Instalar o Foundry Local**: Siga a Sessão 1 para concluir a instalação e configuração
3. **Executar o exemplo 01**: Comece pela integração básica da API REST para verificar a configuração
4. **Avançar pelos exemplos**: Conclua os exemplos 01-10 para dominar o conteúdo de forma abrangente

## Indicadores de sucesso

Acompanhe o seu progresso nos 10 exemplos abrangentes:

### Nível fundamental (Exemplos 01-03)
- [ ] Instalar e configurar corretamente o Foundry Local
- [ ] Concluir a integração da API REST (Exemplo 01)
- [ ] Implementar a compatibilidade com o SDK do OpenAI (Exemplo 02)
- [ ] Efetuar a deteção e avaliação comparativa de modelos (Exemplo 03)

### Nível de aplicação (Exemplos 04-06)
- [ ] Implementar e executar pelo menos 4 famílias de modelos diferentes
- [ ] Criar uma aplicação de chat RAG funcional (Exemplo 04)
- [ ] Criar um sistema de orquestração multiagente (Exemplo 05)
- [ ] Implementar o encaminhamento inteligente de modelos (Exemplo 06)

### Nível de integração avançada (Exemplos 07-10)
- [ ] Criar um cliente de API pronto para produção (Exemplo 07)
- [ ] Desenvolver uma aplicação de chat nativa para Windows 11 (Exemplo 08)
- [ ] Implementar um sistema multiagente avançado (Exemplo 09)
- [ ] Criar uma estrutura de ferramentas abrangente (Exemplo 10)

### Indicadores de domínio
- [ ] Executar corretamente os 10 exemplos, sem erros
- [ ] Personalizar pelo menos 3 exemplos para casos de utilização específicos
- [ ] Implementar mais de 2 exemplos em ambientes semelhantes aos de produção
- [ ] Contribuir com melhorias ou extensões para o código de exemplo
- [ ] Integrar padrões do Foundry Local em projetos pessoais/e profissionais

## Guia de início rápido - Todos os 10 exemplos

### Configuração do ambiente (Necessária para todos os exemplos)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Exemplos fundamentais (01-06)

**Exemplo 01: Início rápido do chat REST**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Exemplo 02: Integração do SDK do OpenAI**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Exemplo 03: Deteção e avaliação comparativa de modelos**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Exemplo 04: Aplicação RAG com Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Exemplo 05: Orquestração multiagente**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Exemplo 06: Encaminhador de modelos como ferramentas**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Exemplos de integração avançada (07-10)

**Exemplo 07: Cliente direto da API**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Exemplo 08: Aplicação de chat para Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Exemplo 09: Sistema multiagente avançado**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Amostra 10: Estrutura de ferramentas Foundry**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Resolução de problemas comuns

**Erros de ligação ao Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemas ao carregar modelos**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problemas com dependências**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Resumo

Este módulo representa a vanguarda do desenvolvimento de IA de periferia, combinando as ferramentas empresariais da Microsoft com a flexibilidade e a inovação do ecossistema de código aberto. Ao dominar o Foundry Local através das 10 amostras abrangentes, estará na linha da frente do desenvolvimento de aplicações de IA.

**Percurso de aprendizagem completo:**
- **Fundamentos** (Amostras 01-03): integração de API e gestão de modelos
- **Aplicações** (Amostras 04-06): RAG, agentes e encaminhamento inteligente 
- **Avançado** (Amostras 07-10): frameworks de produção e integração empresarial

Para a integração com o Azure OpenAI (Sessão 2), consulte os ficheiros README de cada amostra para ver as variáveis de ambiente necessárias e as definições da versão da API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->