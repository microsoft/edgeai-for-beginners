#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import os
import atexit
import chainlit as cl
from openai import OpenAI
from foundry_local_sdk import Configuration, FoundryLocalManager

# Global variables for client and model
client = None
model_name = None
manager = None
local_model = None


def cleanup_foundry():
    """Release the OpenAI client, optional HTTP service, and loaded model."""
    if client:
        client.close()
    if manager:
        manager.stop_web_service()
        local_model.unload()
        manager.close()


async def initialize_client():
    """Initialize OpenAI client with Foundry Local or fallback configuration."""
    global client, model_name, manager, local_model
    
    # replace this with model name not alias
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-04"))
    manager = FoundryLocalManager.instance
    local_model = manager.catalog.get_model(alias)
    local_model.download()
    local_model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    model_name = local_model.id
    atexit.register(cleanup_foundry)
    print(f"Initialized Foundry Local with model: {model_name}")
    return True



@cl.on_chat_start
async def start():
    """Initialize the chat session."""
    global client, model_name
    
    if client is None:
        try:
            await initialize_client()
        except Exception as e:
            error_msg = f"❌ **Initialization Error**\n\nCould not initialize the AI client. Please ensure Foundry Local is running.\n\n**Error:** {str(e)}"
            await cl.Message(content=error_msg).send()
            return
    
    welcome_msg = f"""🤖 **Welcome to Foundry Local Chat!**
    
**Model:** {model_name or 'Unknown'}
**Powered by:** Microsoft Foundry Local

You can ask me anything and I'll respond using the local AI model. The conversation supports:
- ✅ Natural language processing
- ✅ Code generation and explanation
- ✅ Question answering
- ✅ Creative writing

Try asking me something!"""
    
    await cl.Message(content=welcome_msg).send()


@cl.on_message
async def main(message: cl.Message):
    """Handle incoming messages and generate responses."""
    global client, model_name
    
    if client is None:
        await cl.Message(content="❌ Error: Client not initialized. Please restart the application.").send()
        return
    
    try:
        # Show typing indicator
        msg = cl.Message(content="")
        await msg.send()
        
        # Create streaming response
        stream = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant powered by Microsoft Foundry Local. Provide clear, accurate, and helpful responses."},
                {"role": "user", "content": message.content}
            ],
            max_tokens=500,
            temperature=0.7,
            stream=True
        )
        
        # Stream the response
        for chunk in stream:
            if hasattr(chunk, 'choices') and len(chunk.choices) > 0:
                delta_content = chunk.choices[0].delta.content
                if delta_content is not None:
                    await msg.stream_token(delta_content)
        
        # Finalize the message
        await msg.update()
        
    except Exception as e:
        error_msg = f"❌ **Error generating response:**\n\n{str(e)}\n\n💡 **Troubleshooting:**\n1. Check that the selected model is available in the Foundry Local catalog.\n2. Confirm the model was downloaded and loaded by the SDK."
        await cl.Message(content=error_msg).send()


# Note: Client initialization happens in @cl.on_chat_start to ensure async context