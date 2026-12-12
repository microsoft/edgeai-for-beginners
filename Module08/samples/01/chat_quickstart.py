#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import os
import sys
from openai import OpenAI
from foundry_local_sdk import Configuration, FoundryLocalManager


def main():
    """Quick chat example using Foundry Local and OpenAI SDK."""
    # Get user prompt from command line or use default
    prompt = " ".join(sys.argv[1:]) or "Say hello from Foundry Local."
    
    azure_endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
    azure_api_key = os.environ.get("AZURE_OPENAI_API_KEY")
    manager = local_model = None

    if azure_endpoint and azure_api_key:
        model = os.environ.get("MODEL", "your-deployment-name")
        client = OpenAI(
            base_url=f"{azure_endpoint}/openai",
            api_key=azure_api_key,
            default_query={
                "api-version": os.environ.get(
                    "AZURE_OPENAI_API_VERSION", "2024-08-01-preview"
                )
            },
        )
    else:
        alias = os.environ.get("MODEL", "qwen3-0.6b")
        FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
        manager = FoundryLocalManager.instance
        local_model = manager.catalog.get_model(alias)
        local_model.download()
        local_model.load()
        manager.start_web_service()
        client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
        model = local_model.id

    try:
        # Create chat completion
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=128
        )
        
        # Print the response
        print("\nResponse:")
        print(response.choices[0].message.content)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        client.close()
        if manager:
            manager.stop_web_service()
            local_model.unload()
            manager.close()


if __name__ == "__main__":
    main()
