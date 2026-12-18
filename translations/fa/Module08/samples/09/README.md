# سامانه ارکستراسیون چندعاملی - Foundry Local

سامانه‌ای پیشرفته و چندعاملی که با Microsoft Foundry Local کار می‌کند و هماهنگی هوشمند عامل‌ها، واگذاری تخصصی وظایف و الگوهای حل مسئله مشارکتی را به نمایش می‌گذارد.

## مرور کلی

این نمونه نشان می‌دهد چگونه با استفاده از Foundry Local سامانه‌های پیچیده عامل‌های هوش مصنوعی بسازید و الگوهای رسمی Microsoft را برای فراخوانی تابع، ارکستراسیون عامل‌ها و گردش‌کارهای مشارکتی هوش مصنوعی پیاده‌سازی کنید.

## معماری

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

## ویژگی‌های کلیدی

### 🤖 **هماهنگی هوشمند عامل‌ها**
- تحلیل پویای وظایف و انتخاب عامل
- توزیع خودکار بار کاری
- تجمیع و ترکیب نتایج
- پروتکل‌های ارتباط میان عامل‌ها

### 🔧 **انواع عامل‌های تخصصی**
- **متخصص کدنویسی**: برنامه‌نویسی، اشکال‌زدایی و بازبینی کد
- **تحلیل‌گر داده**: پردازش داده، مصورسازی و استخراج بینش
- **دستیار پژوهشی**: گردآوری اطلاعات و خلاصه‌سازی
- **متخصص نگارش**: تولید محتوا، ویرایش و مستندسازی
- **حل‌کننده مسئله**: استدلال پیچیده و تصمیم‌گیری

### ⚡ **فراخوانی پیشرفته تابع**
- الگوهای فراخوانی تابع در Microsoft Foundry Local
- تعریف ابزارهای ایمن از نظر نوع
- اعتبارسنجی خودکار پارامترها
- مدیریت خطا و بازیابی
- زنجیره‌سازی و ترکیب ابزارها

### 🎯 **مسیریابی هوشمند وظایف**
- طبقه‌بندی و تحلیل قصد
- تطبیق با قابلیت‌های عامل‌ها
- توازن بار و بهینه‌سازی
- مدیریت جایگزین‌ها و افزونگی

## پیش‌نیازها

### نیازمندی‌های سیستم
- **Python**: نسخه‌های 3.11 تا 3.13 با پشتیبانی از asyncio
- **حافظه**: برای چندین عامل، 16GB یا بیشتر توصیه می‌شود
- **فضای ذخیره‌سازی**: برای چندین مدل، 15GB یا بیشتر
- **CPU/GPU**: پردازنده چندهسته‌ای؛ استفاده از GPU توصیه می‌شود

### وابستگی‌ها
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" aiohttp pydantic rich typer
```

### راه‌اندازی Foundry Local
```powershell
# Install and verify Foundry Local
winget install Microsoft.FoundryLocal
foundry --version

# The SDK resolves, downloads, and loads each selected catalog alias when the sample starts.
```

## شروع سریع

### ۱. گردش‌کار پایه چندعاملی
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

### ۲. ایجاد عامل سفارشی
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

### ۳. یکپارچه‌سازی فراخوانی تابع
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

## ساختار پروژه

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

## نگاهی عمیق به انواع عامل‌ها

### ۱. عامل متخصص کدنویسی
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

### ۲. عامل دستیار پژوهشی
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

### ۳. عامل تحلیل داده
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

## الگوهای ارکستراسیون

### ۱. گردش‌کار ترتیبی
```python
# Define a sequential workflow
workflow = orchestrator.create_workflow("sequential")
workflow.add_step("research", ResearchAgent, "gather_requirements")
workflow.add_step("design", CodeAgent, "create_architecture")  
workflow.add_step("implement", CodeAgent, "write_code")
workflow.add_step("test", CodeAgent, "create_tests")

result = await workflow.execute("Build a REST API for user management")
```

### ۲. اجرای موازی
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

### ۳. انتخاب پویای عامل
```python
# Automatic agent selection based on task analysis
task = "Create a machine learning model to predict customer churn"

# Orchestrator analyzes task and selects appropriate agents
selected_agents = await orchestrator.analyze_task_requirements(task)
# Returns: [DataAgent, CodeAgent, ResearchAgent]

result = await orchestrator.execute_with_agents(task, selected_agents)
```

## یکپارچه‌سازی فراخوانی تابع

### الگوهای Microsoft Foundry Local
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

## قابلیت‌های پیشرفته هماهنگی

### ۱. مدیریت زمینه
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

### ۲. ترکیب نتایج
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

### ۳. تضمین کیفیت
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

## بهینه‌سازی عملکرد

### ۱. متوازن‌سازی بار مدل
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

### ۲. ذخیره‌سازی موقت و حافظه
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

### ۳. اجرای هم‌زمان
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

## نمونه‌های استفاده

### نمونه ۱: گردش‌کار توسعه نرم‌افزار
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

### نمونه ۲: پژوهش و تحلیل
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

### نمونه ۳: جلسه حل مسئله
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

## پیکربندی و سفارشی‌سازی

### پیکربندی عامل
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

### سفارشی‌سازی گردش‌کار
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

## پایش و تحلیل

### ردیابی عملکرد
```python
# Monitor orchestrator performance
metrics = await orchestrator.get_performance_metrics()
print(f"Tasks Completed: {metrics.tasks_completed}")
print(f"Average Response Time: {metrics.avg_response_time}s")
print(f"Success Rate: {metrics.success_rate}%")
print(f"Agent Utilization: {metrics.agent_utilization}")
```

### معیارهای کیفیت
```python
# Track output quality
quality_report = await orchestrator.generate_quality_report()
print(f"Output Consistency: {quality_report.consistency_score}")
print(f"Factual Accuracy: {quality_report.accuracy_score}")
print(f"Completeness: {quality_report.completeness_score}")
```

## دستاوردهای یادگیری

پس از تکمیل این نمونه، با موارد زیر آشنا خواهید شد:

1. **معماری سامانه چندعاملی**
   - الگوهای هماهنگی عامل‌ها
   - راهبردهای توزیع وظایف
   - تکنیک‌های ترکیب نتایج
   - مدیریت زمینه میان عامل‌ها

2. **یکپارچه‌سازی Microsoft Foundry Local**
   - پیاده‌سازی فراخوانی تابع
   - الگوهای یکپارچه‌سازی ابزارها
   - ارکستراسیون چندمدلی
   - بهینه‌سازی عملکرد

3. **ارکستراسیون پیشرفته هوش مصنوعی**
   - طراحی و اجرای گردش‌کار
   - سازوکارهای تضمین کیفیت
   - مدیریت خطا و بازیابی
   - ملاحظات مقیاس‌پذیری

4. **طراحی سامانه آماده تولید**
   - پایش و تحلیل
   - مدیریت پیکربندی
   - بهترین شیوه‌های امنیتی
   - تنظیم عملکرد

## گام‌های بعدی

- **نمونه ۱۰**: یکپارچه‌سازی Foundry Local به‌عنوان ابزار
- **موضوعات پیشرفته**: توسعه عامل سفارشی
- **مقیاس‌پذیری**: سامانه‌های عامل توزیع‌شده
- **یکپارچه‌سازی**: یکپارچه‌سازی گردش‌کار سازمانی

## مشارکت

برای راهنمای مشارکت، به دستورالعمل‌های مخزن اصلی مراجعه کنید.

## مجوز

این نمونه از همان مجوز پروژه Microsoft Foundry Local پیروی می‌کند.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->