# Hướng dẫn phát triển Edge AI trên Windows

## Giới thiệu

Chào mừng bạn đến với Phát triển Edge AI trên Windows — hướng dẫn toàn diện giúp xây dựng các ứng dụng thông minh khai thác sức mạnh của AI trên thiết bị bằng nền tảng Windows AI Foundry của Microsoft. Hướng dẫn này dành riêng cho các nhà phát triển Windows muốn tích hợp những khả năng Edge AI tiên tiến vào ứng dụng, đồng thời tận dụng toàn bộ khả năng tăng tốc phần cứng của Windows.

### Ưu thế AI của Windows

Windows AI Foundry là nền tảng thống nhất, đáng tin cậy và an toàn, hỗ trợ toàn bộ vòng đời phát triển AI — từ chọn và tinh chỉnh mô hình đến tối ưu hóa và triển khai trên các kiến trúc CPU, GPU, NPU và đám mây lai. Nền tảng này phổ cập hóa việc phát triển AI bằng cách cung cấp:

- **Trừu tượng hóa phần cứng**: Triển khai liền mạch trên silicon của AMD, Intel, NVIDIA và Qualcomm
- **Trí tuệ trên thiết bị**: AI bảo vệ quyền riêng tư, chạy hoàn toàn trên phần cứng cục bộ
- **Hiệu suất được tối ưu hóa**: Các mô hình được tối ưu hóa sẵn cho cấu hình phần cứng Windows
- **Sẵn sàng cho doanh nghiệp**: Các tính năng bảo mật và tuân thủ đạt tiêu chuẩn sản xuất

### Windows ML 
Windows Machine Learning (ML) cho phép các nhà phát triển C#, C++ và Python chạy cục bộ các mô hình AI ONNX trên máy tính Windows thông qua ONNX Runtime, với khả năng tự động quản lý execution provider cho các loại phần cứng khác nhau (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) có thể được sử dụng với các mô hình từ PyTorch, Tensorflow/Keras, TFLite, scikit-learn và các framework khác.


![WindowsML Sơ đồ minh họa mô hình ONNX đi qua Windows ML rồi đến NPU, GPU và CPU.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML cung cấp một bản ONNX Runtime dùng chung trên toàn Windows, cùng khả năng tải execution provider động (EP).

### Vì sao chọn Windows cho Edge AI?

**Hỗ trợ phần cứng toàn diện**
Windows ML tự động tối ưu hóa phần cứng trên toàn bộ hệ sinh thái Windows, đảm bảo ứng dụng AI hoạt động tối ưu bất kể kiến trúc silicon bên dưới.

**Runtime AI tích hợp**
Công cụ suy luận Windows ML tích hợp sẵn loại bỏ các yêu cầu thiết lập phức tạp, cho phép nhà phát triển tập trung vào logic ứng dụng thay vì các vấn đề về hạ tầng.

**Tối ưu hóa cho Copilot+ PC**
Các API được thiết kế chuyên biệt cho thế hệ thiết bị Windows mới với Bộ xử lý thần kinh chuyên dụng (NPU) mang lại hiệu suất trên mỗi watt vượt trội.

**Hệ sinh thái nhà phát triển**
Bộ công cụ phong phú gồm tích hợp Visual Studio, tài liệu toàn diện và ứng dụng mẫu giúp rút ngắn chu kỳ phát triển.

## Mục tiêu học tập

Sau khi hoàn thành hướng dẫn phát triển Windows Edge AI này, bạn sẽ nắm vững các kỹ năng thiết yếu để xây dựng ứng dụng AI sẵn sàng đưa vào sản xuất trên nền tảng Windows.

### Năng lực kỹ thuật cốt lõi

**Thành thạo Windows AI Foundry**
- Hiểu kiến trúc và các thành phần của nền tảng Windows AI Foundry
- Nắm vững toàn bộ vòng đời phát triển AI trong hệ sinh thái Windows
- Triển khai các phương pháp bảo mật tối ưu cho ứng dụng AI trên thiết bị
- Tối ưu hóa ứng dụng cho các cấu hình phần cứng Windows khác nhau

**Chuyên môn tích hợp API**
- Thành thạo các API Windows AI cho ứng dụng văn bản, thị giác và đa phương thức
- Tích hợp mô hình ngôn ngữ Phi Silica để tạo văn bản và suy luận
- Triển khai khả năng thị giác máy tính bằng các API xử lý ảnh tích hợp
- Tùy chỉnh mô hình được huấn luyện trước bằng LoRA (Low-Rank Adaptation) (thích ứng hạng thấp)

**Triển khai Foundry Local**
- Duyệt, đánh giá và triển khai mô hình ngôn ngữ nguồn mở bằng CLI Foundry Local
- Hiểu về tối ưu hóa và lượng tử hóa mô hình để triển khai cục bộ
- Triển khai các khả năng AI ngoại tuyến hoạt động mà không cần kết nối internet
- Quản lý vòng đời và cập nhật mô hình trong môi trường sản xuất

**Triển khai Windows ML**
- Đưa mô hình ONNX tùy chỉnh vào ứng dụng Windows bằng Windows ML
- Tận dụng khả năng tăng tốc phần cứng tự động trên kiến trúc CPU, GPU và NPU
- Triển khai suy luận thời gian thực với mức sử dụng tài nguyên tối ưu
- Thiết kế ứng dụng AI có khả năng mở rộng cho nhiều loại thiết bị Windows

### Kỹ năng phát triển ứng dụng

**Phát triển Windows đa nền tảng**
- Xây dựng ứng dụng hỗ trợ AI bằng .NET MAUI để triển khai phổ quát trên Windows
- Tích hợp khả năng AI vào ứng dụng Win32, UWP và Progressive Web
- Triển khai thiết kế giao diện người dùng thích ứng với trạng thái xử lý AI
- Xử lý các thao tác AI bất đồng bộ với các mẫu trải nghiệm người dùng phù hợp

**Tối ưu hóa hiệu suất**
- Đo lường và tối ưu hóa hiệu suất suy luận AI trên các cấu hình phần cứng khác nhau
- Triển khai quản lý bộ nhớ hiệu quả cho mô hình ngôn ngữ lớn
- Thiết kế ứng dụng suy giảm chức năng một cách phù hợp tùy theo khả năng phần cứng sẵn có
- Áp dụng chiến lược lưu vào bộ nhớ đệm cho các thao tác AI thường dùng

**Sẵn sàng đưa vào sản xuất**
- Triển khai xử lý lỗi toàn diện và cơ chế dự phòng
- Thiết kế đo từ xa và giám sát hiệu suất ứng dụng AI
- Áp dụng các phương pháp bảo mật tối ưu cho việc lưu trữ và thực thi mô hình AI cục bộ
- Lập kế hoạch triển khai cho ứng dụng doanh nghiệp và người tiêu dùng

### Hiểu biết về kinh doanh và chiến lược

**Kiến trúc ứng dụng AI**
- Thiết kế kiến trúc lai tối ưu hóa giữa xử lý AI cục bộ và trên đám mây
- Đánh giá sự đánh đổi giữa kích thước mô hình, độ chính xác và tốc độ suy luận
- Lập kế hoạch kiến trúc luồng dữ liệu vừa bảo vệ quyền riêng tư vừa hỗ trợ trí tuệ
- Triển khai giải pháp AI tiết kiệm chi phí, có thể mở rộng theo nhu cầu người dùng

**Định vị thị trường**
- Hiểu lợi thế cạnh tranh của ứng dụng AI gốc Windows
- Xác định các trường hợp sử dụng mà AI trên thiết bị mang lại trải nghiệm người dùng vượt trội
- Phát triển chiến lược tiếp cận thị trường cho ứng dụng Windows tăng cường AI
- Định vị ứng dụng để tận dụng lợi ích của hệ sinh thái Windows

## Mẫu AI trong Windows App SDK

Windows App SDK cung cấp các mẫu toàn diện minh họa việc tích hợp AI trên nhiều framework và tình huống triển khai. Đây là tài liệu tham khảo thiết yếu để hiểu các mô hình phát triển AI trên Windows.

### Mẫu Windows AI Foundry

| Mẫu | Framework | Lĩnh vực trọng tâm | Tính năng chính |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Tích hợp Windows AI APIs | Ứng dụng WinUI hoàn chỉnh minh họa Windows AI APIs, tối ưu hóa ARM64 và triển khai đóng gói |

**Công nghệ chính:**
- Windows AI APIs
- Framework WinUI 3
- Tối ưu hóa nền tảng ARM64
- Tương thích với Copilot+ PC
- Triển khai ứng dụng đóng gói

**Điều kiện tiên quyết:**
- Khuyến nghị Windows 11 với Copilot+ PC
- Visual Studio 2022
- Cấu hình bản dựng ARM64
- Windows App SDK 1.8.1 trở lên

### Mẫu Windows ML

#### Mẫu C++

| Mẫu | Loại | Lĩnh vực trọng tâm | Tính năng chính |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Ứng dụng console | Windows ML cơ bản | Khám phá EP, tùy chọn dòng lệnh, biên dịch mô hình |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Ứng dụng console | Triển khai phụ thuộc framework | Runtime dùng chung, dung lượng triển khai nhỏ hơn |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Ứng dụng console | Triển khai độc lập | Triển khai độc lập, không phụ thuộc runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Cách dùng thư viện | WindowsML trong thư viện dùng chung, quản lý bộ nhớ |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Bản trình diễn | Hướng dẫn ResNet | Chuyển đổi mô hình, biên dịch EP, hướng dẫn Build 2025 |

#### Mẫu# C

**Ứng dụng console**

| Mẫu | Loại | Lĩnh vực trọng tâm | Tính năng chính |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Ứng dụng console | Tích hợp C# cơ bản | Sử dụng helper dùng chung, giao diện dòng lệnh |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Bản trình diễn | Hướng dẫn ResNet | Chuyển đổi mô hình, biên dịch EP, hướng dẫn Build 2025 |

**Ứng dụng GUI**

| Mẫu | Framework | Lĩnh vực trọng tâm | Tính năng chính |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | GUI máy tính để bàn | Phân loại hình ảnh bằng giao diện WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | GUI truyền thống | Phân loại hình ảnh bằng Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | GUI hiện đại | Phân loại hình ảnh bằng giao diện WinUI 3 |

#### Mẫu Python

| Mẫu | Ngôn ngữ | Lĩnh vực trọng tâm | Tính năng chính |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Phân loại hình ảnh | Liên kết Python của WinML, xử lý ảnh hàng loạt |

### Điều kiện tiên quyết của mẫu

**Yêu cầu hệ thống:**
- Máy tính Windows 11 chạy phiên bản 24H2 (bản dựng 26100) trở lên
- Visual Studio 2022 có khối lượng công việc C++ và .NET
- Windows App SDK 1.8.1 trở lên
- Python 3.10–3.13 cho mẫu Python trên thiết bị x64 và ARM64

**Yêu cầu riêng của Windows AI Foundry:**
- Khuyến nghị Copilot+ PC để đạt hiệu suất tối ưu
- Cấu hình bản dựng ARM64 cho các mẫu Windows AI
- Yêu cầu nhận dạng gói (không còn hỗ trợ ứng dụng chưa đóng gói)

### Quy trình làm việc mẫu thường gặp

Phần lớn mẫu Windows ML tuân theo quy trình tiêu chuẩn sau:

1. **Khởi tạo môi trường** - Tạo môi trường ONNX Runtime
2. **Đăng ký Execution Provider** - Phát hiện và đăng ký các bộ tăng tốc phần cứng hiện có (CPU, GPU, NPU)
3. **Tải mô hình** - Tải mô hình ONNX, tùy chọn biên dịch cho phần cứng mục tiêu
4. **Tiền xử lý đầu vào** - Chuyển đổi hình ảnh/dữ liệu sang định dạng đầu vào của mô hình
5. **Chạy suy luận** - Thực thi mô hình và nhận dự đoán
6. **Xử lý kết quả** - Áp dụng softmax và hiển thị các dự đoán hàng đầu

### Các tệp mô hình được sử dụng

| Mô hình | Mục đích | Có sẵn | Ghi chú |
|-------|---------|----------|-------|
| SqueezeNet | Phân loại hình ảnh gọn nhẹ | ✅ Có sẵn | Được huấn luyện trước, sẵn sàng sử dụng |
| ResNet-50 | Phân loại hình ảnh độ chính xác cao | ❌ Cần chuyển đổi | Sử dụng [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) để chuyển đổi |

### Hỗ trợ phần cứng

Tất cả mẫu tự động phát hiện và sử dụng phần cứng hiện có:
- **CPU** - Hỗ trợ phổ quát trên mọi thiết bị Windows
- **GPU** - Tự động phát hiện và tối ưu hóa cho phần cứng đồ họa hiện có
- **NPU** - Tận dụng Bộ xử lý thần kinh trên các thiết bị được hỗ trợ (Copilot+ PC)

## Các thành phần nền tảng Windows AI Foundry

### 1. Windows AI APIs

Windows AI APIs cung cấp các khả năng AI sẵn dùng được hỗ trợ bởi mô hình trên thiết bị, tối ưu hóa về hiệu quả và hiệu suất trên thiết bị Copilot+ PC với yêu cầu thiết lập tối thiểu.

#### Các danh mục API cốt lõi

**Mô hình ngôn ngữ Phi Silica**
- Mô hình ngôn ngữ nhỏ nhưng mạnh mẽ để tạo văn bản và suy luận
- Được tối ưu hóa cho suy luận thời gian thực với mức tiêu thụ điện năng tối thiểu
- Hỗ trợ tinh chỉnh tùy chỉnh bằng kỹ thuật LoRA
- Tích hợp với chức năng tìm kiếm ngữ nghĩa và truy xuất tri thức của Windows

**API thị giác máy tính**
- **Nhận dạng văn bản (OCR)**: Trích xuất văn bản từ hình ảnh với độ chính xác cao
- **Siêu phân giải hình ảnh**: Phóng to hình ảnh bằng mô hình AI cục bộ
- **Phân đoạn hình ảnh**: Nhận diện và tách riêng các đối tượng cụ thể trong hình ảnh
- **Mô tả hình ảnh**: Tạo mô tả văn bản chi tiết cho nội dung trực quan
- **Xóa đối tượng**: Xóa các đối tượng không mong muốn khỏi hình ảnh bằng kỹ thuật tô vẽ AI

**Khả năng đa phương thức**
- **Tích hợp thị giác-ngôn ngữ**: Kết hợp khả năng hiểu văn bản và hình ảnh
- **Tìm kiếm ngữ nghĩa**: Cho phép truy vấn bằng ngôn ngữ tự nhiên trên nội dung đa phương tiện
- **Truy xuất tri thức**: Xây dựng trải nghiệm tìm kiếm thông minh với dữ liệu cục bộ

### 2. Foundry Local

Foundry Local giúp nhà phát triển nhanh chóng truy cập các mô hình ngôn ngữ nguồn mở sẵn dùng trên silicon Windows, cho phép duyệt, thử nghiệm, tương tác và triển khai mô hình trong ứng dụng cục bộ.

#### Ứng dụng mẫu Foundry Local

Kho lưu trữ [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) cung cấp các mẫu toàn diện trên nhiều ngôn ngữ lập trình và framework, minh họa nhiều mô hình tích hợp và trường hợp sử dụng.

| Mẫu | Ngôn ngữ/Framework | Lĩnh vực trọng tâm | Tính năng chính |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Triển khai RAG | Tích hợp Semantic Kernel, kho vector Qdrant, embedding JINA, nạp tài liệu, trò chuyện truyền phát |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Ứng dụng trò chuyện máy tính để bàn | Trò chuyện đa nền tảng, chuyển đổi mô hình cục bộ/và đám mây, tích hợp OpenAI SDK, truyền phát theo thời gian thực |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Tích hợp cơ bản | Cách dùng SDK đơn giản, khởi tạo mô hình, chức năng trò chuyện cơ bản |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Tích hợp cơ bản | Cách dùng Python SDK, phản hồi truyền phát, API tương thích OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Tích hợp hệ thống | Cách dùng SDK cấp thấp, thao tác bất đồng bộ, HTTP client reqwest |

#### Các danh mục mẫu theo trường hợp sử dụng

**RAG (Sinh tăng cường bằng truy xuất)**
- **dotNET/rag**: Triển khai RAG hoàn chỉnh bằng Semantic Kernel, cơ sở dữ liệu vector Qdrant và embedding JINA
- **Kiến trúc**: Nạp tài liệu → Chia đoạn văn bản → Embedding vector → Tìm kiếm tương đồng → Phản hồi nhận biết ngữ cảnh
- **Công nghệ**: Microsoft.SemanticKernel, Qdrant.Client, embedding BERT ONNX, hoàn tất trò chuyện truyền phát

**Ứng dụng máy tính để bàn**
- **electron/foundry-chat**: Ứng dụng trò chuyện sẵn sàng cho sản xuất với khả năng chuyển đổi mô hình cục bộ/và đám mây
- **Tính năng**: Bộ chọn mô hình, phản hồi truyền phát, xử lý lỗi, triển khai đa nền tảng
- **Kiến trúc**: Tiến trình chính Electron, giao tiếp IPC, tập lệnh preload bảo mật

**Ví dụ tích hợp SDK**
- **JavaScript (Node.js)**: Tương tác mô hình cơ bản và phản hồi truyền phát
- **Python**: Sử dụng API tương thích OpenAI với truyền phát bất đồng bộ
- **Rust**: Tích hợp cấp thấp với reqwest và tokio cho các thao tác bất đồng bộ

#### Điều kiện tiên quyết cho mẫu Foundry Local

**Yêu cầu hệ thống:**
- Windows 11 đã cài đặt Foundry Local
- Node.js v16+ cho JavaScript/các mẫu Electron
- .NET 8.0+ cho C# mẫu
- Python 3.10+ cho các mẫu Python
- Rust 1.70+ cho các mẫu Rust

**Cài đặt:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Thiết lập dành riêng cho mẫu

**Mẫu RAG dotNET:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Mẫu trò chuyện Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Các mẫu Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Tính năng chính

**Danh mục mô hình**
- Bộ sưu tập toàn diện các mô hình mã nguồn mở đã được tối ưu hóa trước
- Các mô hình được tối ưu hóa trên CPU, GPU và NPU để triển khai ngay
- Hỗ trợ các họ mô hình phổ biến, bao gồm Llama, Mistral, Phi và các mô hình chuyên biệt theo lĩnh vực

**Tích hợp CLI**
- Giao diện dòng lệnh để quản lý và triển khai mô hình
- Quy trình tối ưu hóa và lượng tử hóa tự động
- Tích hợp với các môi trường phát triển và CI phổ biến/quy trình CD

**Triển khai cục bộ**
- Hoạt động hoàn toàn ngoại tuyến, không phụ thuộc vào đám mây
- Hỗ trợ các định dạng và cấu hình mô hình tùy chỉnh
- Phục vụ mô hình hiệu quả với khả năng tối ưu hóa phần cứng tự động

### 3. Windows ML

Windows ML là nền tảng AI cốt lõi và môi trường thực thi suy luận tích hợp trên Windows, cho phép nhà phát triển triển khai hiệu quả các mô hình tùy chỉnh trên hệ sinh thái phần cứng Windows đa dạng.

#### Lợi ích của kiến trúc

**Hỗ trợ phần cứng phổ quát**
- Tự động tối ưu hóa cho chip AMD, Intel, NVIDIA và Qualcomm
- Hỗ trợ thực thi trên CPU, GPU và NPU với khả năng chuyển đổi liền mạch
- Lớp trừu tượng phần cứng loại bỏ nhu cầu tối ưu hóa riêng cho từng nền tảng

**Tính linh hoạt của mô hình**
- Hỗ trợ định dạng mô hình ONNX với khả năng tự động chuyển đổi từ các framework phổ biến
- Triển khai mô hình tùy chỉnh với hiệu năng đạt chuẩn sản xuất
- Tích hợp với các kiến trúc ứng dụng Windows hiện có

**Tích hợp doanh nghiệp**
- Tương thích với các framework bảo mật và tuân thủ của Windows
- Hỗ trợ các công cụ triển khai và quản lý doanh nghiệp
- Tích hợp với hệ thống quản lý và giám sát thiết bị Windows

## Quy trình phát triển

### Giai đoạn 1: Thiết lập môi trường và cấu hình công cụ

**Chuẩn bị môi trường phát triển**
1. Cài đặt Visual Studio 2022 cùng các workload C++ và .NET
2. Cài đặt Windows App SDK 1.8.1 trở lên
3. Cấu hình các công cụ CLI của Windows AI Foundry
4. Thiết lập tiện ích mở rộng AI Toolkit cho Visual Studio Code
5. Thiết lập các công cụ lập hồ sơ hiệu năng và giám sát
6. Đảm bảo cấu hình bản dựng ARM64 để tối ưu hóa cho Copilot+ PC

**Thiết lập kho lưu trữ mẫu**
1. Sao chép kho lưu trữ [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Điều hướng đến `Samples/WindowsAIFoundry/cs-winui` để xem các ví dụ về Windows AI API
3. Điều hướng đến `Samples/WindowsML` để xem các ví dụ toàn diện về Windows ML
4. Xem lại [các yêu cầu bản dựng](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) cho các nền tảng mục tiêu của bạn

**Khám phá AI Dev Gallery**
- Khám phá các ứng dụng mẫu và bản triển khai tham chiếu
- Thử nghiệm Windows AI API qua các bản trình diễn tương tác
- Xem lại mã nguồn để tìm hiểu các phương pháp và mẫu thiết kế tốt nhất
- Xác định các mẫu phù hợp với trường hợp sử dụng cụ thể của bạn

### Giai đoạn 2: Lựa chọn và tích hợp mô hình

**Phân tích yêu cầu**
- Xác định yêu cầu chức năng cho các tính năng AI
- Đặt ra các giới hạn hiệu năng và mục tiêu tối ưu hóa
- Đánh giá các yêu cầu về quyền riêng tư và bảo mật
- Lập kế hoạch kiến trúc triển khai và chiến lược mở rộng

**Đánh giá mô hình**
- Dùng Foundry Local để thử nghiệm các mô hình mã nguồn mở cho trường hợp sử dụng của bạn
- Đánh giá hiệu năng của Windows AI API so với yêu cầu đối với mô hình tùy chỉnh
- Đánh giá sự đánh đổi giữa kích thước mô hình, độ chính xác và tốc độ suy luận
- Tạo nguyên mẫu các phương pháp tích hợp với những mô hình đã chọn

### Giai đoạn 3: Phát triển ứng dụng

**Tích hợp cốt lõi**
- Triển khai tích hợp Windows AI API với xử lý lỗi phù hợp
- Thiết kế giao diện người dùng phù hợp với quy trình xử lý AI
- Triển khai chiến lược bộ nhớ đệm và tối ưu hóa cho suy luận mô hình
- Bổ sung đo từ xa và giám sát hiệu năng của các hoạt động AI

**Kiểm thử và xác thực**
- Kiểm thử ứng dụng trên nhiều cấu hình phần cứng Windows khác nhau
- Xác thực các chỉ số hiệu năng trong nhiều điều kiện tải
- Triển khai kiểm thử tự động để đảm bảo độ tin cậy của chức năng AI
- Kiểm thử trải nghiệm người dùng với các tính năng được tăng cường bằng AI

### Giai đoạn 4: Tối ưu hóa và triển khai

**Tối ưu hóa hiệu năng**
- Lập hồ sơ hiệu năng ứng dụng trên các cấu hình phần cứng mục tiêu
- Tối ưu hóa mức sử dụng bộ nhớ và chiến lược tải mô hình
- Triển khai hành vi thích ứng dựa trên khả năng phần cứng hiện có
- Tinh chỉnh trải nghiệm người dùng cho các tình huống hiệu năng khác nhau

**Triển khai sản xuất**
- Đóng gói ứng dụng cùng các phần phụ thuộc mô hình AI phù hợp
- Triển khai cơ chế cập nhật mô hình và logic ứng dụng
- Cấu hình giám sát và phân tích cho môi trường sản xuất
- Lập kế hoạch triển khai theo từng đợt cho doanh nghiệp và người tiêu dùng

## Ví dụ triển khai thực tế

### Ví dụ 1: Ứng dụng xử lý tài liệu thông minh

Xây dựng ứng dụng Windows xử lý tài liệu bằng nhiều khả năng AI:

**Công nghệ sử dụng:**
- Phi Silica để tóm tắt tài liệu và trả lời câu hỏi
- OCR API để trích xuất văn bản từ tài liệu được quét
- API mô tả hình ảnh để phân tích biểu đồ và sơ đồ
- Mô hình ONNX tùy chỉnh để phân loại tài liệu

**Phương pháp triển khai:**
- Thiết kế kiến trúc mô-đun với các thành phần AI có thể thay thế
- Triển khai xử lý bất đồng bộ cho các lô tài liệu lớn
- Thêm chỉ báo tiến độ và hỗ trợ hủy cho các thao tác chạy lâu
- Bao gồm khả năng hoạt động ngoại tuyến để xử lý tài liệu nhạy cảm

### Ví dụ 2: Hệ thống quản lý hàng tồn kho bán lẻ

Tạo hệ thống hàng tồn kho ứng dụng AI cho các ứng dụng bán lẻ:

**Công nghệ sử dụng:**
- Phân đoạn hình ảnh để nhận diện sản phẩm
- Mô hình thị giác tùy chỉnh để phân loại thương hiệu và danh mục
- Triển khai các mô hình ngôn ngữ chuyên biệt cho bán lẻ bằng Foundry Local
- Tích hợp với các hệ thống POS và quản lý hàng tồn kho hiện có

**Phương pháp triển khai:**
- Xây dựng tính năng tích hợp camera để quét sản phẩm theo thời gian thực
- Triển khai nhận diện sản phẩm bằng mã vạch và hình ảnh
- Thêm tính năng truy vấn hàng tồn kho bằng ngôn ngữ tự nhiên với các mô hình ngôn ngữ cục bộ
- Thiết kế kiến trúc có khả năng mở rộng để triển khai tại nhiều cửa hàng

### Ví dụ 3: Trợ lý lập hồ sơ y tế

Phát triển công cụ lập hồ sơ y tế bảo vệ quyền riêng tư:

**Công nghệ sử dụng:**
- Phi Silica để tạo ghi chú y tế và hỗ trợ quyết định lâm sàng
- OCR để số hóa hồ sơ y tế viết tay
- Các mô hình ngôn ngữ y tế tùy chỉnh được triển khai qua Windows ML
- Lưu trữ vector cục bộ để truy xuất kiến thức y tế

**Phương pháp triển khai:**
- Đảm bảo hoạt động hoàn toàn ngoại tuyến để bảo vệ quyền riêng tư của bệnh nhân
- Triển khai xác thực và gợi ý thuật ngữ y khoa
- Thêm nhật ký kiểm tra để tuân thủ quy định
- Thiết kế tích hợp với các hệ thống Hồ sơ Sức khỏe Điện tử hiện có

## Chiến lược tối ưu hóa hiệu năng

### Phát triển chú trọng phần cứng

**Tối ưu hóa NPU**
- Thiết kế ứng dụng để tận dụng khả năng NPU trên Copilot+ PC
- Triển khai phương án chuyển đổi dự phòng linh hoạt sang GPU/và CPU trên các thiết bị không có NPU
- Tối ưu hóa định dạng mô hình để tăng tốc riêng cho NPU
- Giám sát mức sử dụng và đặc tính nhiệt của NPU

**Quản lý bộ nhớ**
- Triển khai chiến lược tải và lưu bộ nhớ đệm mô hình hiệu quả
- Dùng ánh xạ bộ nhớ cho các mô hình lớn để giảm thời gian khởi động
- Thiết kế ứng dụng tiết kiệm bộ nhớ cho các thiết bị có tài nguyên hạn chế
- Triển khai lượng tử hóa mô hình để tối ưu hóa bộ nhớ

**Hiệu quả pin**
- Tối ưu hóa các hoạt động AI để giảm thiểu mức tiêu thụ điện năng
- Triển khai xử lý thích ứng dựa trên trạng thái pin
- Thiết kế xử lý nền hiệu quả cho các hoạt động AI liên tục
- Dùng công cụ lập hồ sơ điện năng để tối ưu hóa mức tiêu thụ năng lượng

### Các cân nhắc về khả năng mở rộng

**Đa luồng**
- Thiết kế các hoạt động AI an toàn luồng để xử lý đồng thời
- Triển khai phân phối công việc hiệu quả trên các lõi hiện có
- Dùng các mẫu async/await để thực hiện hoạt động AI không chặn
- Lập kế hoạch tối ưu hóa nhóm luồng cho các cấu hình phần cứng khác nhau

**Chiến lược bộ nhớ đệm**
- Triển khai bộ nhớ đệm thông minh cho các hoạt động AI được dùng thường xuyên
- Thiết kế chiến lược vô hiệu hóa bộ nhớ đệm khi cập nhật mô hình
- Dùng bộ nhớ đệm liên tục cho các thao tác tiền xử lý tốn kém
- Triển khai bộ nhớ đệm phân tán cho các tình huống nhiều người dùng

## Các phương pháp bảo mật và quyền riêng tư tốt nhất

### Bảo vệ dữ liệu

**Xử lý cục bộ**
- Đảm bảo dữ liệu nhạy cảm không bao giờ rời khỏi thiết bị cục bộ
- Triển khai lưu trữ an toàn cho mô hình AI và dữ liệu tạm thời
- Dùng các tính năng bảo mật của Windows để cách ly ứng dụng
- Áp dụng mã hóa cho mô hình được lưu trữ và kết quả xử lý trung gian

**Bảo mật mô hình**
- Xác thực tính toàn vẹn của mô hình trước khi tải và thực thi
- Triển khai cơ chế cập nhật mô hình an toàn
- Dùng mô hình được ký để ngăn chặn giả mạo
- Áp dụng kiểm soát truy cập cho tệp mô hình và cấu hình

### Các cân nhắc về tuân thủ

**Tuân thủ quy định**
- Thiết kế ứng dụng đáp ứng GDPR, HIPAA và các yêu cầu quy định khác
- Triển khai nhật ký kiểm tra cho các quy trình ra quyết định của AI
- Cung cấp tính năng minh bạch cho kết quả do AI tạo ra
- Cho phép người dùng kiểm soát việc xử lý dữ liệu bằng AI

**Bảo mật doanh nghiệp**
- Tích hợp với các chính sách bảo mật doanh nghiệp của Windows
- Hỗ trợ triển khai được quản lý thông qua các công cụ quản lý doanh nghiệp
- Triển khai kiểm soát truy cập dựa trên vai trò cho các tính năng AI
- Cung cấp quyền kiểm soát quản trị đối với chức năng AI

## Khắc phục sự cố và gỡ lỗi

### Các thách thức phát triển thường gặp

**Sự cố cấu hình bản dựng**
- Đảm bảo cấu hình nền tảng ARM64 cho các mẫu Windows AI API
- Xác minh khả năng tương thích phiên bản Windows App SDK (yêu cầu phiên bản 1.8.1 trở lên)
- Kiểm tra cấu hình danh tính gói chính xác (bắt buộc đối với Windows AI API)
- Xác thực rằng công cụ bản dựng hỗ trợ phiên bản framework mục tiêu

**Sự cố tải mô hình**
- Xác thực khả năng tương thích của mô hình ONNX với Windows ML
- Kiểm tra tính toàn vẹn của tệp mô hình và các yêu cầu định dạng
- Xác minh yêu cầu về khả năng phần cứng đối với các mô hình cụ thể
- Gỡ lỗi sự cố cấp phát bộ nhớ khi tải mô hình
- Đảm bảo đăng ký nhà cung cấp thực thi để tăng tốc phần cứng

**Các cân nhắc về chế độ triển khai**
- **Chế độ tự chứa**: Được hỗ trợ đầy đủ nhưng kích thước triển khai lớn hơn
- **Chế độ phụ thuộc framework**: Dung lượng nhỏ hơn nhưng cần có runtime dùng chung
- **Ứng dụng không đóng gói**: Không còn được hỗ trợ cho Windows AI API
- Dùng `dotnet run -p:Platform=ARM64 -p:SelfContained=true` để triển khai ARM64 tự chứa

**Vấn đề hiệu năng**
- Lập hồ sơ hiệu năng ứng dụng trên nhiều cấu hình phần cứng khác nhau
- Xác định các điểm nghẽn trong quy trình xử lý AI
- Tối ưu hóa các thao tác tiền xử lý và hậu xử lý dữ liệu
- Triển khai giám sát hiệu năng và cảnh báo

**Khó khăn khi tích hợp**
- Gỡ lỗi sự cố tích hợp API với cách xử lý lỗi phù hợp
- Xác thực định dạng dữ liệu đầu vào và yêu cầu tiền xử lý
- Kiểm thử kỹ các trường hợp biên và điều kiện lỗi
- Triển khai ghi nhật ký toàn diện để gỡ lỗi sự cố trong môi trường sản xuất

### Công cụ và kỹ thuật gỡ lỗi

**Tích hợp Visual Studio**
- Dùng trình gỡ lỗi AI Toolkit để phân tích quá trình thực thi mô hình
- Triển khai lập hồ sơ hiệu năng cho các hoạt động AI
- Gỡ lỗi các hoạt động AI bất đồng bộ với xử lý ngoại lệ phù hợp
- Dùng công cụ lập hồ sơ bộ nhớ để tối ưu hóa

**Công cụ Windows AI Foundry**
- Tận dụng CLI Foundry Local để kiểm thử và xác thực mô hình
- Dùng các công cụ kiểm thử Windows AI API để xác minh tích hợp
- Triển khai ghi nhật ký tùy chỉnh để giám sát hoạt động AI
- Tạo kiểm thử tự động để đảm bảo độ tin cậy của chức năng AI

## Chuẩn bị ứng dụng cho tương lai

### Các công nghệ mới nổi

**Phần cứng thế hệ tiếp theo**
- Thiết kế ứng dụng để tận dụng các khả năng NPU trong tương lai
- Lập kế hoạch cho kích thước và độ phức tạp mô hình tăng lên
- Triển khai kiến trúc thích ứng với phần cứng không ngừng phát triển
- Cân nhắc các thuật toán sẵn sàng cho điện toán lượng tử để đảm bảo khả năng tương thích trong tương lai

**Các khả năng AI nâng cao**
- Chuẩn bị tích hợp AI đa phương thức trên nhiều loại dữ liệu hơn
- Lập kế hoạch cho AI cộng tác theo thời gian thực giữa nhiều thiết bị
- Thiết kế để hỗ trợ khả năng học liên kết
- Cân nhắc kiến trúc trí tuệ kết hợp biên-đám mây

### Học hỏi và thích ứng liên tục

**Cập nhật mô hình**
- Triển khai cơ chế cập nhật mô hình liền mạch
- Thiết kế ứng dụng để thích ứng với các khả năng mô hình được cải thiện
- Lập kế hoạch đảm bảo tương thích ngược với các mô hình hiện có
- Triển khai thử nghiệm/A/B để đánh giá hiệu năng mô hình

**Phát triển tính năng**
- Thiết kế kiến trúc mô-đun có thể đáp ứng các khả năng AI mới
- Lập kế hoạch tích hợp các Windows AI API mới nổi
- Triển khai cờ tính năng để phát hành dần các khả năng
- Thiết kế giao diện người dùng thích ứng với các tính năng AI được nâng cao

## Kết luận

Phát triển AI biên trên Windows là sự hội tụ giữa các khả năng AI mạnh mẽ với nền tảng Windows vững chắc, an toàn và có khả năng mở rộng. Bằng cách làm chủ hệ sinh thái Windows AI Foundry, nhà phát triển có thể tạo ra các ứng dụng thông minh mang đến trải nghiệm người dùng xuất sắc, đồng thời duy trì các tiêu chuẩn cao nhất về quyền riêng tư, bảo mật và hiệu năng.

Sự kết hợp giữa Windows AI API, Foundry Local và Windows ML tạo nên nền tảng vượt trội để xây dựng thế hệ ứng dụng Windows thông minh tiếp theo. Khi AI tiếp tục phát triển, nền tảng Windows đảm bảo ứng dụng của bạn có thể mở rộng cùng các công nghệ mới nổi mà vẫn duy trì khả năng tương thích và hiệu năng trên hệ sinh thái phần cứng Windows đa dạng.

Dù bạn đang xây dựng ứng dụng cho người tiêu dùng, giải pháp doanh nghiệp hay công cụ chuyên biệt cho ngành, phát triển AI biên trên Windows giúp bạn tạo ra trải nghiệm thông minh, phản hồi nhanh và tích hợp sâu, khai thác toàn bộ tiềm năng của các thiết bị Windows hiện đại.

## Tài nguyên bổ sung

### Tài liệu và học tập
- [Tài liệu Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Tài liệu tham khảo Windows AI API](https://learn.microsoft.com/windows/ai/apis/)
- [Bắt đầu xây dựng ứng dụng bằng Windows AI API](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Bắt đầu với Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Tổng quan về Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Yêu cầu hệ thống Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Thiết lập môi trường phát triển Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Kho lưu trữ mẫu và mã nguồn
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Ví dụ suy luận ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Kho lưu trữ Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Công cụ phát triển
- [AI Toolkit cho Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Các mẫu Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Công cụ chuyển đổi mô hình](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Hỗ trợ kỹ thuật
- [Tài liệu Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Tài liệu ONNX Runtime](https://onnxruntime.ai/docs/)
- [Tài liệu Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Báo cáo sự cố - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Cộng đồng và hỗ trợ
- [Cộng đồng nhà phát triển Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Khóa đào tạo AI trên Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Hướng dẫn này được thiết kế để phát triển cùng hệ sinh thái Windows AI đang tiến bộ nhanh chóng. Các bản cập nhật thường xuyên giúp đảm bảo nội dung phù hợp với những khả năng mới nhất của nền tảng và các phương pháp phát triển tốt nhất.*

[08. Thực hành với Microsoft Foundry Local - Bộ công cụ dành cho nhà phát triển toàn diện](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->