# Foundry Local as API Sample

Dis sample dey use Foundry Local v2 Python SDK to load catalog models and start im optional HTTP service, then e show direct HTTP integration patterns.

## Overview

Based on Microsoft official Foundry Local pattern, dis sample dey provide:
- Direct REST API integration wit FoundryLocalManager
- Custom HTTP client implementation
- Model management and health monitoring
- Streaming and non-streaming response handling
- Production-ready error handling and retry logic

## Prerequisites

1. **How to install Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python packages wey e need**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Use Python 3.11–3.13 wit the shared Module08 requirements.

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
- Pure REST API calls without SDK dependency
- Custom authentication and headers
- Full control over request/response handling

### 2. **Model Management**
- Dynamic model loading and unloading
- Health monitoring and status check
- Performance metrics collection

### 3. **Production Patterns**
- Retry mechanism wit exponential backoff
- Circuit breaker for fault tolerance
- Comprehensive logging and monitoring

### 4. **Flexible Response Handling**
- Streaming responses for real-time application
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

Dis sample dey follow Foundry Local v2.5.0 Python SDK pattern:

1. **SDK setup**: E dey initialize `Configuration` and e dey use di `FoundryLocalManager` singleton
2. **REST endpoints**: Direct calls go `/v1/chat/completions` and oda endpoints
3. **Authentication**: E dey use local service API key value `none`
4. **Model management**: Catalog lookup, download, load, and unload through model handles
5. **Error handling**: Microsoft-recommended error codes and responses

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
- `FOUNDRY_MODEL`: Model wey dem go use by default (default: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Time wey request fit take before e timeout, for seconds (default: 30)
- `FOUNDRY_RETRIES`: Number of times to try again (default: 3)
- `FOUNDRY_LOG_LEVEL`: Logging level (default: "INFO")

## Best Practices

1. **Connection Management**: Reuse HTTP connections for better performance
2. **Error Handling**: Implement correct retry logic wit exponential backoff
3. **Resource Monitoring**: Track model memory usage and performance
4. **Security**: Use correct authentication even for local services
5. **Testing**: Include both unit and integration tests

## Troubleshooting

### Common Issues

**Service no dey respond**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Model Loading Wahala**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Connection Errors**
- Check say the selected model alias dey for SDK catalog
- Check firewall settings
- Make sure say authentication headers correct

## Performance Optimization

1. **Connection Pooling**: Use session objects for multiple requests
2. **Async Operations**: Use asyncio for concurrent requests
3. **Caching**: Cache model responses where e dey necessary
4. **Monitoring**: Track response times and adjust timeouts

## Learning Outcomes

After you don complete dis sample, you go sabi:
- Direct REST API integration wit Foundry Local
- Custom HTTP client implementation pattern
- Production-ready error handling and monitoring
- Microsoft Foundry Local service architecture
- Performance optimization techniques for local AI services

## Next Steps

- Check Sample 08: Windows 11 Chat Application
- Try Sample 09: Multi-Agent Orchestration
- Learn Sample 10: Foundry Local as Tools Integration

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->