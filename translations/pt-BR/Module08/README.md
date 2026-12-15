# Módulo 08: Mão na massa com o Microsoft Foundry Local — kit completo para desenvolvedores

## Visão geral

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) representa a próxima geração de desenvolvimento de IA na borda, oferecendo aos desenvolvedores ferramentas poderosas para criar, implantar e dimensionar aplicativos de IA localmente, mantendo uma integração perfeita com o Azure AI Foundry. Este módulo aborda o Foundry Local de forma abrangente, da instalação ao desenvolvimento avançado de agentes.

**Principais tecnologias:**
- CLI e SDK do Microsoft Foundry Local
- Integração com o Azure AI Foundry
- Inferência de modelos no dispositivo
- Armazenamento em cache e otimização de modelos locais
- Arquiteturas baseadas em agentes

## Objetivos de aprendizagem

Ao concluir este módulo, você será capaz de:

- **Dominar o Foundry Local**: Instalar, configurar e otimizar o ambiente para desenvolvimento no Windows 11
- **Implantar diversos modelos**: Executar localmente modelos phi, qwen, deepseek e GPT com comandos da CLI
- **Criar soluções prontas para produção**: Criar aplicativos de IA com engenharia de prompt avançada e integração de dados
- **Aproveitar o ecossistema de código aberto**: Integrar modelos do Hugging Face e contribuições da comunidade
- **Desenvolver agentes de IA**: Criar agentes inteligentes com recursos de grounding e orquestração
- **Implementar padrões empresariais**: Criar soluções de IA modulares e escaláveis para implantação em produção

## Estrutura das sessões

### [1: Introdução ao Foundry Local](./01.FoundryLocalSetup.md)
**Foco**: Instalação, configuração da CLI, implantação de modelos e otimização de hardware

**Principais tópicos**: Instalação completa • Comandos da CLI • Armazenamento em cache de modelos • Aceleração de hardware • Implantação de vários modelos

**Exemplo**: [Início rápido do chat REST](./samples/01/README.md) • [Integração com o SDK da OpenAI](./samples/02/README.md) • [Descoberta e avaliação comparativa de modelos](./samples/03/README.md)

**Duração**: 2 a 3 horas | **Nível**: Iniciante

---

### [2: Criar soluções de IA com o Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Foco**: Engenharia de prompt avançada, integração de dados e conectividade com a nuvem

**Principais tópicos**: Engenharia de prompt • Integração de dados • Fluxos de trabalho do Azure • Otimização de desempenho • Monitoramento

**Exemplo**: [Aplicativo RAG com Chainlit](./samples/04/README.md)

**Duração**: 2 a 3 horas | **Nível**: Intermediário

---

### [3: Modelos de código aberto no Foundry Local](./03.OpenSourceModels.md)
**Foco**: Integração com o Hugging Face, estratégias BYOM e modelos da comunidade

**Principais tópicos**: Integração com o HuggingFace • Traga seu próprio modelo • Destaques do Model Mondays • Contribuições da comunidade • Seleção de modelos

**Exemplo**: [Orquestração multiagente](./samples/05/README.md)

**Duração**: 2 a 3 horas | **Nível**: Intermediário

---

### [4: Explore modelos de ponta](./04.CuttingEdgeModels.md)
**Foco**: LLMs versus SLMs, implementação de EdgeAI e demonstrações avançadas

**Principais tópicos**: Comparação de modelos • Inferência na borda versus na nuvem • Phi + ONNX Runtime • Aplicativo RAG com Chainlit • Otimização com WebGPU

**Exemplo**: [Roteador de modelos como ferramentas](./samples/06/README.md)

**Duração**: 3 a 4 horas | **Nível**: Avançado

---

### [5: Crie rapidamente agentes com IA](./05.AIPoweredAgents.md)
**Foco**: Arquiteturas de agentes, prompts de sistema, grounding e orquestração

**Principais tópicos**: Padrões de design de agentes • Engenharia de prompts de sistema • Técnicas de grounding • Sistemas multiagente • Implantação em produção

**Exemplo**: [Orquestração multiagente](./samples/05/README.md) • [Sistema multiagente avançado](./samples/09/README.md)

**Duração**: 3 a 4 horas | **Nível**: Avançado

---

### [6: Foundry Local — modelos como ferramentas](./06.ModelsAsTools.md)
**Foco**: Soluções de IA modulares, escalabilidade empresarial e padrões de produção

**Principais tópicos**: Modelos como ferramentas • Implantação no dispositivo • SDK/Integração com API • Arquiteturas empresariais • Estratégias de escalabilidade

**Exemplo**: [Roteador de modelos como ferramentas](./samples/06/README.md) • [Estrutura de ferramentas do Foundry](./samples/10/README.md)

**Duração**: 3 a 4 horas | **Nível**: Especialista

---

### [7: Padrões de integração direta com API](./samples/07/README.md)
**Foco**: Integração pura com a API REST, sem dependências do SDK, para máximo controle

**Principais tópicos**: Implementação de cliente HTTP • Autenticação personalizada • Monitoramento da integridade do modelo • Respostas em streaming • Tratamento de erros em produção

**Exemplo**: [Cliente de API direta](./samples/07/README.md)

**Duração**: 2 a 3 horas | **Nível**: Intermediário

---

### [8: Aplicativo de chat nativo para Windows 11](./samples/08/README.md)
**Foco**: Criação de aplicativos de chat nativos modernos com integração ao Foundry Local

**Principais tópicos**: Desenvolvimento com Electron • Fluent Design System • Integração nativa com o Windows • Streaming em tempo real • Design de interface de chat

**Exemplo**: [Aplicativo de chat para Windows 11](./samples/08/README.md)

**Duração**: 3 a 4 horas | **Nível**: Avançado

---

### [9: Orquestração multiagente avançada](./samples/09/README.md)
**Foco**: Coordenação sofisticada de agentes, delegação de tarefas especializadas e fluxos de trabalho colaborativos de IA

**Principais tópicos**: Coordenação inteligente de agentes • Padrões de chamada de funções • Comunicação entre agentes • Orquestração de fluxos de trabalho • Mecanismos de garantia de qualidade

**Exemplo**: [Sistema multiagente avançado](./samples/09/README.md)

**Duração**: 4 a 5 horas | **Nível**: Especialista

---

### [10: Foundry Local como estrutura de ferramentas](./samples/10/README.md)
**Foco**: Arquitetura que prioriza ferramentas para integrar o Foundry Local a aplicativos e estruturas existentes

**Principais tópicos**: Integração com LangChain • Funções do Semantic Kernel • Estruturas de API REST • Ferramentas de CLI • Integração com Jupyter • Padrões de implantação em produção

**Exemplo**: [Estrutura de ferramentas do Foundry](./samples/10/README.md)

**Duração**: 4 a 5 horas | **Nível**: Especialista

## Pré-requisitos

Por padrão, o Foundry Local atribui uma porta dinâmica. Os exemplos em Python que usam o v2
SDK iniciam o serviço HTTP opcional e leem sua URL de `manager.urls`; clientes externos
podem precisar da porta indicada por `foundry server status`.

### Requisitos do sistema
- **Sistema operacional**: Windows 11 (22H2 ou posterior)
- **Memória**: 16 GB de RAM (32 GB recomendados para modelos maiores)
- **Armazenamento**: 50 GB de espaço livre para armazenar modelos em cache
- **Hardware**: Recomenda-se um dispositivo com NPU (PC Copilot+), GPU opcional
- **Rede**: Internet de alta velocidade para baixar os modelos inicialmente

### Ambiente de desenvolvimento
- Visual Studio Code com a extensão AI Toolkit
- Python 3.11–3.13 e pip (compatível com os requisitos compartilhados do Module08)
- Git para controle de versão
- PowerShell ou Prompt de Comando
- Azure CLI (opcional para integração com a nuvem)

### Conhecimentos prévios
- Noções básicas de IA/e conceitos de ML
- Familiaridade com a linha de comando
- Noções básicas de programação em Python
- Conceitos de API REST
- Conhecimentos básicos de prompts e inferência de modelos

## Cronograma do módulo

**Estimativa total das seções**: 28 a 38 horas ao somar as estimativas das dez seções. Várias seções reutilizam os mesmos exemplos, portanto essa soma não representa o tempo necessário para concluir cada exemplo exclusivo uma única vez.

| Sessão | Área de foco | Exemplos | Tempo | Complexidade |
|---------|------------|---------|------|------------|
|  1 | Configuração e fundamentos | 01, 02, 03 | 2 a 3 horas | Iniciante |
|  2 | Soluções de IA | 04 | 2 a 3 horas | Intermediário |
|  3 | Código aberto | 05 | 2 a 3 horas | Intermediário |
|  4 | Modelos avançados | 06 | 3 a 4 horas | Avançado |
|  5 | Agentes de IA | 05, 09 | 3 a 4 horas | Avançado |
|  6 | Ferramentas empresariais | 06, 10 | 3 a 4 horas | Especialista |
|  7 | Integração direta com API | 07 | 2 a 3 horas | Intermediário |
|  8 | Aplicativo de chat para Windows 11 | 08 | 3 a 4 horas | Avançado |
|  9 | Multiagente avançado | 09 | 4 a 5 horas | Especialista |
| 10 | Estrutura de ferramentas | 10 | 4 a 5 horas | Especialista |

## Principais recursos

**Documentação oficial:**
- [GitHub do Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Código-fonte e exemplos oficiais
- [Documentação do Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Guia completo de configuração e uso
- [Série Model Mondays](https://aka.ms/model-mondays) - Destaques semanais de modelos e tutoriais

**Comunidade e suporte:**
- [Discussões sobre o Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Perguntas e respostas da comunidade e solicitações de recursos
- [Comunidade de desenvolvedores de IA da Microsoft](https://techcommunity.microsoft.com/category/artificialintelligence) - Notícias e práticas recomendadas mais recentes

## Resultados de aprendizagem

Ao concluir este módulo, você estará preparado para:

### Domínio técnico
- **Implantar e gerenciar**: instalações do Foundry Local em ambientes de desenvolvimento e produção
- **Integrar modelos**: Trabalhar perfeitamente com diversas famílias de modelos da Microsoft, do Hugging Face e da comunidade
- **Criar aplicativos**: Criar aplicativos de IA prontos para produção, com recursos avançados e otimizações
- **Desenvolver agentes**: Implementar agentes de IA sofisticados com grounding, raciocínio e integração de ferramentas

### Visão estratégica
- **Decisões de arquitetura**: Escolher com embasamento entre implantação local e na nuvem
- **Otimização de desempenho**: Otimizar o desempenho da inferência em diferentes configurações de hardware
- **Escalabilidade empresarial**: Projetar aplicativos que escalem de protótipos locais a implantações empresariais
- **Privacidade e segurança**: Implementar soluções de IA que preservem a privacidade com inferência local

### Capacidade de inovação
- **Prototipagem rápida**: Criar e testar rapidamente conceitos de aplicativos de IA com todos os 10 padrões de exemplo
- **Integração com a comunidade**: Aproveitar modelos de código aberto e contribuir com o ecossistema
- **Padrões avançados**: Implementar padrões de IA de ponta, incluindo RAG, agentes e integração de ferramentas
- **Domínio de estruturas**: Integração em nível especializado com LangChain, Semantic Kernel, Chainlit e Electron
- **Implantação em produção**: Implantar soluções de IA escaláveis, de protótipos locais a sistemas empresariais
- **Desenvolvimento preparado para o futuro**: Criar aplicativos prontos para tecnologias e padrões emergentes de IA

## Primeiros passos

1. **Configuração do ambiente**: Verifique se você tem o Windows 11 e o hardware recomendado (consulte os Pré-requisitos)
2. **Instalar o Foundry Local**: Siga a Sessão 1 para concluir a instalação e a configuração
3. **Executar o exemplo 01**: Comece com a integração básica à API REST para verificar a configuração
4. **Avançar pelos exemplos**: Conclua os exemplos 01 a 10 para dominar o conteúdo de forma abrangente

## Métricas de sucesso

Acompanhe seu progresso nos 10 exemplos abrangentes:

### Nível fundamental (Exemplos 01 a 03)
- [ ] Instalar e configurar o Foundry Local com sucesso
- [ ] Concluir a integração com a API REST (Exemplo 01)
- [ ] Implementar compatibilidade com o SDK da OpenAI (Exemplo 02)
- [ ] Realizar descoberta e avaliação comparativa de modelos (Exemplo 03)

### Nível de aplicativos (Exemplos 04 a 06)
- [ ] Implantar e executar pelo menos 4 famílias de modelos diferentes
- [ ] Criar um aplicativo de chat RAG funcional (Exemplo 04)
- [ ] Criar um sistema de orquestração multiagente (Exemplo 05)
- [ ] Implementar roteamento inteligente de modelos (Exemplo 06)

### Nível de integração avançada (Exemplos 07 a 10)
- [ ] Criar um cliente de API pronto para produção (Exemplo 07)
- [ ] Desenvolver um aplicativo de chat nativo para Windows 11 (Exemplo 08)
- [ ] Implementar um sistema multiagente avançado (Exemplo 09)
- [ ] Criar uma estrutura abrangente de ferramentas (Exemplo 10)

### Indicadores de domínio
- [ ] Executar todos os 10 exemplos sem erros
- [ ] Personalizar pelo menos 3 exemplos para casos de uso específicos
- [ ] Implantar mais de 2 exemplos em ambientes semelhantes aos de produção
- [ ] Contribuir com melhorias ou extensões para o código de exemplo
- [ ] Integrar padrões do Foundry Local a projetos pessoais/e profissionais

## Guia de início rápido — todos os 10 exemplos

### Configuração do ambiente (Necessário para todos os exemplos)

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

**Exemplo 02: Integração com o SDK da OpenAI**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Exemplo 03: Descoberta e avaliação comparativa de modelos**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Exemplo 04: Aplicativo RAG com Chainlit**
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

**Exemplo 06: Roteador de modelos como ferramentas**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Exemplos de integração avançada (07-10)

**Exemplo 07: Cliente de API direta**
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

**Exemplo 08: Aplicativo de chat para Windows 11**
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

**Exemplo 10: Framework do Foundry Tools**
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

### Solução de problemas comuns

**Erros de conexão do Foundry Local**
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

**Problemas de dependência**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Resumo

Este módulo representa o que há de mais avançado no desenvolvimento de IA de borda, combinando as ferramentas empresariais da Microsoft com a flexibilidade e a inovação do ecossistema de código aberto. Ao dominar o Foundry Local por meio dos 10 exemplos abrangentes, você estará na vanguarda do desenvolvimento de aplicações de IA.

**Caminho completo de aprendizagem:**
- **Fundamentos** (Exemplos 01 a 03): integração de API e gerenciamento de modelos
- **Aplicações** (Exemplos 04 a 06): RAG, agentes e roteamento inteligente 
- **Avançado** (Exemplos 07 a 10): frameworks de produção e integração empresarial

Para integração com o Azure OpenAI (Sessão 2), consulte os arquivos README de cada exemplo para ver as variáveis de ambiente necessárias e as configurações da versão da API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->