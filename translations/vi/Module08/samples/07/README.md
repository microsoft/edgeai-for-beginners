# Foundry Local làm API mẫu

Mẫu này sử dụng SDK Python Foundry Local v2 để tải các mô hình trong danh mục và khởi chạy dịch vụ HTTP tùy chọn, sau đó minh họa các phương thức tích hợp HTTP trực tiếp.

## Tổng quan

Dựa trên các mẫu chính thức của Microsoft Foundry Local, mẫu này cung cấp:
- Tích hợp REST API trực tiếp với FoundryLocalManager
- Triển khai HTTP client tùy chỉnh
- Quản lý mô hình và giám sát tình trạng
- Xử lý phản hồi dạng luồng và không dạng luồng
- Xử lý lỗi và logic thử lại sẵn sàng cho môi trường sản xuất

## Điều kiện tiên quyết

1. **Cài đặt Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Các phần phụ thuộc Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Sử dụng Python 3.11–3.13 cùng các yêu cầu dùng chung của Module08.

## Kiến trúc

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Các tính năng chính

### 1. **Tích hợp HTTP trực tiếp**
- Gọi REST API thuần túy, không phụ thuộc SDK
- Xác thực và header tùy chỉnh
- Toàn quyền kiểm soát việc xử lý/phản hồi

### 2. **Quản lý mô hình**
- Tải và gỡ tải mô hình linh hoạt
- Giám sát tình trạng và kiểm tra trạng thái
- Thu thập chỉ số hiệu năng

### 3. **Các mẫu dùng trong môi trường sản xuất**
- Cơ chế thử lại với thời gian chờ tăng theo cấp số nhân
- Bộ ngắt mạch để tăng khả năng chịu lỗi
- Ghi nhật ký và giám sát toàn diện

### 4. **Xử lý phản hồi linh hoạt**
- Phản hồi dạng luồng cho các ứng dụng thời gian thực
- Xử lý theo lô cho các tình huống cần thông lượng cao
- Phân tích cú pháp và xác thực phản hồi tùy chỉnh

## Ví dụ sử dụng

### Tích hợp API cơ bản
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

### Tích hợp dạng luồng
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

### Giám sát tình trạng
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Cấu trúc tệp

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

## Tích hợp Microsoft Foundry Local

Mẫu này tuân theo mẫu SDK Python Foundry Local v2.5.0:

1. **Tích hợp SDK**: Khởi tạo `Configuration` và sử dụng `FoundryLocalManager` đơn thể
2. **Các endpoint REST**: Gọi trực tiếp `/v1/chat/completions` và các endpoint khác
3. **Xác thực**: Sử dụng giá trị khóa API của dịch vụ cục bộ `none`
4. **Quản lý mô hình**: Tra cứu danh mục, tải xuống, tải và gỡ tải thông qua các handle mô hình
5. **Xử lý lỗi**: Mã lỗi và phản hồi được Microsoft khuyến nghị

## Bắt đầu

1. **Cài đặt các phần phụ thuộc**
   ```bash
   pip install -r requirements.txt
   ```

2. **Chạy ví dụ cơ bản**
   ```bash
   python examples/basic_usage.py
   ```

3. **Thử xử lý dạng luồng**
   ```bash
   python examples/streaming.py
   ```

4. **Thiết lập môi trường sản xuất**
   ```bash
   python examples/production.py
   ```

## Cấu hình

Các biến môi trường để tùy chỉnh:
- `FOUNDRY_MODEL`: Mô hình mặc định cần sử dụng (mặc định: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Thời gian chờ yêu cầu tính bằng giây (mặc định: 30)
- `FOUNDRY_RETRIES`: Số lần thử lại (mặc định: 3)
- `FOUNDRY_LOG_LEVEL`: Cấp độ ghi nhật ký (mặc định: "INFO")

## Các phương pháp hay nhất

1. **Quản lý kết nối**: Tái sử dụng kết nối HTTP để cải thiện hiệu năng
2. **Xử lý lỗi**: Triển khai logic thử lại phù hợp với thời gian chờ tăng theo cấp số nhân
3. **Giám sát tài nguyên**: Theo dõi mức sử dụng bộ nhớ và hiệu năng của mô hình
4. **Bảo mật**: Sử dụng phương thức xác thực phù hợp ngay cả với các dịch vụ cục bộ
5. **Kiểm thử**: Bao gồm cả kiểm thử đơn vị và kiểm thử tích hợp

## Khắc phục sự cố

### Các sự cố thường gặp

**Dịch vụ không phản hồi**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Sự cố khi tải mô hình**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Lỗi kết nối**
- Kiểm tra xem bí danh của mô hình đã chọn có trong danh mục SDK hay không
- Kiểm tra cài đặt tường lửa
- Đảm bảo có các header xác thực phù hợp

## Tối ưu hóa hiệu năng

1. **Gộp nhóm kết nối**: Sử dụng các đối tượng phiên cho nhiều yêu cầu
2. **Thao tác bất đồng bộ**: Tận dụng asyncio để gửi các yêu cầu đồng thời
3. **Bộ nhớ đệm**: Lưu phản hồi của mô hình vào bộ nhớ đệm khi phù hợp
4. **Giám sát**: Theo dõi thời gian phản hồi và điều chỉnh thời gian chờ

## Kết quả học tập

Sau khi hoàn thành mẫu này, bạn sẽ hiểu:
- Tích hợp REST API trực tiếp với Foundry Local
- Các mẫu triển khai HTTP client tùy chỉnh
- Xử lý lỗi và giám sát sẵn sàng cho môi trường sản xuất
- Kiến trúc dịch vụ Microsoft Foundry Local
- Các kỹ thuật tối ưu hóa hiệu năng cho dịch vụ AI cục bộ

## Các bước tiếp theo

- Khám phá Mẫu 08: Ứng dụng trò chuyện trên Windows 11
- Thử Mẫu 09: Điều phối đa tác tử
- Tìm hiểu Mẫu 10: Tích hợp Foundry Local dưới dạng công cụ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->