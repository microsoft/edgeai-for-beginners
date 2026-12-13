#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import os
import atexit
from openai import OpenAI
from typing import List, Dict, Any

from foundry_local_sdk import Configuration, FoundryLocalManager

manager = None
local_model = None


def cleanup_foundry():
    if manager:
        if _client.client:
            _client.client.close()
        manager.stop_web_service()
        local_model.unload()
        manager.close()


class FoundryClient:
    """Shared client for all specialist agents."""
    
    def __init__(self):
        self.client = None
        self.model_name = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenAI client with Foundry Local or fallback configuration."""
        alias = os.environ.get("MODEL", "qwen3-0.6b")
        
        global manager, local_model
        FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-05"))
        manager = FoundryLocalManager.instance
        local_model = manager.catalog.get_model(alias)
        local_model.download()
        local_model.load()
        manager.start_web_service()
        self.client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
        self.model_name = local_model.id
        atexit.register(cleanup_foundry)
        print(f"Initialized Foundry Local with model: {self.model_name}")

    def chat(self, messages: List[Dict[str, str]], max_tokens: int = 300, temperature: float = 0.4) -> str:
        """Send chat completion request to the model."""
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature
        )
        return response.choices[0].message.content


# Global client instance
_client = FoundryClient()


class RetrievalAgent:
    """Agent specialized in retrieving relevant information from knowledge sources."""
    
    SYSTEM = "You are a specialized retrieval agent. Your job is to extract and retrieve the most relevant information from knowledge sources based on a given query. Focus on key facts, data points, and contextual information that would be useful for decision-making."
    
    def run(self, query: str) -> str:
        """Retrieve relevant information based on the query."""
        messages = [
            {"role": "system", "content": self.SYSTEM},
            {"role": "user", "content": f"Query: {query}\n\nRetrieve the most relevant key facts, data points, and contextual information that would help answer this query or support decision-making around it."}
        ]
        return _client.chat(messages)


class ReasoningAgent:
    """Agent specialized in step-by-step analysis and reasoning."""
    
    SYSTEM = "You are a specialized reasoning agent. Your job is to analyze inputs step-by-step and produce structured, logical conclusions. Break down complex problems into manageable parts and provide clear reasoning for your conclusions."
    
    def run(self, context: str, question: str) -> str:
        """Analyze context and question to produce structured conclusions."""
        messages = [
            {"role": "system", "content": self.SYSTEM},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}\n\nAnalyze this step-by-step and provide a structured, logical conclusion with clear reasoning."}
        ]
        return _client.chat(messages, max_tokens=400)


class ExecutionAgent:
    """Agent specialized in creating actionable execution plans."""
    
    SYSTEM = "You are a specialized execution agent. Your job is to transform decisions and conclusions into concrete, actionable steps. Always format your response as valid JSON with an array of action items. Each action should be specific, measurable, and achievable."
    
    def run(self, decision: str) -> str:
        """Transform decision into actionable steps in JSON format."""
        messages = [
            {"role": "system", "content": self.SYSTEM},
            {"role": "user", "content": f"Decision/Conclusion:\n{decision}\n\nCreate 3-5 specific, actionable steps to implement this decision. Format as JSON with this structure:\n{{\"actions\": [{{\"step\": 1, \"description\": \"...\", \"priority\": \"high/medium/low\", \"timeline\": \"...\"}}]}}"}
        ]
        return _client.chat(messages, max_tokens=400, temperature=0.3)
