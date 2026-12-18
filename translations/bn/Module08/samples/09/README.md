# মাল্টি-এজেন্ট অর্কেস্ট্রেশন সিস্টেম - Foundry Local

Microsoft Foundry Local দ্বারা চালিত একটি উন্নত মাল্টি-এজেন্ট সিস্টেম, যা বুদ্ধিদীপ্ত এজেন্ট সমন্বয়, বিশেষায়িত কাজ বণ্টন এবং সহযোগিতামূলক সমস্যা সমাধানের ধরন প্রদর্শন করে।

## সংক্ষিপ্ত বিবরণ

এই নমুনায় Foundry Local ব্যবহার করে কীভাবে অত্যাধুনিক AI এজেন্ট সিস্টেম তৈরি করতে হয়, তা দেখানো হয়েছে। এতে ফাংশন কলিং, এজেন্ট অর্কেস্ট্রেশন এবং সহযোগিতামূলক AI কর্মপ্রবাহের জন্য Microsoft-এর আনুষ্ঠানিক পদ্ধতিগুলো বাস্তবায়ন করা হয়েছে।

## আর্কিটেকচার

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

## মূল বৈশিষ্ট্য

### 🤖 **বুদ্ধিদীপ্ত এজেন্ট সমন্বয়**
- গতিশীল কাজ বিশ্লেষণ ও এজেন্ট নির্বাচন
- স্বয়ংক্রিয় কাজের চাপ বণ্টন
- ফলাফল একত্রিতকরণ ও সমন্বয়
- এজেন্টগুলোর মধ্যে যোগাযোগের প্রোটোকল

### 🔧 **বিশেষায়িত এজেন্টের ধরন**
- **কোড বিশেষজ্ঞ**: প্রোগ্রামিং, ডিবাগিং, কোড পর্যালোচনা
- **ডেটা বিশ্লেষক**: ডেটা প্রক্রিয়াকরণ, দৃশ্যায়ন, অন্তর্দৃষ্টি
- **গবেষণা সহকারী**: তথ্য সংগ্রহ, সারসংক্ষেপ তৈরি
- **লেখালেখি বিশেষজ্ঞ**: বিষয়বস্তু তৈরি, সম্পাদনা, নথিপত্র
- **সমস্যা সমাধানকারী**: জটিল যুক্তি, সিদ্ধান্ত গ্রহণ

### ⚡ **উন্নত ফাংশন কলিং**
- Microsoft Foundry Local-এর ফাংশন কলিং পদ্ধতি
- টাইপ-নিরাপদ টুল সংজ্ঞা
- স্বয়ংক্রিয় প্যারামিটার যাচাইকরণ
- ত্রুটি সামলানো ও পুনরুদ্ধার
- টুল চেইনিং ও সমন্বয়

### 🎯 **স্মার্ট কাজ রাউটিং**
- উদ্দেশ্য শ্রেণিবিন্যাস ও বিশ্লেষণ
- এজেন্টের সক্ষমতার সঙ্গে কাজ মেলানো
- লোড ব্যালান্সিং ও অপ্টিমাইজেশন
- বিকল্প ব্যবস্থা ও অপ্রয়োজনীয়তা সামলানো

## পূর্বশর্ত

### সিস্টেমের আবশ্যকতা
- **Python**: asyncio সমর্থনসহ 3.11–3.13
- **মেমরি**: একাধিক এজেন্টের জন্য 16GB+ সুপারিশ করা হয়
- **স্টোরেজ**: একাধিক মডেলের জন্য 15GB+
- **CPU/GPU**: মাল্টি-কোর প্রসেসর; GPU সুপারিশ করা হয়

### নির্ভরতা
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" aiohttp pydantic rich typer
```

### Foundry Local সেটআপ
```powershell
# Install and verify Foundry Local
winget install Microsoft.FoundryLocal
foundry --version

# The SDK resolves, downloads, and loads each selected catalog alias when the sample starts.
```

## দ্রুত শুরু

### ১. প্রাথমিক মাল্টি-এজেন্ট কর্মপ্রবাহ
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

### ২. কাস্টম এজেন্ট তৈরি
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

### ৩. ফাংশন কলিং ইন্টিগ্রেশন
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

## প্রকল্পের কাঠামো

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

## এজেন্টের ধরন সম্পর্কে বিস্তারিত

### ১. কোড বিশেষজ্ঞ এজেন্ট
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

### ২. গবেষণা সহকারী এজেন্ট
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

### ৩. ডেটা বিশ্লেষণ এজেন্ট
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

## অর্কেস্ট্রেশন পদ্ধতি

### ১. ক্রমিক কর্মপ্রবাহ
```python
# Define a sequential workflow
workflow = orchestrator.create_workflow("sequential")
workflow.add_step("research", ResearchAgent, "gather_requirements")
workflow.add_step("design", CodeAgent, "create_architecture")  
workflow.add_step("implement", CodeAgent, "write_code")
workflow.add_step("test", CodeAgent, "create_tests")

result = await workflow.execute("Build a REST API for user management")
```

### ২. সমান্তরাল সম্পাদন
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

### ৩. গতিশীল এজেন্ট নির্বাচন
```python
# Automatic agent selection based on task analysis
task = "Create a machine learning model to predict customer churn"

# Orchestrator analyzes task and selects appropriate agents
selected_agents = await orchestrator.analyze_task_requirements(task)
# Returns: [DataAgent, CodeAgent, ResearchAgent]

result = await orchestrator.execute_with_agents(task, selected_agents)
```

## ফাংশন কলিং ইন্টিগ্রেশন

### Microsoft Foundry Local-এর পদ্ধতি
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

## উন্নত সমন্বয় বৈশিষ্ট্য

### ১. প্রসঙ্গ ব্যবস্থাপনা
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

### ২. ফলাফল সমন্বয়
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

### ৩. গুণমান নিশ্চিতকরণ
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

## কর্মক্ষমতা অপ্টিমাইজেশন

### ১. মডেল লোড ব্যালান্সিং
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

### ২. ক্যাশিং ও মেমরি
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

### ৩. সমসাময়িক সম্পাদন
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

## ব্যবহারের উদাহরণ

### উদাহরণ ১: সফটওয়্যার উন্নয়ন কর্মপ্রবাহ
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

### উদাহরণ ২: গবেষণা ও বিশ্লেষণ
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

### উদাহরণ ৩: সমস্যা সমাধানের অধিবেশন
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

## কনফিগারেশন ও কাস্টমাইজেশন

### এজেন্ট কনফিগারেশন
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

### কর্মপ্রবাহ কাস্টমাইজেশন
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

## পর্যবেক্ষণ ও অ্যানালিটিক্স

### কর্মক্ষমতা ট্র্যাকিং
```python
# Monitor orchestrator performance
metrics = await orchestrator.get_performance_metrics()
print(f"Tasks Completed: {metrics.tasks_completed}")
print(f"Average Response Time: {metrics.avg_response_time}s")
print(f"Success Rate: {metrics.success_rate}%")
print(f"Agent Utilization: {metrics.agent_utilization}")
```

### গুণমানের মেট্রিক
```python
# Track output quality
quality_report = await orchestrator.generate_quality_report()
print(f"Output Consistency: {quality_report.consistency_score}")
print(f"Factual Accuracy: {quality_report.accuracy_score}")
print(f"Completeness: {quality_report.completeness_score}")
```

## শেখার ফলাফল

এই নমুনাটি সম্পন্ন করার পর, আপনি বুঝতে পারবেন:

1. **মাল্টি-এজেন্ট সিস্টেম আর্কিটেকচার**
   - এজেন্ট সমন্বয়ের পদ্ধতি
   - কাজ বণ্টনের কৌশল
   - ফলাফল সমন্বয়ের কৌশল
   - এজেন্টগুলোর মধ্যে প্রসঙ্গ ব্যবস্থাপনা

2. **Microsoft Foundry Local ইন্টিগ্রেশন**
   - ফাংশন কলিং বাস্তবায়ন
   - টুল ইন্টিগ্রেশনের পদ্ধতি
   - একাধিক মডেলের অর্কেস্ট্রেশন
   - কর্মক্ষমতা অপ্টিমাইজেশন

3. **উন্নত AI অর্কেস্ট্রেশন**
   - কর্মপ্রবাহের নকশা ও সম্পাদন
   - গুণমান নিশ্চিতকরণ ব্যবস্থা
   - ত্রুটি সামলানো ও পুনরুদ্ধার
   - স্কেলযোগ্যতা-সংক্রান্ত বিবেচনা

4. **প্রোডাকশন সিস্টেমের নকশা**
   - পর্যবেক্ষণ ও অ্যানালিটিক্স
   - কনফিগারেশন ব্যবস্থাপনা
   - নিরাপত্তার সেরা অনুশীলন
   - কর্মক্ষমতা টিউনিং

## পরবর্তী পদক্ষেপ

- **নমুনা 10**: টুল ইন্টিগ্রেশন হিসেবে Foundry Local
- **উন্নত বিষয়**: কাস্টম এজেন্ট উন্নয়ন
- **স্কেলিং**: বিতরণকৃত এজেন্ট সিস্টেম
- **ইন্টিগ্রেশন**: এন্টারপ্রাইজ কর্মপ্রবাহ ইন্টিগ্রেশন

## অবদান

অবদান রাখার নির্দেশনার জন্য মূল রিপোজিটরির নির্দেশিকা দেখুন।

## লাইসেন্স

এই নমুনাটি Microsoft Foundry Local প্রকল্পের একই লাইসেন্স অনুসরণ করে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->