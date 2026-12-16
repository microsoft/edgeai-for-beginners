# Buổi 1: Bắt đầu với Foundry Local

## Tóm tắt

Tìm hiểu cách cài đặt, cấu hình và chạy các mô hình AI đầu tiên bằng Microsoft Foundry Local. Buổi thực hành này giới thiệu từng bước về suy luận cục bộ, từ cài đặt đến xây dựng ứng dụng trò chuyện đầu tiên bằng các mô hình như Phi-4, Qwen và DeepSeek.

**Trạng thái phát hành:** Foundry Local là sản phẩm GA, nhưng gói SDK Python hiện tại
được phân loại là Alpha trên PyPI và CLI đang ở trạng thái Preview. Hội thảo này
sử dụng gói SDK hiện tại trong các ví dụ; hãy kiểm tra [trạng thái gói](https://pypi.org/project/foundry-local-sdk/)
và [vòng đời CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
trước khi sử dụng các giao diện đó trong môi trường sản xuất.

## Mục tiêu học tập

Đến cuối buổi này, bạn sẽ có thể:

- **Cài đặt và cấu hình**: Thiết lập Foundry Local và xác minh cài đặt chính xác
- **Thành thạo thao tác CLI**: Sử dụng CLI Foundry Local để quản lý và triển khai mô hình
- **Chạy mô hình đầu tiên**: Triển khai thành công và tương tác với một mô hình AI cục bộ
- **Xây dựng ứng dụng trò chuyện**: Tạo ứng dụng trò chuyện cơ bản bằng SDK Python của Foundry Local
- **Tìm hiểu AI cục bộ**: Nắm được những kiến thức cơ bản về suy luận cục bộ và quản lý mô hình

## Điều kiện tiên quyết

### Yêu cầu hệ thống

- **Windows**: Windows 11 (22H2 trở lên) HOẶC **macOS**: macOS 11 trở lên (hỗ trợ hạn chế)
- **RAM**: Tối thiểu 8GB, khuyến nghị từ 16GB trở lên
- **Dung lượng lưu trữ**: Còn trống từ 10GB để lưu mô hình
- **Python**: Đã cài đặt phiên bản 3.11 trở lên
- **Quyền quản trị viên**: Cần có quyền quản trị viên để cài đặt

### Môi trường phát triển

- Visual Studio Code với phần mở rộng Python (được khuyến nghị)
- Quyền truy cập dòng lệnh (PowerShell trên Windows, Terminal trên macOS)
- Git để sao chép kho lưu trữ (không bắt buộc)

## Lịch trình hội thảo (30 phút)

### Bước 1: Cài đặt Foundry Local (5 phút)

#### Cài đặt trên Windows

Cài đặt Foundry Local bằng trình quản lý gói Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Cách khác: Tải trực tiếp từ [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Cài đặt trên macOS (Hỗ trợ hạn chế)

> [!NOTE]
> Hiện tại, hỗ trợ macOS đang ở giai đoạn xem trước. Hãy xem tài liệu chính thức để biết thông tin mới nhất về khả năng cung cấp.

Nếu có thể, hãy cài đặt bằng Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Cách khác dành cho người dùng macOS:**
- Sử dụng máy ảo Windows 11 (Parallels/UTM) và làm theo các bước dành cho Windows
- Chạy bằng container nếu có và cấu hình `FOUNDRY_LOCAL_ENDPOINT`

### Bước 2: Xác minh cài đặt (3 phút)

Sau khi cài đặt, hãy khởi động lại terminal và xác minh Foundry Local hoạt động:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Kết quả dự kiến sẽ hiển thị thông tin phiên bản và các lệnh khả dụng.

### Bước 3: Thiết lập môi trường Python (5 phút)

Tạo một môi trường Python riêng cho hội thảo này:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Bước 4: Chạy mô hình đầu tiên (7 phút)

Bây giờ, hãy chạy mô hình AI đầu tiên ngay trên máy của chúng ta!

#### Bắt đầu với Phi-4 Mini (Mô hình đầu tiên được khuyến nghị)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Lệnh này sẽ tải mô hình xuống (lần đầu tiên) và tự động khởi động dịch vụ Foundry Local.

#### Kiểm tra các tiến trình đang chạy

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Thử các mô hình khác

Sau khi phi-4-mini hoạt động, hãy thử nghiệm với các mô hình khác:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Bước 5: Xây dựng ứng dụng trò chuyện đầu tiên (10 phút)

Bây giờ, hãy tạo một ứng dụng Python sử dụng các mô hình vừa khởi động.

#### Tạo tập lệnh trò chuyện

Tạo một tệp mới có tên `my_first_chat.py` (hoặc sử dụng ví dụ được cung cấp):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Ví dụ liên quan**: Để biết cách sử dụng nâng cao hơn, hãy xem:
>
> - **Ví dụ Python**: `Workshop/samples/session01/chat_bootstrap.py` - Có phản hồi dạng luồng và xử lý lỗi
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Phiên bản tương tác kèm giải thích chi tiết

#### Kiểm thử ứng dụng trò chuyện

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Cách khác: Sử dụng trực tiếp các ví dụ được cung cấp

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Hoặc khám phá notebook tương tác
Mở notebook/notebooks/session01_chat_bootstrap.ipynb trong VS Code

Hãy thử các cuộc hội thoại ví dụ sau:

- "Microsoft Foundry Local là gì?"
- "Liệt kê 3 lợi ích của việc chạy mô hình AI cục bộ"
- "Giúp tôi hiểu về AI biên"

## Bạn đã hoàn thành những gì

Xin chúc mừng! Bạn đã thành công:

1. ✅ **Cài đặt Foundry Local** và xác minh rằng ứng dụng hoạt động
2. ✅ **Khởi động mô hình AI đầu tiên** (qwen3-0.6b) trên máy cục bộ
3. ✅ **Thử nghiệm các mô hình khác nhau** qua dòng lệnh
4. ✅ **Xây dựng ứng dụng trò chuyện** kết nối với AI cục bộ của bạn
5. ✅ **Trải nghiệm suy luận AI cục bộ** không phụ thuộc vào đám mây

## Tìm hiểu những gì đã diễn ra

### Suy luận AI cục bộ

- Các mô hình AI chạy hoàn toàn trên máy tính của bạn
- Không có dữ liệu nào được gửi lên đám mây
- Phản hồi được tạo cục bộ bằng CPU/GPU
- Quyền riêng tư và bảo mật được đảm bảo

### Quản lý mô hình

- `foundry run` tải xuống và khởi động các mô hình
- **Foundry Local SDK 2.5.0** khởi tạo trình quản lý, dịch vụ web tùy chọn và mô hình danh mục
- Mô hình được lưu vào bộ nhớ đệm cục bộ để sử dụng sau này
- Có thể tải xuống nhiều mô hình nhưng thường chỉ chạy một mô hình tại một thời điểm
- Dịch vụ tự động quản lý vòng đời mô hình

### Cách tiếp cận SDK và CLI

- **Cách tiếp cận CLI**: Quản lý mô hình thủ công bằng `foundry run <model>`
- **Cách tiếp cận SDK**: Khởi tạo `FoundryLocalManager` bằng `Configuration`, sau đó tải xuống/tải mô hình danh mục
- **Khuyến nghị**: Sử dụng SDK cho ứng dụng, CLI để kiểm thử và khám phá

## Tham khảo các lệnh thường dùng

### Các lệnh CLI thiết yếu

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Khuyến nghị về mô hình

- **qwen3-0.6b**: Mô hình khởi đầu nhỏ, có thể chạy bằng CPU
- **phi-4-mini**: Mô hình đa dụng lớn hơn
- **qwen2.5-0.5b**: Suy luận nhanh nhất, dùng rất ít bộ nhớ
- **gpt-oss-20b**: Phản hồi chất lượng cao hơn, cần nhiều tài nguyên hơn
- **qwen2.5-coder-0.5b**: Được tối ưu cho lập trình và các tác vụ về mã

## Khắc phục sự cố

### "Không tìm thấy lệnh Foundry"

**Giải pháp:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Không tải được mô hình"

**Giải pháp:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Kết nối bị từ chối trên localhost"

**Giải pháp:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Các bước tiếp theo

### Các việc cần làm ngay

1. **Thử nghiệm** với các mô hình và lời nhắc khác nhau
2. **Điều chỉnh** ứng dụng trò chuyện để thử các mô hình khác nhau
3. **Tạo** lời nhắc của riêng bạn và kiểm thử phản hồi
4. **Khám phá** Buổi 2: Xây dựng ứng dụng RAG

### Lộ trình học nâng cao

1. **Buổi 2**: Xây dựng giải pháp AI bằng RAG (Tạo sinh tăng cường truy xuất)
2. **Buổi 3**: So sánh các mô hình mã nguồn mở khác nhau
3. **Buổi 4**: Làm việc với các mô hình tiên tiến nhất
4. **Buổi 5**: Xây dựng hệ thống AI đa tác tử

## Biến môi trường (Không bắt buộc)

Để sử dụng nâng cao hơn, bạn có thể đặt các biến môi trường sau:

| Biến | Mục đích | Ví dụ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Mô hình mặc định sẽ sử dụng | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Ghi đè URL điểm cuối | `http://localhost:<port>/v1` |

Tạo một tệp `.env` trong thư mục dự án của bạn:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Thay `<port>` bằng cổng được hiển thị bởi `foundry server status`.

## Tài nguyên bổ sung

### Tài liệu

- [Tài liệu tham khảo SDK Python của Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Hướng dẫn cài đặt Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Danh mục mô hình](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Mã mẫu

- **Ví dụ Python của Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Ứng dụng trò chuyện hoàn chỉnh có phản hồi dạng luồng
- **Notebook của Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Hướng dẫn tương tác
- [Ví dụ 01 của Module08](../Module08/samples/01/README.md) - Hướng dẫn bắt đầu nhanh REST Chat
- [Ví dụ 02 của Module08](../Module08/samples/02/README.md) - Tích hợp OpenAI SDK
- [Ví dụ 03 của Module08](../Module08/samples/03/README.md) - Khám phá và đo điểm chuẩn mô hình

### Cộng đồng

- [Thảo luận trên GitHub của Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Cộng đồng Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Thời lượng buổi học**: 30 phút thực hành + 15 phút hỏi đáp
**Mức độ khó**: Người mới bắt đầu
**Điều kiện tiên quyết**: Windows 11/macOS 11 trở lên, Python 3.11 trở lên, quyền quản trị viên

## Kịch bản ví dụ của hội thảo

### Bối cảnh thực tế

**Kịch bản**: Một nhóm CNTT doanh nghiệp cần đánh giá khả năng suy luận AI trên thiết bị để xử lý phản hồi nhạy cảm của nhân viên mà không gửi dữ liệu đến các dịch vụ bên ngoài.

**Mục tiêu của bạn**: Chứng minh rằng các mô hình AI cục bộ có thể đưa ra phản hồi chất lượng với độ trễ dưới một giây, đồng thời bảo đảm hoàn toàn quyền riêng tư dữ liệu.

### Lời nhắc kiểm thử

Sử dụng các lời nhắc sau để xác thực thiết lập của bạn:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Tiêu chí thành công

- ✅ Tất cả lời nhắc đều nhận được phản hồi trong vòng chưa đến 2 giây
- ✅ Không có dữ liệu nào rời khỏi máy cục bộ của bạn
- ✅ Phản hồi phù hợp và hữu ích
- ✅ Ứng dụng trò chuyện hoạt động trơn tru

Quy trình xác thực này đảm bảo thiết lập Foundry Local của bạn đã sẵn sàng cho các hội thảo nâng cao trong Buổi 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->