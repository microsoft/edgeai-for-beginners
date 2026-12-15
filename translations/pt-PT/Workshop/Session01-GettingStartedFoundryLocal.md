# Sessão 1: Introdução ao Foundry Local

## Resumo

Aprenda a instalar, configurar e executar os seus primeiros modelos de IA com o Microsoft Foundry Local. Esta sessão prática apresenta passo a passo a inferência local, desde a instalação até à criação da sua primeira aplicação de chat com modelos como Phi-4, Qwen e DeepSeek.

**Estado da versão:** O Foundry Local é um produto GA, mas o pacote atual do SDK de Python
está classificado como Alpha no PyPI e a CLI está em versão Preview. Este workshop
utiliza o pacote atual do SDK nos exemplos; consulte o [estado do pacote](https://pypi.org/project/foundry-local-sdk/)
e o [ciclo de vida da CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
antes de utilizar estas interfaces em produção.

## Objetivos de aprendizagem

No final desta sessão, será capaz de:

- **Instalação e configuração**: Configurar o Foundry Local e verificar corretamente a instalação
- **Domínio das operações da CLI**: Utilizar a CLI do Foundry Local para gerir e implementar modelos
- **Executar o primeiro modelo**: Implementar e interagir com êxito com um modelo de IA local
- **Criar uma aplicação de chat**: Criar uma aplicação de chat básica com o SDK de Python do Foundry Local
- **Compreender a IA local**: Compreender os fundamentos da inferência local e da gestão de modelos

## Pré-requisitos

### Requisitos do sistema

- **Windows**: Windows 11 (22H2 ou posterior) OU **macOS**: macOS 11+ (suporte limitado)
- **RAM**: Mínimo de 8 GB; recomendados 16 GB ou mais
- **Armazenamento**: 10 GB ou mais de espaço livre para os modelos
- **Python**: Versão 3.11 ou posterior instalada
- **Acesso de administrador**: Privilégios de administrador para a instalação

### Ambiente de desenvolvimento

- Visual Studio Code com a extensão Python (recomendado)
- Acesso à linha de comandos (PowerShell no Windows, Terminal no macOS)
- Git para clonar repositórios (opcional)

## Plano do workshop (30 minutos)

### Passo 1: Instalar o Foundry Local (5 minutos)

#### Instalação no Windows

Instale o Foundry Local com o gestor de pacotes do Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativa: transfira diretamente de [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalação no macOS (Suporte limitado)

> [!NOTE]
> O suporte para macOS está atualmente em versão Preview. Consulte a documentação oficial para obter as informações mais recentes sobre a disponibilidade.

Se estiver disponível, instale com o Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativa para utilizadores do macOS:**
- Utilize uma máquina virtual com Windows 11 (Parallels/UTM) e siga os passos para Windows
- Execute num contentor, se disponível, e configure-o `FOUNDRY_LOCAL_ENDPOINT`

### Passo 2: Verificar a instalação (3 minutos)

Após a instalação, reinicie o terminal e verifique se o Foundry Local está a funcionar:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

O resultado esperado deverá apresentar informações sobre a versão e os comandos disponíveis.

### Passo 3: Configurar o ambiente Python (5 minutos)

Crie um ambiente Python dedicado para este workshop:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Passo 4: Executar o primeiro modelo (7 minutos)

Agora, vamos executar o nosso primeiro modelo de IA localmente!

#### Comece com o Phi-4 Mini (Primeiro modelo recomendado)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Este comando transfere o modelo (na primeira utilização) e inicia automaticamente o serviço do Foundry Local.

#### Verificar o que está em execução

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Experimentar outros modelos

Depois de o phi-4-mini estar a funcionar, experimente outros modelos:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Passo 5: Criar a primeira aplicação de chat (10 minutos)

Agora, vamos criar uma aplicação Python que utiliza os modelos que acabámos de iniciar.

#### Criar o script de chat

Crie um novo ficheiro com o nome `my_first_chat.py` (ou utilize o exemplo fornecido):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Exemplos relacionados**: Para obter exemplos de utilização mais avançada, consulte:
>
> - **Exemplo de Python**: `Workshop/samples/session01/chat_bootstrap.py` - Inclui respostas em fluxo contínuo e tratamento de erros
> - **Bloco de notas Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Versão interativa com explicações detalhadas

#### Testar a aplicação de chat

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativa: utilize diretamente os exemplos fornecidos

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Ou explore o bloco de notas interativo
Abra os blocos de notas do workshop/notebooks/session01_chat_bootstrap.ipynb no VS Code

Experimente estas conversas de exemplo:

- «O que é o Microsoft Foundry Local?»
- «Indica 3 vantagens de executar modelos de IA localmente»
- «Ajuda-me a compreender a IA de periferia»

## O que conseguiu fazer

Parabéns! Conseguiu:

1. ✅ **Instalar o Foundry Local** e verificar se está a funcionar
2. ✅ **Iniciar o primeiro modelo de IA** (qwen3-0.6b) localmente
3. ✅ **Testar vários modelos** através da linha de comandos
4. ✅ **Criar uma aplicação de chat** que se liga à sua IA local
5. ✅ **Experimentar a inferência de IA local** sem dependências da cloud

## Compreender o que aconteceu

### Inferência de IA local

- Os seus modelos de IA são executados inteiramente no seu computador
- Não são enviados dados para a cloud
- As respostas são geradas localmente, utilizando a CPU/GPU
- A privacidade e a segurança são asseguradas

### Gestão de modelos

- `foundry run` transfere e inicia modelos
- **Foundry Local SDK 2.5.0** inicializa o gestor, o serviço Web opcional e o modelo do catálogo
- Os modelos são armazenados localmente em cache para utilização futura
- É possível transferir vários modelos, mas normalmente apenas um é executado de cada vez
- O serviço gere automaticamente o ciclo de vida dos modelos

### Abordagens com o SDK e a CLI

- **Abordagem com a CLI**: Gestão manual de modelos com `foundry run <model>`
- **Abordagem com o SDK**: Inicialize `FoundryLocalManager` com `Configuration`, depois transfira/e carregue um modelo do catálogo
- **Recomendação**: Utilize o SDK para aplicações e a CLI para testes e exploração

## Referência de comandos comuns

### Comandos essenciais da CLI

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Recomendações de modelos

- **qwen3-0.6b**: Modelo inicial compacto, compatível com CPU
- **phi-4-mini**: Modelo de uso geral de maiores dimensões
- **qwen2.5-0.5b**: Inferência mais rápida e utilização mínima de memória
- **gpt-oss-20b**: Respostas de maior qualidade; requer mais recursos
- **qwen2.5-coder-0.5b**: Otimizado para programação e tarefas de código

## Resolução de problemas

### «Comando Foundry não encontrado»

**Solução:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «Falha ao carregar o modelo»

**Solução:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «Ligação recusada em localhost»

**Solução:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Próximos passos

### Próximas ações imediatas

1. **Experimente** diferentes modelos e instruções
2. **Modifique** a sua aplicação de chat para experimentar diferentes modelos
3. **Crie** as suas próprias instruções e teste as respostas
4. **Explore** Sessão 2: Criar aplicações RAG

### Percurso de aprendizagem avançada

1. **Sessão 2**: Criar soluções de IA com RAG (Geração Aumentada por Recuperação)
2. **Sessão 3**: Comparar diferentes modelos de código aberto
3. **Sessão 4**: Trabalhar com modelos de vanguarda
4. **Sessão 5**: Criar sistemas de IA multiagente

## Variáveis de ambiente (Opcional)

Para uma utilização mais avançada, pode definir estas variáveis de ambiente:

| Variável | Finalidade | Exemplo |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Modelo predefinido a utilizar | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Substituir o URL do ponto final | `http://localhost:<port>/v1` |

Crie um ficheiro `.env` no diretório do projeto:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Substitua `<port>` pela porta apresentada por `foundry server status`.

## Recursos adicionais

### Documentação

- [Referência do SDK de Python do Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Guia de instalação do Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Catálogo de modelos](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Código de exemplo

- **Exemplo de Python da Sessão 01**: `Workshop/samples/session01/chat_bootstrap.py` - Aplicação de chat completa com respostas em fluxo contínuo
- **Bloco de notas da Sessão 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Tutorial interativo
- [Exemplo 01 do Módulo 08](../Module08/samples/01/README.md) - Início rápido de chat REST
- [Exemplo 02 do Módulo 08](../Module08/samples/02/README.md) - Integração com o SDK OpenAI
- [Exemplo 03 do Módulo 08](../Module08/samples/03/README.md) - Descoberta e avaliação comparativa de modelos

### Comunidade

- [Debates no GitHub do Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Comunidade Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Duração da sessão**: 30 minutos de prática + 15 minutos de perguntas e respostas
**Nível de dificuldade**: Iniciante
**Pré-requisitos**: Windows 11/macOS 11+, Python 3.11+, acesso de administrador

## Cenário de exemplo do workshop

### Contexto do mundo real

**Cenário**: Uma equipa de TI empresarial precisa de avaliar a inferência de IA no dispositivo para processar comentários confidenciais dos colaboradores sem enviar dados para serviços externos.

**O seu objetivo**: Demonstrar que os modelos de IA locais podem fornecer respostas de qualidade com latência inferior a um segundo, mantendo a privacidade total dos dados.

### Instruções de teste

Utilize estas instruções para validar a sua configuração:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Critérios de sucesso

- ✅ Todas as instruções recebem respostas em menos de 2 segundos
- ✅ Nenhum dado sai do seu computador local
- ✅ As respostas são pertinentes e úteis
- ✅ A sua aplicação de chat funciona sem problemas

Esta validação garante que a configuração do Foundry Local está pronta para os workshops avançados das Sessões 2 a 6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->