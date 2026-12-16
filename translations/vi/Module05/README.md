# Chương 05: SLMOps - Hướng dẫn toàn diện về vận hành mô hình ngôn ngữ nhỏ

## Tổng quan

SLMOps (Vận hành mô hình ngôn ngữ nhỏ) đại diện cho một phương pháp mang tính cách mạng trong triển khai AI, ưu tiên hiệu quả, tiết kiệm chi phí và khả năng điện toán biên. Hướng dẫn toàn diện này trình bày toàn bộ vòng đời vận hành SLM, từ việc tìm hiểu các khái niệm cơ bản đến triển khai sẵn sàng cho môi trường sản xuất.

---

## [Phần 1: Giới thiệu về SLMOps](./01.IntroduceSLMOps.md)

**Cách mạng hóa hoạt động AI ở biên**

Chương nền tảng này giới thiệu sự chuyển đổi mô hình từ hoạt động AI quy mô lớn truyền thống sang vận hành mô hình ngôn ngữ nhỏ (SLMOps). Bạn sẽ khám phá cách SLMOps giải quyết những thách thức then chốt khi triển khai AI trên quy mô lớn, đồng thời duy trì hiệu quả chi phí và tuân thủ quyền riêng tư.

**Bạn sẽ học được:**
- Sự xuất hiện và tầm quan trọng của SLMOps trong chiến lược AI hiện đại
- Cách SLM thu hẹp khoảng cách giữa hiệu năng và hiệu quả sử dụng tài nguyên
- Các nguyên tắc vận hành cốt lõi, bao gồm quản lý tài nguyên thông minh và kiến trúc ưu tiên quyền riêng tư
- Thách thức triển khai trong thực tế và giải pháp
- Tác động chiến lược đến doanh nghiệp và lợi thế cạnh tranh

**Điểm chính cần ghi nhớ:** SLMOps dân chủ hóa việc triển khai AI bằng cách giúp các tổ chức có hạ tầng kỹ thuật hạn chế tiếp cận được các năng lực xử lý ngôn ngữ tiên tiến, qua đó cho phép rút ngắn chu kỳ phát triển và dự đoán chi phí vận hành chính xác hơn.

---

## [Phần 2: Chưng cất mô hình - Từ lý thuyết đến thực hành](./02.SLMOps-Distillation.md)

**Tạo mô hình hiệu quả thông qua chuyển giao tri thức**

Chưng cất mô hình là kỹ thuật nền tảng để tạo ra các mô hình nhỏ hơn, hiệu quả hơn nhưng vẫn giữ được hiệu năng của các mô hình lớn hơn. Chương này cung cấp hướng dẫn toàn diện về cách triển khai quy trình chưng cất để chuyển giao tri thức từ các mô hình giáo viên lớn sang các mô hình học sinh gọn nhẹ.

**Bạn sẽ học được:**
- Các khái niệm nền tảng và lợi ích của chưng cất mô hình
- Quy trình chưng cất hai giai đoạn: tạo dữ liệu tổng hợp và huấn luyện mô hình học sinh
- Các chiến lược triển khai thực tiễn bằng những mô hình tiên tiến như DeepSeek V3 và Phi-4-mini
- Quy trình chưng cất trên Azure ML cùng các ví dụ thực hành
- Các phương pháp tốt nhất để tinh chỉnh siêu tham số và chiến lược đánh giá
- Các nghiên cứu tình huống thực tế cho thấy mức cải thiện đáng kể về chi phí và hiệu năng

**Điểm chính cần ghi nhớ:** Chưng cất mô hình giúp các tổ chức giảm 85% thời gian suy luận và giảm 95% nhu cầu bộ nhớ, đồng thời giữ lại 92% độ chính xác của mô hình ban đầu, nhờ đó có thể triển khai các năng lực AI tiên tiến trong thực tế.

---

## [Phần 3: Tinh chỉnh - Tùy chỉnh mô hình cho các tác vụ cụ thể](./03.SLMOps-Finetuing.md)

**Điều chỉnh mô hình được huấn luyện trước theo yêu cầu riêng của bạn**

Tinh chỉnh biến các mô hình đa dụng thành giải pháp chuyên biệt phù hợp với các trường hợp sử dụng và lĩnh vực cụ thể của bạn. Chương này trình bày mọi khía cạnh, từ điều chỉnh tham số cơ bản đến các kỹ thuật nâng cao như LoRA và QLoRA để tùy chỉnh mô hình hiệu quả.

**Bạn sẽ học được:**
- Tổng quan toàn diện về các phương pháp tinh chỉnh và ứng dụng của chúng
- Các loại tinh chỉnh khác nhau: tinh chỉnh toàn phần, tinh chỉnh tiết kiệm tham số (PEFT), và các phương pháp dành riêng cho tác vụ
- Triển khai thực hành bằng Microsoft Olive cùng các ví dụ cụ thể
- Các kỹ thuật nâng cao, bao gồm huấn luyện nhiều bộ điều hợp và tối ưu hóa siêu tham số
- Các phương pháp tốt nhất về chuẩn bị dữ liệu, cấu hình huấn luyện và quản lý tài nguyên
- Những thách thức thường gặp và giải pháp đã được chứng minh cho các dự án tinh chỉnh thành công

**Điểm chính cần ghi nhớ:** Tinh chỉnh bằng các công cụ như Microsoft Olive giúp các tổ chức điều chỉnh hiệu quả mô hình được huấn luyện trước theo nhu cầu cụ thể, đồng thời tối ưu hóa hiệu năng và các giới hạn về tài nguyên, qua đó giúp nhiều ứng dụng khác nhau tiếp cận được AI hiện đại nhất.

---

## [Phần 4: Triển khai - Đưa mô hình vào môi trường sản xuất](./04.SLMOps.Deployment.md)

**Đưa mô hình đã tinh chỉnh vào môi trường sản xuất với Foundry Local**

Chương cuối tập trung vào giai đoạn triển khai then chốt, trình bày việc chuyển đổi mô hình, lượng tử hóa và cấu hình môi trường sản xuất. Bạn sẽ học cách triển khai các mô hình đã tinh chỉnh và lượng tử hóa bằng Foundry Local để đạt hiệu năng và mức sử dụng tài nguyên tối ưu.

**Bạn sẽ học được:**
- Quy trình thiết lập môi trường và cài đặt công cụ đầy đủ
- Các kỹ thuật chuyển đổi và lượng tử hóa mô hình cho những kịch bản triển khai khác nhau
- Cấu hình triển khai Foundry Local với các tối ưu hóa riêng cho từng mô hình
- Phương pháp đo điểm chuẩn hiệu năng và xác thực chất lượng
- Khắc phục các sự cố triển khai thường gặp và chiến lược tối ưu hóa
- Các phương pháp tốt nhất về giám sát và bảo trì môi trường sản xuất

**Điểm chính cần ghi nhớ:** Cấu hình triển khai phù hợp cùng các kỹ thuật lượng tử hóa có thể giảm kích thước đến 75% mà vẫn duy trì chất lượng mô hình ở mức chấp nhận được, cho phép triển khai hiệu quả trong môi trường sản xuất trên nhiều cấu hình phần cứng khác nhau.

---

## Bắt đầu

Hướng dẫn này sẽ đưa bạn qua toàn bộ hành trình SLMOps, từ việc tìm hiểu các khái niệm nền tảng đến triển khai sẵn sàng cho môi trường sản xuất. Mỗi chương được xây dựng dựa trên chương trước, cung cấp cả kiến thức lý thuyết lẫn kỹ năng triển khai thực tiễn.

Dù bạn là nhà khoa học dữ liệu muốn tối ưu hóa việc triển khai mô hình, kỹ sư DevOps triển khai hoạt động AI hay lãnh đạo kỹ thuật đang đánh giá SLMOps cho tổ chức của mình, hướng dẫn toàn diện này đều cung cấp kiến thức và công cụ cần thiết để triển khai thành công hoạt động vận hành mô hình ngôn ngữ nhỏ.

**Sẵn sàng bắt đầu?** Hãy bắt đầu với Chương 1 để tìm hiểu các nguyên tắc nền tảng của SLMOps và xây dựng nền tảng cho những kỹ thuật triển khai nâng cao được trình bày trong các chương tiếp theo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->