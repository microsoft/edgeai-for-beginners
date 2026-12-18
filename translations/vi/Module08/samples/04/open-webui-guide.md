# Hướng dẫn tích hợp Open WebUI + Foundry Local

Hướng dẫn này trình bày cách kết nối Open WebUI với Microsoft Foundry Local để có giao diện chuyên nghiệp tương tự ChatGPT, chạy bằng các mô hình AI cục bộ của bạn.

## Tổng quan

Open WebUI cung cấp giao diện trò chuyện hiện đại, thân thiện với người dùng và có thể kết nối với mọi API tương thích với OpenAI. Khi kết nối với Foundry Local, bạn sẽ có:

- **Giao diện chuyên nghiệp**: Giao diện tương tự ChatGPT với thiết kế hiện đại
- **Bảo mật cục bộ**: Mọi hoạt động xử lý đều diễn ra trên thiết bị của bạn
- **Chuyển đổi mô hình**: Dễ dàng chuyển đổi giữa các mô hình cục bộ khác nhau
- **Lịch sử hội thoại**: Lịch sử trò chuyện và ngữ cảnh được lưu liên tục
- **Tải tệp lên**: Khả năng phân tích tài liệu và xử lý tệp
- **Tùy chỉnh vai trò**: Tùy chỉnh lời nhắc hệ thống và vai trò

## Điều kiện tiên quyết

### Phần mềm cần thiết

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Tải mô hình

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Thiết lập nhanh (Được đề xuất)

### Bước 1: Chạy Open WebUI bằng Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Bước 2: Thiết lập ban đầu

1. **Mở trình duyệt**: Truy cập `http://localhost:3000`
2. **Tạo tài khoản**: Thiết lập người dùng quản trị (người dùng đầu tiên sẽ trở thành quản trị viên)
3. **Xác minh kết nối**: Các mô hình sẽ tự động xuất hiện trong danh sách thả xuống

### Bước 3: Kiểm tra kết nối

1. Chọn mô hình của bạn trong danh sách thả xuống (ví dụ: "qwen3-0.6b")
2. Nhập tin nhắn thử nghiệm: "Xin chào! Bạn có thể tự giới thiệu không?"
3. Bạn sẽ thấy phản hồi truyền trực tiếp từ mô hình cục bộ

## Cấu hình nâng cao

### Biến môi trường

| Biến | Mục đích | Mặc định | Ví dụ |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Điểm cuối Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Khóa API (bắt buộc nhưng không được sử dụng cục bộ) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Khóa mã hóa phiên | tự động tạo | `your-secret-key` |
| `ENABLE_SIGNUP` | Cho phép đăng ký người dùng mới | `True` | `False` |

### Cấu hình thủ công (Phương án thay thế)

Nếu biến môi trường không hoạt động, hãy cấu hình thủ công:

1. **Mở Cài đặt**: Nhấp vào Cài đặt (biểu tượng bánh răng)
2. **Đi tới Connections**: Cài đặt → Connections → OpenAI
3. **Thiết lập thông tin API**:
   - URL cơ sở API: `http://host.docker.internal:<port>/v1`
   - Khóa API: `foundry-local-key` (giá trị bất kỳ đều dùng được)
4. **Lưu và kiểm tra**: Nhấp vào "Lưu", sau đó kiểm tra bằng một mô hình

### Lưu trữ dữ liệu liên tục

Để lưu lại các cuộc trò chuyện và cài đặt:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Khắc phục sự cố

### Sự cố kết nối

**Sự cố**: "Kết nối bị từ chối" hoặc không tải được mô hình

**Giải pháp**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Mô hình không xuất hiện

**Sự cố**: Open WebUI không hiển thị mô hình nào trong danh sách thả xuống

**Các bước gỡ lỗi**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Khắc phục**: Đảm bảo mô hình đã được tải đúng cách:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Sự cố mạng Docker

**Sự cố**: `host.docker.internal` không phân giải được

**Giải pháp cho Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Phương án thay thế**: Tìm địa chỉ IP của máy bạn:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Sự cố hiệu năng

**Phản hồi chậm**:
1. Kiểm tra xem mô hình có đang sử dụng khả năng tăng tốc GPU hay không: `foundry model ls`
2. Xác minh tài nguyên hệ thống có đủ hay không (RAM/bộ nhớ GPU)
3. Cân nhắc dùng mô hình nhỏ hơn để kiểm tra

**Sự cố bộ nhớ**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Hướng dẫn sử dụng

### Trò chuyện cơ bản

1. **Chọn mô hình**: Chọn trong danh sách thả xuống (hiển thị các mô hình Foundry Local)
2. **Nhập tin nhắn**: Sử dụng ô nhập văn bản ở phía dưới
3. **Gửi**: Nhấn Enter hoặc nhấp vào nút Gửi
4. **Xem phản hồi**: Xem phản hồi truyền trực tiếp theo thời gian thực

### Tính năng nâng cao

**Tải tệp lên**:
1. Nhấp vào biểu tượng kẹp giấy
2. Tải tài liệu lên (PDF, TXT, v.v.)
3. Đặt câu hỏi về nội dung
4. Mô hình sẽ phân tích và phản hồi dựa trên tài liệu

**Lời nhắc hệ thống tùy chỉnh**:
1. Cài đặt → Cá nhân hóa
2. Đặt lời nhắc hệ thống tùy chỉnh
3. Tạo ra tính cách AI nhất quán/và hành vi

**Quản lý hội thoại**:
- **Cuộc trò chuyện mới**: Nhấp vào "+" để bắt đầu cuộc trò chuyện mới
- **Lịch sử trò chuyện**: Truy cập các cuộc trò chuyện trước đây từ thanh bên
- **Xuất**: Tải lịch sử trò chuyện xuống dưới dạng văn bản/JSON

**So sánh mô hình**:
1. Mở nhiều thẻ trình duyệt cùng truy cập một Open WebUI
2. Chọn các mô hình khác nhau trong từng thẻ
3. So sánh phản hồi cho cùng một lời nhắc

### Các mẫu tích hợp

**Quy trình phát triển**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Triển khai môi trường sản xuất

### Thiết lập bảo mật

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Thiết lập nhiều người dùng

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Giám sát và ghi nhật ký

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Dọn dẹp

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Các bước tiếp theo

### Ý tưởng cải tiến

1. **Mô hình tùy chỉnh**: Thêm các mô hình đã tinh chỉnh của riêng bạn vào Foundry Local
2. **Tích hợp API**: Kết nối với các API bên ngoài thông qua các hàm Open WebUI
3. **Xử lý tài liệu**: Thiết lập các quy trình RAG nâng cao
4. **Đa phương thức**: Cấu hình mô hình thị giác để phân tích hình ảnh

### Các yếu tố cần cân nhắc khi mở rộng quy mô

- **Cân bằng tải**: Nhiều phiên bản Foundry Local nằm sau proxy ngược
- **Định tuyến mô hình**: Các mô hình khác nhau cho từng trường hợp sử dụng
- **Quản lý tài nguyên**: Tối ưu hóa bộ nhớ GPU cho nhiều người dùng đồng thời
- **Chiến lược sao lưu**: Sao lưu thường xuyên dữ liệu hội thoại và cấu hình

## Tài liệu tham khảo

- [Tài liệu Open WebUI](https://docs.openwebui.com/)
- [Kho lưu trữ GitHub của Open WebUI](https://github.com/open-webui/open-webui)
- [Tài liệu Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Hướng dẫn cài đặt Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->