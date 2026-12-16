# Mẫu 02: Tích hợp OpenAI SDK

Minh họa tích hợp nâng cao với OpenAI Python SDK, hỗ trợ cả Microsoft Foundry Local và Azure OpenAI, cùng phản hồi truyền phát và xử lý lỗi phù hợp.

## Tổng quan

Mẫu này minh họa:
- Chuyển đổi liền mạch giữa Foundry Local và Azure OpenAI
- Truyền phát các lượt hoàn tất trò chuyện để cải thiện trải nghiệm người dùng
- Sử dụng FoundryLocalManager SDK đúng cách
- Xử lý lỗi và cơ chế dự phòng mạnh mẽ
- Các mẫu mã sẵn sàng cho môi trường sản xuất

Luồng Azure trên đám mây sử dụng API Microsoft Foundry Models v1 GA. Đặt
điểm cuối tài nguyên không có đường dẫn; mẫu sẽ nối thêm `/openai/v1/` và không
yêu cầu thiết lập `api-version` .

## Điều kiện tiên quyết

- **Foundry Local**: Đã cài đặt (SDK tải mô hình đã chọn và có thể khởi chạy dịch vụ HTTP tùy chọn)
- **Python**: Phiên bản 3.11–3.13, cùng các yêu cầu dùng chung của Module08 và OpenAI SDK
- **Azure OpenAI**: Điểm cuối và khóa API hợp lệ (để suy luận trên đám mây)

## Cài đặt

1. **Thiết lập môi trường Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Cài đặt các phần phụ thuộc:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Chọn mô hình cục bộ (tùy chọn):** đặt `MODEL` thành bí danh trong danh mục; mặc định là `qwen3-0.6b`.

Ví dụ truyền phát sẽ cảnh báo khi mô hình không trả về văn bản hiển thị hoặc chạm đến giới hạn
đầu ra. Phản hồi HTTP thành công không phải lúc nào cũng có nghĩa là câu trả lời đã hoàn chỉnh.
Với mô hình Foundry Local Qwen3 mặc định, hướng dẫn bắt đầu nhanh bổ sung
`/no_think` tùy chọn được tài liệu hướng dẫn và sử dụng ít nhất 512 token đầu ra để bản minh họa ngắn có đủ chỗ
cho văn bản hiển thị. Các nhà cung cấp và bí danh mô hình khác vẫn giữ nguyên thiết lập hiện có.

## Các tình huống sử dụng

### Foundry Local (Mặc định)

**Tùy chọn 1: Sử dụng FoundryLocalManager (Được khuyến nghị)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Kiến trúc mã

### Mẫu Factory cho Client

Mẫu sử dụng mẫu factory để tạo các client phù hợp:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Phản hồi truyền phát

Mẫu minh họa tính năng truyền phát để tạo phản hồi theo thời gian thực:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Biến môi trường

### Cấu hình Foundry Local

| Biến | Mô tả | Mặc định | Bắt buộc |
|----------|-------------|---------|----------|
| `MODEL` | Bí danh Foundry Local hoặc tên triển khai Azure | `qwen3-0.6b` | Không |

### Cấu hình Azure OpenAI

| Biến | Mô tả | Mặc định | Bắt buộc |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Điểm cuối tài nguyên Azure OpenAI | - | Có |
| `AZURE_OPENAI_API_KEY` | Khóa API Azure OpenAI | - | Có |
| `MODEL` | Tên triển khai Azure | `your-deployment-name` | Có |

## Tính năng nâng cao

### Tự động phát hiện dịch vụ

Mẫu tự động phát hiện dịch vụ phù hợp dựa trên các biến môi trường:

1. **Chế độ Azure**: Nếu `AZURE_OPENAI_ENDPOINT` và `AZURE_OPENAI_API_KEY` được thiết lập
2. **Foundry Local**: Được sử dụng theo mặc định khi chưa cấu hình thông tin xác thực Azure

### Xử lý lỗi

- Thông báo lỗi rõ ràng để khắc phục sự cố
- Thông báo lỗi rõ ràng để khắc phục sự cố
- Xử lý ngoại lệ phù hợp đối với sự cố mạng
- Xác thực các biến môi trường bắt buộc

## Các yếu tố cần cân nhắc về hiệu năng

### Đánh đổi giữa cục bộ và đám mây

**Ưu điểm của Foundry Local:**
- ✅ Không mất phí API
- ✅ Bảo mật dữ liệu (không có dữ liệu nào rời khỏi thiết bị)
- ✅ Độ trễ thấp đối với các mô hình được hỗ trợ
- ✅ Hoạt động ngoại tuyến

**Ưu điểm của Azure OpenAI:**
- ✅ Truy cập các mô hình lớn mới nhất
- ✅ Thông lượng cao hơn
- ✅ Không cần năng lực tính toán cục bộ
- ✅ SLA cấp doanh nghiệp

## Khắc phục sự cố

### Các sự cố thường gặp

1. **Lỗi nhập SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Lỗi xác thực Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Không có mô hình:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Kiểm tra tình trạng

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Các bước tiếp theo

- **Mẫu 03**: Khám phá và đánh giá hiệu năng mô hình
- **Mẫu 04**: Xây dựng ứng dụng RAG bằng Chainlit
- **Mẫu 05**: Điều phối đa tác nhân
- **Mẫu 06**: Định tuyến mô hình dưới dạng công cụ

## Tài liệu tham khảo

- [Tài liệu Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Vòng đời API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Tài liệu tham khảo Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Tài liệu OpenAI Python SDK](https://github.com/openai/openai-python)
- [Hướng dẫn hoàn tất truyền phát](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->