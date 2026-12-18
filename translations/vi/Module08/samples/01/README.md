# Mẫu 01: Trò chuyện nhanh qua OpenAI SDK

Ví dụ trò chuyện đơn giản minh họa cách sử dụng OpenAI SDK với Microsoft Foundry Local để suy luận AI cục bộ.

## Tổng quan

Mẫu này minh họa cách:
- Sử dụng OpenAI Python SDK với Foundry Local
- Xử lý cả cấu hình Azure OpenAI và Foundry cục bộ
- Triển khai xử lý lỗi phù hợp và các chiến lược dự phòng
- Sử dụng FoundryLocalManager để quản lý dịch vụ

## Điều kiện tiên quyết

- **Foundry Local**: Đã cài đặt và có sẵn trong PATH
- **Python**: 3.11–3.13 (các yêu cầu dùng chung của Module08)
- **Mô hình**: Bí danh mô hình có sẵn trong Foundry Local (mặc định: `qwen3-0.6b`)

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

3. **Chọn mô hình (tùy chọn):** đặt `MODEL` thành bí danh danh mục Foundry Local. SDK sẽ tải xuống và nạp mô hình.

## Cách sử dụng

### Foundry Local (Mặc định)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Đường dẫn trên đám mây sử dụng API Microsoft Foundry Models v1 được cung cấp rộng rãi tại
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; không cần thiết lập phiên bản API có ngày cụ thể.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Tính năng của mã

### Tích hợp FoundryLocalManager

Mẫu này sử dụng SDK Foundry Local chính thức để quản lý dịch vụ đúng cách:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Xử lý lỗi

Mẫu này báo cáo lỗi khi tải mô hình và khi gửi yêu cầu. Azure OpenAI vẫn khả dụng khi đã cấu hình endpoint và khóa.

## Biến môi trường

| Biến | Mô tả | Mặc định | Bắt buộc |
|----------|-------------|---------|----------|
| `MODEL` | Bí danh Foundry Local hoặc tên triển khai Azure | `qwen3-0.6b` | Không |
| `AZURE_OPENAI_ENDPOINT` | Endpoint tài nguyên Azure OpenAI, không bao gồm `/openai/v1/` | - | Đối với Azure |
| `AZURE_OPENAI_API_KEY` | Khóa API Azure OpenAI | - | Đối với Azure |

## Khắc phục sự cố

### Các vấn đề thường gặp

1. **Lỗi nhập SDK:** cài đặt các yêu cầu Module08 đã được ghim phiên bản.

2. **Kết nối bị từ chối:**
   - Xác nhận bí danh danh mục đã chọn khả dụng và môi trường chạy cục bộ đã được cài đặt.

3. **Không tìm thấy mô hình:**
   - Liệt kê các mô hình khả dụng: `foundry model ls`
   - Kiểm tra bí danh bằng `manager.catalog.list_models()` rồi thử tải xuống lại.

### Xác minh

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Tài liệu tham khảo

- [Tài liệu Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Tài liệu tham khảo API tương thích với OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->