# सत्र २: Azure AI Foundry प्रयोग गरेर AI समाधानहरू निर्माण गर्नुहोस्

## सारांश

Foundry Local र Azure AI Foundry प्रयोग गरेर कार्यान्वयनयोग्य GenAI कार्यप्रवाहहरू कसरी बनाउने भन्ने अन्वेषण गर्नुहोस्। उन्नत prompt engineering सिक्नुहोस्, संरचित डेटा एकीकृत गर्नुहोस्, र पुनः उत्पादन गर्न सकिने पाइपलाइनहरूमार्फत कार्यहरू संयोजन गर्नुहोस्। यहाँ Retrieval-Augmented Generation मा जोड दिइएको छ (RAG) कागजात र डेटासम्बन्धी प्रश्नोत्तरका लागि, तर यी ढाँचाहरू अझ व्यापक GenAI समाधान डिजाइनमा पनि लागू हुन्छन्।

## सिकाइका उद्देश्यहरू

यो सत्र सकिँदासम्म तपाईंले:

- **Prompt Engineering मा निपुण हुनुहोस्**: प्रभावकारी system prompt र grounding रणनीतिहरू डिजाइन गर्नुहोस्
- **RAG ढाँचाहरू कार्यान्वयन गर्नुहोस्**: भेक्टर खोज प्रयोग गरेर कागजातमा आधारित प्रश्नोत्तर प्रणालीहरू बनाउनुहोस्
- **संरचित डेटा एकीकृत गर्नुहोस्**: AI कार्यप्रवाहहरूमा CSV, JSON र तालिकाबद्ध डेटासँग काम गर्नुहोस्
- **उत्पादन-स्तरको RAG बनाउनुहोस्**: Chainlit प्रयोग गरेर विस्तार गर्न सकिने RAG एप्लिकेसनहरू सिर्जना गर्नुहोस्
- **स्थानीय प्रणालीलाई क्लाउडसँग जोड्नुहोस्**: Foundry Local बाट Azure AI Foundry मा स्थानान्तरणका मार्गहरू बुझ्नुहोस्

## पूर्वापेक्षाहरू

- सत्र १ पूरा गरेको (Foundry Local सेटअप)
- भेक्टर डेटाबेस र embeddings बारे आधारभूत बुझाइ
- Python प्रोग्रामिङको अनुभव
- कागजात प्रशोधनका अवधारणासँग परिचित

Azure क्लाउड एकीकरणमा सामान्य उपलब्धतामा रहेको Microsoft Foundry
Models v1 API प्रयोग गरिन्छ। यसको OpenAI-compatible आधार URL को अन्त्यमा `/openai/v1/`; मिति सहितको
`api-version` सेटिङ आवश्यक पर्दैन।

### बहु-प्लेटफर्म वातावरणको द्रुत सुरुवात (Windows र macOS)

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

यदि तपाईंको वातावरणमा Foundry Local का macOS binaries अझै उपलब्ध छैनन् भने, Windows VM वा container मा सेवा चलाउनुहोस् र यो सेट गर्नुहोस्:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## जाँच: Foundry Local वातावरण परीक्षण

डेमो सुरु गर्नुअघि आफ्नो स्थानीय वातावरण परीक्षण गर्नुहोस्:

```powershell
foundry --version              # Ensure CLI is installed
foundry status                 # Service status
foundry run qwen3-0.6b   # Start baseline SLM
curl http://localhost:<port>/v1/models  # Validate API (should list running model)
```

यदि अन्तिम आदेश असफल भयो भने, सेवा सुरु गर्नुहोस् (वा पुनः सुरु गर्नुहोस्) : `foundry server start`.

## डेमो प्रवाह (३० मिनेट)

### १. System Prompt र Grounding रणनीतिहरू (१० मिनेट)

#### चरण १.१: उन्नत Prompt Engineering

सिर्जना गर्नुहोस् `samples/02-rag-solutions/prompt_engineering.py`:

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

#### चरण १.२: Grounding रणनीतिहरू परीक्षण गर्नुहोस्

```powershell
# Ensure qwen3-0.6b is running
foundry run qwen3-0.6b

# Run the prompt engineering demo
python samples/02-rag-solutions/prompt_engineering.py
```

### २. Prompt मार्फत तालिकाबद्ध डेटा एकीकृत गर्नुहोस् (CSV प्रश्नोत्तर) (१० मिनेट)

#### चरण २.१: CSV डेटा एकीकरण

सिर्जना गर्नुहोस् `samples/02-rag-solutions/csv_qa_system.py`:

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

#### चरण २.२: CSV प्रश्नोत्तर प्रणाली परीक्षण गर्नुहोस्

```powershell
# Run the CSV Q&A demo
python samples/02-rag-solutions/csv_qa_system.py
```

### ३. सुरुवाती परियोजना: 02-grounding-data मा रूपान्तरण गर्नुहोस् (५ मिनेट)

#### चरण ३.१: सुधारिएको कागजात RAG प्रणाली

सिर्जना गर्नुहोस् `samples/02-rag-solutions/document_rag.py`:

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

### ४. CLI बाट Azure मा स्थानान्तरणको मार्ग देखाउनुहोस् (५ मिनेट)

#### चरण ४.१: स्थानान्तरण रणनीतिको अवलोकन

सिर्जना गर्नुहोस् `samples/02-rag-solutions/migration_guide.py`:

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

#### चरण ४.२: स्थानान्तरणका ढाँचाहरू परीक्षण गर्नुहोस्

```powershell
# Run the migration demo
python samples/02-rag-solutions/migration_guide.py
```

## समेटिएका मुख्य अवधारणाहरू

### १. उन्नत Prompt Engineering

- **System Prompt**: डोमेन-विशेषज्ञ व्यक्तित्वहरू
- **Grounding रणनीतिहरू**: सन्दर्भ एकीकरणका प्रविधिहरू
- **Temperature नियन्त्रण**: सिर्जनशीलता र एकरूपताबीच सन्तुलन
- **Token व्यवस्थापन**: सन्दर्भको कुशल प्रयोग

### २. संरचित डेटा एकीकरण

- **CSV प्रशोधन**: AI मोडेलहरूसँग Pandas एकीकरण
- **सांख्यिकीय विश्लेषण**: स्वचालित डेटा सारांशकरण
- **सन्दर्भ सिर्जना**: प्रश्नका आधारमा गतिशील सन्दर्भ सिर्जना
- **बहु-ढाँचा समर्थन**: JSON, CSV र तालिकाबद्ध डेटा

### ३. RAG कार्यान्वयनका ढाँचाहरू

- **भेक्टर खोज**: TF-IDF र cosine similarity
- **कागजात पुनःप्राप्ति**: सान्दर्भिकता स्कोरिङ र क्रम निर्धारण
- **सन्दर्भ संयोजन**: बहु-कागजात संश्लेषण
- **उत्तर निर्माण**: आधारयुक्त प्रतिक्रिया सिर्जना

### ४. क्लाउड स्थानान्तरण रणनीतिहरू

- **एकीकृत API**: स्थानीय र क्लाउड दुवैका लागि एउटै codebase
- **वातावरण अमूर्तीकरण**: कन्फिगरेसनद्वारा निर्देशित परिनियोजन
- **विकास कार्यप्रवाह**: स्थानीय → स्टेजिङ → उत्पादन
- **लागत अनुकूलन**: स्थानीय विकास, क्लाउड उत्पादन

## उत्पादनसम्बन्धी विचारहरू

### १. कार्यसम्पादन अनुकूलन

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

### २. त्रुटि व्यवस्थापन

```python
# Robust error handling
result = rag_system.generate_answer(question)
print(result["answer"])
```

### ३. अनुगमन र अवलोकनीयता

```python
# Track RAG performance
metrics = {
    "retrieval_time": time.time() - start_time,
    "context_relevance": avg_similarity_score,
    "token_usage": response.usage.total_tokens,
    "user_satisfaction": feedback_score
}
```

## अर्का चरणहरू

यो सत्र पूरा गरेपछि:

1. **सत्र ३ अन्वेषण गर्नुहोस्**: Foundry Local मा खुला-स्रोत मोडेलहरू
2. **उत्पादन-स्तरको RAG बनाउनुहोस्**: Chainlit प्रयोग गरेर कार्यान्वयन गर्नुहोस् (नमुना ०४)
3. **उन्नत भेक्टर खोज**: Chroma वा Pinecone सँग एकीकृत गर्नुहोस्
4. **क्लाउड स्थानान्तरण**: Azure AI Foundry मा परिनियोजन गर्नुहोस्
5. **RAG को गुणस्तर मूल्याङ्कन गर्नुहोस्**: चलाउनुहोस् `cd Workshop/samples;python -m session02.rag_eval_ragas` मापन गर्न answer_relevancyविश्वसनीयता, र context_precision ragas प्रयोग गरेर

### ऐच्छिक सुधारहरू

| श्रेणी | सुधार | औचित्य | दिशा |
|----------|-------------|-----------|-----------|
| पुनःप्राप्ति | TF-IDF को सट्टा भेक्टर स्टोर प्रयोग गर्नुहोस् (FAISS / Chroma) | राम्रो अर्थगत पुनःप्राप्ति र विस्तारयोग्यता | कागजातका खण्डहरू (५००–८०० अक्षर)मा विभाजन गर्नुहोस्, embeddings बनाउनुहोस् र index स्थायी रूपमा सुरक्षित गर्नुहोस् |
| हाइब्रिड Index | अर्थगत र कीवर्डमा आधारित दोहोरो फिल्टरिङ | संख्यात्मक प्रश्नहरूमा शुद्धता सुधार गर्छ / code सम्बन्धी प्रश्नहरू | पहिले कीवर्डअनुसार फिल्टर गर्नुहोस्, त्यसपछि cosine similarity अनुसार क्रम मिलाउनुहोस् |
| Embeddings | धेरै embedding मोडेलहरूको मूल्याङ्कन गर्नुहोस् | सान्दर्भिकता र गतिको अनुकूलन गर्नुहोस् | A/B: MiniLM बनाम E5-small बनाम स्थानीय रूपमा होस्ट गरिएको encoder |
| क्यासिङ | embeddings र पुनःप्राप्तिका नतिजाहरू क्यास गर्नुहोस् | बारम्बार गरिने प्रश्नहरूको विलम्ब घटाउनुहोस् | डिस्कमा सरल pickle / hash key सहित sqlite |
| मूल्याङ्कन | ragas डेटासेट विस्तार गर्नुहोस् | सांख्यिकीय रूपमा अर्थपूर्ण गुणस्तर | ५०–१०० प्रश्न छनोट गर्नुहोस्/A + सन्दर्भहरू; विषयअनुसार तह छुट्याउनुहोस् |
| मेट्रिक्स | पुनःप्राप्ति र निर्माणको समय रेकर्ड गर्नुहोस् | कार्यसम्पादन प्रोफाइलिङ | रेकर्ड गर्नुहोस् `retrieval_ms`, `gen_ms`, `tokens` हरेक कलमा |
| सुरक्षा उपायहरू | भ्रम सिर्जना हुँदा वैकल्पिक प्रतिक्रिया थप्नुहोस् | अझ सुरक्षित उत्तरहरू | यदि विश्वसनीयता < सीमाभन्दा कम भएमा → उत्तर: "अपर्याप्त सन्दर्भ।" |
| वैकल्पिक मार्ग | स्थानीय मोडेलबाट Azure मोडेलमा क्रमिक रूपमा जानुहोस् | हाइब्रिड गुणस्तर वृद्धि | विश्वास कम हुँदा उही OpenAI API मार्फत क्लाउडमा पठाउनुहोस् |
| पुनरुत्पादनीयता | स्थिर तुलना रनहरू | दोहोर्‍याउन सकिने मूल्याङ्कन सेटहरू | seed निश्चित गर्नुहोस्, `temperature=0`र sampler को अनियमितता बन्द गर्नुहोस् |
| अनुगमन | मूल्याङ्कन रनको इतिहास सुरक्षित गर्नुहोस् | प्रतिगमन पहिचान | JSON पङ्क्तिहरू थप्नुहोस्, जसमा/ टाइमस्ट्याम्प र मेट्रिक्सका परिवर्तनहरू |

#### उदाहरण: पुनःप्राप्ति समय थप्ने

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

#### ragas मार्फत मूल्याङ्कन विस्तार गर्ने

1. यी फिल्डहरू भएको JSONL तयार गर्नुहोस्: `user_input`, `response`, `retrieved_contexts` (सूची), `reference`
2. बाट मेट्रिक्स सिर्जना गर्नुहोस् `ragas.metrics.collections` बाटको LLM प्रयोग गरेर `ragas.llms.llm_factory`
3. हरेक रेकर्डलाई स्कोर गर्नुहोस् `metric.score(...)` (वा `metric.batch_score(...)`) र मानहरूको समग्र गणना गर्नुहोस्
4. मेट्रिक्स भण्डारण गर्नुहोस् (CSV/JSON) प्रवृत्ति विश्लेषणका लागि।

#### भेक्टर स्टोरको द्रुत सुरुवात (FAISS)

```python
import faiss, numpy as np
index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)  # embeddings = np.array([...]) normalized
D, I = index.search(query_vec, k)
```

डिस्कमा स्थायी रूपमा सुरक्षित गर्न `faiss.write_index(index, "kb.index")`.

## थप स्रोतहरू

### कागजातहरू
- [Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Azure AI Foundry RAG ढाँचाहरू](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/retrieval-augmented-generation)
- [Prompt Engineering मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/advanced-prompt-engineering)
- [Ragas मूल्याङ्कनसम्बन्धी कागजातहरू](https://docs.ragas.io)

### नमुना कोड
- [Module08 नमुना ०४](../Module08/samples/04/README.md) - Chainlit RAG एप्लिकेसन
- [उन्नत बहु-एजेन्ट प्रणाली](../Module08/samples/09/README.md) - एजेन्ट समन्वयका ढाँचाहरू

---

**सत्र अवधि**: ३० मिनेटको अभ्यास + १५ मिनेट प्रश्नोत्तर
**कठिनाइ स्तर**: मध्यम
**पूर्वापेक्षाहरू**: सत्र १ पूरा गरेको, Python को आधारभूत ज्ञान

## नमुना परिदृश्य र कार्यशाला मिलान

| कार्यशाला स्क्रिप्ट / Notebook | परिदृश्य | लक्ष्य | मुख्य डेटासेट / स्रोत | उदाहरण प्रश्न |
|----------------------------|----------|------|-----------------------|------------------|
| `samples/session02/rag_pipeline.py` / `notebooks/session02_rag_pipeline.ipynb` | गोपनीयता र कार्यसम्पादनसम्बन्धी बारम्बार सोधिने प्रश्नहरूको उत्तर दिने आन्तरिक सहायता ज्ञानकोष | embeddings सहितको न्यूनतम इन-मेमोरी RAG | `DOCS` स्क्रिप्टमा भएको सूची (५ वटा छोटा अंश) | स्थानीय inference सँग RAG किन प्रयोग गर्ने? |
| `samples/session02/rag_eval_ragas.py` / `notebooks/session02_rag_eval_ragas.ipynb` | पुनःप्राप्तिको विश्वसनीयताका आधारभूत मेट्रिक्स स्थापित गर्ने गुणस्तर विश्लेषक | सानो कृत्रिम डेटासेटमा ragas मेट्रिक्स गणना गर्नुहोस् | `DOCS`, `QUESTIONS`, `GROUND_TRUTH` arrays | स्थानीय inference ले के फाइदा दिन्छ? |
| `prompt_engineering.py` (उन्नत) | धेरै क्षेत्रका लागि आधारयुक्त prompt तयार गर्ने डोमेन विषयविज्ञ | डोमेनका system prompt र token प्रभाव तुलना गर्नुहोस् | इनलाइन `contexts` dict | Foundry Local ले मोडेल क्यासिङ कसरी व्यवस्थापन गर्छ? |
| `csv_qa_system.py` | निर्यात गरिएका डेटामा अन्तरक्रियात्मक विश्लेषण गर्ने बिक्री सञ्चालन टोली | बिक्रीको सानो अंशको सारांश बनाउनुहोस् र प्रश्न सोध्नुहोस् | निर्मित `sample_sales_data.csv` (१० पङ्क्ति) | कुन उत्पादनको औसत बिक्री रकम सबैभन्दा बढी छ? |
| `document_rag.py` | आन्तरिक wiki का कागजातहरूमा RAG प्रयोग गर्ने उत्पादन टोली | सान्दर्भिक कागजातहरू पुनःप्राप्त गर्नुहोस् र उद्धृत गर्नुहोस् | `create_sample_knowledge_base()` सूची | Edge AI का फाइदाहरू के हुन्? |
| `migration_guide.py` | क्लाउड स्थानान्तरण योजना तयार गर्ने वास्तुकार | स्थानीय र Azure API बीचको समानता देखाउनुहोस् | स्थिर परीक्षण prompt हरू | Edge AI का फाइदाहरू २–३ वाक्यमा व्याख्या गर्नुहोस्। |

### डेटासेटका अंशहरू
इनलाइन RAG पाइपलाइनका कागजातहरूको सूची:
```python
DOCS = [
    "Foundry Local provides an OpenAI-compatible local inference endpoint.",
    "Retrieval Augmented Generation (RAG) improves answer grounding by injecting relevant context passages.",
    "Edge AI reduces latency and preserves privacy by executing models locally.",
    "Small Language Models can achieve competitive quality with reduced resource usage.",
    "Vector similarity search retrieves semantically relevant documents for a query.",
]
```

Ragas मूल्याङ्कनका सत्य-टुपलहरू:
```python
QUESTIONS = ["What advantage does local inference offer?", "How does RAG improve answer grounding?"]
GROUND_TRUTH = [
    "Local inference reduces latency and preserves privacy.",
    "RAG adds retrieved context snippets to improve factual grounding."
]
```

### परिदृश्यको विवरण
सहायता इन्जिनियरिङ समूह ग्राहकको डेटा बाहिर नपठाई आन्तरिक बारम्बार सोधिने प्रश्नहरूको उत्तर दिन द्रुत प्रोटोटाइप चाहन्छ। सत्र २ का सामग्रीहरू न्यूनतम अस्थायी RAG बाट अघि बढ्छन् (स्थायी भण्डारणबिना) → संरचित CSV प्रश्नोत्तर → उद्धरणसहित कागजात पुनःप्राप्ति → वस्तुगत गुणस्तर मूल्याङ्कन (ragas) → Azure staging का लागि तयार स्थानान्तरण रणनीतिसम्म।

### विस्तारका मार्गहरू
वैकल्पिक सुधारहरू तालिका प्रयोग गरी यसलाई विकसित गर्नुहोस्: TF-IDF को सट्टा FAISS प्रयोग गर्नुहोस्/Chroma, मूल्याङ्कनका लागि सामग्री सङ्ग्रह विस्तार गर्नुहोस् (५०–१०० प्रश्न/A), विश्वसनीयता < सीमाभन्दा कम हुँदा ठूलो मोडेलमा पठाउने वैकल्पिक मार्ग थप्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->