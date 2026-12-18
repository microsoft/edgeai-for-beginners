# Foundry Local ကို ကိရိယာများအဖြစ် ပေါင်းစည်းခြင်း

Microsoft ၏ တရားဝင်ပုံစံများအတိုင်း Microsoft Foundry Local ကို ပိုမိုကြီးမားသော အက်ပလီကေးရှင်းများအတွင်း ခေါ်ယူအသုံးပြုနိုင်သည့် ကိရိယာများအဖြစ် ပေါင်းစည်းရန် ပြည့်စုံသော မူဘောင်တစ်ခု။

## ခြုံငုံသုံးသပ်ချက်

ဤနမူနာတွင် Foundry Local မော်ဒယ်များကို ရှိပြီးသား အက်ပလီကေးရှင်းများ၊ လုပ်ငန်းစဉ်စီးဆင်းမှုများနှင့် ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်များတွင် ပေါင်းစည်းအသုံးပြုနိုင်သည့် ပြန်လည်အသုံးပြုနိုင်သော ကိရိယာများအဖြစ် မည်သို့ဖော်ထုတ်ပေးရမည်ကို ပြသထားသည်။ ကိရိယာပေါင်းစည်းခြင်းနှင့် function ခေါ်ယူခြင်းအတွက် Microsoft က အကြံပြုထားသော ပုံစံများကိုလည်း ဖော်ပြထားသည်။

## အဓိကသဘောတရားများ

### 🔧 **ကိရိယာကို ဦးစားပေးသော ဗိသုကာပုံစံ**
- ခေါ်ယူအသုံးပြုနိုင်သော function များအဖြစ် Foundry Local မော်ဒယ်များ
- စံသတ်မှတ်ထားသော ကိရိယာ အင်တာဖေ့စ်များနှင့် schema များ
- ရှိပြီးသား codebase များနှင့် ချောမွေ့စွာ ပေါင်းစည်းခြင်း
- အမျိုးအစားဘေးကင်းလုံခြုံမှုရှိသော ကိရိယာ သတ်မှတ်ချက်များနှင့် အတည်ပြုစစ်ဆေးခြင်း

### ⚡ **Function ခေါ်ယူမှုပုံစံများ**
- Microsoft Foundry Local ၏ function ခေါ်ယူမှု အကောင်အထည်ဖော်ပုံ
- OpenAI နှင့် ကိုက်ညီသော ကိရိယာ သတ်မှတ်ချက်များ
- ပါရာမီတာများကို အလိုအလျောက် အတည်ပြုစစ်ဆေးခြင်းနှင့် ပြောင်းလဲခြင်း
- အမှားကိုင်တွယ်ခြင်းနှင့် တုံ့ပြန်မှုပုံစံချခြင်း

### 🔌 **ပေါင်းစည်းရေး မူဘောင်များ**
- **LangChain ပေါင်းစည်းမှု**: LangChain ကိရိယာများအတွက် မူရင်းပံ့ပိုးမှု
- **Semantic Kernel**: Microsoft Semantic Kernel function များ
- **REST API**: HTTP အခြေပြု ကိရိယာ endpoint များ
- **CLI ကိရိယာများ**: Command-line interface ပေါင်းစည်းမှု
- **Jupyter Notebooks**: အပြန်အလှန်တုံ့ပြန်နိုင်သော ဖွံ့ဖြိုးရေးကိရိယာများ

### 🎯 **အသုံးပြုမှုကိစ္စ ပုံစံများ**
- ကုဒ်ကို ဆန်းစစ်ခြင်းနှင့် ထုတ်လုပ်ခြင်းဆိုင်ရာ ကိရိယာများ
- အကြောင်းအရာကို စီမံဆောင်ရွက်ခြင်းနှင့် အကျဉ်းချုပ်ခြင်း
- ဒေတာကို ဆန်းစစ်ခြင်းနှင့် မြင်သာအောင် ဖော်ပြခြင်း
- သုတေသနနှင့် အချက်အလက် ရှာဖွေရယူခြင်း
- ဆုံးဖြတ်ချက်ချရာတွင် ပံ့ပိုးပေးသည့် စနစ်များ

## ဗိသုကာပုံစံ

```
┌─────────────────────────────────────────────────────────────────┐
│                    Application Layer                            │
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│  │  LangChain  │  │  Semantic   │  │  Custom     │            │
│  │    Tools    │  │   Kernel    │  │    Apps     │            │
│  └─────────────┘  └─────────────┘  └─────────────┘            │
└─────────────────┬─────────────────┬─────────────────────────────┘
                  │                 │
                  ▼                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Tool Integration Layer                       │
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│  │ Function    │  │   REST      │  │    CLI      │            │
│  │ Registry    │  │  Gateway    │  │  Interface  │            │
│  └─────────────┘  └─────────────┘  └─────────────┘            │
└─────────────────────────┬───────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────────┐
│                Microsoft Foundry Local Service                  │
│                                                                 │
│ • Model Management        • Function Calling Support           │
│ • Inference Engine        • Tool Schema Validation             │
│ • Context Handling        • Response Formatting                │
└─────────────────────────────────────────────────────────────────┘
```

## ကြိုတင်လိုအပ်ချက်များ

### စနစ်လိုအပ်ချက်များ
- **Python**: asyncio ပံ့ပိုးမှုပါဝင်သော 3.11–3.13
- **Node.js**: v18 နှင့်အထက် (JavaScript ပေါင်းစည်းမှုများအတွက်)
- **မမ်မိုရီ**: 12GB နှင့်အထက်ကို အကြံပြုသည်
- **သိုလှောင်မှု**: မော်ဒယ်များနှင့် ကိရိယာများအတွက် 10GB နှင့်အထက်

### အဓိက မှီခိုမှုများ
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" langchain semantic-kernel fastapi uvicorn typer rich
```

### မူဘောင်အလိုက် မှီခိုမှုများ
```bash
# LangChain integration
pip install langchain-openai

# Semantic Kernel integration  
pip install semantic-kernel

# Web framework integration
pip install fastapi uvicorn streamlit gradio

# Development tools
pip install jupyter ipywidgets
```

## အမြန်စတင်ရန်

### ၁။ အခြေခံကိရိယာ ဖန်တီးခြင်း
```python
from foundry_tools import FoundryTool, FoundryToolRegistry

# Create a simple analysis tool
@FoundryTool(
    name="code_analyzer",
    description="Analyze code quality and suggest improvements",
    model="qwen3-0.6b"
)
async def analyze_code(code: str, language: str = "python") -> dict:
    """Analyze code and return quality metrics and suggestions."""
    pass

# Register and use the tool
registry = FoundryToolRegistry()
await registry.register(analyze_code)

result = await registry.call("code_analyzer", {
    "code": "def hello(): print('world')",
    "language": "python"
})
```

### ၂။ LangChain ပေါင်းစည်းမှု
```python
from langchain.tools import BaseTool
from foundry_tools.langchain import FoundryLangChainTool

# Create LangChain-compatible tool
class CodeAnalyzerTool(FoundryLangChainTool):
    name = "code_analyzer"
    description = "Analyze code quality using Foundry Local"
    model = "qwen3-0.6b"
    
    async def _arun(self, code: str, language: str = "python") -> str:
        return await self.foundry_call({
            "code": code,
            "language": language
        })

# Use with a LangChain 1.x agent
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model=model_id,  # Resolved variant ID (model.id) from the Foundry Local SDK
    base_url="http://localhost:<port>/v1",
    api_key="none",
)
agent = create_agent(model=llm, tools=[CodeAnalyzerTool()])
result = await agent.ainvoke({
    "messages": [{"role": "user", "content": "Analyze: def hello(): print('world')"}]
})
```

### ၃။ REST API ပေါင်းစည်းမှု
```python
from fastapi import FastAPI
from foundry_tools.rest import FoundryRESTEndpoint

app = FastAPI()

# Auto-generate REST endpoints from Foundry tools
foundry_api = FoundryRESTEndpoint()
await foundry_api.register_tool("code_analyzer", analyze_code)

# Mount endpoints
app.include_router(foundry_api.router, prefix="/foundry/v1")

# Use via HTTP
# POST /foundry/v1/code_analyzer
# {
#   "code": "def hello(): print('world')",
#   "language": "python"
# }
```

## ပရောဂျက် ဖွဲ့စည်းပုံ

```
10/
├── README.md                    # This documentation
├── requirements.txt             # Python dependencies
├── foundry_tools/
│   ├── __init__.py             # Package initialization
│   ├── core/
│   │   ├── __init__.py
│   │   ├── tool_base.py        # Base tool implementation
│   │   ├── registry.py         # Tool registry
│   │   ├── validation.py       # Schema validation
│   │   └── client.py           # Foundry Local client
│   ├── integrations/
│   │   ├── __init__.py
│   │   ├── langchain.py        # LangChain integration
│   │   ├── semantic_kernel.py  # Semantic Kernel integration
│   │   ├── rest_api.py         # REST API framework
│   │   ├── cli.py              # Command-line interface
│   │   └── jupyter.py          # Jupyter notebook tools
│   ├── frameworks/
│   │   ├── __init__.py
│   │   ├── fastapi_tools.py    # FastAPI integration
│   │   ├── streamlit_tools.py  # Streamlit integration
│   │   ├── gradio_tools.py     # Gradio integration
│   │   └── flask_tools.py      # Flask integration
│   └── tools/
│       ├── __init__.py
│       ├── code_tools.py       # Code analysis tools
│       ├── content_tools.py    # Content processing tools
│       ├── data_tools.py       # Data analysis tools
│       ├── research_tools.py   # Research and retrieval tools
│       └── decision_tools.py   # Decision support tools
├── examples/
│   ├── basic_tools.py          # Simple tool examples
│   ├── langchain_demo.py       # LangChain integration
│   ├── semantic_kernel_demo.py # Semantic Kernel demo
│   ├── rest_api_server.py      # REST API server
│   ├── cli_application.py      # CLI application
│   ├── jupyter_notebook.ipynb  # Interactive notebook
│   ├── streamlit_app.py        # Streamlit application
│   └── production_deployment.py # Production patterns
├── integrations/
│   ├── vscode_extension/       # VS Code extension
│   ├── github_actions/         # CI/CD workflows
│   ├── azure_functions/        # Serverless deployment
│   └── docker_containers/      # Containerization
└── tests/
    ├── test_tools.py           # Tool tests
    ├── test_integrations.py    # Integration tests
    └── test_frameworks.py      # Framework tests
```

## အဓိက ကိရိယာပုံစံများ

### ၁။ Function အခြေပြု ကိရိယာများ
```python
from foundry_tools import FoundryTool
from typing import List, Dict, Any

@FoundryTool(
    name="summarize_content",
    description="Summarize long-form content into key points",
    model="qwen3-0.6b",
    parameters={
        "content": {"type": "string", "description": "Content to summarize"},
        "max_points": {"type": "integer", "description": "Maximum summary points", "default": 5},
        "style": {"type": "string", "description": "Summary style", "enum": ["bullet", "paragraph", "outline"]}
    }
)
async def summarize_content(
    content: str, 
    max_points: int = 5, 
    style: str = "bullet"
) -> Dict[str, Any]:
    """Summarize content using Foundry Local model."""
    
    # The decorator automatically handles:
    # - Parameter validation
    # - Foundry Local client setup
    # - Error handling and logging
    # - Response formatting
    
    system_prompt = f"""
    Summarize the following content into {max_points} key points.
    Use {style} format for the summary.
    """
    
    # This gets automatically routed to Foundry Local
    return {
        "summary": "Generated summary here...",
        "points": max_points,
        "style": style,
        "word_count": len(content.split())
    }
```

### ၂။ Class အခြေပြု ကိရိယာများ
```python
from foundry_tools.core import BaseFoundryTool

class CodeAnalysisTool(BaseFoundryTool):
    """Advanced code analysis tool with state management."""
    
    name = "advanced_code_analyzer"
    description = "Perform comprehensive code analysis"
    model = "qwen3-0.6b"
    
    def __init__(self):
        super().__init__()
        self.analysis_cache = {}
        self.supported_languages = ["python", "javascript", "typescript", "java", "csharp"]
    
    async def validate_input(self, **kwargs) -> bool:
        """Custom input validation."""
        language = kwargs.get("language", "").lower()
        return language in self.supported_languages
    
    async def execute(self, code: str, language: str, analysis_type: str = "full") -> Dict[str, Any]:
        """Execute code analysis."""
        
        # Check cache
        cache_key = f"{hash(code)}_{language}_{analysis_type}"
        if cache_key in self.analysis_cache:
            return self.analysis_cache[cache_key]
        
        # Perform analysis using Foundry Local
        result = await self.foundry_call({
            "system_prompt": f"Analyze this {language} code for {analysis_type} analysis",
            "user_prompt": f"Code to analyze:\n\n```{language}\n{code}\n```",
            "max_tokens": 1000
        })
        
        # Process and cache result
        analysis_result = self.process_analysis_result(result, analysis_type)
        self.analysis_cache[cache_key] = analysis_result
        
        return analysis_result
    
    def process_analysis_result(self, raw_result: str, analysis_type: str) -> Dict[str, Any]:
        """Process the raw analysis result into structured data."""
        # Implementation here
        pass
```

### ၃။ ဒေတာကို စီးဆင်းပေးပို့သော ကိရိယာများ
```python
from foundry_tools import StreamingFoundryTool
from typing import AsyncGenerator

@StreamingFoundryTool(
    name="code_generator",
    description="Generate code with real-time streaming",
    model="qwen2.5-0.5b"
)
async def generate_code(
    specification: str,
    language: str = "python",
    include_tests: bool = False
) -> AsyncGenerator[Dict[str, Any], None]:
    """Generate code with streaming responses."""
    
    # Yield metadata first
    yield {
        "type": "metadata",
        "language": language,
        "include_tests": include_tests,
        "estimated_lines": 50
    }
    
    # Stream code generation
    async for chunk in foundry_stream({
        "prompt": f"Generate {language} code: {specification}",
        "stream": True
    }):
        yield {
            "type": "code_chunk",
            "content": chunk.content,
            "complete": chunk.finish_reason is not None
        }
    
    # Yield final result
    if include_tests:
        async for test_chunk in foundry_stream({
            "prompt": f"Generate unit tests for the above {language} code",
            "stream": True
        }):
            yield {
                "type": "test_chunk", 
                "content": test_chunk.content,
                "complete": test_chunk.finish_reason is not None
            }
```

## ပေါင်းစည်းမှု ဥပမာများ

### LangChain ပေါင်းစည်းမှု
```python
from langchain.agents import create_agent
from foundry_tools.langchain import FoundryToolkit

# Create Foundry-powered toolkit
toolkit = FoundryToolkit()
toolkit.add_tool("code_analyzer", model="qwen3-0.6b")
toolkit.add_tool("content_summarizer", model="qwen2.5-0.5b") 
toolkit.add_tool("research_assistant", model="phi-3.5-mini")

# Create a LangChain 1.x agent with Foundry tools
agent = create_agent(
    model=toolkit.get_llm(),  # Uses Foundry Local as LLM
    tools=toolkit.get_tools(),
    system_prompt="You are a helpful assistant with access to Foundry Local tools.",
)

# Use the agent
result = await agent.ainvoke({
    "messages": [{"role": "user", "content": "Analyze this Python code and summarize any issues you find"}]
})
```

### Semantic Kernel ပေါင်းစည်းမှု
```python
from openai import AsyncOpenAI
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import OpenAIChatCompletion
from foundry_tools.semantic_kernel import FoundryKernelPlugin

# Initialize kernel with Foundry Local
kernel = Kernel()

# Add Foundry Local as chat service through its OpenAI-compatible endpoint
foundry_service = OpenAIChatCompletion(
    service_id="foundry_chat",
    ai_model_id=model_id,  # Resolved variant ID (model.id) from the Foundry Local SDK
    async_client=AsyncOpenAI(base_url="http://localhost:<port>/v1", api_key="none"),
)
kernel.add_service(foundry_service)

# Create and add Foundry plugin
foundry_plugin = FoundryKernelPlugin()
foundry_plugin.add_function("analyze_code", model="qwen3-0.6b")
foundry_plugin.add_function("summarize_text", model="qwen2.5-0.5b")

kernel.add_plugin(foundry_plugin, plugin_name="foundry_tools")

# Use in Semantic Kernel workflows
result = await kernel.invoke(
    plugin_name="foundry_tools",
    function_name="analyze_code",
    code="def hello(): print('world')",
    language="python",
)
```

### FastAPI ပေါင်းစည်းမှု
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from foundry_tools.rest import FoundryRESTFramework

app = FastAPI(title="Foundry Local Tools API")

# Initialize Foundry REST framework
foundry_framework = FoundryRESTFramework()

# Auto-register all available tools
await foundry_framework.auto_register_tools([
    "code_analyzer",
    "content_summarizer", 
    "data_processor",
    "research_assistant"
])

# Mount Foundry endpoints
app.include_router(
    foundry_framework.get_router(),
    prefix="/api/v1/foundry",
    tags=["foundry-tools"]
)

# Custom endpoint using Foundry tools
class AnalysisRequest(BaseModel):
    code: str
    language: str = "python"

@app.post("/api/v1/analyze")
async def analyze_code_endpoint(request: AnalysisRequest):
    try:
        result = await foundry_framework.call_tool(
            "code_analyzer",
            code=request.code,
            language=request.language
        )
        return {"success": True, "analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Health check endpoint
@app.get("/api/v1/health")
async def health_check():
    status = await foundry_framework.get_health_status()
    return {
        "foundry_status": status.foundry_running,
        "active_models": status.loaded_models,
        "available_tools": status.available_tools
    }
```

### Command-line ပေါင်းစည်းမှု
```python
import typer
from rich.console import Console
from rich.table import Table
from foundry_tools.cli import FoundryCLI

app = typer.Typer(name="foundry-tools")
console = Console()
foundry_cli = FoundryCLI()

@app.command()
async def analyze(
    file_path: str = typer.Argument(..., help="Path to code file"),
    language: str = typer.Option("python", help="Programming language"),
    output: str = typer.Option("table", help="Output format (table, json, yaml)")
):
    """Analyze code file using Foundry Local."""
    
    try:
        with open(file_path, 'r') as f:
            code = f.read()
        
        result = await foundry_cli.call_tool(
            "code_analyzer",
            code=code,
            language=language
        )
        
        if output == "table":
            table = Table(title=f"Code Analysis: {file_path}")
            table.add_column("Metric", style="cyan")
            table.add_column("Value", style="magenta")
            
            for key, value in result.items():
                table.add_row(key, str(value))
            
            console.print(table)
        
        elif output == "json":
            console.print_json(data=result)
        
        else:
            console.print(result)
            
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)

@app.command()
async def list_tools():
    """List all available Foundry tools."""
    
    tools = await foundry_cli.list_available_tools()
    
    table = Table(title="Available Foundry Tools")
    table.add_column("Name", style="cyan")
    table.add_column("Description", style="white")
    table.add_column("Model", style="yellow")
    
    for tool in tools:
        table.add_row(
            tool["name"],
            tool["description"][:50] + "..." if len(tool["description"]) > 50 else tool["description"],
            tool["model"]
        )
    
    console.print(table)

if __name__ == "__main__":
    app()
```

## အဆင့်မြင့် ပုံစံများ

### ၁။ ကိရိယာများကို ပေါင်းစပ်ခြင်း
```python
from foundry_tools import CompositeFoundryTool

@CompositeFoundryTool(
    name="full_code_review",
    description="Comprehensive code review using multiple analysis tools"
)
async def comprehensive_code_review(code: str, language: str = "python") -> Dict[str, Any]:
    """Perform comprehensive code review using multiple tools."""
    
    # Run multiple analyses in parallel
    analyses = await asyncio.gather(
        call_tool("code_analyzer", code=code, language=language),
        call_tool("security_scanner", code=code, language=language),
        call_tool("performance_analyzer", code=code, language=language),
        call_tool("style_checker", code=code, language=language)
    )
    
    # Synthesize results
    return await call_tool("analysis_synthesizer", analyses=analyses)
```

### အကြောင်းအရာကို သိရှိတုံ့ပြန်သော ကိရိယာများ
```python
from foundry_tools.context import ContextAwareFoundryTool

class ProjectAnalyzerTool(ContextAwareFoundryTool):
    """Analyze entire project with context awareness."""
    
    async def execute(self, project_path: str, analysis_depth: str = "shallow") -> Dict[str, Any]:
        """Analyze project with full context."""
        
        # Build project context
        context = await self.build_project_context(project_path)
        
        # Analyze with context
        return await self.foundry_call_with_context({
            "prompt": f"Analyze this {context.language} project",
            "context": context.to_dict(),
            "analysis_depth": analysis_depth
        })
    
    async def build_project_context(self, project_path: str) -> ProjectContext:
        """Build comprehensive project context."""
        # Implementation here
        pass
```

### ၃။ ကိရိယာများကို ဆက်တိုက်ချိတ်ဆက်ခြင်း
```python
from foundry_tools.chains import FoundryToolChain

# Define a tool chain for document processing
doc_processing_chain = FoundryToolChain([
    ("extract_text", {"input": "document_path"}),
    ("summarize_content", {"input": "extracted_text", "style": "outline"}),
    ("generate_keywords", {"input": "summary"}),
    ("create_metadata", {"input": ["summary", "keywords"]})
])

# Execute the chain
result = await doc_processing_chain.execute({
    "document_path": "/path/to/document.pdf"
})
```

## စွမ်းဆောင်ရည် မြှင့်တင်ခြင်း

### ၁။ ကက်ရှ်အသုံးပြုမှု နည်းဗျူဟာများ
```python
from foundry_tools.cache import CacheConfig, CacheStrategy

cache_config = CacheConfig(
    strategy=CacheStrategy.LRU,
    max_size=1000,
    ttl=3600,  # 1 hour
    key_generator="content_hash"
)

# Apply to specific tools
@FoundryTool(
    name="cached_analyzer",
    cache_config=cache_config
)
async def cached_code_analyzer(code: str) -> Dict[str, Any]:
    # Expensive analysis that benefits from caching
    pass
```

### ၂။ မော်ဒယ်အစုကို စီမံခန့်ခွဲခြင်း
```python
from foundry_tools.pool import ModelPoolConfig

pool_config = ModelPoolConfig(
    models={
        "qwen3-0.6b": {"instances": 2, "priority": "high"},
        "qwen2.5-0.5b": {"instances": 1, "priority": "medium"},
        "phi-3.5-mini": {"instances": 1, "priority": "low"}
    },
    load_balancing="round_robin",
    health_check_interval=30
)

# Configure tool registry with pool
registry = FoundryToolRegistry(model_pool_config=pool_config)
```

### ၃။ အစုလိုက် စီမံဆောင်ရွက်ခြင်း
```python
from foundry_tools.batch import BatchProcessor

@BatchProcessor(
    batch_size=10,
    timeout=60,
    parallel_batches=3
)
async def batch_code_analysis(code_files: List[str]) -> List[Dict[str, Any]]:
    """Process multiple code files in batches."""
    results = []
    
    for code_file in code_files:
        with open(code_file, 'r') as f:
            code = f.read()
        
        result = await call_tool("code_analyzer", code=code)
        results.append(result)
    
    return results
```

## စောင့်ကြည့်ခြင်းနှင့် မြင်သာမှု

### ၁။ ကိရိယာဆိုင်ရာ မက်ထရစ်များ
```python
from foundry_tools.monitoring import ToolMetrics

# Automatic metrics collection
metrics = await ToolMetrics.get_tool_performance("code_analyzer")
print(f"Average execution time: {metrics.avg_execution_time}s")
print(f"Success rate: {metrics.success_rate}%")
print(f"Cache hit rate: {metrics.cache_hit_rate}%")
```

### ၂။ ကျန်းမာရေးအခြေအနေ စောင့်ကြည့်ခြင်း
```python
from foundry_tools.health import HealthMonitor

health_monitor = HealthMonitor()

# Monitor tool health
health_status = await health_monitor.check_all_tools()
print(f"Healthy tools: {health_status.healthy_count}")
print(f"Failed tools: {health_status.failed_tools}")
```

### ၃။ အသုံးပြုမှုဆိုင်ရာ ခွဲခြမ်းစိတ်ဖြာချက်များ
```python
from foundry_tools.analytics import UsageAnalytics

analytics = UsageAnalytics()

# Track tool usage patterns
usage_report = await analytics.generate_usage_report(
    start_date="2024-01-01",
    end_date="2024-01-31"
)

print(f"Most used tool: {usage_report.most_used_tool}")
print(f"Peak usage time: {usage_report.peak_usage_time}")
```

## သင်ယူရရှိမည့်အချက်များ

ဤနမူနာကို ပြီးဆုံးပါက အောက်ပါတို့ကို နားလည်လာမည်ဖြစ်သည်။

1. **ကိရိယာ ပေါင်းစည်းမှုပုံစံများ**
   - Function အခြေပြုနှင့် class အခြေပြု ကိရိယာ ဒီဇိုင်း
   - Microsoft Foundry Local ပေါင်းစည်းမှုပုံစံများ
   - Schema အတည်ပြုစစ်ဆေးခြင်းနှင့် အမျိုးအစားဘေးကင်းလုံခြုံမှု
   - အမှားကိုင်တွယ်ခြင်းနှင့် ပြန်လည်ထူထောင်ခြင်း

2. **မူဘောင် ပေါင်းစည်းမှု**
   - LangChain ကိရိယာများ ဖန်တီးခြင်း
   - Semantic Kernel function ပေါင်းစည်းမှု
   - REST API မူဘောင် ပေါင်းစည်းမှု
   - CLI အက်ပလီကေးရှင်း ဖွံ့ဖြိုးတည်ဆောက်ခြင်း

3. **ထုတ်လုပ်ရေးပတ်ဝန်းကျင်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ**
   - စွမ်းဆောင်ရည် မြှင့်တင်ရေး နည်းဗျူဟာများ
   - ကက်ရှ်နှင့် ရင်းမြစ်များကို စီမံခန့်ခွဲခြင်း
   - စောင့်ကြည့်ခြင်းနှင့် မြင်သာမှု
   - လုံခြုံရေးနှင့် အတည်ပြုစစ်ဆေးခြင်း

4. **အဆင့်မြင့် ကိရိယာပုံစံများ**
   - ကိရိယာများကို ပေါင်းစပ်ခြင်းနှင့် ဆက်တိုက်ချိတ်ဆက်ခြင်း
   - အကြောင်းအရာကို သိရှိတုံ့ပြန်သော စီမံဆောင်ရွက်မှု
   - အစုလိုက်နှင့် စီးဆင်းမှုအလိုက် လုပ်ဆောင်မှုများ
   - စိတ်ကြိုက် ပေါင်းစည်းမှု ဖွံ့ဖြိုးတည်ဆောက်ခြင်း

## နောက်တစ်ဆင့်များ

- **ပေါင်းစည်းရေး ပရောဂျက်များ**: သင်နှစ်သက်သော မူဘောင်များကို အသုံးပြုပြီး စိတ်ကြိုက် ပေါင်းစည်းမှုများ တည်ဆောက်ပါ
- **ကိရိယာ ဖွံ့ဖြိုးတည်ဆောက်ခြင်း**: သင့်နယ်ပယ်အတွက် အထူးပြု ကိရိယာများ ဖန်တီးပါ
- **စွမ်းဆောင်ရည် ချိန်ညှိခြင်း**: သင့်သီးခြားအသုံးပြုမှုကိစ္စများအတွက် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ပါ
- **ထုတ်လုပ်ရေးတွင် ဖြန့်ချိခြင်း**: လုပ်ငန်းအဆင့် အသုံးပြုမှုအတွက် ကိရိယာများကို အတိုင်းအတာချဲ့ပါ

## ပံ့ပိုးကူညီခြင်း

ပံ့ပိုးကူညီမှုဆိုင်ရာ ညွှန်ကြားချက်များအတွက် ပင်မ repository လမ်းညွှန်ချက်များကို ကြည့်ပါ။

## လိုင်စင်

ဤနမူနာသည် Microsoft Foundry Local ပရောဂျက်နှင့် တူညီသော လိုင်စင်ကို လိုက်နာသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->