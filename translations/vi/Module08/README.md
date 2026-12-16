# Mô-đun 08: Thực hành với Microsoft Foundry Local - Bộ công cụ dành cho nhà phát triển hoàn chỉnh

## Tổng quan

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) đại diện cho thế hệ phát triển AI biên tiếp theo, cung cấp cho nhà phát triển các công cụ mạnh mẽ để xây dựng, triển khai và mở rộng ứng dụng AI cục bộ, đồng thời duy trì khả năng tích hợp liền mạch với Azure AI Foundry. Mô-đun này trình bày toàn diện về Foundry Local, từ cài đặt đến phát triển tác tử nâng cao.

**Các công nghệ chính:**
- CLI và SDK của Microsoft Foundry Local
- Tích hợp Azure AI Foundry
- Suy luận mô hình trên thiết bị
- Lưu vào bộ nhớ đệm và tối ưu hóa mô hình cục bộ
- Kiến trúc dựa trên tác tử

## Mục tiêu học tập

Sau khi hoàn thành mô-đun này, bạn sẽ có thể:

- **Thành thạo Foundry Local**: Cài đặt, cấu hình và tối ưu hóa cho hoạt động phát triển trên Windows 11
- **Triển khai nhiều mô hình đa dạng**: Chạy cục bộ các mô hình phi, qwen, deepseek và GPT bằng lệnh CLI
- **Xây dựng giải pháp sẵn sàng cho môi trường thực tế**: Tạo ứng dụng AI với kỹ thuật thiết kế lời nhắc nâng cao và tích hợp dữ liệu
- **Tận dụng hệ sinh thái mã nguồn mở**: Tích hợp các mô hình Hugging Face và đóng góp từ cộng đồng
- **Phát triển tác tử AI**: Xây dựng tác tử thông minh có khả năng neo dữ liệu và điều phối
- **Triển khai các mô hình mẫu dành cho doanh nghiệp**: Tạo giải pháp AI mô-đun, có khả năng mở rộng để triển khai trong môi trường thực tế

## Cấu trúc buổi học

### [1: Bắt đầu với Foundry Local](./01.FoundryLocalSetup.md)
**Trọng tâm**: Cài đặt, thiết lập CLI, triển khai mô hình và tối ưu hóa phần cứng

**Chủ đề chính**: Cài đặt đầy đủ • Lệnh CLI • Lưu mô hình vào bộ nhớ đệm • Tăng tốc phần cứng • Triển khai nhiều mô hình

**Ví dụ mẫu**: [Hướng dẫn nhanh về REST Chat](./samples/01/README.md) • [Tích hợp OpenAI SDK](./samples/02/README.md) • [Khám phá và đo hiệu năng mô hình](./samples/03/README.md)

**Thời lượng**: 2-3 giờ | **Cấp độ**: Người mới bắt đầu

---

### [2: Xây dựng giải pháp AI với Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Trọng tâm**: Thiết kế lời nhắc nâng cao, tích hợp dữ liệu và kết nối đám mây

**Chủ đề chính**: Thiết kế lời nhắc • Tích hợp dữ liệu • Quy trình Azure • Tối ưu hóa hiệu năng • Giám sát

**Ví dụ mẫu**: [Ứng dụng RAG với Chainlit](./samples/04/README.md)

**Thời lượng**: 2-3 giờ | **Cấp độ**: Trung cấp

---

### [3: Mô hình mã nguồn mở với Foundry Local](./03.OpenSourceModels.md)
**Trọng tâm**: Tích hợp Hugging Face, chiến lược BYOM và mô hình cộng đồng

**Chủ đề chính**: Tích hợp HuggingFace • Mang mô hình của riêng bạn • Thông tin chuyên sâu từ Model Mondays • Đóng góp cộng đồng • Lựa chọn mô hình

**Ví dụ mẫu**: [Điều phối nhiều tác tử](./samples/05/README.md)

**Thời lượng**: 2-3 giờ | **Cấp độ**: Trung cấp

---

### [4: Khám phá các mô hình tiên tiến](./04.CuttingEdgeModels.md)
**Trọng tâm**: LLM so với SLM, triển khai EdgeAI và bản minh họa nâng cao

**Chủ đề chính**: So sánh mô hình • Suy luận biên so với đám mây • Phi + ONNX Runtime • Ứng dụng RAG với Chainlit • Tối ưu hóa WebGPU

**Ví dụ mẫu**: [Bộ định tuyến Models-as-Tools](./samples/06/README.md)

**Thời lượng**: 3-4 giờ | **Cấp độ**: Nâng cao

---

### [5: Xây dựng tác tử tích hợp AI nhanh chóng](./05.AIPoweredAgents.md)
**Trọng tâm**: Kiến trúc tác tử, lời nhắc hệ thống, neo dữ liệu và điều phối

**Chủ đề chính**: Mẫu thiết kế tác tử • Thiết kế lời nhắc hệ thống • Kỹ thuật neo dữ liệu • Hệ thống nhiều tác tử • Triển khai trong môi trường thực tế

**Ví dụ mẫu**: [Điều phối nhiều tác tử](./samples/05/README.md) • [Hệ thống nhiều tác tử nâng cao](./samples/09/README.md)

**Thời lượng**: 3-4 giờ | **Cấp độ**: Nâng cao

---

### [6: Foundry Local - Mô hình làm công cụ](./06.ModelsAsTools.md)
**Trọng tâm**: Giải pháp AI mô-đun, mở rộng quy mô doanh nghiệp và các mẫu triển khai thực tế

**Chủ đề chính**: Mô hình làm công cụ • Triển khai trên thiết bị • SDK/Tích hợp API • Kiến trúc doanh nghiệp • Chiến lược mở rộng quy mô

**Ví dụ mẫu**: [Bộ định tuyến Models-as-Tools](./samples/06/README.md) • [Khung công cụ Foundry](./samples/10/README.md)

**Thời lượng**: 3-4 giờ | **Cấp độ**: Chuyên gia

---

### [7: Các mẫu tích hợp API trực tiếp](./samples/07/README.md)
**Trọng tâm**: Tích hợp API REST thuần túy, không phụ thuộc SDK để kiểm soát tối đa

**Chủ đề chính**: Triển khai máy khách HTTP • Xác thực tùy chỉnh • Giám sát tình trạng mô hình • Phản hồi truyền trực tuyến • Xử lý lỗi trong môi trường thực tế

**Ví dụ mẫu**: [Máy khách API trực tiếp](./samples/07/README.md)

**Thời lượng**: 2-3 giờ | **Cấp độ**: Trung cấp

---

### [8: Ứng dụng trò chuyện gốc trên Windows 11](./samples/08/README.md)
**Trọng tâm**: Xây dựng ứng dụng trò chuyện gốc hiện đại có tích hợp Foundry Local

**Chủ đề chính**: Phát triển Electron • Fluent Design System • Tích hợp gốc Windows • Truyền trực tuyến theo thời gian thực • Thiết kế giao diện trò chuyện

**Ví dụ mẫu**: [Ứng dụng trò chuyện Windows 11](./samples/08/README.md)

**Thời lượng**: 3-4 giờ | **Cấp độ**: Nâng cao

---

### [9: Điều phối nhiều tác tử nâng cao](./samples/09/README.md)
**Trọng tâm**: Phối hợp tác tử tinh vi, phân công nhiệm vụ chuyên biệt và quy trình AI cộng tác

**Chủ đề chính**: Phối hợp tác tử thông minh • Mẫu gọi hàm • Giao tiếp giữa các tác tử • Điều phối quy trình • Cơ chế đảm bảo chất lượng

**Ví dụ mẫu**: [Hệ thống nhiều tác tử nâng cao](./samples/09/README.md)

**Thời lượng**: 4-5 giờ | **Cấp độ**: Chuyên gia

---

### [10: Foundry Local làm khung công cụ](./samples/10/README.md)
**Trọng tâm**: Kiến trúc ưu tiên công cụ để tích hợp Foundry Local vào các ứng dụng và khung hiện có

**Chủ đề chính**: Tích hợp LangChain • Hàm Semantic Kernel • Khung API REST • Công cụ CLI • Tích hợp Jupyter • Mẫu triển khai trong môi trường thực tế

**Ví dụ mẫu**: [Khung công cụ Foundry](./samples/10/README.md)

**Thời lượng**: 4-5 giờ | **Cấp độ**: Chuyên gia

## Điều kiện tiên quyết

Theo mặc định, Foundry Local gán một cổng động. Các ví dụ Python sử dụng
SDK v2 sẽ khởi chạy dịch vụ HTTP tùy chọn và đọc URL của dịch vụ từ `manager.urls`; các ứng dụng bên ngoài
có thể cần cổng được hiển thị bởi `foundry server status`.

### Yêu cầu hệ thống
- **Hệ điều hành**: Windows 11 (22H2 trở lên)
- **Bộ nhớ**: RAM 16GB (Khuyến nghị 32GB cho các mô hình lớn hơn)
- **Dung lượng lưu trữ**: Còn trống 50GB để lưu mô hình vào bộ nhớ đệm
- **Phần cứng**: Khuyến nghị thiết bị có NPU (Copilot+ PC), GPU không bắt buộc
- **Mạng**: Kết nối internet tốc độ cao để tải mô hình lần đầu

### Môi trường phát triển
- Visual Studio Code với phần mở rộng AI Toolkit
- Python 3.11–3.13 và pip (tương thích với các yêu cầu dùng chung của Module08)
- Git để quản lý phiên bản
- PowerShell hoặc Command Prompt
- Azure CLI (không bắt buộc, dùng cho tích hợp đám mây)

### Kiến thức tiên quyết
- Hiểu biết cơ bản về AI/các khái niệm ML
- Quen thuộc với dòng lệnh
- Kiến thức cơ bản về lập trình Python
- Các khái niệm về REST API
- Kiến thức cơ bản về tạo lời nhắc và suy luận mô hình

## Tiến trình mô-đun

**Tổng thời lượng ước tính các phần**: 28-38 giờ nếu cộng thời lượng ước tính của cả mười phần. Một số phần dùng lại cùng ví dụ mẫu, vì vậy tổng thời lượng này không thể hiện thời gian cần thiết để hoàn thành mỗi ví dụ mẫu duy nhất một lần.

| Buổi | Trọng tâm | Ví dụ mẫu | Thời gian | Độ phức tạp |
|---------|------------|---------|------|------------|
|  1 | Thiết lập và kiến thức cơ bản | 01, 02, 03 | 2-3 giờ | Người mới bắt đầu |
|  2 | Giải pháp AI | 04 | 2-3 giờ | Trung cấp |
|  3 | Mã nguồn mở | 05 | 2-3 giờ | Trung cấp |
|  4 | Mô hình nâng cao | 06 | 3-4 giờ | Nâng cao |
|  5 | Tác tử AI | 05, 09 | 3-4 giờ | Nâng cao |
|  6 | Công cụ doanh nghiệp | 06, 10 | 3-4 giờ | Chuyên gia |
|  7 | Tích hợp API trực tiếp | 07 | 2-3 giờ | Trung cấp |
|  8 | Ứng dụng trò chuyện Windows 11 | 08 | 3-4 giờ | Nâng cao |
|  9 | Nhiều tác tử nâng cao | 09 | 4-5 giờ | Chuyên gia |
| 10 | Khung công cụ | 10 | 4-5 giờ | Chuyên gia |

## Tài nguyên chính

**Tài liệu chính thức:**
- [GitHub Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Mã nguồn và ví dụ mẫu chính thức
- [Tài liệu Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Hướng dẫn cài đặt và sử dụng đầy đủ
- [Loạt bài Model Mondays](https://aka.ms/model-mondays) - Điểm nổi bật về mô hình và hướng dẫn hằng tuần

**Cộng đồng và hỗ trợ:**
- [Thảo luận về Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Hỏi đáp cộng đồng và yêu cầu tính năng
- [Cộng đồng nhà phát triển Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - Tin tức mới nhất và các phương pháp hay nhất

## Kết quả học tập

Sau khi hoàn thành mô-đun này, bạn sẽ có thể:

### Nắm vững kỹ thuật
- **Triển khai và quản lý**: các bản cài đặt Foundry Local trong môi trường phát triển và sản xuất
- **Tích hợp mô hình**: Làm việc liền mạch với nhiều dòng mô hình khác nhau từ Microsoft, Hugging Face và cộng đồng
- **Xây dựng ứng dụng**: Tạo ứng dụng AI sẵn sàng cho môi trường thực tế với các tính năng và tối ưu hóa nâng cao
- **Phát triển tác tử**: Triển khai các tác tử AI tinh vi với khả năng neo dữ liệu, suy luận và tích hợp công cụ

### Hiểu biết chiến lược
- **Quyết định kiến trúc**: Đưa ra lựa chọn sáng suốt giữa triển khai cục bộ và trên đám mây
- **Tối ưu hóa hiệu năng**: Tối ưu hóa hiệu năng suy luận trên nhiều cấu hình phần cứng khác nhau
- **Mở rộng quy mô doanh nghiệp**: Thiết kế ứng dụng có thể mở rộng từ nguyên mẫu cục bộ đến triển khai cấp doanh nghiệp
- **Quyền riêng tư và bảo mật**: Triển khai giải pháp AI bảo vệ quyền riêng tư bằng suy luận cục bộ

### Năng lực đổi mới
- **Tạo nguyên mẫu nhanh**: Nhanh chóng xây dựng và thử nghiệm các ý tưởng ứng dụng AI theo cả 10 mẫu ví dụ
- **Tích hợp cộng đồng**: Tận dụng mô hình mã nguồn mở và đóng góp cho hệ sinh thái
- **Mẫu nâng cao**: Triển khai các mẫu AI tiên tiến, bao gồm RAG, tác tử và tích hợp công cụ
- **Thành thạo khung**: Tích hợp ở cấp chuyên gia với LangChain, Semantic Kernel, Chainlit và Electron
- **Triển khai trong môi trường thực tế**: Triển khai giải pháp AI có khả năng mở rộng, từ nguyên mẫu cục bộ đến hệ thống doanh nghiệp
- **Phát triển sẵn sàng cho tương lai**: Xây dựng ứng dụng sẵn sàng cho các công nghệ và mẫu AI mới nổi

## Bắt đầu

1. **Thiết lập môi trường**: Đảm bảo có Windows 11 với phần cứng được khuyến nghị (xem Điều kiện tiên quyết)
2. **Cài đặt Foundry Local**: Làm theo Buổi 1 để hoàn tất cài đặt và cấu hình
3. **Chạy Ví dụ mẫu 01**: Bắt đầu với tích hợp REST API cơ bản để xác minh thiết lập
4. **Tiến hành qua các ví dụ mẫu**: Hoàn thành các ví dụ mẫu 01-10 để nắm vững toàn diện

## Chỉ số thành công

Theo dõi tiến trình của bạn qua cả 10 ví dụ mẫu toàn diện:

### Cấp độ nền tảng (Ví dụ mẫu 01-03)
- [ ] Cài đặt và cấu hình Foundry Local thành công
- [ ] Hoàn thành tích hợp REST API (Ví dụ mẫu 01)
- [ ] Triển khai khả năng tương thích với OpenAI SDK (Ví dụ mẫu 02)
- [ ] Khám phá và đo hiệu năng mô hình (Ví dụ mẫu 03)

### Cấp độ ứng dụng (Ví dụ mẫu 04-06)
- [ ] Triển khai và chạy ít nhất 4 dòng mô hình khác nhau
- [ ] Xây dựng ứng dụng trò chuyện RAG hoạt động đầy đủ (Ví dụ mẫu 04)
- [ ] Tạo hệ thống điều phối nhiều tác tử (Ví dụ mẫu 05)
- [ ] Triển khai định tuyến mô hình thông minh (Ví dụ mẫu 06)

### Cấp độ tích hợp nâng cao (Ví dụ mẫu 07-10)
- [ ] Xây dựng máy khách API sẵn sàng cho môi trường thực tế (Ví dụ mẫu 07)
- [ ] Phát triển ứng dụng trò chuyện gốc trên Windows 11 (Ví dụ mẫu 08)
- [ ] Triển khai hệ thống nhiều tác tử nâng cao (Ví dụ mẫu 09)
- [ ] Tạo khung công cụ toàn diện (Ví dụ mẫu 10)

### Dấu hiệu thành thạo
- [ ] Chạy thành công cả 10 ví dụ mẫu mà không gặp lỗi
- [ ] Tùy chỉnh ít nhất 3 ví dụ mẫu cho các trường hợp sử dụng cụ thể
- [ ] Triển khai hơn 2 ví dụ mẫu trong môi trường gần giống thực tế
- [ ] Đóng góp cải tiến hoặc phần mở rộng cho mã ví dụ mẫu
- [ ] Tích hợp các mẫu Foundry Local vào các dự án/cá nhân và chuyên môn

## Hướng dẫn bắt đầu nhanh - Cả 10 ví dụ mẫu

### Thiết lập môi trường (Bắt buộc cho tất cả ví dụ mẫu)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Các ví dụ mẫu nền tảng cốt lõi (01-06)

**Ví dụ mẫu 01: Hướng dẫn nhanh về REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Ví dụ mẫu 02: Tích hợp OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Ví dụ mẫu 03: Khám phá và đo hiệu năng mô hình**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Ví dụ mẫu 04: Ứng dụng RAG với Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Ví dụ mẫu 05: Điều phối nhiều tác tử**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Ví dụ mẫu 06: Bộ định tuyến Models-as-Tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Các ví dụ mẫu tích hợp nâng cao (07-10)

**Ví dụ mẫu 07: Máy khách API trực tiếp**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Ví dụ mẫu 08: Ứng dụng trò chuyện Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Ví dụ mẫu 09: Hệ thống nhiều tác tử nâng cao**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Mẫu 10: Khung công cụ Foundry**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Khắc phục các sự cố thường gặp

**Lỗi kết nối Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Sự cố tải mô hình**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Sự cố về phần phụ thuộc**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Tóm tắt

Mô-đun này đại diện cho bước tiến tiên phong trong lĩnh vực phát triển AI biên, kết hợp các công cụ cấp doanh nghiệp của Microsoft với tính linh hoạt và sự đổi mới của hệ sinh thái mã nguồn mở. Bằng cách thành thạo Foundry Local qua cả 10 mẫu toàn diện, bạn sẽ đi đầu trong lĩnh vực phát triển ứng dụng AI.

**Lộ trình học tập hoàn chỉnh:**
- **Nền tảng** (Mẫu 01-03): tích hợp API và quản lý mô hình
- **Ứng dụng** (Mẫu 04-06): RAG, tác tử và định tuyến thông minh 
- **Nâng cao** (Mẫu 07-10): khung sản xuất và tích hợp doanh nghiệp

Để tích hợp Azure OpenAI (Buổi 2), hãy xem các tệp README riêng của từng mẫu để biết các biến môi trường bắt buộc và cài đặt phiên bản API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->