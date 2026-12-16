# Chương 07: Các mẫu EdgeAI

Edge AI là sự hội tụ giữa trí tuệ nhân tạo và điện toán biên, cho phép xử lý thông minh trực tiếp trên thiết bị mà không cần kết nối với đám mây. Chương này khám phá năm cách triển khai EdgeAI khác nhau trên nhiều nền tảng và framework, cho thấy tính linh hoạt và sức mạnh của việc chạy các mô hình AI ở biên.

## 1. EdgeAI trên NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano đánh dấu bước đột phá trong lĩnh vực điện toán AI biên dễ tiếp cận, mang lại hiệu năng AI lên đến 67 TOPS trong một thiết bị nhỏ gọn có kích thước bằng thẻ tín dụng. Nền tảng AI biên mạnh mẽ này giúp mọi người dễ dàng tiếp cận việc phát triển AI tạo sinh, từ người đam mê, sinh viên đến nhà phát triển chuyên nghiệp.

### Các tính năng chính
- Mang lại hiệu năng AI lên đến 67 TOPS — cải thiện 1,7 lần so với thế hệ trước
- 1024 lõi CUDA và tối đa 32 lõi Tensor để xử lý AI
- CPU Arm Cortex-A78AE v8.2 64-bit 6 lõi với tần số tối đa 1,5 GHz
- Có giá chỉ $249, mang đến cho nhà phát triển, sinh viên và những người sáng tạo nền tảng có giá phải chăng và dễ tiếp cận nhất

### Ứng dụng
Jetson Orin Nano nổi bật trong việc chạy các mô hình AI tạo sinh hiện đại, bao gồm vision transformer, mô hình ngôn ngữ lớn và mô hình ngôn ngữ-thị giác. Thiết bị được thiết kế chuyên biệt cho các trường hợp sử dụng GenAI, và giờ đây bạn có thể chạy nhiều LLM trên một thiết bị cầm vừa lòng bàn tay. Các trường hợp sử dụng phổ biến bao gồm robot ứng dụng AI, máy bay không người lái thông minh, camera thông minh và thiết bị biên tự hành.

**Tìm hiểu thêm**: [Siêu máy tính Jetson Orin Nano của NVIDIA: Bước tiến lớn tiếp theo trong EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI trong ứng dụng di động với .NET MAUI và ONNX Runtime GenAI

Giải pháp này minh họa cách tích hợp AI tạo sinh và mô hình ngôn ngữ lớn (LLM) vào các ứng dụng di động đa nền tảng bằng .NET MAUI (Giao diện ứng dụng đa nền tảng) và ONNX Runtime GenAI. Cách tiếp cận này cho phép các nhà phát triển .NET xây dựng những ứng dụng di động tinh vi có hỗ trợ AI, chạy nguyên bản trên thiết bị Android và iOS.

### Các tính năng chính
- Được xây dựng trên framework .NET MAUI, cung cấp một cơ sở mã duy nhất cho ứng dụng Android và iOS
- Tích hợp ONNX Runtime GenAI cho phép chạy trực tiếp các mô hình AI tạo sinh trên thiết bị di động
- Hỗ trợ nhiều bộ tăng tốc phần cứng được tối ưu cho thiết bị di động, bao gồm CPU, GPU và bộ xử lý AI di động chuyên dụng
- Các tối ưu hóa dành riêng cho nền tảng như CoreML trên iOS và NNAPI trên Android thông qua ONNX Runtime
- Triển khai toàn bộ quy trình AI tạo sinh, bao gồm tiền xử lý và hậu xử lý, suy luận, xử lý logits, tìm kiếm và lấy mẫu, cùng quản lý bộ nhớ đệm KV

### Lợi ích khi phát triển
Cách tiếp cận .NET MAUI cho phép nhà phát triển tận dụng các kỹ năng C# và .NET hiện có khi xây dựng các ứng dụng AI đa nền tảng. Framework ONNX Runtime GenAI hỗ trợ nhiều kiến trúc mô hình, bao gồm Llama, Mistral, Phi, Gemma và nhiều mô hình khác. Các kernel ARM64 được tối ưu hóa giúp tăng tốc phép nhân ma trận lượng tử hóa INT4, đảm bảo hiệu năng hiệu quả trên phần cứng di động mà vẫn duy trì trải nghiệm phát triển .NET quen thuộc.

### Trường hợp sử dụng
Giải pháp này lý tưởng cho các nhà phát triển muốn xây dựng ứng dụng di động ứng dụng AI bằng công nghệ .NET, bao gồm chatbot thông minh, ứng dụng nhận dạng hình ảnh, công cụ dịch ngôn ngữ và hệ thống đề xuất cá nhân hóa. Các ứng dụng này chạy hoàn toàn trên thiết bị để tăng cường quyền riêng tư và khả năng hoạt động ngoại tuyến.

**Tìm hiểu thêm**: [Ví dụ về .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI trên Azure với Small Language Models Engine

Giải pháp EdgeAI dựa trên Azure của Microsoft tập trung vào việc triển khai hiệu quả các mô hình ngôn ngữ nhỏ (SLM) trong môi trường lai giữa đám mây và biên. Cách tiếp cận này thu hẹp khoảng cách giữa các dịch vụ AI quy mô đám mây và yêu cầu triển khai ở biên.

### Ưu điểm kiến trúc
- Tích hợp liền mạch với các dịch vụ Azure AI
- Chạy SLM/LLM và mô hình đa phương thức trên thiết bị cũng như trên đám mây bằng ONNX Runtime
- Được tối ưu cho triển khai quy mô doanh nghiệp
- Hỗ trợ cập nhật và quản lý mô hình liên tục

### Trường hợp sử dụng
Giải pháp EdgeAI trên Azure nổi bật trong các tình huống cần triển khai AI cấp doanh nghiệp với khả năng quản lý trên đám mây. Các trường hợp này bao gồm xử lý tài liệu thông minh, phân tích thời gian thực và quy trình AI lai tận dụng cả tài nguyên điện toán đám mây lẫn điện toán biên.

**Tìm hiểu thêm**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI với Windows ML](./windowdeveloper.md)

Windows ML là runtime tiên tiến của Microsoft, được tối ưu để suy luận mô hình hiệu năng cao ngay trên thiết bị và đơn giản hóa việc triển khai; đây cũng là nền tảng của Windows AI Foundry. Nền tảng này cho phép nhà phát triển tạo các ứng dụng Windows có hỗ trợ AI, tận dụng toàn bộ dải phần cứng PC.

### Khả năng của nền tảng
- Hoạt động trên mọi PC chạy Windows 11 phiên bản 24H2 (bản dựng 26100) trở lên
- Hoạt động trên mọi phần cứng PC x64 và ARM64, kể cả PC không có NPU hoặc GPU
- Cho phép nhà phát triển sử dụng mô hình của riêng mình và triển khai hiệu quả trên hệ sinh thái đối tác silicon, bao gồm AMD, Intel, NVIDIA và Qualcomm, với CPU, GPU và NPU
- Nhờ tận dụng các API hạ tầng, nhà phát triển không còn cần tạo nhiều bản dựng ứng dụng để nhắm đến các loại silicon khác nhau

### Lợi ích dành cho nhà phát triển
Windows ML trừu tượng hóa phần cứng và các nhà cung cấp thực thi để bạn có thể tập trung viết mã. Ngoài ra, Windows ML tự động cập nhật để hỗ trợ các NPU, GPU và CPU mới nhất khi chúng được phát hành. Nền tảng này cung cấp một framework thống nhất để phát triển AI trên hệ sinh thái phần cứng Windows đa dạng.

**Tìm hiểu thêm**: 
- [Tổng quan về Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Hướng dẫn phát triển EdgeAI trên Windows](./windowdeveloper.md) - Hướng dẫn toàn diện về phát triển Windows Edge AI

## [5. EdgeAI với ứng dụng Foundry Local](./foundrylocal.md)

Foundry Local cho phép nhà phát triển Windows và Mac xây dựng các ứng dụng Tạo sinh tăng cường bằng truy xuất (RAG) bằng tài nguyên cục bộ trong .NET, kết hợp mô hình ngôn ngữ cục bộ với khả năng tìm kiếm ngữ nghĩa. Cách tiếp cận này cung cấp các giải pháp AI ưu tiên quyền riêng tư, hoạt động hoàn toàn trên hạ tầng cục bộ.

### Kiến trúc kỹ thuật
- Kết hợp mô hình ngôn ngữ Phi, Local Embeddings và Semantic Kernel để tạo một kịch bản RAG
- Sử dụng embedding làm các vectơ (mảng) các giá trị dấu phẩy động biểu thị nội dung và ý nghĩa ngữ nghĩa của nội dung đó
- Semantic Kernel đóng vai trò là bộ điều phối chính, tích hợp Phi và Smart Components để tạo quy trình RAG liền mạch
- Hỗ trợ cơ sở dữ liệu vectơ cục bộ, bao gồm SQLite và Qdrant

### Lợi ích khi triển khai
RAG, hay Tạo sinh tăng cường bằng truy xuất, chỉ là cách nói hoa mỹ cho việc “tra cứu một số thông tin rồi đưa chúng vào lời nhắc”. Cách triển khai cục bộ này đảm bảo quyền riêng tư dữ liệu đồng thời tạo ra các câu trả lời thông minh dựa trên cơ sở tri thức tùy chỉnh. Cách tiếp cận này đặc biệt hữu ích trong các tình huống doanh nghiệp cần bảo đảm chủ quyền dữ liệu và khả năng hoạt động ngoại tuyến.

**Tìm hiểu thêm**: 
- [Foundry Local](./foundrylocal.md)
- [Các mẫu RAG của Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Foundry Local trên Windows

Microsoft Foundry Local cung cấp máy chủ REST tương thích với OpenAI, sử dụng ONNX Runtime để chạy mô hình cục bộ trên Windows. Dưới đây là bản tóm tắt nhanh đã được xác thực; xem tài liệu chính thức để biết đầy đủ chi tiết.

- Bắt đầu: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Kiến trúc: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Tham chiếu CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Hướng dẫn Windows đầy đủ trong repo này: [foundrylocal.md](./foundrylocal.md)

Cài đặt hoặc nâng cấp trên Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Khám phá các danh mục CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Chạy một mô hình và khám phá endpoint động:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Trong ví dụ Windows Foundry Local v2.5.0, `qwen3-0.6b` là bí danh CLI. Tính khả dụng của mô hình và biến thể có thể phụ thuộc vào thiết bị đích; xem [hướng dẫn Foundry Local](./foundrylocal.md) để biết chi tiết về danh mục.

Kiểm tra REST nhanh để liệt kê mô hình (thay PORT bằng giá trị từ status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Mẹo:
- Tích hợp SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Sử dụng mô hình của riêng bạn (biên dịch): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Tài nguyên phát triển Windows EdgeAI

Dành cho các nhà phát triển nhắm mục tiêu cụ thể đến nền tảng Windows, chúng tôi đã tạo một hướng dẫn toàn diện bao quát toàn bộ hệ sinh thái Windows EdgeAI. Tài nguyên này cung cấp thông tin chi tiết về Windows AI Foundry, bao gồm API, công cụ và các phương pháp hay nhất để phát triển EdgeAI trên Windows.

### Nền tảng Windows AI Foundry
Nền tảng Windows AI Foundry cung cấp bộ công cụ và API toàn diện được thiết kế riêng cho việc phát triển Edge AI trên thiết bị Windows. Nền tảng này bao gồm hỗ trợ chuyên biệt cho phần cứng tăng tốc bằng NPU, tích hợp Windows ML và các kỹ thuật tối ưu hóa dành riêng cho nền tảng.

**Hướng dẫn toàn diện**: [Hướng dẫn phát triển EdgeAI trên Windows](./windowdeveloper.md)

Hướng dẫn này bao gồm:
- Tổng quan về nền tảng Windows AI Foundry và các thành phần
- API Phi Silica để suy luận hiệu quả trên phần cứng NPU
- API Thị giác máy tính để xử lý hình ảnh và OCR
- Tích hợp và tối ưu hóa runtime Windows ML
- Foundry Local CLI để phát triển và kiểm thử cục bộ
- Chiến lược tối ưu hóa phần cứng cho thiết bị Windows
- Ví dụ triển khai thực tế và các phương pháp hay nhất

### [AI Toolkit để phát triển Edge AI](./aitoolkit.md)
Đối với các nhà phát triển sử dụng Visual Studio Code, tiện ích mở rộng AI Toolkit cung cấp môi trường phát triển toàn diện dành riêng cho việc xây dựng, kiểm thử và triển khai ứng dụng Edge AI. Bộ công cụ này đơn giản hóa toàn bộ quy trình phát triển Edge AI ngay trong VS Code.

**Hướng dẫn phát triển**: [AI Toolkit để phát triển Edge AI](./aitoolkit.md)

Hướng dẫn AI Toolkit bao gồm:
- Khám phá và lựa chọn mô hình để triển khai ở biên
- Quy trình kiểm thử và tối ưu hóa cục bộ
- Tích hợp ONNX và Ollama cho các mô hình biên
- Kỹ thuật chuyển đổi và lượng tử hóa mô hình
- Phát triển tác tử cho các tình huống biên
- Đánh giá và giám sát hiệu năng
- Chuẩn bị triển khai và các phương pháp hay nhất

## Kết luận

Năm cách triển khai EdgeAI này cho thấy các giải pháp AI biên hiện nay đã trưởng thành và đa dạng đến mức nào. Từ các thiết bị biên tăng tốc bằng phần cứng như Jetson Orin Nano đến các framework phần mềm như ONNX Runtime GenAI và Windows ML, nhà phát triển có nhiều lựa chọn chưa từng có để triển khai ứng dụng thông minh ở biên. 

Điểm chung của tất cả các nền tảng này là giúp mọi người dễ dàng tiếp cận các năng lực AI, đưa công nghệ học máy tinh vi đến với nhà phát triển ở nhiều cấp độ kỹ năng và trong nhiều trường hợp sử dụng khác nhau. Dù xây dựng ứng dụng di động, phần mềm máy tính để bàn hay hệ thống nhúng, các giải pháp EdgeAI này đều cung cấp nền tảng cho thế hệ ứng dụng thông minh tiếp theo, hoạt động hiệu quả và riêng tư ở biên.

Mỗi nền tảng có những ưu điểm riêng: Jetson Orin Nano dành cho điện toán biên tăng tốc bằng phần cứng, ONNX Runtime GenAI dành cho phát triển di động đa nền tảng, Azure EdgeAI dành cho tích hợp đám mây-biên cấp doanh nghiệp, Windows ML dành cho ứng dụng gốc Windows và Foundry Local dành cho triển khai RAG chú trọng quyền riêng tư. Kết hợp lại, chúng tạo thành một hệ sinh thái toàn diện để phát triển EdgeAI.

[Tiếp theo: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->