# Chương 04: Chuyển đổi định dạng mô hình và lượng tử hóa - Tổng quan chương

Sự xuất hiện của EdgeAI đã khiến việc chuyển đổi định dạng mô hình và lượng tử hóa trở thành những công nghệ thiết yếu để triển khai các khả năng học máy tiên tiến trên các thiết bị có tài nguyên hạn chế. Chương toàn diện này cung cấp hướng dẫn đầy đủ về cách tìm hiểu, triển khai và tối ưu hóa mô hình cho các tình huống triển khai trên thiết bị biên.

## 📚 Cấu trúc chương và lộ trình học tập

Chương này được tổ chức thành bảy phần theo trình tự, mỗi phần xây dựng dựa trên phần trước để giúp bạn hiểu toàn diện về tối ưu hóa mô hình cho điện toán biên:

---

## [Phần 1: Nền tảng chuyển đổi định dạng mô hình và lượng tử hóa](./01.Introduce.md)

### 🎯 Tổng quan
Phần nền tảng này thiết lập khung lý thuyết cho việc tối ưu hóa mô hình trong môi trường điện toán biên, bao gồm các mức độ chính xác lượng tử hóa từ 1-bit đến 8-bit và những chiến lược chuyển đổi định dạng chủ chốt.

**Chủ đề chính:**
- Khung phân loại độ chính xác (độ chính xác cực thấp, thấp, trung bình)
- Ưu điểm và trường hợp sử dụng của định dạng GGUF và ONNX
- Lợi ích của lượng tử hóa đối với hiệu quả vận hành và tính linh hoạt khi triển khai
- So sánh điểm chuẩn hiệu năng và dung lượng bộ nhớ

**Kết quả học tập:**
- Hiểu các mức độ và phân loại lượng tử hóa
- Xác định các kỹ thuật chuyển đổi định dạng phù hợp
- Tìm hiểu các chiến lược tối ưu hóa nâng cao cho triển khai trên thiết bị biên

---

## [Phần 2: Hướng dẫn triển khai Llama.cpp](./02.Llamacpp.md)

### 🎯 Tổng quan
Hướng dẫn toàn diện về cách triển khai Llama.cpp, một framework C++ mạnh mẽ cho phép suy luận Mô hình Ngôn ngữ Lớn hiệu quả với thiết lập tối thiểu trên nhiều cấu hình phần cứng khác nhau.

**Chủ đề chính:**
- Cài đặt trên các nền tảng Windows, macOS và Linux
- Chuyển đổi định dạng GGUF và các mức lượng tử hóa khác nhau (Q2_K đến Q8_0)
- Tăng tốc phần cứng với CUDA, Metal, OpenCL và Vulkan
- Tích hợp Python và chiến lược triển khai trong môi trường sản xuất

**Kết quả học tập:**
- Thành thạo cài đặt đa nền tảng và biên dịch từ mã nguồn
- Triển khai các kỹ thuật lượng tử hóa và tối ưu hóa mô hình
- Triển khai mô hình ở chế độ máy chủ với tích hợp REST API

---

## [Phần 3: Bộ công cụ tối ưu hóa Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Tổng quan
Khám phá Microsoft Olive, bộ công cụ tối ưu hóa mô hình có nhận biết phần cứng với hơn 40 thành phần tối ưu hóa tích hợp, được thiết kế để triển khai mô hình cấp doanh nghiệp trên nhiều nền tảng phần cứng khác nhau.

**Chủ đề chính:**
- Các tính năng tự động tối ưu hóa với lượng tử hóa động và tĩnh
- Khả năng tối ưu có nhận biết phần cứng để triển khai trên CPU, GPU và NPU
- Hỗ trợ các mô hình phổ biến (Llama, Phi, Qwen, Gemma) ngay khi cài đặt
- Tích hợp doanh nghiệp với Azure ML và quy trình làm việc trong môi trường sản xuất

**Kết quả học tập:**
- Tận dụng tối ưu hóa tự động cho nhiều kiến trúc mô hình
- Triển khai chiến lược triển khai đa nền tảng
- Xây dựng quy trình tối ưu hóa sẵn sàng cho doanh nghiệp

---

## [Phần 4: Bộ công cụ tối ưu hóa OpenVINO](./04.openvino.md)

### 🎯 Tổng quan
Khám phá toàn diện bộ công cụ OpenVINO của Intel, một nền tảng mã nguồn mở để triển khai các giải pháp AI hiệu năng cao trên môi trường đám mây, tại chỗ và thiết bị biên, với Neural Network Compression Framework nâng cao (NNCF) .

**Chủ đề chính:**
- Triển khai đa nền tảng với khả năng tăng tốc phần cứng (CPU, GPU, VPU, bộ tăng tốc AI)
- Neural Network Compression Framework (NNCF) để lượng tử hóa và cắt tỉa nâng cao
- OpenVINO GenAI để tối ưu hóa và triển khai mô hình ngôn ngữ lớn
- Khả năng máy chủ mô hình cấp doanh nghiệp và chiến lược triển khai có thể mở rộng

**Kết quả học tập:**
- Thành thạo quy trình chuyển đổi và tối ưu hóa mô hình OpenVINO
- Triển khai các kỹ thuật lượng tử hóa nâng cao với NNCF
- Triển khai mô hình đã tối ưu trên nhiều nền tảng phần cứng với Model Server

---

## [Phần 5: Tìm hiểu sâu về framework Apple MLX](./05.AppleMLX.md)

### 🎯 Tổng quan
Nội dung toàn diện về Apple MLX, một framework mang tính đột phá được thiết kế riêng để học máy hiệu quả trên Apple Silicon, nhấn mạnh các khả năng của Mô hình Ngôn ngữ Lớn và triển khai cục bộ.

**Chủ đề chính:**
- Ưu điểm của kiến trúc bộ nhớ hợp nhất và Metal Performance Shaders
- Hỗ trợ các mô hình LLaMA, Mistral, Phi-3, Qwen và Code Llama
- Tinh chỉnh LoRA để tùy biến mô hình hiệu quả
- Tích hợp Hugging Face và hỗ trợ lượng tử hóa (4-bit và 8-bit)

**Kết quả học tập:**
- Thành thạo tối ưu hóa Apple Silicon để triển khai LLM
- Triển khai các kỹ thuật tinh chỉnh và tùy biến mô hình
- Xây dựng ứng dụng AI doanh nghiệp với các tính năng bảo mật nâng cao

---

## [Phần 6: Tổng hợp quy trình phát triển Edge AI](./06.workflow-synthesis.md)

### 🎯 Tổng quan
Tổng hợp toàn diện tất cả framework tối ưu hóa thành các quy trình thống nhất, ma trận quyết định và phương pháp tối ưu nhất để triển khai Edge AI sẵn sàng cho môi trường sản xuất trên nhiều nền tảng và trường hợp sử dụng, bao gồm môi trường di động, máy tính để bàn và đám mây.

**Chủ đề chính:**
- Kiến trúc quy trình thống nhất tích hợp nhiều framework tối ưu hóa
- Cây quyết định lựa chọn framework và phân tích đánh đổi hiệu năng
- Xác thực mức độ sẵn sàng cho môi trường sản xuất và chiến lược triển khai toàn diện
- Chiến lược đảm bảo khả năng thích ứng trong tương lai với phần cứng và kiến trúc mô hình mới

**Kết quả học tập:**
- Thành thạo cách lựa chọn framework có hệ thống dựa trên yêu cầu và ràng buộc
- Triển khai quy trình Edge AI cấp sản xuất với khả năng giám sát toàn diện
- Thiết kế quy trình linh hoạt, có thể phát triển cùng các công nghệ và yêu cầu mới

---

## [Phần 7: Bộ công cụ tối ưu hóa Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Tổng quan
Khám phá toàn diện Qualcomm QNN (Mạng nơ-ron Qualcomm), một framework suy luận AI thống nhất được thiết kế để khai thác kiến trúc điện toán không đồng nhất của Qualcomm, bao gồm NPU Hexagon, GPU Adreno và CPU Kryo, nhằm đạt hiệu năng và hiệu quả năng lượng tối đa trên thiết bị di động và thiết bị biên.

**Chủ đề chính:**
- Điện toán không đồng nhất với khả năng truy cập thống nhất vào NPU, GPU và CPU
- Tối ưu hóa có nhận biết phần cứng cho các nền tảng Snapdragon với khả năng phân phối khối lượng công việc thông minh
- Các kỹ thuật lượng tử hóa nâng cao (INT8, INT16, độ chính xác hỗn hợp) để triển khai trên thiết bị di động
- Suy luận tiết kiệm điện năng, được tối ưu cho thiết bị dùng pin và ứng dụng thời gian thực

**Kết quả học tập:**
- Thành thạo khả năng tăng tốc phần cứng Qualcomm để triển khai AI trên thiết bị di động
- Triển khai các chiến lược tối ưu hóa tiết kiệm điện năng cho điện toán biên
- Triển khai mô hình sẵn sàng cho môi trường sản xuất trên hệ sinh thái Qualcomm với hiệu năng tối ưu

---

## 🎯 Kết quả học tập của chương

Sau khi hoàn thành chương toàn diện này, người đọc sẽ đạt được:

### **Năng lực kỹ thuật**
- Hiểu sâu các mức độ lượng tử hóa và ứng dụng thực tiễn
- Kinh nghiệm thực hành với nhiều framework tối ưu hóa
- Kỹ năng triển khai trong môi trường sản xuất cho môi trường điện toán biên

### **Hiểu biết chiến lược**
- Khả năng lựa chọn phương thức tối ưu hóa có nhận biết phần cứng
- Đưa ra quyết định sáng suốt về các đánh đổi hiệu năng
- Chiến lược triển khai và giám sát sẵn sàng cho doanh nghiệp

### **Điểm chuẩn hiệu năng**

| Framework | Lượng tử hóa | Mức sử dụng bộ nhớ | Mức cải thiện tốc độ | Trường hợp sử dụng |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4GB | 2-3x | Triển khai đa nền tảng |
| Olive | INT4 | giảm 60-75% | 2-6x | Quy trình làm việc doanh nghiệp |
| OpenVINO | INT8/INT4 | giảm 50-75% | 2-5x | Tối ưu hóa phần cứng Intel |
| QNN | INT8/INT4 | giảm 50-80% | 5-15x | Di động Qualcomm/thiết bị biên |
| MLX | 4-bit | ~4GB | 2-4x | Tối ưu hóa Apple Silicon |

## 🚀 Các bước tiếp theo và ứng dụng nâng cao

- [Bài thực hành tùy chọn: Chạy mô hình ngôn ngữ đã lượng tử hóa trên NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Chạy mô hình GGUF đã lượng tử hóa trên CPU ARM64 bằng llama.cpp và thử một bài kiểm tra hiệu năng ONNX riêng
  với các thiết lập CPU và Neutron provider.

Chương này cung cấp nền tảng toàn diện cho:
- Phát triển mô hình tùy chỉnh cho các lĩnh vực cụ thể
- Nghiên cứu về tối ưu hóa AI biên
- Phát triển ứng dụng AI thương mại
- Triển khai AI biên quy mô lớn trong doanh nghiệp

Kiến thức từ bảy phần này cung cấp bộ công cụ toàn diện để định hướng trong bối cảnh tối ưu hóa và triển khai mô hình AI biên đang phát triển nhanh chóng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->