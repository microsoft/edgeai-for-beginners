# جلسه ۲: ساخت راهکارهای هوش مصنوعی با Azure AI Foundry

## چکیده

بررسی کنید چگونه با استفاده از Foundry Local و Azure AI Foundry گردش‌کارهای کاربردی GenAI بسازید. مهندسی پیشرفتهٔ پرامپت را بیاموزید، داده‌های ساخت‌یافته را ادغام کنید و وظایف را با خط لوله‌های تکرارپذیر هماهنگ کنید. تمرکز این جلسه بر تولید تقویت‌شده با بازیابی است (RAG) برای پرسش‌وپاسخ دربارهٔ اسناد و داده‌هاست، اما این الگوها برای طراحی گسترده‌تر راهکارهای GenAI نیز کاربرد دارند.

## اهداف یادگیری

در پایان این جلسه، شما می‌توانید:

- **تسلط بر مهندسی پرامپت**: طراحی پرامپت‌های سیستمی مؤثر و راهبردهای مبتنی بر زمینه
- **پیاده‌سازی الگوهای RAG**: ساخت سامانه‌های پرسش‌وپاسخ مبتنی بر اسناد با جست‌وجوی برداری
- **ادغام داده‌های ساخت‌یافته**: کار با داده‌های CSV، JSON و جدولی در گردش‌کارهای هوش مصنوعی
- **ساخت RAG آمادهٔ تولید**: ایجاد برنامه‌های RAG مقیاس‌پذیر با Chainlit
- **پیوند محیط محلی با ابر**: آشنایی با مسیرهای مهاجرت از Foundry Local به Azure AI Foundry

## پیش‌نیازها

- تکمیل جلسهٔ ۱ (راه‌اندازی Foundry Local)
- آشنایی مقدماتی با پایگاه‌های دادهٔ برداری و embeddingها
- تجربهٔ برنامه‌نویسی با Python
- آشنایی با مفاهیم پردازش اسناد

ادغام ابری Azure از نسخهٔ در دسترس عموم Microsoft Foundry استفاده می‌کند
Models v1 API. نشانی پایهٔ سازگار با OpenAI آن به `/openai/v1/`ختم می‌شود؛ تنظیمی با تاریخ مشخص
`api-version` لازم نیست.

### شروع سریع محیط چندسکویی (Windows و macOS)

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" sentence-transformers ragas==0.4.4 datasets scikit-learn
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" sentence-transformers ragas==0.4.4 datasets scikit-learn
```

اگر فایل‌های اجرایی Foundry Local برای macOS هنوز در محیط شما در دسترس نیستند، سرویس را در یک ماشین مجازی یا کانتینر Windows اجرا کنید و این مقدار را تنظیم کنید:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## اعتبارسنجی: بررسی محیط Foundry Local

پیش از شروع نمایش‌ها، محیط محلی‌تان را اعتبارسنجی کنید:

```powershell
foundry --version              # Ensure CLI is installed
foundry status                 # Service status
foundry run qwen3-0.6b   # Start baseline SLM
curl http://localhost:<port>/v1/models  # Validate API (should list running model)
```

اگر آخرین فرمان با خطا روبه‌رو شد، سرویس را راه‌اندازی (یا دوباره راه‌اندازی) کنید: `foundry server start`.

## روند نمایش (۳۰ دقیقه)

### ۱. پرامپت‌های سیستمی و راهبردهای مبتنی بر زمینه (۱۰ دقیقه)

#### گام ۱.۱: مهندسی پیشرفتهٔ پرامپت

ایجاد `samples/02-rag-solutions/prompt_engineering.py`:

```python
#!/usr/bin/env python3
"""
Advanced Prompt Engineering with Foundry Local
Demo: System prompts, grounding, and context management
Reference: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python
"""

import os
from utils.workshop_utils import get_client
from typing import List, Dict, Any

class PromptEngineer:
    """Advanced prompt engineering utilities for Foundry Local"""

    def __init__(self):
        self.manager, self.client, self.model_id = get_client("qwen3-0.6b")

    def create_grounded_prompt(self,
                             context: str,
                             question: str,
                             domain: str = "general") -> List[Dict[str, str]]:
        """Create a grounded prompt with context and domain expertise"""

        system_prompts = {
            "general": "You are a helpful AI assistant. Use the provided context to answer questions accurately and concisely.",
            "medical": "You are a medical AI assistant. Provide evidence-based responses using the medical literature context. Always include disclaimers about consulting healthcare professionals.",
            "legal": "You are a legal research assistant. Analyze the provided legal documents and statutes. Note that this is for informational purposes only.",
            "technical": "You are a technical documentation assistant. Provide detailed, accurate responses based on the technical documentation provided.",
            "financial": "You are a financial analysis assistant. Use the provided financial data to give insights while noting this is not financial advice."
        }

        return [
            {
                "role": "system",
                "content": system_prompts.get(domain, system_prompts["general"])
            },
            {
                "role": "user",
                "content": f"""
                Context Information:
                {context}

                Question: {question}

                Please provide a comprehensive answer based on the context above. If the context doesn't contain enough information to fully answer the question, please state that clearly.
                """.strip()
            }
        ]

    def chat_with_grounding(self,
                          context: str,
                          question: str,
                          domain: str = "general") -> Dict[str, Any]:
        """Execute grounded chat completion"""

        messages = self.create_grounded_prompt(context, question, domain)

        response = self.client.chat.completions.create(
            model=self.model_id,
            messages=messages,
            max_tokens=1000,
            temperature=0.3,
            top_p=0.9
        )
        return {
            "answer": response.choices[0].message.content,
            "model": response.model,
            "tokens": response.usage.total_tokens if response.usage else None,
            "context_length": len(context),
            "domain": domain
        }

def demo_grounding_strategies():
    """Demonstrate different grounding strategies"""

    engineer = PromptEngineer()

    # Sample contexts for different domains
    contexts = {
        "technical": """
        Microsoft Foundry Local is a development platform that enables running AI models locally on Windows devices.
        It supports various model formats including ONNX and provides hardware acceleration through DirectML.
        The platform includes a CLI for model management and an OpenAI-compatible API for integration.
        Models can be cached locally and run without internet connectivity.
        """,

        "financial": """
        Q3 2024 Results: Revenue $45.2M (up 23% YoY), Operating Margin 18.5%,
        Cash Flow $12.3M, R&D Investment $8.7M (19% of revenue).
        Key metrics: Customer Acquisition Cost $1,200, Lifetime Value $15,600, Monthly Churn 2.1%.
        Geographic breakdown: North America 65%, Europe 25%, APAC 10%.
        """
    }

    questions = {
        "technical": "How does Foundry Local handle model caching and what are the benefits?",
        "financial": "What is the current financial health and what are the key performance indicators?"
    }

    for domain in ["technical", "financial"]:
        print(f"\n{'='*50}")
        print(f"Domain: {domain.upper()}")
        print(f"{'='*50}")

        result = engineer.chat_with_grounding(
            context=contexts[domain],
            question=questions[domain],
            domain=domain
        )

        print(f"Answer: {result['answer']}")
        print(f"Tokens used: {result['tokens']}")
        print(f"Context length: {result['context_length']} characters")

if __name__ == "__main__":
    demo_grounding_strategies()
```

#### گام ۱.۲: آزمودن راهبردهای مبتنی بر زمینه

```powershell
# Ensure qwen3-0.6b is running
foundry run qwen3-0.6b

# Run the prompt engineering demo
python samples/02-rag-solutions/prompt_engineering.py
```

### ۲. ادغام داده‌های جدولی با پرامپت‌ها (پرسش‌وپاسخ CSV) (۱۰ دقیقه)

#### گام ۲.۱: ادغام داده‌های CSV

ایجاد `samples/02-rag-solutions/csv_qa_system.py`:

```python
#!/usr/bin/env python3
"""
CSV Q&A System with Foundry Local
Demo: Structured data integration and tabular reasoning
Reference: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python
"""

import pandas as pd
import json
import os
from typing import Dict, Any, List
import io
from utils.workshop_utils import get_client

class CSVQASystem:
    """CSV Question-Answering system using Foundry Local"""

    def __init__(self):
        self.manager, self.client, self.model_id = get_client("qwen3-0.6b")
        self.data = None
        self.summary_stats = None

    def load_csv_data(self, csv_path: str) -> bool:
        """Load and analyze CSV data"""
        try:
            self.data = pd.read_csv(csv_path)
            self.summary_stats = self._generate_summary_stats()
            return True
        except Exception as e:
            print(f"Error loading CSV: {e}")
            return False

    def _generate_summary_stats(self) -> Dict[str, Any]:
        """Generate comprehensive summary statistics"""
        stats = {
            "shape": self.data.shape,
            "columns": list(self.data.columns),
            "dtypes": self.data.dtypes.to_dict(),
            "null_counts": self.data.isnull().sum().to_dict(),
            "sample_rows": self.data.head(3).to_dict('records')
        }

        # Add numerical statistics for numeric columns
        numeric_cols = self.data.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            stats["numeric_summary"] = self.data[numeric_cols].describe().to_dict()

        # Add categorical summaries
        categorical_cols = self.data.select_dtypes(include=['object']).columns
        if len(categorical_cols) > 0:
            stats["categorical_summary"] = {}
            for col in categorical_cols:
                stats["categorical_summary"][col] = {
                    "unique_count": self.data[col].nunique(),
                    "top_values": self.data[col].value_counts().head(5).to_dict()
                }

        return stats

    def create_data_context(self, question: str) -> str:
        """Create relevant data context for the question"""
        context_parts = [
            f"Dataset Overview:",
            f"- Shape: {self.summary_stats['shape'][0]} rows, {self.summary_stats['shape'][1]} columns",
            f"- Columns: {', '.join(self.summary_stats['columns'])}"
        ]

        # Add sample data
        context_parts.append("\nSample Data:")
        for i, row in enumerate(self.summary_stats['sample_rows'][:3]):
            context_parts.append(f"Row {i+1}: {json.dumps(row, default=str)}")

        # Add relevant statistics based on question content
        question_lower = question.lower()

        if any(word in question_lower for word in ['average', 'mean', 'sum', 'count', 'max', 'min', 'statistics']):
            if 'numeric_summary' in self.summary_stats:
                context_parts.append("\nNumerical Statistics:")
                for col, stats in self.summary_stats['numeric_summary'].items():
                    context_parts.append(f"{col}: mean={stats['mean']:.2f}, std={stats['std']:.2f}, min={stats['min']}, max={stats['max']}")

        if any(word in question_lower for word in ['category', 'group', 'type', 'unique']):
            if 'categorical_summary' in self.summary_stats:
                context_parts.append("\nCategorical Data Summary:")
                for col, info in self.summary_stats['categorical_summary'].items():
                    context_parts.append(f"{col}: {info['unique_count']} unique values, top: {list(info['top_values'].keys())[:3]}")

        return "\n".join(context_parts)

    def answer_question(self, question: str) -> Dict[str, Any]:
        """Answer questions about the CSV data"""

        if self.data is None:
            return {"error": "No data loaded. Please load CSV data first."}

        context = self.create_data_context(question)

        messages = [
            {
                "role": "system",
                "content": """
                You are a data analysis assistant. You have access to a CSV dataset and its summary statistics.
                Answer questions about the data accurately based on the provided context.
                If calculations are needed, explain your reasoning.
                If the data doesn't contain enough information to answer the question, state that clearly.
                """.strip()
            },
            {
                "role": "user",
                "content": f"""
                Data Context:
                {context}

                Question: {question}

                Please analyze the data and provide a comprehensive answer.
                """.strip()
            }
        ]

        try:
            response = self.client.chat.completions.create(
                model=self.model_id,
                messages=messages,
                max_tokens=800,
                temperature=0.2
            )

            return {
                "answer": response.choices[0].message.content,
                "model": response.model,
                "tokens": response.usage.total_tokens if response.usage else None,
                "dataset_shape": self.data.shape
            }

        except Exception as e:
            raise RuntimeError(f"CSV chat completion failed: {e}") from e

def create_sample_dataset():
    """Create a sample dataset for demonstration"""

    # Create sample sales data
    sales_data = {
        'Date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05',
                 '2024-01-06', '2024-01-07', '2024-01-08', '2024-01-09', '2024-01-10'],
        'Product': ['Laptop', 'Phone', 'Tablet', 'Laptop', 'Phone',
                   'Accessories', 'Laptop', 'Tablet', 'Phone', 'Accessories'],
        'Sales_Amount': [1200, 800, 600, 1100, 850, 150, 1300, 580, 780, 200],
        'Quantity': [1, 1, 1, 1, 1, 3, 1, 1, 1, 4],
        'Region': ['North', 'South', 'East', 'West', 'North',
                  'South', 'East', 'West', 'North', 'South'],
        'Sales_Rep': ['Alice', 'Bob', 'Charlie', 'Diana', 'Alice',
                     'Bob', 'Charlie', 'Diana', 'Alice', 'Bob']
    }

    df = pd.DataFrame(sales_data)
    csv_path = "samples/02-rag-solutions/sample_sales_data.csv"

    # Ensure directory exists
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)

    df.to_csv(csv_path, index=False)
    return csv_path

def demo_csv_qa():
    """Demonstrate CSV Q&A capabilities"""

    # Create sample dataset
    csv_path = create_sample_dataset()
    print(f"Created sample dataset: {csv_path}")

    # Initialize Q&A system
    qa_system = CSVQASystem()

    # Load data
    if not qa_system.load_csv_data(csv_path):
        print("Failed to load CSV data")
        return

    print(f"\nLoaded dataset with shape: {qa_system.data.shape}")

    # Example questions
    questions = [
        "What is the total sales amount?",
        "Which product has the highest average sales amount?",
        "How many sales were made in the North region?",
        "Who is the top performing sales representative?",
        "What is the average quantity sold per transaction?"
    ]

    for i, question in enumerate(questions, 1):
        print(f"\n{'='*60}")
        print(f"Question {i}: {question}")
        print(f"{'='*60}")

        result = qa_system.answer_question(question)

        if "error" in result:
            print(f"Error: {result['error']}")
        else:
            print(f"Answer: {result['answer']}")
            print(f"Tokens used: {result['tokens']}")

if __name__ == "__main__":
    demo_csv_qa()
```

#### گام ۲.۲: آزمودن سامانهٔ پرسش‌وپاسخ CSV

```powershell
# Run the CSV Q&A demo
python samples/02-rag-solutions/csv_qa_system.py
```

### ۳. پروژهٔ آغازین: اقتباس از 02-grounding-data (۵ دقیقه)

#### گام ۳.۱: سامانهٔ پیشرفتهٔ RAG برای اسناد

ایجاد `samples/02-rag-solutions/document_rag.py`:

```python
#!/usr/bin/env python3
"""
Document RAG System with Foundry Local
Demo: Document processing, vector search, and retrieval-augmented generation
Reference: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python
"""

import os
from utils.workshop_utils import get_client
from typing import List, Dict, Any
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
import json

class SimpleRAGSystem:
    """Simple RAG system using TF-IDF for demonstration"""

    def __init__(self):
        self.manager, self.client, self.model_id = get_client("qwen3-0.6b")
        self.documents = []
        self.vectorizer = None
        self.doc_vectors = None

    def add_documents(self, documents: List[str]):
        """Add documents to the knowledge base"""
        self.documents.extend(documents)
        self._create_vectors()

    def _create_vectors(self):
        """Create TF-IDF vectors for documents"""
        if not self.documents:
            return

        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2)
        )

        self.doc_vectors = self.vectorizer.fit_transform(self.documents)

    def retrieve_relevant_docs(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """Retrieve most relevant documents for a query"""
        if not self.documents or self.vectorizer is None:
            return []

        # Vectorize query
        query_vector = self.vectorizer.transform([query])

        # Calculate similarities
        similarities = cosine_similarity(query_vector, self.doc_vectors).flatten()

        # Get top-k documents
        top_indices = np.argsort(similarities)[::-1][:top_k]

        results = []
        for idx in top_indices:
            if similarities[idx] > 0.1:  # Minimum similarity threshold
                results.append({
                    "content": self.documents[idx],
                    "similarity": float(similarities[idx]),
                    "index": int(idx)
                })

        return results

    def generate_answer(self,
                       question: str,
                       max_context_docs: int = 3) -> Dict[str, Any]:
        """Generate answer using retrieved documents"""

        # Retrieve relevant documents
        relevant_docs = self.retrieve_relevant_docs(question, max_context_docs)

        if not relevant_docs:
            context = "No relevant documents found in the knowledge base."
        else:
            context_parts = []
            for i, doc in enumerate(relevant_docs, 1):
                context_parts.append(f"Document {i} (relevance: {doc['similarity']:.3f}):\n{doc['content']}")
            context = "\n\n".join(context_parts)

        messages = [
            {
                "role": "system",
                "content": """
                You are a helpful AI assistant that answers questions based on provided documents.
                Use the context documents to provide accurate, detailed answers.
                If the documents don't contain sufficient information, say so clearly.
                Always cite which documents you're referencing in your answer.
                """.strip()
            },
            {
                "role": "user",
                "content": f"""
                Context Documents:
                {context}

                Question: {question}

                Please provide a comprehensive answer based on the context documents above.
                """.strip()
            }
        ]

        response = self.client.chat.completions.create(
            model=self.model_id,
            messages=messages,
            max_tokens=1000,
            temperature=0.3
        )

        return {
            "answer": response.choices[0].message.content,
            "model": response.model,
            "tokens": response.usage.total_tokens if response.usage else None,
            "retrieved_docs": len(relevant_docs),
            "context_length": len(context)
        }

def create_sample_knowledge_base() -> List[str]:
    """Create a sample knowledge base about AI and technology"""

    documents = [
        """
        Microsoft Foundry Local is a comprehensive development platform that enables developers to run AI models locally on Windows devices.
        It provides hardware acceleration through DirectML and supports various model formats including ONNX.
        The platform includes a command-line interface for model management and an OpenAI-compatible API for seamless integration.
        """,

        """
        Edge AI refers to the deployment of artificial intelligence algorithms directly on edge devices, such as smartphones, IoT devices, and local computers.
        This approach reduces latency, improves privacy, and enables offline functionality.
        Edge AI is particularly important for real-time applications and scenarios where data privacy is critical.
        """,

        """
        Small Language Models (SLMs) are compressed versions of large language models that maintain much of their capabilities while requiring significantly fewer computational resources.
        Examples include Microsoft's Phi models, which can run efficiently on consumer hardware.
        SLMs are ideal for edge deployment and privacy-sensitive applications.
        """,

        """
        Vector databases store and retrieve data based on vector representations, enabling semantic search and similarity matching.
        They are essential components in RAG (Retrieval-Augmented Generation) systems, where relevant context is retrieved to enhance AI responses.
        Popular vector databases include Chroma, Pinecone, and Weaviate.
        """,

        """
        Prompt engineering is the practice of crafting effective prompts to guide AI model behavior and improve response quality.
        Techniques include few-shot learning, chain-of-thought prompting, and system message optimization.
        Well-designed prompts can significantly improve model performance on specific tasks.
        """,

        """
        Azure AI Foundry provides cloud-based AI development capabilities, including model training, deployment, and monitoring.
        It offers integration with Azure services and supports both custom and pre-trained models.
        The platform enables seamless scaling from local development to enterprise deployment.
        """
    ]

    return [doc.strip() for doc in documents]

def demo_document_rag():
    """Demonstrate document RAG capabilities"""

    # Create RAG system
    rag_system = SimpleRAGSystem()

    # Add sample knowledge base
    documents = create_sample_knowledge_base()
    rag_system.add_documents(documents)

    print(f"Loaded {len(documents)} documents into knowledge base")

    # Example questions
    questions = [
        "What is Microsoft Foundry Local and what are its key features?",
        "How do Small Language Models differ from regular language models?",
        "What is the role of vector databases in RAG systems?",
        "What are the benefits of Edge AI?",
        "How can I improve my prompt engineering skills?"
    ]

    for i, question in enumerate(questions, 1):
        print(f"\n{'='*70}")
        print(f"Question {i}: {question}")
        print(f"{'='*70}")

        result = rag_system.generate_answer(question)

        print(f"Answer: {result['answer']}")
        print(f"Retrieved {result['retrieved_docs']} documents")
        print(f"Tokens used: {result['tokens']}")

if __name__ == "__main__":
    demo_document_rag()
```

### ۴. نمایش مسیر مهاجرت از CLI به Azure (۵ دقیقه)

#### گام ۴.۱: مروری بر راهبرد مهاجرت

ایجاد `samples/02-rag-solutions/migration_guide.py`:

```python
#!/usr/bin/env python3
"""
Foundry Local to Azure AI Foundry Migration Guide
Demo: Code patterns and migration strategies
Reference: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python
"""

import os
from openai import OpenAI
from typing import Dict, Any, Optional
from utils.workshop_utils import get_client

class UnifiedAIClient:
    """Unified client that works with both Foundry Local and Azure AI Foundry"""

    def __init__(self,
                 environment: str = "local",
                 azure_endpoint: Optional[str] = None,
                 azure_api_key: Optional[str] = None):

        self.environment = environment

        if environment == "local":
            self.manager, self.client, self.default_model = get_client("qwen3-0.6b")

        elif environment == "azure":
            # Azure AI Foundry configuration
            if not azure_endpoint or not azure_api_key:
                raise ValueError("Azure endpoint and API key required for Azure environment")

            self.client = OpenAI(
                base_url=f"{azure_endpoint.rstrip('/')}/openai/v1/",
                api_key=azure_api_key
            )
            self.default_model = "gpt-4"  # Or your Azure deployment name

        else:
            raise ValueError("Environment must be 'local' or 'azure'")

    def chat_completion(self,
                       messages: list,
                       model_id: Optional[str] = None,
                       **kwargs) -> Dict[str, Any]:
        """Use a Foundry Local variant ID or an Azure deployment name."""

        selected_model_id = model_id or self.default_model

        response = self.client.chat.completions.create(
            model=selected_model_id,
            messages=messages,
            **kwargs
        )
        return {
            "response": response.choices[0].message.content,
            "model": response.model,
            "tokens": response.usage.total_tokens if response.usage else None,
            "environment": self.environment
        }

    def get_available_models(self) -> Dict[str, Any]:
        """Get available models in current environment"""

        if self.environment == "local":
            return {
                "models": [self.default_model],
                "environment": "local"
            }
        models_response = self.client.models.list()
        return {
            "models": [model.id for model in models_response.data],
            "environment": "azure"
        }

def demo_migration_patterns():
    """Demonstrate migration patterns between local and cloud"""

    print("Foundry Local to Azure AI Foundry Migration Demo")
    print("=" * 60)

    # Test message
    test_messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Provide concise, accurate responses."
        },
        {
            "role": "user",
            "content": "Explain the benefits of edge AI in 2-3 sentences."
        }
    ]

    # Test with Foundry Local
    print("\n1. Testing with Foundry Local:")
    print("-" * 40)

    local_client = UnifiedAIClient(environment="local")
    local_result = local_client.chat_completion(
        messages=test_messages,
        max_tokens=200,
        temperature=0.7
    )
    print(f"Local Response: {local_result['response']}")
    print(f"  Model: {local_result['model']}")
    print(f"  Tokens: {local_result['tokens']}")

    # Show Azure configuration (commented out as it requires credentials)
    print("\n2. Azure AI Foundry Configuration:")
    print("-" * 40)
    print("""
    # To migrate to Azure AI Foundry, configure as follows:

    azure_client = UnifiedAIClient(
        environment="azure",
        azure_endpoint="https://your-resource.openai.azure.com",
        azure_api_key="your-api-key"
    )

    # Same API calls work in both environments!
    azure_result = azure_client.chat_completion(
        messages=test_messages,
        max_tokens=200,
        temperature=0.7
    )
    """)

    # Migration strategy
    print("\n3. Migration Strategy:")
    print("-" * 40)
    print("""
    Step 1: Develop and test locally with Foundry Local
    Step 2: Use environment variables for configuration
    Step 3: Test with Azure AI Foundry in staging
    Step 4: Deploy to production with Azure AI Foundry

    Benefits of this approach:
    ✓ Faster development cycle (no network latency)
    ✓ Lower development costs (no API charges)
    ✓ Privacy during development (local processing)
    ✓ Easy scaling to production (same API)
    """)

    # Configuration examples
    print("\n4. Environment-based Configuration:")
    print("-" * 40)
    print("""
    # .env file for development
    AI_ENVIRONMENT=local
    FOUNDRY_LOCAL_URL=http://localhost:<port>/v1
    DEFAULT_MODEL=qwen3-0.6b

    # .env file for production
    AI_ENVIRONMENT=azure
    AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
    AZURE_OPENAI_API_KEY=your-api-key
    DEFAULT_MODEL=gpt-4
    """)

if __name__ == "__main__":
    demo_migration_patterns()
```

#### گام ۴.۲: آزمودن الگوهای مهاجرت

```powershell
# Run the migration demo
python samples/02-rag-solutions/migration_guide.py
```

## مفاهیم کلیدی پوشش‌داده‌شده

### ۱. مهندسی پیشرفتهٔ پرامپت

- **پرامپت‌های سیستمی**: شخصیت‌های متخصص در حوزه‌های خاص
- **راهبردهای مبتنی بر زمینه**: روش‌های ادغام زمینه
- **کنترل دما**: ایجاد تعادل میان خلاقیت و سازگاری
- **مدیریت توکن**: استفادهٔ کارآمد از زمینه

### ۲. ادغام داده‌های ساخت‌یافته

- **پردازش CSV**: ادغام Pandas با مدل‌های هوش مصنوعی
- **تحلیل آماری**: خلاصه‌سازی خودکار داده‌ها
- **ایجاد زمینه**: ایجاد پویای زمینه بر اساس پرس‌وجوها
- **پشتیبانی از چند قالب**: داده‌های JSON، CSV و جدولی

### ۳. الگوهای پیاده‌سازی RAG

- **جست‌وجوی برداری**: TF-IDF و شباهت کسینوسی
- **بازیابی اسناد**: امتیازدهی و رتبه‌بندی میزان ارتباط
- **ترکیب زمینه**: ترکیب چند سند
- **تولید پاسخ**: ایجاد پاسخ مبتنی بر زمینه

### ۴. راهبردهای مهاجرت به ابر

- **APIهای یکپارچه**: یک کدبیس برای محیط محلی و ابری
- **انتزاع محیط**: استقرار مبتنی بر پیکربندی
- **گردش‌کار توسعه**: محلی → مرحلهٔ آزمایشی → تولید
- **بهینه‌سازی هزینه**: توسعهٔ محلی، تولید در ابر

## ملاحظات محیط تولید

### ۱. بهینه‌سازی کارایی

```python
# Optimize for production RAG
rag_config = {
    "max_context_docs": 5,
    "similarity_threshold": 0.15,
    "max_tokens": 1000,
    "temperature": 0.2,
    "chunk_size": 500,
    "chunk_overlap": 50
}
```

### ۲. مدیریت خطا

```python
# Robust error handling
result = rag_system.generate_answer(question)
print(result["answer"])
```

### ۳. پایش و مشاهده‌پذیری

```python
# Track RAG performance
metrics = {
    "retrieval_time": time.time() - start_time,
    "context_relevance": avg_similarity_score,
    "token_usage": response.usage.total_tokens,
    "user_satisfaction": feedback_score
}
```

## گام‌های بعدی

پس از تکمیل این جلسه:

1. **جلسهٔ ۳ را بررسی کنید**: مدل‌های متن‌باز در Foundry Local
2. **ساخت RAG آمادهٔ تولید**: پیاده‌سازی با Chainlit (نمونهٔ 04)
3. **جست‌وجوی برداری پیشرفته**: ادغام با Chroma یا Pinecone
4. **مهاجرت به ابر**: استقرار در Azure AI Foundry
5. **ارزیابی کیفیت RAG**: اجرا کنید `cd Workshop/samples;python -m session02.rag_eval_ragas` تا اندازه‌گیری کنید answer_relevancy، میزان وفاداری و context_precision با استفاده از ragas

### بهبودهای اختیاری

| دسته‌بندی | بهبود | دلیل | جهت‌گیری |
|----------|-------------|-----------|-----------|
| بازیابی | جایگزینی TF-IDF با مخزن برداری (FAISS / Chroma) | یادآوری معنایی و مقیاس‌پذیری بهتر | قطعه‌بندی اسناد (۵۰۰ تا ۸۰۰ نویسه)، embedding و ذخیره‌سازی پایدار نمایه |
| نمایهٔ ترکیبی | فیلترگذاری دوگانهٔ معنایی و کلیدواژه‌ای | دقت را در پرس‌وجوهای عددی و / کدی بهبود می‌دهد | فیلتر بر اساس کلیدواژه، سپس رتبه‌بندی بر مبنای شباهت کسینوسی |
| Embeddingها | ارزیابی چندین مدل embedding | بهینه‌سازی تعادل میان ارتباط و سرعت | الف/ب: MiniLM در برابر E5-small در برابر رمزگذار میزبانی‌شدهٔ محلی |
| ذخیره‌سازی نهان | ذخیرهٔ نهان embeddingها و نتایج بازیابی | کاهش تأخیر پرس‌وجوهای تکراری | فایل pickle ساده روی دیسک / sqlite با کلید hash |
| ارزیابی | گسترش مجموعه‌دادهٔ ragas | کیفیت معنادار از نظر آماری | تنظیم گزینش‌شدهٔ ۵۰ تا ۱۰۰ پرسش/الف + زمینه‌ها؛ دسته‌بندی بر اساس موضوع |
| معیارها | ثبت زمان بازیابی و تولید | تحلیل کارایی | ثبت `retrieval_ms`, `gen_ms`, `tokens` به‌ازای هر فراخوانی |
| سازوکارهای حفاظتی | افزودن راهکار جایگزین برای توهم | پاسخ‌های ایمن‌تر | اگر میزان وفاداری از < آستانه کمتر بود → پاسخ: «زمینهٔ کافی وجود ندارد.» |
| راهکار جایگزین | زنجیره‌کردن مدل محلی → Azure | بهبود کیفیت ترکیبی | در صورت اطمینان پایین، از طریق همان OpenAI API به ابر هدایت شود |
| قطعی‌گرایی | اجرای مقایسهٔ پایدار | مجموعه‌های ارزیابی تکرارپذیر | ثابت‌کردن seed، `temperature=0`غیرفعال‌کردن تصادفی‌بودن نمونه‌گیر |
| پایش | ذخیرهٔ تاریخچهٔ اجرای ارزیابی | تشخیص بازگشت خطا | افزودن سطرهای JSON با/ مهر زمانی + تغییرات معیارها |

#### نمونه: افزودن زمان‌سنجی بازیابی

```python
import time
start_ret = time.time()
idxs = retrieve(query)
retrieval_ms = (time.time() - start_ret) * 1000
start_gen = time.time()
text, usage = chat_once(alias, messages=messages, max_tokens=250, temperature=0.2)
gen_ms = (time.time() - start_gen) * 1000
record = {"retrieval_ms": retrieval_ms, "gen_ms": gen_ms, "tokens": getattr(usage,'total_tokens',None)}
```

#### مقیاس‌دادن ارزیابی با ragas

1. یک فایل JSONL با فیلدهای زیر بسازید: `user_input`, `response`, `retrieved_contexts` (فهرست), `reference`
2. معیارها را از `ragas.metrics.collections` با یک LLM از `ragas.llms.llm_factory`
3. برای هر رکورد امتیاز محاسبه کنید با `metric.score(...)` (یا `metric.batch_score(...)`) و مقادیر را تجمیع کنید
4. معیارها را ذخیره کنید (CSV/JSON) برای تحلیل روند.

#### شروع سریع مخزن برداری (FAISS)

```python
import faiss, numpy as np
index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)  # embeddings = np.array([...]) normalized
D, I = index.search(query_vec, k)
```

برای ماندگاری روی دیسک از `faiss.write_index(index, "kb.index")`.

## منابع بیشتر

### مستندات
- [Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [الگوهای RAG در Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/retrieval-augmented-generation)
- [راهنمای مهندسی پرامپت](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/advanced-prompt-engineering)
- [مستندات ارزیابی Ragas](https://docs.ragas.io)

### کد نمونه
- [Module08 Sample 04](../Module08/samples/04/README.md) - برنامهٔ RAG با Chainlit
- [سامانهٔ چندعاملی پیشرفته](../Module08/samples/09/README.md) - الگوهای هماهنگی عامل‌ها

---

**مدت جلسه**: ۳۰ دقیقه تمرین عملی + ۱۵ دقیقه پرسش‌وپاسخ
**سطح دشواری**: متوسط
**پیش‌نیازها**: تکمیل جلسهٔ ۱، آشنایی مقدماتی با Python

## سناریوی نمونه و نگاشت کارگاه

| اسکریپت کارگاه / دفترچه | سناریو | هدف | مجموعه‌دادهٔ اصلی / منبع | نمونه پرسش |
|----------------------------|----------|------|-----------------------|------------------|
| `samples/session02/rag_pipeline.py` / `notebooks/session02_rag_pipeline.ipynb` | پایگاه دانش پشتیبانی داخلی برای پاسخ به پرسش‌های متداول دربارهٔ حریم خصوصی و کارایی | RAG حداقلی در حافظه با embeddingها | `DOCS` فهرست در اسکریپت (۵ متن کوتاه) | چرا از RAG همراه با استنتاج محلی استفاده کنیم؟ |
| `samples/session02/rag_eval_ragas.py` / `notebooks/session02_rag_eval_ragas.ipynb` | تحلیل‌گر کیفیت در حال تعیین خط مبنای معیارهای وفاداری بازیابی | محاسبهٔ معیارهای ragas روی مجموعه‌دادهٔ مصنوعی کوچک | `DOCS`, `QUESTIONS`, `GROUND_TRUTH` آرایه‌ها | چه مزیتی دارد که استنتاج به‌صورت محلی انجام شود؟ |
| `prompt_engineering.py` (پیشرفته) | متخصص حوزه در حال تدوین پرامپت‌های مبتنی بر زمینه برای چندین حوزهٔ کاری | مقایسهٔ پرامپت‌های سیستمی حوزه‌ای و تأثیر توکن‌ها | درون‌خطی `contexts` دیکشنری | Foundry Local چگونه حافظهٔ نهان مدل را مدیریت می‌کند؟ |
| `csv_qa_system.py` | تیم عملیات فروش در حال بررسی تحلیل تعاملی روی خروجی‌های داده | خلاصه‌سازی و پرس‌وجو از بخش کوچکی از داده‌های فروش | تولیدشده `sample_sales_data.csv` (۱۰ ردیف) | کدام محصول بالاترین میانگین مبلغ فروش را دارد؟ |
| `document_rag.py` | تیم محصول در حال بررسی RAG اسناد برای ویکی داخلی | بازیابی و ارجاع به اسناد مرتبط | `create_sample_knowledge_base()` فهرست | مزایای Edge AI چیست؟ |
| `migration_guide.py` | معمار در حال آماده‌سازی طرح مهاجرت به ابر | نمایش هم‌ارزی API محلی→Azure | پرامپت‌های آزمون ایستا | مزایای Edge AI را در ۲ تا ۳ جمله توضیح دهید. |

### بخش‌هایی از مجموعه‌داده
فهرست اسناد خط لولهٔ RAG درون‌خطی:
```python
DOCS = [
    "Foundry Local provides an OpenAI-compatible local inference endpoint.",
    "Retrieval Augmented Generation (RAG) improves answer grounding by injecting relevant context passages.",
    "Edge AI reduces latency and preserves privacy by executing models locally.",
    "Small Language Models can achieve competitive quality with reduced resource usage.",
    "Vector similarity search retrieves semantically relevant documents for a query.",
]
```

تاپل‌های حقیقت ارزیابی Ragas:
```python
QUESTIONS = ["What advantage does local inference offer?", "How does RAG improve answer grounding?"]
GROUND_TRUTH = [
    "Local inference reduces latency and preserves privacy.",
    "RAG adds retrieved context snippets to improve factual grounding."
]
```

### شرح سناریو
گروه مهندسی پشتیبانی به نمونهٔ اولیه‌ای سریع نیاز دارد تا به پرسش‌های متداول داخلی پاسخ دهد، بی‌آنکه داده‌های مشتری را در معرض دید بیرونی قرار دهد. دستاوردهای جلسهٔ ۲ از یک RAG حداقلی و موقت پیش می‌روند (بدون ماندگاری داده) → پرسش‌وپاسخ ساخت‌یافته دربارهٔ CSV → بازیابی اسناد همراه با ارجاع → ارزیابی عینی کیفیت (ragas) → راهبرد مهاجرتی آماده برای مرحلهٔ آزمایشی Azure.

### مسیرهای گسترش
از جدول بهبودهای اختیاری برای تکامل استفاده کنید: جایگزینی TF-IDF با FAISS/و Chroma، افزایش پیکرهٔ ارزیابی به (۵۰ تا ۱۰۰ پرسش/الف)، افزودن مسیر جایگزین و ارجاع به مدلی بزرگ‌تر هنگامی که میزان وفاداری از < آستانه کمتر شود.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->