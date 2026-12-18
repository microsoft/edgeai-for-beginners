# AGENTS.md

> **Guia do Programador para Contribuir para EdgeAI for Beginners**
> 
> Este documento fornece informações abrangentes para programadores, agentes de IA e colaboradores que trabalham neste repositório. Abrange a configuração, os fluxos de trabalho de desenvolvimento, os testes e as melhores práticas.
> 
> **Última atualização**: 12 de dezembro de 2026 | **Versão do documento**: 3.1

## Índice

- [Descrição geral do projeto](#project-overview)
- [Estrutura do repositório](#repository-structure)
- [Pré-requisitos](#prerequisites)
- [Comandos de configuração](#setup-commands)
- [Fluxo de trabalho de desenvolvimento](#development-workflow)
- [Instruções de teste](#testing-instructions)
- [Diretrizes de estilo de código](#code-style-guidelines)
- [Diretrizes para pedidos de incorporação](#pull-request-guidelines)
- [Sistema de tradução](#translation-system)
- [Integração do Foundry Local](#foundry-local-integration)
- [Compilação e implementação](#build-and-deployment)
- [Problemas comuns e resolução de problemas](#common-issues-and-troubleshooting)
- [Recursos adicionais](#additional-resources)
- [Notas específicas do projeto](#project-specific-notes)
- [Obter ajuda](#getting-help)

## Descrição geral do projeto

EdgeAI for Beginners é um repositório educativo abrangente que ensina o desenvolvimento de IA de periferia com modelos de linguagem pequenos (SLMs). O curso abrange os fundamentos da IA de periferia, a implementação de modelos, técnicas de otimização e implementações prontas para produção com o Microsoft Foundry Local e várias estruturas de IA.

**Tecnologias principais:**
- Python 3.8+ para exemplos gerais; Python 3.11+ para exemplos do SDK do Foundry Local
- .NET C# (IA/Exemplos de ML)
- JavaScript/Node.js com Electron (para aplicações de ambiente de trabalho)
- SDK do Microsoft Foundry Local
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Estruturas de IA: LangChain, Semantic Kernel, Chainlit
- Otimização de modelos: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Tipo de repositório:** Repositório de conteúdo educativo com 8 módulos e 10 aplicações de exemplo abrangentes

**Arquitetura:** Percurso de aprendizagem com vários módulos e exemplos práticos que demonstram padrões de implementação de IA de periferia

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

- **Python 3.11+** - Para exemplos do SDK do Foundry Local 2.5.0; outros exemplos poderão ter requisitos próprios
- **Node.js 16+** - Para a aplicação de exemplo Electron
- **Git** - Para controlo de versões
- **Microsoft Foundry Local** - Para executar modelos de IA localmente

### Ferramentas recomendadas

- **Visual Studio Code** - Com as extensões Python, Jupyter e Pylance
- **Windows Terminal** - Para uma melhor experiência de linha de comandos (utilizadores do Windows)
- **Docker** - Para desenvolvimento em contentores (opcional)

### Requisitos do sistema

- **RAM**: 8 GB no mínimo; recomenda-se 16 GB ou mais para cenários com vários modelos
- **Armazenamento**: 10 GB ou mais de espaço livre para modelos e dependências
- **SO**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **Hardware**: CPU com suporte para AVX2; GPU (CUDA, NPU Qualcomm) opcional, mas recomendado

### Conhecimentos necessários

- Conhecimentos básicos de programação em Python
- Familiaridade com interfaces de linha de comandos
- Compreensão dos conceitos de IA/e ML (para o desenvolvimento de exemplos)
- Fluxos de trabalho do Git e processos de pedidos de incorporação

## Comandos de configuração

### Configuração do repositório

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Configuração dos exemplos Python (exemplos de Module08 e Workshop)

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

### Configuração dos exemplos Node.js (Exemplo 08 - Aplicação de chat para Windows)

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

O Foundry Local é necessário para executar os exemplos. Transfira-o e instale-o a partir do repositório oficial:

**Instalação:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manual**: Transfira a partir da [página de versões](https://github.com/microsoft/Foundry-Local/releases)

**Início rápido:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Nota**: O Foundry Local seleciona automaticamente a variante de modelo mais adequada ao seu hardware (GPU CUDA, NPU Qualcomm ou CPU).

### Estado GA e orientações sobre a API

- A Microsoft anunciou a disponibilidade geral do Foundry Local, mas não parta do princípio de que todos os SDK ou ferramentas têm o mesmo ciclo de vida. Em 2026-12-13, o pacote Python mais recente, `foundry-local-sdk` 2.5.0, está classificado como Alpha no PyPI; o pacote anterior, 1.2.4, também está classificado como Alpha. Utilize o pacote 2.5.0 fixado para estes exemplos, mas descreva a respetiva API Python como Alpha até que os metadados oficiais do pacote identifiquem uma versão GA.
- A CLI do Foundry Local está em Pré-visualização no Microsoft Learn. A versão mais recente da CLI é `cli-preview-0.14.0`; descreva as instruções da CLI como Pré-visualização, não como GA.
- Os exemplos na cloud do Azure do curso utilizam a API compatível com OpenAI v1 do Microsoft Foundry Models, disponível em geral. Defina o URL base como `<resource-endpoint>/openai/v1/`; não adicione um parâmetro `api-version` . Atualmente, o curso não utiliza `azure-ai-projects`, por isso, não o adicione como dependência não utilizada.
- O mínimo do cliente OpenAI para Python nos ambientes do curso é `3.68.0`. Mantenha esse requisito mínimo alinhado em todos os ficheiros requirements e células de instalação dos notebooks.

Referências oficiais sobre o estado:

- [Anúncio da disponibilidade geral do Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [SDK Python do Foundry Local no PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referência da CLI do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Ciclo de vida da API v1 do Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [SDK OpenAI para Python no PyPI](https://pypi.org/project/openai/)

## Fluxo de trabalho de desenvolvimento

### Desenvolvimento de conteúdo

Este repositório contém sobretudo **conteúdo educativo em Markdown**. Ao efetuar alterações:

1. Edite os `.md` ficheiros nos diretórios dos módulos adequados
2. Siga os padrões de formatação existentes
3. Certifique-se de que os exemplos de código estão corretos e foram testados
4. Atualize o conteúdo traduzido correspondente, se necessário (ou deixe que a automatização trate disso)

### Desenvolvimento de aplicações de exemplo

Para os exemplos Python do Module08 (exemplos 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Para os exemplos Python do Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Para o exemplo Electron (exemplo 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Testar aplicações de exemplo

Os exemplos Python não têm testes automatizados, mas podem ser validados através da sua execução:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

O exemplo Electron tem uma infraestrutura de testes:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Instruções de teste

### Validação do conteúdo

O repositório utiliza fluxos de trabalho de tradução automatizados. Não é necessário efetuar testes manuais às traduções.

**Validação manual das alterações ao conteúdo:**
1. Reveja a apresentação do Markdown através da pré-visualização dos `.md` ficheiros
2. Verifique se todas as ligações apontam para destinos válidos
3. Teste os excertos de código incluídos na documentação
4. Confirme que as imagens são apresentadas corretamente

### Testes das aplicações de exemplo

**Os exemplos do/Module08/08 (da aplicação Electron) incluem testes abrangentes:**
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

**Os exemplos Python devem ser testados manualmente:**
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

### Conteúdo Markdown

- Utilize uma hierarquia de títulos consistente (# para o título, ## para as secções principais, ### para as subsecções)
- Inclua blocos de código com identificadores de linguagem: ```python, ```bash, ```javascript
- Siga a formatação existente para tabelas, listas e ênfase
- Mantenha as linhas legíveis (procure atingir ~80-100 caracteres, sem ser um limite rígido)
- Utilize ligações relativas para referências internas

### Estilo de código Python

- Siga as convenções PEP 8
- Utilize anotações de tipos quando apropriado
- Inclua docstrings para funções e classes
- Utilize nomes de variáveis significativos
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
- Utilize Prettier para formatar o código
- Utilize a sintaxe moderna ES6+
- Siga os padrões existentes na base de código

## Diretrizes para pedidos de incorporação

### Fluxo de trabalho de contribuição

1. **Crie uma bifurcação do repositório** e crie um novo ramo a partir de `main`
2. **Efetue as alterações** seguindo as diretrizes de estilo de código
3. **Teste exaustivamente** utilizando as instruções de teste acima
4. **Faça commits com mensagens claras** seguindo o formato de commits convencionais
5. **Envie as alterações para a sua bifurcação** e crie um pedido de incorporação
6. **Responda aos comentários** dos responsáveis pela manutenção durante a revisão

### Convenção de nomenclatura dos ramos

- `feature/<module>-<description>` - Para novas funcionalidades ou conteúdo
- `fix/<module>-<description>` - Para correções de erros
- `docs/<description>` - Para melhorias da documentação
- `refactor/<description>` - Para refatorização do código

### Formato das mensagens de commit

Siga [Conventional Commits](https://www.conventionalcommits.org/):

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

Todos os colaboradores têm de seguir o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/). Consulte o ficheiro [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) antes de contribuir.

### Antes de submeter

**Para alterações ao conteúdo:**
- Pré-visualize todos os ficheiros Markdown modificados
- Verifique se as ligações e imagens funcionam
- Procure erros ortográficos e gramaticais

**Para alterações ao código de exemplo (exemplos do/Module08/08):**
```bash
npm run lint
npm test
```

**Para alterações aos exemplos Python:**
- Teste se o exemplo é executado com êxito
- Verifique se o tratamento de erros funciona
- Verifique a compatibilidade com o Foundry Local

### Processo de revisão

- As alterações ao conteúdo educativo são revistas quanto à precisão e clareza
- Os exemplos de código são testados para confirmar o seu funcionamento
- As atualizações das traduções são tratadas automaticamente pelo GitHub Actions

## Sistema de tradução

**IMPORTANTE:** Este repositório utiliza traduções automatizadas através do GitHub Actions.

- As traduções estão no `/translations/` diretório (mais de 50 idiomas)
- Automatizadas através do `co-op-translator.yml` fluxo de trabalho
- **NÃO edite manualmente os ficheiros de tradução** - serão substituídos
- Edite apenas os ficheiros de origem em inglês na raiz e nos diretórios dos módulos
- As traduções são geradas automaticamente quando se envia uma alteração para o ramo `main` branch

## Integração do Foundry Local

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

### Utilização do SDK (Python)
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

### Variáveis de ambiente para exemplos

A maioria dos exemplos utiliza estas variáveis de ambiente:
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

**Nota**: O SDK do Foundry Local 2.5.0 executa a inferência no próprio processo por predefinição. Os exemplos que utilizam HTTP compatível com OpenAI têm de iniciar explicitamente o serviço Web opcional e utilizar o URL indicado. Os alias do catálogo e as variantes disponíveis dependem do hardware e podem mudar ao longo do tempo. O pacote Python está classificado como Alpha; a CLI está em Pré-visualização.

## Compilação e implementação

### Implementação do conteúdo

Este repositório é sobretudo documentação — não é necessário um processo de compilação para o conteúdo.

### Compilação das aplicações de exemplo

**Aplicação Electron (exemplos do/Module08/08):**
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

**Exemplos Python:**
Não é necessário um processo de compilação — os exemplos são executados diretamente com o interpretador Python.

## Problemas comuns e resolução de problemas

> **Sugestão**: Consulte os [problemas no GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) para encontrar problemas conhecidos e soluções.

### Problemas críticos (Bloqueante)

#### O Foundry Local não está em execução
**Problema:** Os exemplos falham com erros de ligação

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

#### Problemas com ambientes virtuais Python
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
**Problema:** Falhas de npm install ou de compilação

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
**Problema:** O pedido de incorporação da tradução entra em conflito com as suas alterações

**Solução:**
- Edite apenas os ficheiros de origem em inglês
- Deixe que o fluxo de trabalho de tradução automatizado trate das traduções
- Se ocorrerem conflitos, integre `main` no seu ramo depois de as traduções serem incorporadas

#### Falhas na transferência de modelos
**Problema:** O Foundry Local não consegue transferir modelos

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

### Percursos de aprendizagem
- **Percurso para principiantes:** Módulos 01-02 (7-9 horas)
- **Percurso intermédio:** Módulos 03-04 (9-11 horas)
- **Percurso avançado:** Módulos 05-07 (12-15 horas)
- **Percurso especializado:** Módulo 08 (8-10 horas)
- **Workshop prático:** Materiais do Workshop (6-8 horas)

### Conteúdo principal dos módulos
- **Module01:** Fundamentos de IA de periferia e estudos de caso do mundo real
- **Module02:** Modelos de linguagem pequenos (SLM) e arquiteturas
- **Module03:** Estratégias de implementação local e na cloud
- **Módulo 04:** Otimização de modelos com várias estruturas de trabalho (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Módulo 05:** SLMOps - operações em produção
- **Módulo 06:** Agentes de IA e chamadas de funções
- **Módulo 07:** Implementações específicas da plataforma
- **Módulo 08:** Kit de ferramentas Foundry Local com 10 exemplos abrangentes

### Dependências externas
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Ambiente de execução de modelos de IA locais com API compatível com OpenAI
  - [Documentação](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Estrutura de trabalho de otimização
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Kit de ferramentas de otimização de modelos
- [OpenVINO](https://docs.openvino.ai/) - Kit de ferramentas de otimização da Intel

## Notas específicas do projeto

### Aplicações de exemplo do Módulo 08

O repositório inclui 10 aplicações de exemplo abrangentes:

1. **01-REST Chat Quickstart** - Integração básica do SDK OpenAI
2. **02-OpenAI SDK Integration** - Funcionalidades avançadas do SDK
3. **03-Model Discovery & Benchmarking** - Ferramentas de comparação de modelos
4. **04-Chainlit RAG Application** - Geração aumentada por recuperação
5. **05-Multi-Agent Orchestration** - Coordenação básica de agentes
6. **06-Models-as-Tools Router** - Encaminhamento inteligente de modelos
7. **07-Direct API Client** - Integração de API de baixo nível
8. **08-Windows 11 Chat App** - Aplicação de ambiente de trabalho Electron nativa
9. **09-Advanced Multi-Agent System** - Orquestração complexa de agentes
10. **10-Foundry Tools Framework** - Integração com LangChain/e Semantic Kernel

### Aplicações de exemplo do workshop

O workshop inclui 6 sessões progressivas com implementações práticas:

1. **Sessão 01** - Configuração inicial do chat com integração do Foundry Local
2. **Sessão 02** - Pipeline RAG e avaliação com RAGAS
3. **Sessão 03** - Avaliação comparativa de modelos de código aberto
4. **Sessão 04** - Comparação e seleção de modelos
5. **Sessão 05** - Sistemas de orquestração multiagente
6. **Sessão 06** - Encaminhamento de modelos e gestão de pipelines

Cada exemplo demonstra diferentes aspetos do desenvolvimento de IA na periferia com o Foundry Local.

### Considerações de desempenho

- Os SLMs estão otimizados para implementação na periferia (2-16 GB de RAM)
- A inferência local proporciona tempos de resposta de 50-500 ms
- As técnicas de quantização permitem reduzir o tamanho em 75%, mantendo 85% do desempenho
- Capacidades de conversação em tempo real com modelos locais

### Segurança e privacidade

- Todo o processamento é efetuado localmente — não são enviados dados para a cloud
- Adequado para aplicações sensíveis em termos de privacidade (saúde, finanças)
- Cumpre os requisitos de soberania dos dados
- O Foundry Local é executado inteiramente em hardware local

## Obter ajuda

### Documentação

- **README principal**: [README.md](README.md) - Visão geral do repositório e percursos de aprendizagem
- **Guia de estudo**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Recursos de aprendizagem e cronograma
- **Suporte**: [SUPPORT.md](SUPPORT.md) - Como obter ajuda
- **Segurança**: [SECURITY.md](SECURITY.md) - Comunicação de problemas de segurança

### Suporte da comunidade

- **Problemas do GitHub**: [Comunicar erros ou solicitar funcionalidades](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Debates do GitHub**: [Fazer perguntas e partilhar ideias](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Problemas do Foundry Local**: [Problemas técnicos com o Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contacto

- **Responsáveis pela manutenção**: Consulte [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Problemas de segurança**: Siga as práticas de divulgação responsável descritas em [SECURITY.md](SECURITY.md)
- **Suporte da Microsoft**: Para obter suporte empresarial, contacte o serviço de apoio ao cliente da Microsoft

### Recursos adicionais

- **Microsoft Learn**: [Percursos de aprendizagem sobre IA e aprendizagem automática](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Documentação do Foundry Local**: [Documentação oficial](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Exemplos da comunidade**: Consulte [Debates do GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) para ver contribuições da comunidade

---

**Este é um repositório educativo dedicado ao ensino do desenvolvimento de IA na periferia. A principal forma de contribuir consiste em melhorar o conteúdo educativo e adicionar/melhorar aplicações de exemplo que demonstrem conceitos de IA na periferia.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->