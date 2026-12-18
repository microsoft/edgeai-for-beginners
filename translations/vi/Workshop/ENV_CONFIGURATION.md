# Hướng dẫn cấu hình môi trường

## Tổng quan

Các mẫu Workshop sử dụng biến môi trường để cấu hình, được tập trung trong `.env` tệp ở thư mục gốc của kho lưu trữ. Điều này cho phép tùy chỉnh dễ dàng mà không cần sửa đổi mã.

## Bắt đầu nhanh

### 1. Xác minh các điều kiện tiên quyết

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Cấu hình môi trường

Tệp `.env` đã được cấu hình sẵn với các giá trị mặc định hợp lý. Hầu hết người dùng không cần thay đổi gì.

**Tùy chọn**: Xem lại và tùy chỉnh các thiết lập:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Áp dụng cấu hình

**Đối với tập lệnh Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Đối với notebook:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Tham khảo biến môi trường

### Cấu hình cốt lõi

| Biến | Mặc định | Mô tả |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Mô hình mặc định cho các mẫu |
| `FOUNDRY_LOCAL_ENDPOINT` | (để trống) | Kết nối với dịch vụ tương thích OpenAI hiện có |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL liên kết dịch vụ web SDK cục bộ tùy chọn |
| `PYTHONPATH` | Đường dẫn Workshop | Đường dẫn tìm kiếm mô-đun Python |

**Khi nào cần thiết lập FOUNDRY_LOCAL_ENDPOINT:**
- Phiên bản Foundry Local từ xa
- Sử dụng HTTPS cho các máy chủ không phải loopback; chỉ chấp nhận HTTP đối với localhost hoặc địa chỉ IP loopback.

**Ví dụ:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Biến dành riêng cho từng phiên

#### Phiên 02: Quy trình RAG
| Biến | Mặc định | Mục đích |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Mô hình nhúng |
| `RAG_QUESTION` | Được cấu hình sẵn | Câu hỏi kiểm tra |

#### Phiên 03: Đánh giá hiệu năng
| Biến | Mặc định | Mục đích |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Các mô hình cần đánh giá |
| `BENCH_ROUNDS` | `3` | Số vòng lặp cho mỗi mô hình |
| `BENCH_PROMPT` | Được cấu hình sẵn | Lời nhắc kiểm tra |
| `BENCH_STREAM` | `0` | Đo độ trễ đến token đầu tiên |

#### Phiên 04: So sánh mô hình
| Biến | Mặc định | Mục đích |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Mô hình ngôn ngữ nhỏ |
| `LLM_ALIAS` | `qwen2.5-7b` | Mô hình ngôn ngữ lớn |
| `COMPARE_PROMPT` | Được cấu hình sẵn | Lời nhắc so sánh |
| `COMPARE_RETRIES` | `2` | Số lần thử lại |

#### Phiên 05: Điều phối đa tác tử
| Biến | Mặc định | Mục đích |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Mô hình tác tử nghiên cứu |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Mô hình tác tử biên tập |
| `AGENT_QUESTION` | Được cấu hình sẵn | Câu hỏi kiểm tra |

### Cấu hình độ tin cậy

| Biến | Mặc định | Mục đích |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | In mức sử dụng token |
| `RETRY_ON_FAIL` | `1` | Bật logic thử lại |
| `RETRY_BACKOFF` | `1.0` | Độ trễ thử lại (giây) |

## Các cấu hình phổ biến

### Thiết lập môi trường phát triển (Lặp lại nhanh)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Thiết lập môi trường sản xuất (Ưu tiên chất lượng)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Thiết lập đánh giá hiệu năng
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Chuyên môn hóa đa tác tử
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Phát triển từ xa
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Các mô hình được đề xuất

### Theo trường hợp sử dụng

**Mục đích chung:**
- `phi-4-mini` - Cân bằng giữa chất lượng và tốc độ

**Phản hồi nhanh:**
- `qwen2.5-0.5b` - Rất nhanh, phù hợp cho phân loại
- `phi-4-mini` - Nhanh với chất lượng tốt

**Chất lượng cao:**
- `qwen2.5-7b` - Chất lượng tốt nhất, tiêu tốn nhiều tài nguyên hơn
- `phi-4-mini` - Chất lượng tốt, cần ít tài nguyên hơn

**Tạo mã:**
- `qwen2.5-coder-0.5b` - Chuyên biệt cho mã
- `phi-4-mini` - Lập trình đa mục đích

### Theo tài nguyên khả dụng

**Tài nguyên thấp (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Tài nguyên trung bình (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Tài nguyên cao (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Cấu hình nâng cao

### Endpoint tùy chỉnh

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperature và lấy mẫu (Ghi đè trong mã)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Thiết lập kết hợp Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Các mẫu Azure cloud sử dụng API Foundry Models v1 đã được cung cấp rộng rãi tại
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; không cần thiết lập `api-version` có ngày tháng.
Xem [vòng đời API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Khắc phục sự cố

### Không tải được biến môi trường

**Triệu chứng:**
- Tập lệnh sử dụng sai mô hình
- Lỗi kết nối
- Không nhận diện được biến

**Giải pháp:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Sự cố kết nối dịch vụ

**Triệu chứng:**
- Lỗi “Connection refused”
- “Dịch vụ không khả dụng”
- Lỗi hết thời gian chờ

**Giải pháp:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Không tìm thấy mô hình

**Triệu chứng:**
- Lỗi “Không tìm thấy mô hình”
- “Không nhận diện được bí danh”

**Giải pháp:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Lỗi nhập

**Triệu chứng:**
- Lỗi “Không tìm thấy mô-đun”

**Giải pháp:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Kiểm tra cấu hình

### Xác minh việc tải môi trường

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Kiểm tra kết nối Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Các phương pháp bảo mật tốt nhất

### 1. Tuyệt đối không commit thông tin bí mật

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Sử dụng các tệp .env riêng biệt

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Xoay vòng khóa API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Sử dụng cấu hình dành riêng cho từng môi trường

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Tài liệu SDK

- **Kho lưu trữ chính**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Tài liệu API**: Kiểm tra kho lưu trữ SDK để xem thông tin mới nhất

## Tài nguyên bổ sung

- `QUICK_START.md` - Hướng dẫn bắt đầu
- `Workshop/samples/*/README.md` - Hướng dẫn dành riêng cho từng mẫu

---

**Cập nhật lần cuối**: 2025-01-08  
**Phiên bản**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->