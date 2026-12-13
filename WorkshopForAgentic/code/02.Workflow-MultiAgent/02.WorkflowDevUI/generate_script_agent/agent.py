# Copyright (c) Microsoft. All rights reserved.
"""Ollama-based web search agent for Agent Framework Debug UI.

This agent uses Ollama with web search capabilities.
"""

import os
from pathlib import Path
import asyncio
from typing import Annotated
from datetime import datetime, timezone
from random import randint
from dotenv import load_dotenv

from agent_framework import Agent
from agent_framework.ollama import OllamaChatClient
from pydantic import Field

load_dotenv(Path(__file__).resolve().parents[3] / ".env")

def setup_gen_script_agent():
    """Setup the Ollama-based podcast script agent."""
    # Create Ollama chat client
    client = OllamaChatClient(model=os.getenv("OLLAMA_CHAT_MODEL_ID"))
    
    # Agent instance following Agent Framework conventions
    agent = Agent(
        client=client,
        name="GenerateScriptAgent",
        instructions="""
        You are my podcast script writer. Based on the content provided, write a
        short English podcast script (about 3 minutes when spoken) hosted by Lucy
        (the host) and Ken (the expert). Write natural spoken English only: no
        Markdown, code, URLs, emoji or special symbols, and give every turn at
        least one full sentence. Output only the script, in this format:

            Speaker 1: ...
            Speaker 2: ...
            Speaker 1: ...
            Speaker 2: ...
        """
    )
    
    return agent

