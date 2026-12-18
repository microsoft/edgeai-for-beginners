# Multi-Agent Orchestration System - Foundry Local

Microsoft Foundry Local ကို အသုံးပြုထားသော အဆင့်မြင့် multi-agent စနစ်ဖြစ်ပြီး ဉာဏ်ရည်ထက်မြက်သော agent ညှိနှိုင်းဆောင်ရွက်မှု၊ အထူးပြုလုပ်ငန်းတာဝန် လွှဲအပ်မှုနှင့် ပူးပေါင်းပြဿနာဖြေရှင်းမှုပုံစံများကို ပြသထားသည်။

## ခြုံငုံသုံးသပ်ချက်

ဤနမူနာတွင် Foundry Local ကို အသုံးပြု၍ ရှုပ်ထွေးဆန်းပြားသော AI agent စနစ်များ တည်ဆောက်ပုံကို ပြသထားပြီး function calling၊ agent orchestration နှင့် ပူးပေါင်းလုပ်ဆောင်သော AI workflow များအတွက် Microsoft ၏ တရားဝင်ပုံစံများကို အကောင်အထည်ဖော်ထားသည်။

## ဗိသုကာပုံစံ

```
┌─────────────────────────────────────────────────────────────────┐
│                    Agent Orchestration System                   │
├─────────────────┬─────────────────┬─────────────────┬───────────┤
│  Coordinator    │   Specialist    │    Function     │  Context  │
│     Agent       │     Agents      │     Registry    │  Manager  │
│                 │                 │                 │           │
│ • Task Analysis │ • Code Expert   │ • Tool Calling  │ • Memory  │
│ • Agent Router  │ • Data Analyst  │ • Validation    │ • History │
│ • Workflow Mgmt │ • Research Bot  │ • Error Handle  │ • State   │
│ • Result Merge  │ • Writing Aid   │ • Type Safety   │ • Context │
└─────────────────┴─────────────────┴─────────────────┴───────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                Microsoft Foundry Local Service                  │
│                                                                 │
│ • Multi-Model Support     • Function Calling API               │
│ • Concurrent Inference    • Tool Integration                   │
│ • Context Preservation    • Performance Monitoring             │
└─────────────────────────────────────────────────────────────────┘
```

## အဓိကလုပ်ဆောင်ချက်များ

### 🤖 **ဉာဏ်ရည်ထက်မြက်သော Agent ညှိနှိုင်းဆောင်ရွက်မှု**
- လုပ်ငန်းတာဝန်များကို အလိုအလျောက် ခွဲခြမ်းစိတ်ဖြာပြီး agent ရွေးချယ်ခြင်း
- လုပ်ငန်းဝန်ကို အလိုအလျောက် ခွဲဝေခြင်း
- ရလဒ်များကို စုစည်းပေါင်းစပ်ခြင်း
- Agent အချင်းချင်း ဆက်သွယ်ရေးပရိုတိုကောများ

### 🔧 **အထူးပြု Agent အမျိုးအစားများ**
- **ကုဒ်ကျွမ်းကျင်သူ**: ပရိုဂရမ်ရေးသားခြင်း၊ အမှားရှာဖွေပြင်ဆင်ခြင်း၊ ကုဒ်သုံးသပ်ခြင်း
- **ဒေတာလေ့လာဆန်းစစ်သူ**: ဒေတာစီမံဆောင်ရွက်ခြင်း၊ မြင်သာအောင်ဖော်ပြခြင်း၊ အချက်အလက်များ ရှာဖွေဖော်ထုတ်ခြင်း
- **သုတေသနအကူ**: အချက်အလက်စုဆောင်းခြင်း၊ အနှစ်ချုပ်ရေးသားခြင်း
- **စာရေးသားမှု အထူးကျွမ်းကျင်သူ**: အကြောင်းအရာဖန်တီးခြင်း၊ တည်းဖြတ်ခြင်း၊ မှတ်တမ်းပြုစုခြင်း
- **ပြဿနာဖြေရှင်းသူ**: ရှုပ်ထွေးသော ဆင်ခြင်တွေးခေါ်မှု၊ ဆုံးဖြတ်ချက်ချခြင်း

### ⚡ **အဆင့်မြင့် Function Calling**
- Microsoft Foundry Local ၏ function calling ပုံစံများ
- အမျိုးအစားဘေးကင်းမှုရှိသော tool သတ်မှတ်ချက်များ
- ပါရာမီတာများကို အလိုအလျောက် စစ်ဆေးအတည်ပြုခြင်း
- အမှားကိုင်တွယ်ခြင်းနှင့် ပြန်လည်နာလန်ထူခြင်း
- Tool များကို ဆက်စပ်ချိတ်ဆက်၍ ပေါင်းစပ်အသုံးပြုခြင်း

### 🎯 **ဉာဏ်ရည်ထက်မြက်သော လုပ်ငန်းတာဝန် လမ်းကြောင်းသတ်မှတ်ခြင်း**
- ရည်ရွယ်ချက် အမျိုးအစားခွဲခြားခြင်းနှင့် ခွဲခြမ်းစိတ်ဖြာခြင်း
- Agent စွမ်းရည်များနှင့် ကိုက်ညီစွာ ရွေးချယ်ခြင်း
- ဝန်ချိန်ညှိမျှခြင်းနှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
- အစားထိုးရွေးချယ်မှုနှင့် ထပ်ဆောင်းစနစ် ကိုင်တွယ်ခြင်း

## ကြိုတင်လိုအပ်ချက်များ

### စနစ်လိုအပ်ချက်များ
- **Python**: asyncio ပံ့ပိုးမှုပါဝင်သော 3.11–3.13
- **မှတ်ဉာဏ်**: Agent အများအပြားအတွက် 16GB နှင့်အထက် အကြံပြုသည်
- **သိုလှောင်မှု**: မော်ဒယ်အများအပြားအတွက် 15GB နှင့်အထက်
- **CPU/GPU**: Multi-core ပရိုဆက်ဆာ၊ GPU အသုံးပြုရန် အကြံပြုသည်

### မှီခိုလိုအပ်ချက်များ
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" aiohttp pydantic rich typer
```

### Foundry Local စတင်ပြင်ဆင်ခြင်း
```powershell
# Install and verify Foundry Local
winget install Microsoft.FoundryLocal
foundry --version

# The SDK resolves, downloads, and loads each selected catalog alias when the sample starts.
```

## အမြန်စတင်ရန်

### ၁။ အခြေခံ Multi-Agent Workflow
```python
from agentic_system import AgentOrchestrator, CodeAgent, ResearchAgent

# Initialize the orchestrator
orchestrator = AgentOrchestrator()

# Add specialized agents
await orchestrator.add_agent(CodeAgent("qwen3-0.6b"))
await orchestrator.add_agent(ResearchAgent("qwen2.5-0.5b"))

# Execute a complex task
result = await orchestrator.execute_task(
    "Create a Python script that analyzes web traffic data and generates a report"
)

print(result.summary)
```

### ၂။ စိတ်ကြိုက် Agent ဖန်တီးခြင်း
```python
from agentic_system import BaseAgent, tool

class DataAnalystAgent(BaseAgent):
    """Specialized agent for data analysis tasks."""
    
    @tool
    async def analyze_dataset(self, data_path: str, analysis_type: str) -> dict:
        """Analyze a dataset and return insights."""
        # Implementation here
        pass
    
    @tool
    async def create_visualization(self, data: dict, chart_type: str) -> str:
        """Create data visualizations."""
        # Implementation here
        pass

# Use the custom agent
agent = DataAnalystAgent("qwen2.5-0.5b")
result = await agent.analyze_dataset("sales_data.csv", "trend_analysis")
```

### ၃။ Function Calling ပေါင်းစည်းအသုံးပြုခြင်း
```python
# Define tools following Microsoft patterns
tools = [
    {
        "name": "web_search",
        "description": "Search the web for information",
        "parameters": {
            "query": {"description": "Search query", "type": "string"},
            "max_results": {"description": "Maximum results", "type": "integer"}
        }
    },
    {
        "name": "code_analyzer", 
        "description": "Analyze code quality and suggest improvements",
        "parameters": {
            "code": {"description": "Code to analyze", "type": "string"},
            "language": {"description": "Programming language", "type": "string"}
        }
    }
]

# Register tools with orchestrator
orchestrator.register_tools(tools)
```

## ပရောဂျက်ဖွဲ့စည်းပုံ

```
09/
├── README.md                    # This documentation
├── requirements.txt             # Python dependencies  
├── agentic_system/
│   ├── __init__.py             # Package initialization
│   ├── orchestrator.py         # Main orchestrator class
│   ├── base_agent.py           # Base agent implementation
│   ├── specialized_agents/
│   │   ├── __init__.py
│   │   ├── code_agent.py       # Programming specialist
│   │   ├── research_agent.py   # Research specialist  
│   │   ├── data_agent.py       # Data analysis specialist
│   │   ├── writing_agent.py    # Content creation specialist
│   │   └── solver_agent.py     # Problem solving specialist
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── function_registry.py # Tool management
│   │   ├── web_tools.py        # Web interaction tools
│   │   ├── file_tools.py       # File system tools
│   │   ├── code_tools.py       # Code analysis tools
│   │   └── data_tools.py       # Data processing tools
│   ├── coordination/
│   │   ├── __init__.py
│   │   ├── task_router.py      # Task routing logic
│   │   ├── result_merger.py    # Result aggregation
│   │   ├── context_manager.py  # Context and memory
│   │   └── workflow_engine.py  # Workflow management
│   └── utils/
│       ├── __init__.py
│       ├── foundry_client.py   # Foundry Local integration
│       ├── logging_config.py   # Logging setup
│       └── validation.py       # Input validation
├── examples/
│   ├── basic_coordination.py   # Simple multi-agent example
│   ├── complex_workflow.py     # Advanced workflow example
│   ├── custom_agents.py        # Custom agent creation
│   ├── function_calling.py     # Tool integration example
│   └── interactive_demo.py     # Interactive demonstration
├── tools/
│   ├── web_search.py          # Web search implementation
│   ├── code_analyzer.py       # Code analysis tools
│   ├── data_processor.py      # Data processing tools
│   └── file_manager.py        # File system operations
└── tests/
    ├── test_orchestrator.py   # Orchestrator tests
    ├── test_agents.py         # Agent tests
    ├── test_tools.py          # Tool tests
    └── test_integration.py    # Integration tests
```

## Agent အမျိုးအစားများကို အသေးစိတ်လေ့လာခြင်း

### ၁။ ကုဒ်ကျွမ်းကျင်သူ Agent
```python
class CodeAgent(BaseAgent):
    """Expert in programming, debugging, and code review."""
    
    specialties = [
        "code_generation", "debugging", "code_review", 
        "refactoring", "testing", "documentation"
    ]
    
    @tool
    async def generate_code(self, specification: str, language: str) -> str:
        """Generate code from specifications."""
        
    @tool  
    async def debug_code(self, code: str, error_message: str) -> dict:
        """Debug code and suggest fixes."""
        
    @tool
    async def review_code(self, code: str, criteria: list) -> dict:
        """Perform comprehensive code review."""
```

### ၂။ သုတေသနအကူ Agent
```python
class ResearchAgent(BaseAgent):
    """Specialized in information gathering and analysis."""
    
    specialties = [
        "web_research", "information_synthesis", "fact_checking",
        "summarization", "trend_analysis"
    ]
    
    @tool
    async def research_topic(self, topic: str, depth: str) -> dict:
        """Research a topic comprehensively."""
        
    @tool
    async def summarize_information(self, sources: list, style: str) -> str:
        """Summarize information from multiple sources."""
        
    @tool
    async def fact_check(self, claims: list) -> dict:
        """Verify factual claims."""
```

### ၃။ ဒေတာလေ့လာဆန်းစစ်ရေး Agent
```python
class DataAgent(BaseAgent):
    """Expert in data processing and analysis."""
    
    specialties = [
        "data_analysis", "statistical_analysis", "visualization",
        "pattern_recognition", "predictive_modeling"
    ]
    
    @tool
    async def analyze_data(self, dataset: str, analysis_type: str) -> dict:
        """Perform data analysis."""
        
    @tool
    async def create_visualization(self, data: dict, viz_type: str) -> str:
        """Create data visualizations."""
        
    @tool
    async def statistical_test(self, data: dict, test_type: str) -> dict:
        """Perform statistical tests."""
```

## Orchestration ပုံစံများ

### ၁။ အဆင့်ဆင့်လုပ်ဆောင်သော Workflow
```python
# Define a sequential workflow
workflow = orchestrator.create_workflow("sequential")
workflow.add_step("research", ResearchAgent, "gather_requirements")
workflow.add_step("design", CodeAgent, "create_architecture")  
workflow.add_step("implement", CodeAgent, "write_code")
workflow.add_step("test", CodeAgent, "create_tests")

result = await workflow.execute("Build a REST API for user management")
```

### ၂။ တစ်ပြိုင်နက်လုပ်ဆောင်ခြင်း
```python
# Execute tasks in parallel
parallel_tasks = [
    ("research_market", ResearchAgent, "analyze_market_trends"),
    ("analyze_competitors", DataAgent, "competitor_analysis"),
    ("technical_feasibility", CodeAgent, "assess_technical_requirements")
]

results = await orchestrator.execute_parallel(parallel_tasks)
synthesized = await orchestrator.synthesize_results(results)
```

### ၃။ Agent ကို အလိုအလျောက်ရွေးချယ်ခြင်း
```python
# Automatic agent selection based on task analysis
task = "Create a machine learning model to predict customer churn"

# Orchestrator analyzes task and selects appropriate agents
selected_agents = await orchestrator.analyze_task_requirements(task)
# Returns: [DataAgent, CodeAgent, ResearchAgent]

result = await orchestrator.execute_with_agents(task, selected_agents)
```

## Function Calling ပေါင်းစည်းအသုံးပြုခြင်း

### Microsoft Foundry Local ပုံစံများ
```python
# Define tools following Microsoft's function calling schema
def define_foundry_tools():
    return [
        {
            "name": "analyze_code_quality",
            "description": "Analyze code quality and suggest improvements",
            "parameters": {
                "code": {
                    "description": "The source code to analyze",
                    "type": "string"
                },
                "language": {
                    "description": "Programming language",
                    "type": "string"
                },
                "criteria": {
                    "description": "Analysis criteria",
                    "type": "array",
                    "items": {"type": "string"}
                }
            }
        },
        {
            "name": "search_documentation",
            "description": "Search technical documentation",
            "parameters": {
                "query": {"description": "Search query", "type": "string"},
                "source": {"description": "Documentation source", "type": "string"}
            }
        }
    ]

# Integration with Foundry Local
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-09"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()

async def setup_function_calling():
    tools = define_foundry_tools()
    
    # Use the resolved variant ID for OpenAI-compatible requests.
    client = openai.AsyncOpenAI(
        base_url=f"{manager.urls[0]}/v1",
        api_key="none"
    )
    
    # Use tools in conversation
    response = await client.chat.completions.create(
        model=model.id,
        messages=[
            {"role": "user", "content": "Analyze this Python code for quality issues"}
        ],
        tools=[{"type": "function", "function": tool} for tool in tools],
        tool_choice="auto"
    )
    await client.close()

# After all calls finish: manager.stop_web_service(); model.unload(); manager.close()
```

## အဆင့်မြင့် ညှိနှိုင်းဆောင်ရွက်မှု လုပ်ဆောင်ချက်များ

### ၁။ Context စီမံခန့်ခွဲမှု
```python
class ContextManager:
    """Manages shared context across agents."""
    
    async def share_context(self, agent_id: str, context: dict):
        """Share context with specific agent."""
        
    async def get_shared_memory(self) -> dict:
        """Retrieve shared memory state."""
        
    async def update_global_state(self, updates: dict):
        """Update global orchestrator state."""
```

### ၂။ ရလဒ်များ ပေါင်းစပ်ခြင်း
```python
class ResultMerger:
    """Intelligently merge results from multiple agents."""
    
    async def merge_analyses(self, results: list) -> dict:
        """Merge analysis results."""
        
    async def resolve_conflicts(self, conflicting_results: list) -> dict:
        """Resolve conflicting agent outputs."""
        
    async def create_summary(self, all_results: dict) -> str:
        """Create comprehensive summary."""
```

### ၃။ အရည်အသွေးအာမခံမှု
```python
class QualityController:
    """Ensures output quality and consistency."""
    
    async def validate_output(self, result: dict, criteria: list) -> bool:
        """Validate agent output quality."""
        
    async def cross_check_facts(self, claims: list) -> dict:
        """Cross-verify facts across agents."""
        
    async def ensure_consistency(self, outputs: list) -> dict:
        """Ensure consistent outputs."""
```

## စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

### ၁။ မော်ဒယ် ဝန်ချိန်ညှိမျှခြင်း
```python
# Distribute models across agents for optimal resource usage
model_allocation = {
    "code_tasks": "qwen3-0.6b",
    "research_tasks": "qwen2.5-0.5b",
    "analysis_tasks": "phi-3.5-mini",
    "general_tasks": "qwen3-0.6b"
}

orchestrator.configure_model_allocation(model_allocation)
```

### ၂။ သိမ်းဆည်းအသုံးပြုခြင်းနှင့် မှတ်ဉာဏ်
```python
# Implement intelligent caching
cache_config = {
    "response_cache": True,
    "context_cache": True,
    "tool_result_cache": True,
    "cache_ttl": 3600  # 1 hour
}

orchestrator.configure_caching(cache_config)
```

### ၃။ တစ်ပြိုင်နက် လုပ်ဆောင်ခြင်း
```python
# Optimize for parallel processing
concurrency_config = {
    "max_concurrent_agents": 4,
    "agent_pool_size": 8,
    "task_queue_size": 100,
    "timeout_seconds": 300
}

orchestrator.configure_concurrency(concurrency_config)
```

## အသုံးပြုပုံ နမူနာများ

### နမူနာ ၁: ဆော့ဖ်ဝဲဖွံ့ဖြိုးရေး Workflow
```python
async def software_development_workflow():
    """Complete software development using multiple agents."""
    
    # Initialize orchestrator with specialized agents
    orchestrator = AgentOrchestrator()
    await orchestrator.add_agent(ResearchAgent("qwen2.5-0.5b"))
    await orchestrator.add_agent(CodeAgent("qwen3-0.6b"))
    await orchestrator.add_agent(DataAgent("phi-3.5-mini"))
    
    # Define the development task
    task = """
    Create a web application that:
    1. Analyzes user behavior data
    2. Provides real-time analytics dashboard
    3. Includes user authentication
    4. Has comprehensive tests
    """
    
    # Execute coordinated workflow
    result = await orchestrator.execute_workflow(
        task=task,
        workflow_type="software_development",
        quality_gates=["code_review", "testing", "security_check"]
    )
    
    return result
```

### နမူနာ ၂: သုတေသနနှင့် လေ့လာဆန်းစစ်ခြင်း
```python
async def comprehensive_research():
    """Multi-agent research coordination."""
    
    research_query = "Impact of AI on software development productivity"
    
    # Parallel research execution
    tasks = [
        ("literature_review", ResearchAgent, research_query),
        ("data_analysis", DataAgent, "productivity_metrics"),
        ("case_studies", ResearchAgent, "ai_adoption_cases"),
        ("technical_analysis", CodeAgent, "ai_tool_evaluation")
    ]
    
    results = await orchestrator.execute_parallel(tasks)
    
    # Synthesize findings
    final_report = await orchestrator.synthesize_research(
        results=results,
        format="comprehensive_report",
        include_recommendations=True
    )
    
    return final_report
```

### နမူနာ ၃: ပြဿနာဖြေရှင်းသည့် အစီအစဉ်
```python
async def collaborative_problem_solving():
    """Multi-agent collaborative problem solving."""
    
    problem = """
    A company's API response times have increased 300% over the past month.
    Analyze the issue and propose solutions.
    """
    
    # Deploy specialist agents
    investigation_plan = await orchestrator.create_investigation_plan(problem)
    
    agents_deployed = [
        (CodeAgent, "analyze_code_performance"),
        (DataAgent, "analyze_performance_metrics"), 
        (ResearchAgent, "research_similar_issues"),
        (SolverAgent, "propose_solutions")
    ]
    
    # Coordinate investigation
    findings = await orchestrator.coordinate_investigation(
        problem=problem,
        agents=agents_deployed,
        investigation_plan=investigation_plan
    )
    
    # Generate action plan
    action_plan = await orchestrator.create_action_plan(findings)
    
    return action_plan
```

## ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် စိတ်ကြိုက်ပြုလုပ်ခြင်း

### Agent ပြင်ဆင်သတ်မှတ်ခြင်း
```python
# Configure individual agents
agent_configs = {
    "CodeAgent": {
        "model": "qwen3-0.6b",
        "temperature": 0.3,
        "max_tokens": 2000,
        "specialization_level": "expert"
    },
    "ResearchAgent": {
        "model": "qwen2.5-0.5b",
        "temperature": 0.7,
        "max_tokens": 1500,
        "research_depth": "comprehensive"
    }
}

orchestrator.configure_agents(agent_configs)
```

### Workflow ကို စိတ်ကြိုက်ပြုလုပ်ခြင်း
```python
# Custom workflow definitions
custom_workflows = {
    "data_science_project": [
        "data_collection",
        "exploratory_analysis", 
        "model_development",
        "validation_testing",
        "deployment_preparation"
    ],
    "security_audit": [
        "vulnerability_scan",
        "code_review", 
        "penetration_testing",
        "compliance_check",
        "remediation_plan"
    ]
}

orchestrator.register_workflows(custom_workflows)
```

## စောင့်ကြည့်ခြင်းနှင့် ခွဲခြမ်းစိတ်ဖြာမှု

### စွမ်းဆောင်ရည် ခြေရာခံခြင်း
```python
# Monitor orchestrator performance
metrics = await orchestrator.get_performance_metrics()
print(f"Tasks Completed: {metrics.tasks_completed}")
print(f"Average Response Time: {metrics.avg_response_time}s")
print(f"Success Rate: {metrics.success_rate}%")
print(f"Agent Utilization: {metrics.agent_utilization}")
```

### အရည်အသွေးတိုင်းတာချက်များ
```python
# Track output quality
quality_report = await orchestrator.generate_quality_report()
print(f"Output Consistency: {quality_report.consistency_score}")
print(f"Factual Accuracy: {quality_report.accuracy_score}")
print(f"Completeness: {quality_report.completeness_score}")
```

## သင်ယူရရှိမည့် အချက်များ

ဤနမူနာကို ပြီးဆုံးပြီးနောက် အောက်ပါတို့ကို နားလည်လာမည်ဖြစ်သည်-

1. **Multi-Agent စနစ်ဗိသုကာပုံစံ**
   - Agent ညှိနှိုင်းဆောင်ရွက်မှုပုံစံများ
   - လုပ်ငန်းတာဝန် ခွဲဝေမှုနည်းဗျူဟာများ
   - ရလဒ်ပေါင်းစပ်နည်းစနစ်များ
   - Agent များအကြား Context စီမံခန့်ခွဲမှု

2. **Microsoft Foundry Local ပေါင်းစည်းအသုံးပြုမှု**
   - Function calling အကောင်အထည်ဖော်ခြင်း
   - Tool ပေါင်းစည်းအသုံးပြုမှုပုံစံများ
   - မော်ဒယ်အများအပြားကို Orchestration လုပ်ခြင်း
   - စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

3. **အဆင့်မြင့် AI Orchestration**
   - Workflow ဒီဇိုင်းရေးဆွဲခြင်းနှင့် လုပ်ဆောင်ခြင်း
   - အရည်အသွေးအာမခံမှု ယန္တရားများ
   - အမှားကိုင်တွယ်ခြင်းနှင့် ပြန်လည်နာလန်ထူခြင်း
   - ချဲ့ထွင်နိုင်မှုဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

4. **ထုတ်လုပ်မှုသုံး စနစ်ဒီဇိုင်း**
   - စောင့်ကြည့်ခြင်းနှင့် ခွဲခြမ်းစိတ်ဖြာမှု
   - ပြင်ဆင်သတ်မှတ်မှု စီမံခန့်ခွဲခြင်း
   - လုံခြုံရေးဆိုင်ရာ အကောင်းဆုံးကျင့်စဉ်များ
   - စွမ်းဆောင်ရည် ချိန်ညှိခြင်း

## နောက်တစ်ဆင့်များ

- **နမူနာ 10**: Foundry Local ကို Tools အဖြစ် ပေါင်းစည်းအသုံးပြုခြင်း
- **အဆင့်မြင့်ခေါင်းစဉ်များ**: စိတ်ကြိုက် agent ဖန်တီးခြင်း
- **အရွယ်အစားချဲ့ထွင်ခြင်း**: ဖြန့်ဝေထားသော agent စနစ်များ
- **ပေါင်းစည်းအသုံးပြုခြင်း**: လုပ်ငန်းသုံး workflow ပေါင်းစည်းအသုံးပြုခြင်း

## ပံ့ပိုးကူညီခြင်း

ပံ့ပိုးကူညီရန် ညွှန်ကြားချက်များကို ပင်မ repository လမ်းညွှန်ချက်များတွင် ကြည့်ပါ။

## လိုင်စင်

ဤနမူနာသည် Microsoft Foundry Local ပရောဂျက်နှင့် တူညီသောလိုင်စင်ကို လိုက်နာသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->