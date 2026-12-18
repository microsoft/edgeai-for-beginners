# Mẫu 04: Ứng dụng trò chuyện Chainlit sẵn sàng cho môi trường sản xuất

Mẫu toàn diện này minh họa nhiều cách xây dựng ứng dụng trò chuyện sẵn sàng cho môi trường sản xuất bằng Microsoft Foundry Local, với giao diện web hiện đại, phản hồi dạng luồng và các công nghệ trình duyệt tiên tiến.

## Bao gồm những gì

- **🚀 Ứng dụng trò chuyện Chainlit** (`app.py`): Ứng dụng trò chuyện sẵn sàng cho môi trường sản xuất với phản hồi dạng luồng
- **🌐 Bản minh họa WebGPU** (`webgpu-demo/`): Suy luận AI trên trình duyệt với khả năng tăng tốc phần cứng
- **🎨 Tích hợp Open WebUI** (`open-webui-guide.md`): Giao diện chuyên nghiệp tương tự ChatGPT
- **📚 Sổ tay học tập** (`chainlit_app.ipynb`): Tài liệu học tập tương tác

## Bắt đầu nhanh

### 1. Ứng dụng trò chuyện Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Mở tại: `http://localhost:8080`

### 2. Bản minh họa WebGPU trên trình duyệt

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Mở tại: `http://localhost:5173`

### 3. Thiết lập Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Mở tại: `http://localhost:3000`

## Các mẫu kiến trúc

### Ma trận quyết định: cục bộ hay đám mây

| Tình huống | Khuyến nghị | Lý do |
|----------|----------------|--------|
| **Dữ liệu nhạy cảm về quyền riêng tư** | 🏠 Cục bộ (Foundry) | Dữ liệu không bao giờ rời khỏi thiết bị |
| **Lập luận phức tạp** | ☁️ Đám mây (Azure OpenAI) | Truy cập các mô hình lớn hơn |
| **Trò chuyện thời gian thực** | 🏠 Cục bộ (Foundry) | Độ trễ thấp hơn, phản hồi nhanh hơn |
| **Phân tích tài liệu** | 🔄 Kết hợp | Dùng cục bộ để trích xuất, đám mây để phân tích |
| **Tạo mã** | 🏠 Cục bộ (Foundry) | Quyền riêng tư + mô hình chuyên biệt |
| **Nhiệm vụ nghiên cứu** | ☁️ Đám mây (Azure OpenAI) | Cần cơ sở tri thức rộng |

### So sánh công nghệ

| Công nghệ | Trường hợp sử dụng | Ưu điểm | Nhược điểm |
|------------|----------|------|------|
| **Chainlit** | Nhà phát triển Python, tạo mẫu nhanh | Thiết lập dễ dàng, hỗ trợ phản hồi dạng luồng | Chỉ hỗ trợ Python |
| **WebGPU** | Quyền riêng tư tối đa, trường hợp sử dụng ngoại tuyến | Tích hợp sẵn trong trình duyệt, không cần máy chủ | Kích thước mô hình bị giới hạn |
| **Open WebUI** | Triển khai môi trường sản xuất, nhóm | Giao diện chuyên nghiệp, quản lý người dùng | Cần Docker |

## Điều kiện tiên quyết

- **Foundry Local**: Đã cài đặt và đang chạy ([Tải xuống](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 đến 3.13 với môi trường ảo
- **Chainlit**: 2.12.0, cài đặt từ `Module08/requirements.txt`
- **Mô hình**: Một mô hình cục bộ tương thích, chẳng hạn như `qwen3-0.6b`
- **Trình duyệt**: Chrome/Edge có hỗ trợ WebGPU dành cho bản minh họa
- **Docker**: Dành cho Open WebUI (không bắt buộc)

## Cài đặt và thiết lập

### 1. Thiết lập môi trường Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Thiết lập Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Các ứng dụng mẫu

### Ứng dụng trò chuyện Chainlit

**Tính năng:**
- 🚀 **Phản hồi dạng luồng theo thời gian thực**: Token xuất hiện ngay khi được tạo
- 🛡️ **Xử lý lỗi mạnh mẽ**: Suy giảm chức năng và khôi phục một cách ổn định
- 🎨 **Giao diện hiện đại**: Có sẵn giao diện trò chuyện chuyên nghiệp
- 🔧 **Cấu hình linh hoạt**: Biến môi trường và tự động phát hiện
- 📱 **Thiết kế đáp ứng**: Hoạt động trên máy tính để bàn và thiết bị di động

**Bắt đầu nhanh:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Bản minh họa WebGPU trên trình duyệt

**Tính năng:**
- 🌐 **AI tích hợp trong trình duyệt**: Không cần máy chủ, chạy hoàn toàn trong trình duyệt
- ⚡ **Tăng tốc WebGPU**: Tăng tốc phần cứng khi có thể
- 🔒 **Quyền riêng tư tối đa**: Dữ liệu không bao giờ rời khỏi thiết bị của bạn
- 🎯 **Không cần cài đặt**: Hoạt động trên mọi trình duyệt tương thích
- 🔄 **Chuyển đổi dự phòng ổn định**: Chuyển sang CPU nếu WebGPU không khả dụng

**Đang chạy:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Tích hợp Open WebUI

**Tính năng:**
- 🎨 **Giao diện tương tự ChatGPT**: Giao diện chuyên nghiệp, quen thuộc
- 👥 **Hỗ trợ nhiều người dùng**: Tài khoản người dùng và lịch sử hội thoại
- 📁 **Xử lý tệp**: Tải lên và phân tích tài liệu
- 🔄 **Chuyển đổi mô hình**: Dễ dàng chuyển đổi giữa các mô hình khác nhau
- 🐳 **Triển khai Docker**: Thiết lập đóng gói trong vùng chứa, sẵn sàng cho môi trường sản xuất

**Thiết lập nhanh:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Tham khảo cấu hình

### Biến môi trường

| Biến | Mô tả | Mặc định | Ví dụ |
|----------|-------------|---------|----------|
| `MODEL` | Bí danh mô hình cần sử dụng | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Điểm cuối Foundry Local | Tự động phát hiện | `http://localhost:<port>` |
| `API_KEY` | Khóa API (không bắt buộc khi dùng cục bộ) | `""` | `your-api-key` |

## Khắc phục sự cố

### Các vấn đề thường gặp

**Ứng dụng Chainlit:**

1. **Dịch vụ không khả dụng:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Xung đột cổng:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Vấn đề về môi trường Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Bản minh họa WebGPU:**

1. **WebGPU không được hỗ trợ:**
   - Cập nhật lên Chrome/Edge 113 trở lên
   - Bật WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Kiểm tra trạng thái GPU: `chrome://gpu`
   - Bản minh họa sẽ tự động chuyển sang CPU

2. **Lỗi tải mô hình:**
   - Đảm bảo có kết nối internet để tải mô hình
   - Kiểm tra bảng điều khiển trình duyệt để tìm lỗi CORS
   - Xác minh rằng bạn đang cung cấp nội dung qua HTTP (không phải file://)

**Open WebUI:**

1. **Kết nối bị từ chối:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Mô hình không xuất hiện:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Danh sách kiểm tra xác thực

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Cách sử dụng nâng cao

### Tối ưu hóa hiệu suất

**Chainlit:**
- Dùng phản hồi dạng luồng để cải thiện cảm nhận về tốc độ
- Triển khai gộp kết nối để xử lý đồng thời ở mức cao
- Lưu vào bộ nhớ đệm phản hồi của mô hình cho các truy vấn lặp lại
- Theo dõi mức sử dụng bộ nhớ với lịch sử hội thoại dài

**WebGPU:**
- Dùng WebGPU để đạt quyền riêng tư và tốc độ tối đa
- Triển khai lượng tử hóa mô hình để dùng các mô hình nhỏ hơn
- Dùng Web Workers để xử lý trong nền
- Lưu các mô hình đã biên dịch vào bộ nhớ trình duyệt

**Open WebUI:**
- Dùng ổ đĩa bền vững để lưu lịch sử hội thoại
- Cấu hình giới hạn tài nguyên cho vùng chứa Docker
- Triển khai chiến lược sao lưu dữ liệu người dùng
- Thiết lập proxy ngược để xử lý kết thúc SSL

### Các mẫu tích hợp

**Kết hợp cục bộ/Đám mây:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Quy trình đa phương thức:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Triển khai môi trường sản xuất

### Các cân nhắc về bảo mật

- **Khóa API**: Dùng biến môi trường, tuyệt đối không mã hóa cứng
- **Mạng**: Dùng HTTPS trong môi trường sản xuất, cân nhắc VPN để nhóm truy cập
- **Kiểm soát truy cập**: Triển khai xác thực cho Open WebUI
- **Quyền riêng tư dữ liệu**: Kiểm tra dữ liệu nào được giữ cục bộ và dữ liệu nào được gửi lên đám mây
- **Cập nhật**: Luôn cập nhật Foundry Local và các vùng chứa

### Giám sát và bảo trì

- **Kiểm tra tình trạng hoạt động**: Triển khai giám sát điểm cuối
- **Ghi nhật ký**: Tập trung nhật ký từ tất cả các thành phần
- **Số liệu**: Theo dõi thời gian phản hồi, tỷ lệ lỗi và mức sử dụng tài nguyên
- **Sao lưu**: Sao lưu định kỳ dữ liệu hội thoại và cấu hình

## Tài liệu tham khảo và tài nguyên

### Tài liệu
- [Tài liệu Chainlit](https://docs.chainlit.io/) - Hướng dẫn đầy đủ về khung phần mềm
- [Tài liệu Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Tài liệu chính thức của Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Tích hợp WebGPU
- [Tài liệu Open WebUI](https://docs.openwebui.com/) - Cấu hình nâng cao

### Tệp mẫu
- [`app.py`](../../../../../Module08/samples/04/app.py) - Ứng dụng Chainlit sẵn sàng cho môi trường sản xuất
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Sổ tay học tập
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Suy luận AI trên trình duyệt
- [`open-webui-guide.md`](./open-webui-guide.md) - Hướng dẫn thiết lập Open WebUI đầy đủ

### Các mẫu liên quan
- [Tài liệu Phiên 4](../../04.CuttingEdgeModels.md) - Hướng dẫn đầy đủ về phiên
- [Các mẫu Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Các mẫu chính thức

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->