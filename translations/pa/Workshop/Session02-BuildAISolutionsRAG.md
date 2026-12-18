# ਸੈਸ਼ਨ 2: Azure AI Foundry ਨਾਲ AI ਹੱਲ ਬਣਾਓ

## ਸਾਰ

Foundry Local ਅਤੇ Azure AI Foundry ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਾਰਗਰ GenAI ਵਰਕਫ਼ਲੋ ਬਣਾਉਣ ਦਾ ਤਰੀਕਾ ਜਾਣੋ। ਉੱਨਤ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ ਸਿੱਖੋ, ਸੰਰਚਿਤ ਡਾਟਾ ਜੋੜੋ ਅਤੇ ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਪਾਈਪਲਾਈਨਾਂ ਨਾਲ ਕੰਮਾਂ ਦਾ ਤਾਲਮੇਲ ਕਰੋ। ਭਾਵੇਂ ਧਿਆਨ Retrieval-Augmented Generation (RAG) ਨਾਲ ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਡਾਟਾ ਬਾਰੇ ਸਵਾਲ-ਜਵਾਬ ਉੱਤੇ ਹੈ, ਇਹ ਤਰੀਕੇ GenAI ਹੱਲਾਂ ਦੇ ਹੋਰ ਵਿਸ਼ਾਲ ਡਿਜ਼ਾਈਨ ਉੱਤੇ ਵੀ ਲਾਗੂ ਹੁੰਦੇ ਹਨ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਸੈਸ਼ਨ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ:

- **ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ ਵਿੱਚ ਮੁਹਾਰਤ ਹਾਸਲ ਕਰੋ**: ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਅਤੇ ਗਰਾਊਂਡਿੰਗ ਰਣਨੀਤੀਆਂ ਬਣਾਓ
- **RAG ਪੈਟਰਨ ਲਾਗੂ ਕਰੋ**: ਵੈਕਟਰ ਖੋਜ ਨਾਲ ਦਸਤਾਵੇਜ਼-ਅਧਾਰਿਤ ਸਵਾਲ-ਜਵਾਬ ਸਿਸਟਮ ਬਣਾਓ
- **ਸੰਰਚਿਤ ਡਾਟਾ ਜੋੜੋ**: AI ਵਰਕਫ਼ਲੋ ਵਿੱਚ CSV, JSON ਅਤੇ ਟੇਬਲਰ ਡਾਟਾ ਨਾਲ ਕੰਮ ਕਰੋ
- **ਪ੍ਰੋਡਕਸ਼ਨ RAG ਬਣਾਓ**: Chainlit ਨਾਲ ਸਕੇਲ ਹੋਣ ਵਾਲੀਆਂ RAG ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ
- **ਲੋਕਲ ਤੋਂ ਕਲਾਉਡ ਤੱਕ ਪੁਲ ਬਣਾਓ**: Foundry Local ਤੋਂ Azure AI Foundry ਤੱਕ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਰਸਤੇ ਸਮਝੋ

## ਪੂਰਵ-ਲੋੜਾਂ

- ਸੈਸ਼ਨ 1 ਪੂਰਾ ਕੀਤਾ ਹੋਵੇ (Foundry Local ਸੈੱਟਅੱਪ)
- ਵੈਕਟਰ ਡਾਟਾਬੇਸ ਅਤੇ embeddings ਦੀ ਬੁਨਿਆਦੀ ਸਮਝ
- Python ਪ੍ਰੋਗਰਾਮਿੰਗ ਦਾ ਤਜਰਬਾ
- ਦਸਤਾਵੇਜ਼ ਪ੍ਰੋਸੈਸਿੰਗ ਦੇ ਸੰਕਲਪਾਂ ਨਾਲ ਜਾਣ-ਪਛਾਣ

Azure ਕਲਾਉਡ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਆਮ ਤੌਰ ’ਤੇ ਉਪਲਬਧ Microsoft Foundry
Models v1 API ਵਰਤਦੀ ਹੈ। ਇਸਦਾ OpenAI-ਅਨੁਕੂਲ ਬੇਸ URL ਇਸ ਨਾਲ ਖਤਮ ਹੁੰਦਾ ਹੈ `/openai/v1/`; ਮਿਤੀ ਵਾਲੀ
`api-version` ਸੈਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

### ਕਰਾਸ-ਪਲੇਟਫਾਰਮ ਵਾਤਾਵਰਣ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ (Windows ਅਤੇ macOS)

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

ਜੇ ਤੁਹਾਡੇ ਵਾਤਾਵਰਣ ਵਿੱਚ Foundry Local ਦੇ macOS ਬਾਈਨਰੀ ਹਾਲੇ ਉਪਲਬਧ ਨਹੀਂ ਹਨ, ਤਾਂ ਸੇਵਾ Windows VM ਜਾਂ ਕੰਟੇਨਰ ਉੱਤੇ ਚਲਾਓ ਅਤੇ ਇਹ ਸੈੱਟ ਕਰੋ:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## ਜਾਂਚ: Foundry Local ਵਾਤਾਵਰਣ ਦੀ ਪੜਤਾਲ

ਡੈਮੋ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਆਪਣੇ ਲੋਕਲ ਵਾਤਾਵਰਣ ਦੀ ਜਾਂਚ ਕਰੋ:

```powershell
foundry --version              # Ensure CLI is installed
foundry status                 # Service status
foundry run qwen3-0.6b   # Start baseline SLM
curl http://localhost:<port>/v1/models  # Validate API (should list running model)
```

ਜੇ ਆਖਰੀ ਕਮਾਂਡ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ (ਜਾਂ ਮੁੜ-ਸ਼ੁਰੂ ਕਰੋ) ਸੇਵਾ ਨੂੰ: `foundry server start`.

## ਡੈਮੋ ਦਾ ਕ੍ਰਮ (30 ਮਿੰਟ)

### 1. ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਅਤੇ ਗਰਾਊਂਡਿੰਗ ਰਣਨੀਤੀਆਂ (10 ਮਿੰਟ)

#### ਕਦਮ 1.1: ਉੱਨਤ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ

ਬਣਾਓ `samples/02-rag-solutions/prompt_engineering.py`:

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

#### ਕਦਮ 1.2: ਗਰਾਊਂਡਿੰਗ ਰਣਨੀਤੀਆਂ ਦੀ ਜਾਂਚ ਕਰੋ

```powershell
# Ensure qwen3-0.6b is running
foundry run qwen3-0.6b

# Run the prompt engineering demo
python samples/02-rag-solutions/prompt_engineering.py
```

### 2. ਪ੍ਰੌਂਪਟਾਂ ਨਾਲ ਟੇਬਲਰ ਡਾਟਾ ਜੋੜੋ (CSV ਸਵਾਲ-ਜਵਾਬ) (10 ਮਿੰਟ)

#### ਕਦਮ 2.1: CSV ਡਾਟਾ ਇੰਟੀਗ੍ਰੇਸ਼ਨ

ਬਣਾਓ `samples/02-rag-solutions/csv_qa_system.py`:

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

#### ਕਦਮ 2.2: CSV ਸਵਾਲ-ਜਵਾਬ ਸਿਸਟਮ ਦੀ ਜਾਂਚ ਕਰੋ

```powershell
# Run the CSV Q&A demo
python samples/02-rag-solutions/csv_qa_system.py
```

### 3. ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੋਜੈਕਟ: 02-grounding-data ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ (5 ਮਿੰਟ)

#### ਕਦਮ 3.1: ਵਧਾਇਆ ਹੋਇਆ ਦਸਤਾਵੇਜ਼ RAG ਸਿਸਟਮ

ਬਣਾਓ `samples/02-rag-solutions/document_rag.py`:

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

### 4. CLI ਤੋਂ Azure ਤੱਕ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦਾ ਰਾਹ ਦਿਖਾਓ (5 ਮਿੰਟ)

#### ਕਦਮ 4.1: ਮਾਈਗ੍ਰੇਸ਼ਨ ਰਣਨੀਤੀ ਦਾ ਜਾਇਜ਼ਾ

ਬਣਾਓ `samples/02-rag-solutions/migration_guide.py`:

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

#### ਕਦਮ 4.2: ਮਾਈਗ੍ਰੇਸ਼ਨ ਪੈਟਰਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

```powershell
# Run the migration demo
python samples/02-rag-solutions/migration_guide.py
```

## ਕਵਰ ਕੀਤੇ ਮੁੱਖ ਸੰਕਲਪ

### 1. ਉੱਨਤ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ

- **ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ**: ਖੇਤਰ-ਵਿਸ਼ੇਸ਼ ਮਾਹਰ ਸ਼ਖ਼ਸੀਅਤਾਂ
- **ਗਰਾਊਂਡਿੰਗ ਰਣਨੀਤੀਆਂ**: ਸੰਦਰਭ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਤਕਨੀਕਾਂ
- **Temperature ਕੰਟਰੋਲ**: ਰਚਨਾਤਮਕਤਾ ਅਤੇ ਇਕਸਾਰਤਾ ਵਿਚਕਾਰ ਸੰਤੁਲਨ
- **Token ਪ੍ਰਬੰਧਨ**: ਸੰਦਰਭ ਦੀ ਕੁਸ਼ਲ ਵਰਤੋਂ

### 2. ਸੰਰਚਿਤ ਡਾਟਾ ਇੰਟੀਗ੍ਰੇਸ਼ਨ

- **CSV ਪ੍ਰੋਸੈਸਿੰਗ**: AI ਮਾਡਲਾਂ ਨਾਲ Pandas ਇੰਟੀਗ੍ਰੇਸ਼ਨ
- **ਅੰਕੜਾ ਵਿਸ਼ਲੇਸ਼ਣ**: ਆਟੋਮੈਟਿਕ ਡਾਟਾ ਸੰਖੇਪ
- **ਸੰਦਰਭ ਬਣਾਉਣਾ**: ਸਵਾਲਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਗਤੀਸ਼ੀਲ ਸੰਦਰਭ ਬਣਾਉਣਾ
- **ਬਹੁ-ਫਾਰਮੈਟ ਸਮਰਥਨ**: JSON, CSV ਅਤੇ ਟੇਬਲਰ ਡਾਟਾ

### 3. RAG ਲਾਗੂ ਕਰਨ ਦੇ ਪੈਟਰਨ

- **ਵੈਕਟਰ ਖੋਜ**: TF-IDF ਅਤੇ ਕੋਸਾਈਨ ਸਮਾਨਤਾ
- **ਦਸਤਾਵੇਜ਼ ਪ੍ਰਾਪਤੀ**: ਸੰਬੰਧਤਾ ਸਕੋਰਿੰਗ ਅਤੇ ਦਰਜਾਬੰਦੀ
- **ਸੰਦਰਭ ਦਾ ਸੰਯੋਜਨ**: ਕਈ ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਸੰਸਲੇਸ਼ਣ
- **ਜਵਾਬ ਤਿਆਰ ਕਰਨਾ**: ਗਰਾਊਂਡ ਕੀਤੇ ਜਵਾਬ ਬਣਾਉਣਾ

### 4. ਕਲਾਉਡ ਮਾਈਗ੍ਰੇਸ਼ਨ ਰਣਨੀਤੀਆਂ

- **ਏਕੀਕ੍ਰਿਤ APIs**: ਲੋਕਲ ਅਤੇ ਕਲਾਉਡ ਲਈ ਇੱਕੋ ਕੋਡਬੇਸ
- **ਵਾਤਾਵਰਣ ਦਾ ਅਮੂਰਤੀਕਰਨ**: ਸੰਰਚਨਾ-ਅਧਾਰਿਤ ਡਿਪਲੌਇਮੈਂਟ
- **ਵਿਕਾਸ ਵਰਕਫ਼ਲੋ**: ਲੋਕਲ → ਸਟੇਜਿੰਗ → ਪ੍ਰੋਡਕਸ਼ਨ
- **ਲਾਗਤ ਅਨੁਕੂਲਨ**: ਲੋਕਲ ਵਿਕਾਸ, ਕਲਾਉਡ ਪ੍ਰੋਡਕਸ਼ਨ

## ਪ੍ਰੋਡਕਸ਼ਨ ਸੰਬੰਧੀ ਵਿਚਾਰ

### 1. ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ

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

### 2. ਗਲਤੀ ਸੰਭਾਲ

```python
# Robust error handling
result = rag_system.generate_answer(question)
print(result["answer"])
```

### 3. ਨਿਗਰਾਨੀ ਅਤੇ ਦੇਖਣਯੋਗਤਾ

```python
# Track RAG performance
metrics = {
    "retrieval_time": time.time() - start_time,
    "context_relevance": avg_similarity_score,
    "token_usage": response.usage.total_tokens,
    "user_satisfaction": feedback_score
}
```

## ਅਗਲੇ ਕਦਮ

ਇਹ ਸੈਸ਼ਨ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ:

1. **ਸੈਸ਼ਨ 3 ਬਾਰੇ ਜਾਣੋ**: Foundry Local ਵਿੱਚ ਓਪਨ-ਸੋਰਸ ਮਾਡਲ
2. **ਪ੍ਰੋਡਕਸ਼ਨ RAG ਬਣਾਓ**: Chainlit ਨਾਲ ਲਾਗੂ ਕਰੋ (ਨਮੂਨਾ 04)
3. **ਉੱਨਤ ਵੈਕਟਰ ਖੋਜ**: Chroma ਜਾਂ Pinecone ਨਾਲ ਜੋੜੋ
4. **ਕਲਾਉਡ ਮਾਈਗ੍ਰੇਸ਼ਨ**: Azure AI Foundry ਉੱਤੇ ਡਿਪਲੌਇ ਕਰੋ
5. **RAG ਦੀ ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ**: ਚਲਾਓ `cd Workshop/samples;python -m session02.rag_eval_ragas` ਮਾਪਣ ਲਈ answer_relevancy, ਭਰੋਸੇਯੋਗਤਾ ਅਤੇ context_precision ragas ਦੀ ਵਰਤੋਂ ਕਰਕੇ

### ਵਿਕਲਪਿਕ ਸੁਧਾਰ

| ਸ਼੍ਰੇਣੀ | ਸੁਧਾਰ | ਤਰਕ | ਦਿਸ਼ਾ |
|----------|-------------|-----------|-----------|
| ਪ੍ਰਾਪਤੀ | TF-IDF ਦੀ ਥਾਂ ਵੈਕਟਰ ਸਟੋਰ ਵਰਤੋ (FAISS / Chroma) | ਬਿਹਤਰ ਅਰਥਕ ਪ੍ਰਾਪਤੀ ਅਤੇ ਸਕੇਲੇਬਿਲਟੀ | ਦਸਤਾਵੇਜ਼ਾਂ ਨੂੰ ਖੰਡਾਂ ਵਿੱਚ ਵੰਡੋ (500–800 ਅੱਖਰ), embeddings ਬਣਾਓ, ਇੰਡੈਕਸ ਸੰਭਾਲੋ |
| ਹਾਈਬ੍ਰਿਡ ਇੰਡੈਕਸ | ਦੋਹਰੀ ਅਰਥਕ ਅਤੇ ਕੀਵਰਡ ਫਿਲਟਰਿੰਗ | ਅੰਕੀ / ਕੋਡ ਸਵਾਲਾਂ ਦੀ ਸ਼ੁੱਧਤਾ ਵਧਾਉਂਦਾ ਹੈ | ਕੀਵਰਡ ਨਾਲ ਫਿਲਟਰ ਕਰੋ, ਫਿਰ ਕੋਸਾਈਨ ਸਮਾਨਤਾ ਅਨੁਸਾਰ ਦਰਜਾਬੰਦੀ ਕਰੋ |
| Embeddings | ਕਈ embedding ਮਾਡਲਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ | ਸੰਬੰਧਤਾ ਅਤੇ ਗਤੀ ਵਿਚਕਾਰ ਅਨੁਕੂਲਨ ਕਰੋ | A/B: MiniLM ਬਨਾਮ E5-small ਬਨਾਮ ਲੋਕਲ ਤੌਰ ’ਤੇ ਹੋਸਟ ਕੀਤਾ encoder |
| ਕੈਸ਼ਿੰਗ | Embeddings ਅਤੇ ਪ੍ਰਾਪਤੀ ਦੇ ਨਤੀਜੇ ਕੈਸ਼ ਕਰੋ | ਦੁਹਰਾਏ ਸਵਾਲਾਂ ਦੀ ਦੇਰੀ ਘਟਾਓ | ਸਧਾਰਨ ਡਿਸਕ-ਉੱਤੇ pickle / hash key ਨਾਲ sqlite |
| ਮੁਲਾਂਕਣ | ragas ਡਾਟਾਸੈੱਟ ਵਧਾਓ | ਅੰਕੜਿਆਂ ਪੱਖੋਂ ਅਰਥਪੂਰਨ ਗੁਣਵੱਤਾ | 50–100 ਸਵਾਲ ਚੁਣੋ/A + ਸੰਦਰਭ; ਵਿਸ਼ੇ ਅਨੁਸਾਰ ਵਰਗੀਕ੍ਰਿਤ ਕਰੋ |
| ਮੈਟ੍ਰਿਕਸ | ਪ੍ਰਾਪਤੀ ਅਤੇ ਜਨਰੇਸ਼ਨ ਦਾ ਸਮਾਂ ਦਰਜ ਕਰੋ | ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਪ੍ਰੋਫ਼ਾਈਲਿੰਗ | ਦਰਜ ਕਰੋ `retrieval_ms`, `gen_ms`, `tokens` ਹਰ ਕਾਲ ਲਈ |
| ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ | ਭਰਮਾਤਮਕ ਜਵਾਬਾਂ ਲਈ ਫਾਲਬੈਕ ਜੋੜੋ | ਵਧੇਰੇ ਸੁਰੱਖਿਅਤ ਜਵਾਬ | ਜੇ faithfulness < ਥ੍ਰੈਸ਼ਹੋਲਡ → ਜਵਾਬ: "ਨਾਕਾਫ਼ੀ ਸੰਦਰਭ।" |
| ਫਾਲਬੈਕ | ਲੋਕਲ ਮਾਡਲ ਤੋਂ Azure ਮਾਡਲ ਵੱਲ ਕੈਸਕੇਡ ਕਰੋ | ਹਾਈਬ੍ਰਿਡ ਗੁਣਵੱਤਾ ਵਿੱਚ ਵਾਧਾ | ਘੱਟ ਭਰੋਸੇ ਵੇਲੇ ਉਸੇ OpenAI API ਰਾਹੀਂ ਕਲਾਉਡ ਵੱਲ ਭੇਜੋ |
| ਨਿਰਧਾਰਿਤਤਾ | ਸਥਿਰ ਤੁਲਨਾਤਮਕ ਰਨ | ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਮੁਲਾਂਕਣ ਸੈੱਟ | seed ਨਿਰਧਾਰਤ ਕਰੋ, `temperature=0`, sampler ਦੀ ਬੇਤਰਤੀਬੀ ਬੰਦ ਕਰੋ |
| ਨਿਗਰਾਨੀ | ਮੁਲਾਂਕਣ ਰਨ ਦਾ ਇਤਿਹਾਸ ਸੰਭਾਲੋ | ਰਿਗ੍ਰੈਸ਼ਨ ਦੀ ਪਛਾਣ | JSON ਲਾਈਨਾਂ ਜੋੜੋ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ/ ਟਾਈਮਸਟੈਂਪ ਅਤੇ ਮੈਟ੍ਰਿਕਸ ਦੇ ਫ਼ਰਕ ਹੋਣ |

#### ਉਦਾਹਰਨ: ਪ੍ਰਾਪਤੀ ਦਾ ਸਮਾਂ ਜੋੜਨਾ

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

#### ragas ਨਾਲ ਮੁਲਾਂਕਣ ਦਾ ਵਿਸਤਾਰ

1. ਇਨ੍ਹਾਂ ਫੀਲਡਾਂ ਵਾਲੀ JSONL ਤਿਆਰ ਕਰੋ: `user_input`, `response`, `retrieved_contexts` (ਸੂਚੀ), `reference`
2. ਇਸ ਤੋਂ ਮੈਟ੍ਰਿਕਸ ਬਣਾਓ `ragas.metrics.collections` ਦੇ LLM ਨਾਲ `ragas.llms.llm_factory`
3. ਹਰ ਰਿਕਾਰਡ ਨੂੰ ਇਸ ਨਾਲ ਸਕੋਰ ਦਿਓ `metric.score(...)` (ਜਾਂ `metric.batch_score(...)`) ਅਤੇ ਮੁੱਲਾਂ ਦਾ ਇਕੱਠਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ
4. ਮੈਟ੍ਰਿਕਸ ਸੰਭਾਲੋ (CSV/JSON) ਰੁਝਾਨ ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ।

#### ਵੈਕਟਰ ਸਟੋਰ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ (FAISS)

```python
import faiss, numpy as np
index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)  # embeddings = np.array([...]) normalized
D, I = index.search(query_vec, k)
```

ਡਿਸਕ ਉੱਤੇ ਸਥਾਈ ਸੰਭਾਲ ਲਈ ਵਰਤੋ `faiss.write_index(index, "kb.index")`.

## ਹੋਰ ਸਰੋਤ

### ਦਸਤਾਵੇਜ਼ੀਕਰਨ
- [Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Azure AI Foundry RAG ਪੈਟਰਨ](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/retrieval-augmented-generation)
- [ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/advanced-prompt-engineering)
- [Ragas ਮੁਲਾਂਕਣ ਦਸਤਾਵੇਜ਼](https://docs.ragas.io)

### ਨਮੂਨਾ ਕੋਡ
- [Module08 Sample 04](../Module08/samples/04/README.md) - Chainlit RAG ਐਪਲੀਕੇਸ਼ਨ
- [ਉੱਨਤ ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ](../Module08/samples/09/README.md) - ਏਜੰਟ ਤਾਲਮੇਲ ਦੇ ਪੈਟਰਨ

---

**ਸੈਸ਼ਨ ਦੀ ਮਿਆਦ**: 30 ਮਿੰਟ ਅਭਿਆਸ + 15 ਮਿੰਟ ਸਵਾਲ-ਜਵਾਬ
**ਮੁਸ਼ਕਲ ਪੱਧਰ**: ਦਰਮਿਆਨਾ
**ਪੂਰਵ-ਲੋੜਾਂ**: ਸੈਸ਼ਨ 1 ਪੂਰਾ ਹੋਇਆ ਹੋਵੇ, Python ਦਾ ਬੁਨਿਆਦੀ ਗਿਆਨ

## ਨਮੂਨਾ ਦ੍ਰਿਸ਼ ਅਤੇ ਵਰਕਸ਼ਾਪ ਮੈਪਿੰਗ

| ਵਰਕਸ਼ਾਪ ਸਕ੍ਰਿਪਟ / ਨੋਟਬੁੱਕ | ਦ੍ਰਿਸ਼ | ਟੀਚਾ | ਮੁੱਖ ਡਾਟਾਸੈੱਟ / ਸਰੋਤ | ਉਦਾਹਰਨ ਸਵਾਲ |
|----------------------------|----------|------|-----------------------|------------------|
| `samples/session02/rag_pipeline.py` / `notebooks/session02_rag_pipeline.ipynb` | ਅੰਦਰੂਨੀ ਸਹਾਇਤਾ ਗਿਆਨ-ਅਧਾਰ, ਜੋ ਗੋਪਨੀਯਤਾ ਅਤੇ ਕਾਰਗੁਜ਼ਾਰੀ ਬਾਰੇ ਆਮ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿੰਦਾ ਹੈ | Embeddings ਨਾਲ ਘੱਟੋ-ਘੱਟ ਇਨ-ਮੈਮੋਰੀ RAG | `DOCS` ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਸੂਚੀ (5 ਛੋਟੇ ਅੰਸ਼) | ਲੋਕਲ ਇਨਫ਼ਰੈਂਸ ਨਾਲ RAG ਕਿਉਂ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ? |
| `samples/session02/rag_eval_ragas.py` / `notebooks/session02_rag_eval_ragas.ipynb` | ਗੁਣਵੱਤਾ ਵਿਸ਼ਲੇਸ਼ਕ, ਜੋ ਪ੍ਰਾਪਤੀ ਦੀ ਭਰੋਸੇਯੋਗਤਾ ਲਈ ਆਧਾਰ-ਰੇਖਾ ਮੈਟ੍ਰਿਕਸ ਤੈਅ ਕਰ ਰਿਹਾ ਹੈ | ਛੋਟੇ ਸਿੰਥੈਟਿਕ ਡਾਟਾਸੈੱਟ ਉੱਤੇ ragas ਮੈਟ੍ਰਿਕਸ ਗਣਨਾ ਕਰੋ | `DOCS`, `QUESTIONS`, `GROUND_TRUTH` ਐਰੇ | ਲੋਕਲ ਇਨਫ਼ਰੈਂਸ ਕਿਹੜਾ ਫ਼ਾਇਦਾ ਦਿੰਦਾ ਹੈ? |
| `prompt_engineering.py` (ਉੱਨਤ) | ਖੇਤਰਕ ਮਾਹਰ, ਜੋ ਕਈ ਵਰਟੀਕਲਾਂ ਲਈ ਗਰਾਊਂਡ ਕੀਤੇ ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਦਾ ਹੈ | ਖੇਤਰ-ਵਿਸ਼ੇਸ਼ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟਾਂ ਅਤੇ token ਦੇ ਪ੍ਰਭਾਵ ਦੀ ਤੁਲਨਾ ਕਰੋ | ਇਨਲਾਈਨ `contexts` dict | Foundry Local ਮਾਡਲ ਕੈਸ਼ਿੰਗ ਨੂੰ ਕਿਵੇਂ ਸੰਭਾਲਦਾ ਹੈ? |
| `csv_qa_system.py` | ਸੇਲਜ਼ ਓਪਰੇਸ਼ਨ ਟੀਮ, ਜੋ ਐਕਸਪੋਰਟ ਕੀਤੇ ਡਾਟਾ ਉੱਤੇ ਇੰਟਰਐਕਟਿਵ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਦੀ ਹੈ | ਛੋਟੇ ਵਿਕਰੀ ਡਾਟਾ ਹਿੱਸੇ ਦਾ ਸੰਖੇਪ ਬਣਾਓ ਅਤੇ ਸਵਾਲ ਪੁੱਛੋ | ਤਿਆਰ ਕੀਤੇ `sample_sales_data.csv` (10 ਕਤਾਰਾਂ) | ਕਿਹੜੇ ਉਤਪਾਦ ਦੀ ਔਸਤ ਵਿਕਰੀ ਰਕਮ ਸਭ ਤੋਂ ਵੱਧ ਹੈ? |
| `document_rag.py` | ਉਤਪਾਦ ਟੀਮ, ਜੋ ਅੰਦਰੂਨੀ ਵਿਕੀ ਲਈ ਦਸਤਾਵੇਜ਼ RAG ਦੀ ਖੋਜ ਕਰ ਰਹੀ ਹੈ | ਸੰਬੰਧਿਤ ਦਸਤਾਵੇਜ਼ ਪ੍ਰਾਪਤ ਕਰੋ ਅਤੇ ਹਵਾਲੇ ਦਿਓ | `create_sample_knowledge_base()` ਸੂਚੀ | Edge AI ਦੇ ਕੀ ਲਾਭ ਹਨ? |
| `migration_guide.py` | ਆਰਕੀਟੈਕਟ, ਜੋ ਕਲਾਉਡ ਮਾਈਗ੍ਰੇਸ਼ਨ ਯੋਜਨਾ ਤਿਆਰ ਕਰ ਰਿਹਾ ਹੈ | ਲੋਕਲ→Azure API ਸਮਾਨਤਾ ਦਿਖਾਓ | ਸਥਿਰ ਟੈਸਟ ਪ੍ਰੌਂਪਟ | Edge AI ਦੇ ਲਾਭ 2–3 ਵਾਕਾਂ ਵਿੱਚ ਸਮਝਾਓ। |

### ਡਾਟਾਸੈੱਟ ਦੇ ਅੰਸ਼
ਇਨਲਾਈਨ RAG ਪਾਈਪਲਾਈਨ ਦਸਤਾਵੇਜ਼ ਸੂਚੀ:
```python
DOCS = [
    "Foundry Local provides an OpenAI-compatible local inference endpoint.",
    "Retrieval Augmented Generation (RAG) improves answer grounding by injecting relevant context passages.",
    "Edge AI reduces latency and preserves privacy by executing models locally.",
    "Small Language Models can achieve competitive quality with reduced resource usage.",
    "Vector similarity search retrieves semantically relevant documents for a query.",
]
```

Ragas ਮੁਲਾਂਕਣ ਦੇ ਸੱਚੇ ਮੁੱਲਾਂ ਵਾਲੇ ਟਿਊਪਲ:
```python
QUESTIONS = ["What advantage does local inference offer?", "How does RAG improve answer grounding?"]
GROUND_TRUTH = [
    "Local inference reduces latency and preserves privacy.",
    "RAG adds retrieved context snippets to improve factual grounding."
]
```

### ਦ੍ਰਿਸ਼ ਦਾ ਵੇਰਵਾ
ਸਹਾਇਤਾ ਇੰਜੀਨੀਅਰਿੰਗ ਸਮੂਹ ਗਾਹਕਾਂ ਦਾ ਡਾਟਾ ਬਾਹਰ ਸਾਂਝਾ ਕੀਤੇ ਬਿਨਾਂ ਅੰਦਰੂਨੀ ਆਮ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਲਈ ਤੇਜ਼ ਪ੍ਰੋਟੋਟਾਈਪ ਚਾਹੁੰਦਾ ਹੈ। ਸੈਸ਼ਨ 2 ਦੀਆਂ ਕਲਾਕ੍ਰਿਤੀਆਂ ਘੱਟੋ-ਘੱਟ ਅਸਥਾਈ RAG ਤੋਂ ਅੱਗੇ ਵਧਦੀਆਂ ਹਨ (ਸਥਾਈ ਸੰਭਾਲ ਤੋਂ ਬਿਨਾਂ) → ਸੰਰਚਿਤ CSV ਸਵਾਲ-ਜਵਾਬ → ਹਵਾਲਿਆਂ ਸਮੇਤ ਦਸਤਾਵੇਜ਼ ਪ੍ਰਾਪਤੀ → ਉਦੇਸ਼ਪੂਰਨ ਗੁਣਵੱਤਾ ਮੁਲਾਂਕਣ (ragas) → Azure ਸਟੇਜਿੰਗ ਲਈ ਤਿਆਰ ਮਾਈਗ੍ਰੇਸ਼ਨ ਰਣਨੀਤੀ ਤੱਕ।

### ਵਿਸਤਾਰ ਦੇ ਰਸਤੇ
ਵਿਕਲਪਿਕ ਸੁਧਾਰਾਂ ਵਾਲੀ ਸਾਰਣੀ ਵਰਤ ਕੇ ਵਿਕਾਸ ਕਰੋ: TF‑IDF ਦੀ ਥਾਂ FAISS ਲਗਾਓ/Chroma, ਮੁਲਾਂਕਣ ਡਾਟਾ-ਸੰਗ੍ਰਹਿ ਵਧਾਓ (50–100 ਸਵਾਲ/A), ਅਤੇ faithfulness < ਥ੍ਰੈਸ਼ਹੋਲਡ ਤੋਂ ਹੇਠਾਂ ਹੋਣ ’ਤੇ ਵੱਡੇ ਮਾਡਲ ਵੱਲ ਫਾਲਬੈਕ ਜੋੜੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->