# ملٹی ایجنٹ آرکیسٹریشن سسٹم - Foundry Local

Microsoft Foundry Local سے تقویت یافتہ ایک جدید ملٹی ایجنٹ سسٹم، جو ذہین ایجنٹ کوآرڈینیشن، مخصوص کاموں کی تفویض اور باہمی اشتراک سے مسائل حل کرنے کے طریقوں کا مظاہرہ کرتا ہے۔

## جائزہ

یہ نمونہ دکھاتا ہے کہ Foundry Local استعمال کرتے ہوئے جدید AI ایجنٹ سسٹم کیسے بنائے جائیں، اور اس میں Microsoft کے فنکشن کالنگ، ایجنٹ آرکیسٹریشن اور باہمی اشتراک پر مبنی AI ورک فلو کے سرکاری طریقے نافذ کیے گئے ہیں۔

## آرکیٹیکچر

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

## اہم خصوصیات

### 🤖 **ذہین ایجنٹ کوآرڈینیشن**
- کاموں کا متحرک تجزیہ اور ایجنٹ کا انتخاب
- کام کے بوجھ کی خودکار تقسیم
- نتائج کا یکجا کرنا اور ترکیب
- ایجنٹس کے درمیان رابطے کے پروٹوکول

### 🔧 **خصوصی ایجنٹ کی اقسام**
- **کوڈ ماہر**: پروگرامنگ، ڈیبگنگ، کوڈ کا جائزہ
- **ڈیٹا تجزیہ کار**: ڈیٹا پراسیسنگ، تصور کاری، بصیرتیں
- **تحقیقی معاون**: معلومات جمع کرنا، خلاصہ سازی
- **تحریری ماہر**: مواد تخلیق کرنا، تدوین، دستاویز نویسی
- **مسئلہ حل کرنے والا**: پیچیدہ استدلال، فیصلہ سازی

### ⚡ **جدید فنکشن کالنگ**
- Microsoft Foundry Local کے فنکشن کالنگ کے طریقے
- ٹائپ سے محفوظ ٹول کی تعریفیں
- پیرامیٹرز کی خودکار توثیق
- خرابیوں سے نمٹنا اور بحالی
- ٹولز کی زنجیربندی اور ترکیب

### 🎯 **ذہین کام کی روٹنگ**
- مقصد کی درجہ بندی اور تجزیہ
- ایجنٹ کی صلاحیتوں سے مطابقت
- لوڈ کی متوازن تقسیم اور اصلاح
- متبادل طریقوں اور اضافی نظام کی مدد سے خرابیوں سے نمٹنا

## پیشگی تقاضے

### سسٹم کے تقاضے
- **Python**: asyncio کی معاونت کے ساتھ 3.11–3.13
- **میموری**: متعدد ایجنٹس کے لیے 16GB یا اس سے زیادہ تجویز کردہ
- **اسٹوریج**: متعدد ماڈلز کے لیے 15GB یا اس سے زیادہ
- **CPU/GPU**: ملٹی کور پروسیسر؛ GPU تجویز کردہ

### انحصار
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" aiohttp pydantic rich typer
```

### Foundry Local کی ترتیب
```powershell
# Install and verify Foundry Local
winget install Microsoft.FoundryLocal
foundry --version

# The SDK resolves, downloads, and loads each selected catalog alias when the sample starts.
```

## فوری آغاز

### 1. بنیادی ملٹی ایجنٹ ورک فلو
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

### 2. حسبِ ضرورت ایجنٹ بنانا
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

### 3. فنکشن کالنگ کا انضمام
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

## پروجیکٹ کی ساخت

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

## ایجنٹ کی اقسام کی تفصیلی وضاحت

### 1. کوڈ ماہر ایجنٹ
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

### 2. تحقیقی معاون ایجنٹ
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

### 3. ڈیٹا تجزیہ ایجنٹ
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

## آرکیسٹریشن کے طریقے

### 1. سلسلہ وار ورک فلو
```python
# Define a sequential workflow
workflow = orchestrator.create_workflow("sequential")
workflow.add_step("research", ResearchAgent, "gather_requirements")
workflow.add_step("design", CodeAgent, "create_architecture")  
workflow.add_step("implement", CodeAgent, "write_code")
workflow.add_step("test", CodeAgent, "create_tests")

result = await workflow.execute("Build a REST API for user management")
```

### 2. متوازی اجرا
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

### 3. ایجنٹ کا متحرک انتخاب
```python
# Automatic agent selection based on task analysis
task = "Create a machine learning model to predict customer churn"

# Orchestrator analyzes task and selects appropriate agents
selected_agents = await orchestrator.analyze_task_requirements(task)
# Returns: [DataAgent, CodeAgent, ResearchAgent]

result = await orchestrator.execute_with_agents(task, selected_agents)
```

## فنکشن کالنگ کا انضمام

### Microsoft Foundry Local کے طریقے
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

## جدید کوآرڈینیشن کی خصوصیات

### 1. سیاق و سباق کا انتظام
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

### 2. نتائج کی ترکیب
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

### 3. معیار کی یقین دہانی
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

## کارکردگی کی اصلاح

### 1. ماڈل لوڈ کی متوازن تقسیم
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

### 2. کیشنگ اور میموری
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

### 3. بیک وقت اجرا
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

## استعمال کی مثالیں

### مثال 1: سافٹ ویئر ڈویلپمنٹ ورک فلو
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

### مثال 2: تحقیق اور تجزیہ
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

### مثال 3: مسئلہ حل کرنے کا سیشن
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

## ترتیب اور تخصیص

### ایجنٹ کی ترتیب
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

### ورک فلو کی تخصیص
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

## نگرانی اور تجزیات

### کارکردگی کی نگرانی
```python
# Monitor orchestrator performance
metrics = await orchestrator.get_performance_metrics()
print(f"Tasks Completed: {metrics.tasks_completed}")
print(f"Average Response Time: {metrics.avg_response_time}s")
print(f"Success Rate: {metrics.success_rate}%")
print(f"Agent Utilization: {metrics.agent_utilization}")
```

### معیار کے پیمانے
```python
# Track output quality
quality_report = await orchestrator.generate_quality_report()
print(f"Output Consistency: {quality_report.consistency_score}")
print(f"Factual Accuracy: {quality_report.accuracy_score}")
print(f"Completeness: {quality_report.completeness_score}")
```

## سیکھنے کے نتائج

یہ نمونہ مکمل کرنے کے بعد، آپ درج ذیل باتیں سمجھ سکیں گے:

1. **ملٹی ایجنٹ سسٹم کا آرکیٹیکچر**
   - ایجنٹ کوآرڈینیشن کے طریقے
   - کام تقسیم کرنے کی حکمتِ عملیاں
   - نتائج کی ترکیب کی تکنیکیں
   - ایجنٹس کے درمیان سیاق و سباق کا انتظام

2. **Microsoft Foundry Local کا انضمام**
   - فنکشن کالنگ کا نفاذ
   - ٹولز کے انضمام کے طریقے
   - متعدد ماڈلز کی آرکیسٹریشن
   - کارکردگی کی اصلاح

3. **جدید AI آرکیسٹریشن**
   - ورک فلو کی تیاری اور اجرا
   - معیار کی یقین دہانی کے طریقۂ کار
   - خرابیوں سے نمٹنا اور بحالی
   - قابلِ توسیع ہونے سے متعلق امور

4. **پروڈکشن سسٹم کا ڈیزائن**
   - نگرانی اور تجزیات
   - ترتیب کا انتظام
   - سیکیورٹی کے بہترین طریقے
   - کارکردگی کو بہتر بنانا

## اگلے مراحل

- **نمونہ 10**: Foundry Local کو ٹولز کے طور پر استعمال کرنے کا انضمام
- **جدید موضوعات**: حسبِ ضرورت ایجنٹ کی تیاری
- **توسیع**: تقسیم شدہ ایجنٹ سسٹمز
- **انضمام**: انٹرپرائز ورک فلو کا انضمام

## تعاون

تعاون سے متعلق ہدایات کے لیے مرکزی ذخیرے کی رہنما ہدایات دیکھیں۔

## لائسنس

یہ نمونہ Microsoft Foundry Local پروجیکٹ کے ہی لائسنس کے تحت ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->