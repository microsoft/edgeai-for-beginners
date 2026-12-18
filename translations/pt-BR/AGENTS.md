# AGENTS.md

> **Guia do desenvolvedor para contribuir com EdgeAI for Beginners**
> 
> Este documento fornece informações abrangentes para desenvolvedores, agentes de IA e colaboradores que trabalham neste repositório. Ele aborda configuração, fluxos de trabalho de desenvolvimento, testes e práticas recomendadas.
> 
> **Última atualização**: 12 de dezembro de 2026 | **Versão do documento**: 3.1

## Sumário

- [Visão geral do projeto](#project-overview)
- [Estrutura do repositório](#repository-structure)
- [Pré-requisitos](#prerequisites)
- [Comandos de configuração](#setup-commands)
- [Fluxo de trabalho de desenvolvimento](#development-workflow)
- [Instruções de teste](#testing-instructions)
- [Diretrizes de estilo de código](#code-style-guidelines)
- [Diretrizes para pull requests](#pull-request-guidelines)
- [Sistema de tradução](#translation-system)
- [Integração com o Foundry Local](#foundry-local-integration)
- [Compilação e implantação](#build-and-deployment)
- [Problemas comuns e solução de problemas](#common-issues-and-troubleshooting)
- [Recursos adicionais](#additional-resources)
- [Observações específicas do projeto](#project-specific-notes)
- [Obter ajuda](#getting-help)

## Visão geral do projeto

EdgeAI for Beginners é um repositório educacional abrangente que ensina desenvolvimento de Edge AI com Small Language Models (SLMs). O curso aborda fundamentos de Edge AI, implantação de modelos, técnicas de otimização e implementações prontas para produção usando o Microsoft Foundry Local e várias estruturas de IA.

**Principais tecnologias:**
- Python 3.8+ para exemplos gerais; Python 3.11+ para exemplos do SDK do Foundry Local
- .NET C# (IA//ML Samples)
- JavaScript/Node.js com Electron (para aplicativos de desktop)
- SDK do Microsoft Foundry Local
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Estruturas de IA: LangChain, Semantic Kernel, Chainlit
- Otimização de modelos: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Tipo de repositório:** Repositório de conteúdo educacional com 8 módulos e 10 aplicativos de exemplo abrangentes

**Arquitetura:** Trilha de aprendizado com vários módulos e exemplos práticos que demonstram padrões de implantação de IA na borda

## Estrutura do repositório

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Pré-requisitos

### Ferramentas necessárias

- **Python 3.11+** - Para exemplos do SDK do Foundry Local 2.5.0; outros exemplos podem ter seus próprios requisitos
- **Node.js 16+** - Para o aplicativo de exemplo com Electron
- **Git** - Para controle de versão
- **Microsoft Foundry Local** - Para executar modelos de IA localmente

### Ferramentas recomendadas

- **Visual Studio Code** - Com as extensões Python, Jupyter e Pylance
- **Windows Terminal** - Para uma melhor experiência de linha de comando (usuários do Windows)
- **Docker** - Para desenvolvimento em contêineres (opcional)

### Requisitos do sistema

- **RAM**: Mínimo de 8 GB; 16 GB ou mais recomendados para cenários com vários modelos
- **Armazenamento**: 10 GB ou mais de espaço livre para modelos e dependências
- **SO**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **Hardware**: CPU com suporte a AVX2; GPU (CUDA, NPU Qualcomm) opcional, mas recomendado

### Conhecimentos prévios

- Conhecimento básico de programação em Python
- Familiaridade com interfaces de linha de comando
- Conhecimento de conceitos de IA//ML (para o desenvolvimento dos exemplos)
- Fluxos de trabalho do Git e processos de pull request

## Comandos de configuração

### Configuração do repositório

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Configuração dos exemplos em Python (Exemplos do Module08 e do Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Configuração dos exemplos em Node.js (Exemplo 08 - Aplicativo de chat para Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Configuração do Foundry Local

O Foundry Local é necessário para executar os exemplos. Baixe e instale-o usando o repositório oficial:

**Instalação:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manual**: Baixe na [página de versões](https://github.com/microsoft/Foundry-Local/releases)

**Início rápido:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Observação**: O Foundry Local seleciona automaticamente a melhor variante de modelo para seu hardware (GPU CUDA, NPU Qualcomm ou CPU).

### Status de disponibilidade geral e orientações sobre a API

- A Microsoft anunciou que o Foundry Local está disponível para uso geral, mas não presuma que cada SDK ou ferramenta tenha o mesmo ciclo de vida. Em 13/12/2026, o pacote Python mais recente, `foundry-local-sdk` 2.5.0, está classificado como Alpha no PyPI; o pacote anterior, 1.2.4, também está classificado como Alpha. Use o pacote fixado na versão 2.5.0 para estes exemplos, mas descreva a API Python como Alpha até que os metadados oficiais do pacote indiquem uma versão GA.
- A CLI do Foundry Local está em versão Preview no Microsoft Learn. A versão mais recente da CLI é `cli-preview-0.14.0`; descreva as instruções da CLI como Preview, não como GA.
- Os exemplos de nuvem do Azure no curso usam a API v1 do Microsoft Foundry Models, compatível com OpenAI e disponível para uso geral. Defina a URL base como `<resource-endpoint>/openai/v1/`; não adicione um parâmetro `api-version` . Atualmente, o curso não usa `azure-ai-projects`, portanto, não o adicione como dependência não utilizada.
- A versão mínima do cliente OpenAI para Python nos ambientes do curso é `3.68.0`. Mantenha essa versão mínima alinhada entre os arquivos de requisitos e as células de instalação dos notebooks.

Referências oficiais de status:

- [Anúncio de disponibilidade geral do Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [SDK Python do Foundry Local no PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referência da CLI do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Ciclo de vida da API v1 do Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [SDK OpenAI para Python no PyPI](https://pypi.org/project/openai/)

## Fluxo de trabalho de desenvolvimento

### Desenvolvimento de conteúdo

Este repositório contém principalmente conteúdo educacional em **Markdown**. Ao fazer alterações:

1. Edite os arquivos `.md` nos diretórios de módulos apropriados
2. Siga os padrões de formatação existentes
3. Verifique se os exemplos de código estão corretos e foram testados
4. Atualize o conteúdo traduzido correspondente, se necessário (ou deixe que a automação cuide disso)

### Desenvolvimento de aplicativos de exemplo

Para os exemplos em Python do Module08 (exemplos 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Para os exemplos em Python do Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Para o exemplo com Electron (exemplo 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testar aplicativos de exemplo

Os exemplos em Python não têm testes automatizados, mas podem ser validados executando-os:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

O exemplo com Electron tem infraestrutura de testes:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Instruções de teste

### Validação do conteúdo

O repositório usa fluxos de trabalho de tradução automatizados. Não é necessário testar as traduções manualmente.

**Validação manual para alterações de conteúdo:**
1. Revise a renderização do Markdown visualizando os arquivos `.md` arquivos
2. Verifique se todos os links apontam para destinos válidos
3. Teste os trechos de código incluídos na documentação
4. Verifique se as imagens são carregadas corretamente

### Testes de aplicativos de exemplo

**Exemplos do/Module08/08 (aplicativo Electron) contam com testes abrangentes:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Os exemplos em Python devem ser testados manualmente:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Diretrizes de estilo de código

### Conteúdo em Markdown

- Use uma hierarquia consistente de títulos (# para o título, ## para as seções principais, ### para as subseções)
- Inclua blocos de código com especificadores de linguagem: ```python, ```bash, ```javascript
- Siga a formatação existente para tabelas, listas e destaques
- Mantenha as linhas legíveis (procure manter ~entre 80 e 100 caracteres, sem ser uma regra rígida)
- Use links relativos para referências internas

### Estilo de código Python

- Siga as convenções da PEP 8
- Use dicas de tipo quando apropriado
- Inclua docstrings para funções e classes
- Use nomes de variáveis significativos
- Mantenha as funções focadas e concisas

### JavaScript/Estilo de código Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Convenções principais:**
- A configuração do ESLint é fornecida no exemplo 08
- Use o Prettier para formatar o código
- Use a sintaxe moderna do ES6+
- Siga os padrões existentes na base de código

## Diretrizes para pull requests

### Fluxo de contribuição

1. **Faça um fork do repositório** e crie uma nova branch a partir de `main`
2. **Faça suas alterações** seguindo as diretrizes de estilo de código
3. **Teste minuciosamente** usando as instruções de teste acima
4. **Faça commits com mensagens claras** seguindo o formato de commits convencionais
5. **Envie as alterações para seu fork** e crie um pull request
6. **Responda aos comentários** dos mantenedores durante a revisão

### Convenção de nomenclatura de branches

- `feature/<module>-<description>` - Para novos recursos ou conteúdo
- `fix/<module>-<description>` - Para correções de bugs
- `docs/<description>` - Para melhorias na documentação
- `refactor/<description>` - Para refatoração de código

### Formato das mensagens de commit

Siga o padrão [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Exemplos:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Formato do título
```
[ModuleXX] Brief description of change
```
ou
```
[Module08/samples/XX] Description for sample changes
```

### Código de Conduta

Todos os colaboradores devem seguir o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/). Leia o arquivo [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) antes de contribuir.

### Antes de enviar

**Para alterações de conteúdo:**
- Visualize todos os arquivos Markdown modificados
- Verifique se os links e as imagens funcionam
- Procure erros de digitação e gramática

**Para alterações no código de exemplo (Exemplos do/Module08/08):**
```bash
npm run lint
npm test
```

**Para alterações em exemplos Python:**
- Teste se o exemplo é executado com sucesso
- Verifique se o tratamento de erros funciona
- Verifique a compatibilidade com o Foundry Local

### Processo de revisão

- As alterações no conteúdo educacional são revisadas quanto à precisão e clareza
- Os exemplos de código são testados para verificar sua funcionalidade
- As atualizações de tradução são gerenciadas automaticamente pelo GitHub Actions

## Sistema de tradução

**IMPORTANTE:** Este repositório usa tradução automatizada por meio do GitHub Actions.

- As traduções ficam no `/translations/` diretório (mais de 50 idiomas)
- Automatizadas pelo fluxo de trabalho `co-op-translator.yml` workflow
- **NÃO edite manualmente os arquivos de tradução** - eles serão sobrescritos
- Edite somente os arquivos-fonte em inglês na raiz e nos diretórios de módulos
- As traduções são geradas automaticamente quando há push para a branch `main` branch

## Integração com o Foundry Local

A maioria dos exemplos do Module08 requer que o Microsoft Foundry Local esteja em execução.

### Instalação e configuração

**Instalar o Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Instalar o SDK Python:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Iniciar o Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Uso do SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Verificar o Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Variáveis de ambiente para os exemplos

A maioria dos exemplos usa estas variáveis de ambiente:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Observação**: O SDK do Foundry Local 2.5.0 executa a inferência no próprio processo por padrão. Os exemplos que usam HTTP compatível com OpenAI precisam iniciar explicitamente o serviço Web opcional e usar a URL informada por ele. Os aliases do catálogo e as variantes disponíveis dependem do hardware e podem mudar com o tempo. O pacote Python está classificado como Alpha; a CLI está em Preview.

## Compilação e implantação

### Implantação de conteúdo

Este repositório é principalmente documentação — não é necessário um processo de compilação para o conteúdo.

### Compilação de aplicativos de exemplo

**Aplicativo Electron (Exemplos do/Module08/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Exemplos em Python:**
Não é necessário um processo de compilação: os exemplos são executados diretamente com o interpretador Python.

## Problemas comuns e solução de problemas

> **Dica**: Consulte [os problemas do GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) para ver problemas e soluções conhecidos.

### Problemas críticos (Bloqueante)

#### Foundry Local não está em execução
**Problema:** Os exemplos falham com erros de conexão

**Solução:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Problemas comuns (Moderado)

#### Problemas com o ambiente virtual do Python
**Problema:** Erros de importação de módulos

**Solução:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problemas de compilação do Electron
**Problema:** Falhas em npm install ou na compilação

**Solução:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problemas de fluxo de trabalho (Menor)

#### Conflitos no fluxo de trabalho de tradução
**Problema:** O pull request de tradução entra em conflito com suas alterações

**Solução:**
- Edite somente os arquivos-fonte em inglês
- Deixe que o fluxo de trabalho de tradução automatizada cuide das traduções
- Se houver conflitos, faça o merge de `main` na sua branch depois que as traduções forem mescladas

#### Falhas no download de modelos
**Problema:** O Foundry Local não consegue baixar modelos

**Solução:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Recursos adicionais

### Trilhas de aprendizado
- **Trilha para iniciantes:** Módulos 01-02 (7 a 9 horas)
- **Trilha intermediária:** Módulos 03-04 (9 a 11 horas)
- **Trilha avançada:** Módulos 05-07 (12 a 15 horas)
- **Trilha especializada:** Módulo 08 (8 a 10 horas)
- **Workshop prático:** Materiais do Workshop (6 a 8 horas)

### Principais conteúdos dos módulos
- **Module01:** Fundamentos de Edge AI e estudos de caso do mundo real
- **Module02:** Small Language Model (SLM) famílias e arquiteturas
- **Module03:** Estratégias de implantação local e na nuvem
- **Module04:** Otimização de modelos com várias estruturas (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - operações em produção
- **Module06:** Agentes de IA e chamadas de funções
- **Module07:** Implementações específicas da plataforma
- **Module08:** Kit de ferramentas Foundry Local com 10 exemplos abrangentes

### Dependências externas
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Ambiente de execução de modelos de IA local com API compatível com OpenAI
  - [Documentação](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK do Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK do JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Estrutura de otimização
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Kit de ferramentas para otimização de modelos
- [OpenVINO](https://docs.openvino.ai/) - Kit de ferramentas de otimização da Intel

## Observações específicas do projeto

### Aplicativos de exemplo do Module08

O repositório inclui 10 aplicativos de exemplo abrangentes:

1. **01-Introdução rápida ao chat REST** - Integração básica com o SDK da OpenAI
2. **02-Integração com o SDK da OpenAI** - Recursos avançados do SDK
3. **03-Descoberta e comparação de modelos** - Ferramentas de comparação de modelos
4. **04-Aplicativo RAG com Chainlit** - Geração aumentada por recuperação
5. **05-Orquestração multiagente** - Coordenação básica de agentes
6. **06-Roteador de modelos como ferramentas** - Roteamento inteligente de modelos
7. **07-Cliente de API direto** - Integração de baixo nível com a API
8. **08-Aplicativo de chat para Windows 11** - Aplicativo nativo para desktop com Electron
9. **09-Sistema multiagente avançado** - Orquestração complexa de agentes
10. **10-Estrutura Foundry Tools** - LangChain/Integração com Semantic Kernel

### Aplicativos de exemplo do Workshop

O Workshop inclui 6 sessões progressivas com implementações práticas:

1. **Sessão 01** - Inicialização do chat com integração ao Foundry Local
2. **Sessão 02** - Pipeline RAG e avaliação com RAGAS
3. **Sessão 03** - Comparação de modelos de código aberto
4. **Sessão 04** - Comparação e seleção de modelos
5. **Sessão 05** - Sistemas de orquestração multiagente
6. **Sessão 06** - Roteamento de modelos e gerenciamento de pipelines

Cada exemplo demonstra diferentes aspectos do desenvolvimento de IA de borda com o Foundry Local.

### Considerações sobre desempenho

- Os SLMs são otimizados para implantação na borda (2 a 16 GB de RAM)
- A inferência local oferece tempos de resposta de 50 a 500 ms
- As técnicas de quantização reduzem o tamanho em 75%, mantendo 85% do desempenho
- Recursos de conversação em tempo real com modelos locais

### Segurança e privacidade

- Todo o processamento ocorre localmente; nenhum dado é enviado para a nuvem
- Adequado para aplicativos que lidam com dados confidenciais (saúde, finanças)
- Atende aos requisitos de soberania de dados
- O Foundry Local é executado inteiramente em hardware local

## Como obter ajuda

### Documentação

- **README principal**: [README.md](README.md) - Visão geral do repositório e trilhas de aprendizado
- **Guia de estudos**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Recursos de aprendizagem e cronograma
- **Suporte**: [SUPPORT.md](SUPPORT.md) - Como obter ajuda
- **Segurança**: [SECURITY.md](SECURITY.md) - Como relatar problemas de segurança

### Suporte da comunidade

- **Problemas no GitHub**: [Relate bugs ou solicite recursos](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Discussões no GitHub**: [Faça perguntas e compartilhe ideias](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Problemas do Foundry Local**: [Problemas técnicos com o Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contato

- **Mantenedores**: Consulte [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Problemas de segurança**: Siga as diretrizes de divulgação responsável em [SECURITY.md](SECURITY.md)
- **Suporte da Microsoft**: Para obter suporte empresarial, entre em contato com o atendimento ao cliente da Microsoft

### Recursos adicionais

- **Microsoft Learn**: [Trilhas de aprendizagem sobre IA e aprendizado de máquina](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Documentação do Foundry Local**: [Documentação oficial](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Exemplos da comunidade**: Confira [Discussões no GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) para ver contribuições da comunidade

---

**Este é um repositório educacional voltado ao ensino do desenvolvimento de IA de borda. O principal tipo de contribuição é melhorar o conteúdo educacional e adicionar e/aprimorar aplicativos de exemplo que demonstram conceitos de IA de borda.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->