# Session 1: How to Start with Foundry Local

## Short Summary

Learn how to install, configure, and run your first AI models with Microsoft Foundry Local. This hands-on session go show you step by step how local inference dey work, from installation reach building your first chat application with models like Phi-4, Qwen, and DeepSeek.

**Release status:** Foundry Local na GA product, but the current Python SDK
package get Alpha classification for PyPI and the CLI still dey Preview. This workshop
dey use the current SDK package for im samples; check the [package status](https://pypi.org/project/foundry-local-sdk/)
and [CLI lifecycle](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
before you use those interfaces for production.

## Wetin You Go Learn

By the time this session finish, you go fit:

- **Install and Configure**: Set up Foundry Local and verify say installation correct
- **Master CLI Operations**: Use Foundry Local CLI to manage and deploy models
- **Run Your First Model**: Deploy and interact with local AI model successfully
- **Build Chat App**: Create basic chat application with Foundry Local Python SDK
- **Understand Local AI**: Understand the basics of local inference and model management

## Wetin You Need First

### System Requirements

- **Windows**: Windows 11 (22H2 or later) OR **macOS**: macOS 11+ (limited support)
- **RAM**: At least 8GB, but 16GB+ na better
- **Storage**: At least 10GB free space for models
- **Python**: Python 3.11 or later don dey installed
- **Admin Access**: Administrator permission to install am

### Development Environment

- Visual Studio Code with Python extension (na wetin we recommend)
- Command line access (PowerShell for Windows, Terminal for macOS)
- Git to clone repositories (optional)

## Workshop Plan (30 minutes)

### Step 1: Install Foundry Local (5 minutes)

#### Windows Installation

Install Foundry Local with Windows package manager:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Another way: Download directly from [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS Installation (Limited Support)

> [!NOTE]
> macOS support still dey preview. Check official documentation to see the latest availability.

If e dey available, install am with Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Another option for macOS users:**
- Use Windows 11 VM (Parallels/UTM) and follow the Windows steps
- Run am through container if e dey available, then configure am `FOUNDRY_LOCAL_ENDPOINT`

### Step 2: Verify Installation (3 minutes)

After installation, restart your terminal and check say Foundry Local dey work:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

The expected output suppose show version information and available commands.

### Step 3: Set Up Python Environment (5 minutes)

Create separate Python environment for this workshop:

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

### Step 4: Run Your First Model (7 minutes)

Now make we run our first AI model locally!

#### Start with Phi-4 Mini (First Model We Recommend)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> This command go download the model (the first time) and e go start the Foundry Local service automatically.

#### Check Wetin Dey Run

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Try Different Models

Once phi-4-mini dey work, try other models:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Step 5: Build Your First Chat Application (10 minutes)

Now make we create Python application wey dey use the models we just start.

#### Create the Chat Script

Create new file wey dem call `my_first_chat.py` (or use the sample we provide):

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
> **Related Examples**: To see more advanced usage, check:
>
> - **Python Sample**: `Workshop/samples/session01/chat_bootstrap.py` - E get streaming responses and error handling
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interactive version with detailed explanations

#### Test Your Chat Application

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Another way: Use the samples we provide directly

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Or explore the interactive notebook
Open Workshop/notebooks/session01_chat_bootstrap.ipynb for VS Code

Try these example conversations:

- "Wetin be Microsoft Foundry Local?"
- "List 3 benefits of running AI models locally"
- "Help me understand edge AI"

## Wetin You Don Do

Congratulations! You don successfully:

1. ✅ **Install Foundry Local** and confirm say e dey work
2. ✅ **Start your first AI model** (qwen3-0.6b) locally
3. ✅ **Test different models** through command line
4. ✅ **Build chat application** wey connect to your local AI
5. ✅ **Try local AI inference** without depending on cloud

## Understand Wetin Happen

### Local AI Inference

- Your AI models dey run completely for your computer
- No data dey go to cloud
- CPU dey generate responses locally/GPU
- Privacy and security dey protected

### Model Management

- `foundry run` dey download and start models
- **Foundry Local SDK 2.5.0** dey initialize the manager, optional web service, and catalog model
- Models dey cache locally so you fit use dem again later
- You fit download plenty models, but normally na one dey run at a time
- The service dey manage model lifecycle automatically

### SDK vs CLI Ways

- **CLI Approach**: Manage models by hand with `foundry run <model>`
- **SDK Approach**: Initialize `FoundryLocalManager` with `Configuration`, then download/load one catalog model
- **Recommendation**: Use SDK for applications, and CLI for testing and exploring

## Common Commands Reference

### Important CLI Commands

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

### Models We Recommend

- **qwen3-0.6b**: Small starter model wey fit run with CPU
- **phi-4-mini**: Bigger model wey fit do general work
- **qwen2.5-0.5b**: Inference wey fast pass, and e no use plenty memory
- **gpt-oss-20b**: Responses wey get better quality, but e need more resources
- **qwen2.5-coder-0.5b**: Dem optimize am for programming and code work

## How to Fix Problems

### "Foundry command not found"

**Solution:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Model failed to load"

**Solution:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Connection refused on localhost"

**Solution:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Next Steps

### Things to Do Next

1. **Try** different models and prompts
2. **Change** your chat application so you fit try different models
3. **Create** your own prompts and test the responses
4. **Explore** Session 2: Building RAG applications

### Advanced Learning Path

1. **Session 2**: Build AI solutions with RAG (Retrieval-Augmented Generation)
2. **Session 3**: Compare different open-source models
3. **Session 4**: Work with cutting-edge models
4. **Session 5**: Build multi-agent AI systems

## Environment Variables (Optional)

If you wan do more advanced things, you fit set these environment variables:

| Variable | Wetin E Do | Example |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Default model wey you go use | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Change endpoint URL | `http://localhost:<port>/v1` |

Create `.env` file for your project directory:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Replace `<port>` with the port wey `foundry server status`.

## Additional Resources

### Documentation

- [Foundry Local Python SDK Reference](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local Installation Guide](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Model Catalog](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Sample Code

- **Session01 Python Sample**: `Workshop/samples/session01/chat_bootstrap.py` - Complete chat app with streaming
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interactive tutorial
- [Module08 Sample 01](../Module08/samples/01/README.md) - REST Chat Quickstart
- [Module08 Sample 02](../Module08/samples/02/README.md) - OpenAI SDK Integration
- [Module08 Sample 03](../Module08/samples/03/README.md) - Model Discovery & Benchmarking

### Community

- [Foundry Local GitHub Discussions](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI Community](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Session Duration**: 30 minutes hands-on + 15 minutes Q&A
**Difficulty Level**: Beginner
**Wetin You Need First**: Windows 11/macOS 11+, Python 3.11+, Admin access

## Example Scenario for the Workshop

### Real-World Context

**Scenario**: Enterprise IT team need to check on-device AI inference for processing sensitive employee feedback without sending data to outside services.

**Your Goal**: Show say local AI models fit give quality responses in less than one second while keeping all data private.

### Test Prompts

Use these prompts to check your setup:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Success Criteria

- ✅ All prompts get responses within 2 seconds
- ✅ No data comot from your local machine
- ✅ Responses dey relevant and helpful
- ✅ Your chat application dey work smoothly

This check go make sure say your Foundry Local setup don ready for the advanced workshops for Sessions 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->