# Foundry Local as API Sample

This sample uses the Foundry Local v2 Python SDK to load catalog models and start its optional HTTP service, then demonstrates direct HTTP integration patterns.

## Overview

Based on Microsoft's official Foundry Local patterns, this sample provides:
- Direct REST API integration with FoundryLocalManager
- Custom HTTP client implementation
- Model management and health monitoring
- Streaming and non-streaming response handling
- Production-ready error handling and retry logic

## Prerequisites

1. **Foundry Local Installation**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python Dependencies**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Use Python 3.11–3.13 with the shared Module08 requirements.

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Key Features

### 1. **Direct HTTP Integration**
- Pure REST API calls without SDK dependencies
- Custom authentication and headers
- Full control over request/response handling

### 2. **Model Management**
- Dynamic model loading and unloading
- Health monitoring and status checks
- Performance metrics collection

### 3. **Production Patterns**
- Retry mechanisms with exponential backoff
- Circuit breaker for fault tolerance
- Comprehensive logging and monitoring

### 4. **Flexible Response Handling**
- Streaming responses for real-time applications
- Batch processing for high-throughput scenarios
- Custom response parsing and validation

## Usage Examples

### Basic API Integration
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Streaming Integration
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Health Monitoring
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## File Structure

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local Integration

This sample follows the Foundry Local v2.5.0 Python SDK pattern:

1. **SDK Integration**: Initializes `Configuration` and uses the `FoundryLocalManager` singleton
2. **REST Endpoints**: Direct calls to `/v1/chat/completions` and other endpoints
3. **Authentication**: Uses the local service API key value `none`
4. **Model Management**: Catalog lookup, download, load, and unload through model handles
5. **Error Handling**: Microsoft-recommended error codes and responses

## Getting Started

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Basic Example**
   ```bash
   python examples/basic_usage.py
   ```

3. **Try Streaming**
   ```bash
   python examples/streaming.py
   ```

4. **Production Setup**
   ```bash
   python examples/production.py
   ```

## Configuration

Environment variables for customization:
- `FOUNDRY_MODEL`: Default model to use (default: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Request timeout in seconds (default: 30)
- `FOUNDRY_RETRIES`: Number of retry attempts (default: 3)
- `FOUNDRY_LOG_LEVEL`: Logging level (default: "INFO")

## Best Practices

1. **Connection Management**: Reuse HTTP connections for better performance
2. **Error Handling**: Implement proper retry logic with exponential backoff
3. **Resource Monitoring**: Track model memory usage and performance
4. **Security**: Use proper authentication even for local services
5. **Testing**: Include both unit and integration tests

## Troubleshooting

### Common Issues

**Service Not Responding**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Model Loading Issues**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Connection Errors**
- Check that the selected model alias exists in the SDK catalog
- Check firewall settings
- Ensure proper authentication headers

## Performance Optimization

1. **Connection Pooling**: Use session objects for multiple requests
2. **Async Operations**: Leverage asyncio for concurrent requests
3. **Caching**: Cache model responses where appropriate
4. **Monitoring**: Track response times and adjust timeouts

## Learning Outcomes

After completing this sample, you will understand:
- Direct REST API integration with Foundry Local
- Custom HTTP client implementation patterns
- Production-ready error handling and monitoring
- Microsoft Foundry Local service architecture
- Performance optimization techniques for local AI services

## Next Steps

- Explore Sample 08: Windows 11 Chat Application
- Try Sample 09: Multi-Agent Orchestration
- Learn Sample 10: Foundry Local as Tools Integration

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->