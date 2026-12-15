# Sessão 1: Introdução ao Foundry Local

## Resumo

Aprenda a instalar, configurar e executar seus primeiros modelos de IA usando o Microsoft Foundry Local. Esta sessão prática oferece uma introdução passo a passo à inferência local, desde a instalação até a criação do seu primeiro aplicativo de chat usando modelos como Phi-4, Qwen e DeepSeek.

**Status da versão:** O Foundry Local é um produto GA, mas o pacote atual do SDK do Python
é classificado como Alpha no PyPI, e a CLI está em versão Preview. Este workshop
usa o pacote atual do SDK em seus exemplos; consulte o [status do pacote](https://pypi.org/project/foundry-local-sdk/)
e o [ciclo de vida da CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
antes de usar essas interfaces em produção.

## Objetivos de aprendizagem

Ao final desta sessão, você será capaz de:

- **Instalar e configurar**: Configurar o Foundry Local e verificar corretamente a instalação
- **Dominar as operações da CLI**: Usar a CLI do Foundry Local para gerenciar e implantar modelos
- **Executar seu primeiro modelo**: Implantar e interagir com sucesso com um modelo de IA local
- **Criar um aplicativo de chat**: Criar um aplicativo de chat básico usando o SDK do Foundry Local para Python
- **Entender a IA local**: Compreender os fundamentos da inferência local e do gerenciamento de modelos

## Pré-requisitos

### Requisitos do sistema

- **Windows**: Windows 11 (22H2 ou posterior) OU **macOS**: macOS 11 ou posterior (suporte limitado)
- **RAM**: Mínimo de 8 GB; recomenda-se 16 GB ou mais
- **Armazenamento**: 10 GB ou mais de espaço livre para os modelos
- **Python**: Versão 3.11 ou posterior instalada
- **Acesso de administrador**: Privilégios de administrador para a instalação

### Ambiente de desenvolvimento

- Visual Studio Code com a extensão do Python (recomendado)
- Acesso à linha de comando (PowerShell no Windows, Terminal no macOS)
- Git para clonar repositórios (opcional)

## Etapas do workshop (30 minutos)

### Etapa 1: instalar o Foundry Local (5 minutos)

#### Instalação no Windows

Instale o Foundry Local usando o gerenciador de pacotes do Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativa: baixe diretamente do [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalação no macOS (Suporte limitado)

> [!NOTE]
> Atualmente, o suporte ao macOS está em versão preview. Consulte a documentação oficial para saber a disponibilidade mais recente.

Se estiver disponível, instale usando o Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativa para usuários do macOS:**
- Use uma VM do Windows 11 (Parallels/UTM) e siga as etapas do Windows
- Execute em um contêiner, se disponível, e configure `FOUNDRY_LOCAL_ENDPOINT`

### Etapa 2: verificar a instalação (3 minutos)

Após a instalação, reinicie o terminal e verifique se o Foundry Local está funcionando:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

A saída esperada deve mostrar informações da versão e os comandos disponíveis.

### Etapa 3: configurar o ambiente do Python (5 minutos)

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

### Etapa 4: executar seu primeiro modelo (7 minutos)

Agora, vamos executar nosso primeiro modelo de IA localmente!

#### Comece com o Phi-4 Mini (Primeiro modelo recomendado)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Este comando baixa o modelo (na primeira vez) e inicia automaticamente o serviço do Foundry Local.

#### Verifique o que está em execução

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Experimente outros modelos

Quando o phi-4-mini estiver funcionando, experimente outros modelos:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Etapa 5: criar seu primeiro aplicativo de chat (10 minutos)

Agora, vamos criar um aplicativo Python que usa os modelos que acabamos de iniciar.

#### Crie o script de chat

Crie um novo arquivo chamado `my_first_chat.py` (ou use o exemplo fornecido):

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
> **Exemplos relacionados**: Para usos mais avançados, consulte:
>
> - **Exemplo de Python**: `Workshop/samples/session01/chat_bootstrap.py` - Inclui respostas em fluxo contínuo e tratamento de erros
> - **Notebook do Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Versão interativa com explicações detalhadas

#### Teste seu aplicativo de chat

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativa: use diretamente os exemplos fornecidos

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Ou explore o notebook interativo
Abra o notebook do workshop/notebooks/session01_chat_bootstrap.ipynb no VS Code

Experimente estas conversas de exemplo:

- "O que é o Microsoft Foundry Local?"
- "Liste 3 benefícios de executar modelos de IA localmente"
- "Ajude-me a entender a IA de borda"

## O que você realizou

Parabéns! Você conseguiu:

1. ✅ **Instalar o Foundry Local** e verificar se está funcionando
2. ✅ **Iniciar seu primeiro modelo de IA** (qwen3-0.6b) localmente
3. ✅ **Testar diferentes modelos** pela linha de comando
4. ✅ **Criar um aplicativo de chat** que se conecta à sua IA local
5. ✅ **Experimentar a inferência de IA local** sem depender da nuvem

## Entenda o que aconteceu

### Inferência de IA local

- Seus modelos de IA são executados inteiramente no seu computador
- Nenhum dado é enviado para a nuvem
- As respostas são geradas localmente usando sua CPU/GPU
- A privacidade e a segurança são preservadas

### Gerenciamento de modelos

- `foundry run` baixa e inicia modelos
- **Foundry Local SDK 2.5.0** inicializa o gerenciador, o serviço Web opcional e o modelo do catálogo
- Os modelos são armazenados em cache localmente para uso futuro
- É possível baixar vários modelos, mas normalmente apenas um é executado por vez
- O serviço gerencia automaticamente o ciclo de vida do modelo

### Abordagens com SDK e CLI

- **Abordagem com CLI**: Gerenciamento manual de modelos com `foundry run <model>`
- **Abordagem com SDK**: Inicialize `FoundryLocalManager` com `Configuration`, depois baixe/e carregue um modelo do catálogo
- **Recomendação**: Use o SDK para aplicativos e a CLI para testes e exploração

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
- **phi-4-mini**: Modelo maior de uso geral
- **qwen2.5-0.5b**: Inferência mais rápida, uso mínimo de memória
- **gpt-oss-20b**: Respostas de maior qualidade; requer mais recursos
- **qwen2.5-coder-0.5b**: Otimizado para programação e tarefas de código

## Solução de problemas

### "Comando Foundry não encontrado"

**Solução:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Falha ao carregar o modelo"

**Solução:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Conexão recusada no localhost"

**Solução:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Próximas etapas

### Próximas ações imediatas

1. **Experimente** diferentes modelos e prompts
2. **Modifique** seu aplicativo de chat para experimentar diferentes modelos
3. **Crie** seus próprios prompts e teste as respostas
4. **Explore** Sessão 2: criação de aplicativos RAG

### Trilha de aprendizagem avançada

1. **Sessão 2**: Crie soluções de IA com RAG (Geração aumentada por recuperação)
2. **Sessão 3**: Compare diferentes modelos de código aberto
3. **Sessão 4**: Trabalhe com modelos de ponta
4. **Sessão 5**: Crie sistemas de IA multiagente

## Variáveis de ambiente (Opcional)

Para usos mais avançados, você pode definir estas variáveis de ambiente:

| Variável | Finalidade | Exemplo |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Modelo padrão a ser usado | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Substituir a URL do endpoint | `http://localhost:<port>/v1` |

Crie um arquivo `.env` no diretório do projeto:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Substitua `<port>` pela porta exibida por `foundry server status`.

## Recursos adicionais

### Documentação

- [Referência do SDK do Foundry Local para Python](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Guia de instalação do Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Catálogo de modelos](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Código de exemplo

- **Exemplo Python da Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Aplicativo de chat completo com respostas em fluxo contínuo
- **Notebook da Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Tutorial interativo
- [Exemplo 01 do Module08](../Module08/samples/01/README.md) - Início rápido de chat REST
- [Exemplo 02 do Module08](../Module08/samples/02/README.md) - Integração com o SDK da OpenAI
- [Exemplo 03 do Module08](../Module08/samples/03/README.md) - Descoberta e avaliação comparativa de modelos

### Comunidade

- [Discussões do Foundry Local no GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Comunidade do Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Duração da sessão**: 30 minutos de atividades práticas + 15 minutos de perguntas e respostas
**Nível de dificuldade**: Iniciante
**Pré-requisitos**: Windows 11/macOS 11 ou posterior, Python 3.11 ou posterior, acesso de administrador

## Cenário de exemplo do workshop

### Contexto do mundo real

**Cenário**: Uma equipe de TI corporativa precisa avaliar a inferência de IA no dispositivo para processar comentários confidenciais de funcionários sem enviar dados a serviços externos.

**Seu objetivo**: Demonstrar que os modelos de IA locais podem fornecer respostas de qualidade com latência inferior a um segundo, mantendo total privacidade dos dados.

### Prompts de teste

Use estes prompts para validar sua configuração:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Critérios de sucesso

- ✅ Todos os prompts recebem respostas em menos de 2 segundos
- ✅ Nenhum dado sai do seu computador local
- ✅ As respostas são relevantes e úteis
- ✅ Seu aplicativo de chat funciona sem problemas

Esta validação garante que sua configuração do Foundry Local está pronta para os workshops avançados das Sessões 2 a 6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->