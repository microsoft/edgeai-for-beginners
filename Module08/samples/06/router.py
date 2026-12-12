#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import os
import sys
import atexit
import json
from typing import Dict, Any, Optional
from openai import OpenAI
from foundry_local_sdk import Configuration, FoundryLocalManager

manager = None
loaded_models = []
router_client = None


def cleanup_foundry():
    if manager:
        if router_client:
            router_client.close()
        manager.stop_web_service()
        for model in loaded_models:
            model.unload()
        manager.close()


class ModelRouter:
    """Intelligent model router that selects appropriate models for different task types."""
    
    def __init__(self):
        self.client = None
        self.base_url = None
        self.model_ids = {}
        self.tools = self._load_tool_registry()
        self._initialize_client()
    
    def _load_tool_registry(self) -> Dict[str, Dict[str, Any]]:
        """Load tool registry from environment or use defaults."""
        default_tools = {
            "general": {
                "model": os.environ.get("GENERAL_MODEL", "qwen3-0.6b"),
                "notes": "Fast general-purpose chat and Q&A",
                "temperature": 0.7
            },
            "reasoning": {
                "model": os.environ.get("REASONING_MODEL", "phi-3.5-mini"),
                "notes": "Step-by-step analysis and logical reasoning",
                "temperature": 0.3
            },
            "code": {
                "model": os.environ.get("CODE_MODEL", "qwen2.5-0.5b"),
                "notes": "Code generation, debugging, and technical tasks",
                "temperature": 0.2
            },
            "creative": {
                "model": os.environ.get("CREATIVE_MODEL", "qwen3-0.6b"),
                "notes": "Creative writing and storytelling",
                "temperature": 0.9
            }
        }
        
        # Check for environment override
        tools_env = os.environ.get("TOOL_REGISTRY")
        if tools_env:
            try:
                custom_tools = json.loads(tools_env)
                return custom_tools
            except json.JSONDecodeError:
                print("Warning: Invalid TOOL_REGISTRY JSON, using defaults")
        
        return default_tools
    
    def _initialize_client(self):
        """Load configured models and initialize the OpenAI-compatible client."""
        global manager, loaded_models
        FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-06"))
        manager = FoundryLocalManager.instance

        for alias in dict.fromkeys(tool["model"] for tool in self.tools.values()):
            model = manager.catalog.get_model(alias)
            model.download()
            model.load()
            self.model_ids[alias] = model.id
            loaded_models.append(model)

        manager.start_web_service()
        self.base_url = manager.urls[0]
        self.client = OpenAI(base_url=f"{self.base_url}/v1", api_key="none")
        global router_client
        router_client = self.client
        atexit.register(cleanup_foundry)
        print(f"Initialized Foundry Local SDK at {self.base_url}")
    
    def check_service_health(self) -> Dict[str, Any]:
        """Check Foundry Local service health and available models."""
        try:
            # Try to list models
            models_response = self.client.models.list()
            available_models = [model.id for model in models_response.data]
            
            return {
                "status": "healthy",
                "base_url": self.base_url,
                "available_models": available_models,
                "tools_configured": list(self.tools.keys())
            }
        except Exception as e:
            return {
                "status": "error",
                "base_url": self.base_url,
                "error": str(e)
            }
    
    def select_tool(self, user_query: str) -> str:
        """Select the most appropriate tool based on the user query."""
        query_lower = user_query.lower()
        
        # Code-related keywords
        code_keywords = ["code", "python", "function", "class", "method", "bug", "debug", 
                        "programming", "script", "algorithm", "implementation", "refactor"]
        if any(keyword in query_lower for keyword in code_keywords):
            return "code"
        
        # Reasoning keywords
        reasoning_keywords = ["why", "how", "explain", "step-by-step", "reason", "analyze", 
                             "think", "logic", "because", "cause", "compare", "evaluate"]
        if any(keyword in query_lower for keyword in reasoning_keywords):
            return "reasoning"
        
        # Creative keywords
        creative_keywords = ["story", "poem", "creative", "imagine", "write", "tale", 
                           "narrative", "fiction", "character", "plot"]
        if any(keyword in query_lower for keyword in creative_keywords):
            return "creative"
        
        # Default to general
        return "general"
    
    def chat(self, model: str, content: str, max_tokens: int = 300, temperature: Optional[float] = None) -> str:
        """Send chat completion request to the specified model."""
        params = {
            "model": self.model_ids[model],
            "messages": [{"role": "user", "content": content}],
            "max_tokens": max_tokens
        }

        if temperature is not None:
            params["temperature"] = temperature

        response = self.client.chat.completions.create(**params)
        return response.choices[0].message.content
    
    def route_and_run(self, prompt: str) -> Dict[str, Any]:
        """Route the prompt to the appropriate model and generate response."""
        tool_key = self.select_tool(prompt)
        tool_config = self.tools[tool_key]
        model = tool_config["model"]
        temperature = tool_config.get("temperature", 0.7)
        
        print(f"Selected tool: {tool_key} (model: {model})")
        
        answer = self.chat(
            model=model, 
            content=prompt, 
            max_tokens=400, 
            temperature=temperature
        )
        
        return {
            "tool": tool_key,
            "model": model,
            "tool_description": tool_config["notes"],
            "temperature": temperature,
            "answer": answer
        }


def main():
    """Main function for the model router."""
    router = ModelRouter()
    
    # Check service health
    health = router.check_service_health()
    print(f"Service Health: {json.dumps(health, indent=2)}")
    
    if health["status"] == "error":
        print(f"Warning: Service health check failed. Proceeding anyway...")
    
    # Get user prompt
    user_prompt = " ".join(sys.argv[1:]) or "Write three benefits of on-device AI in JSON format."
    print(f"\nUser Prompt: {user_prompt}")
    
    # Route and execute
    try:
        result = router.route_and_run(user_prompt)
        print(f"\nResult: {json.dumps(result, indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
