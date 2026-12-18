# Chương 06: Hệ thống tác nhân SLM: Tổng quan toàn diện

Chương này giới thiệu các tác nhân AI và Mô hình Ngôn ngữ Nhỏ (SLM) qua ba bài học: khái niệm về tác nhân và một tích hợp cục bộ có tài liệu hướng dẫn, gọi hàm và Giao thức Ngữ cảnh Mô hình (MCP). Các ví dụ phân biệt mã Python có thể chạy với những so sánh mang tính khái niệm để bạn có thể đối chiếu từng API với tài liệu hiện hành.

## [Phần 1: Nền tảng về tác nhân AI và Mô hình Ngôn ngữ Nhỏ](./01.IntroduceAgent.md)

Phần đầu tiên giới thiệu các khái niệm về tác nhân, mô hình nhỏ và những đánh đổi khi triển khai trên thiết bị biên. Phần này bao gồm một ví dụ Python có tài liệu hướng dẫn, sử dụng Microsoft Agent Framework với Foundry Local. Các so sánh với những môi trường chạy khác chỉ mang tính khái niệm, không phải hướng dẫn cài đặt hay ví dụ API đã được xác minh.

### Các khái niệm chính được đề cập:
- **Khái niệm về tác nhân**: Cách mô hình, công cụ và ứng dụng phối hợp với nhau
- **Kiến thức nền tảng về SLM**: Kích thước và năng lực của mô hình cục bộ ảnh hưởng như thế nào đến yêu cầu thiết bị
- **Những đánh đổi khi triển khai trên thiết bị biên**: Các yếu tố cần cân nhắc về định dạng mô hình, phần cứng và suy luận cục bộ
- **Tích hợp có tài liệu hướng dẫn**: Ví dụ Python kết nối một tác nhân với Foundry Local

Bài học mô tả các cách tiếp cận môi trường chạy khác ở cấp độ khái niệm. Bài học không khẳng định rằng chỉ riêng xử lý cục bộ đã đảm bảo quyền riêng tư, bảo mật hoặc khả năng hoạt động ngoại tuyến.

## [Phần 2: Gọi hàm trong Mô hình Ngôn ngữ Nhỏ](./02.FunctionCalling.md)

Phần thứ hai đi sâu vào **khả năng gọi hàm**, cơ chế biến các mô hình ngôn ngữ tĩnh thành tác nhân AI năng động có thể tương tác với thế giới thực. Phần tìm hiểu chuyên sâu về kỹ thuật này bao quát toàn bộ quy trình, từ phát hiện ý định đến tích hợp phản hồi.

### Các lĩnh vực triển khai cốt lõi:
- **Quy trình có hệ thống**: Tìm hiểu chi tiết về tích hợp công cụ, định nghĩa hàm, phát hiện ý định, tạo đầu ra JSON và thực thi bên ngoài
- **Tích hợp Foundry Local**: Ví dụ Python sử dụng SDK hiện hành và định dạng yêu cầu gọi công cụ tương thích với OpenAI
- **Các mẫu hình khái niệm**: Ví dụ về công cụ tùy chỉnh, quy trình nhiều bước và xác thực ở phía ứng dụng
- **Các yếu tố cần cân nhắc trong môi trường sản xuất**: Giới hạn tốc độ, ghi nhật ký kiểm tra, biện pháp bảo mật và chiến lược tối ưu hóa hiệu năng

Bài học phân biệt ví dụ Foundry Local có thể chạy với các tích hợp mang tính khái niệm hoặc được lưu trữ bên ngoài, vốn cần thiết lập gói và dịch vụ hiện hành riêng.

## [Phần 3: Giao thức Ngữ cảnh Mô hình (MCP) tích hợp](./03.IntroduceMCP.md)

Phần cuối cùng giới thiệu **Giao thức Ngữ cảnh Mô hình (MCP)**, một tiêu chuẩn mở để kết nối các ứng dụng AI với công cụ và dữ liệu. Các ví dụ sử dụng SDK Python chính thức `mcp` phiên bản 2.3.0 và đề cập đến stdio cùng phương thức truyền tải Streamable HTTP hiện hành.

### Điểm nổi bật về tích hợp:
- **Kiến trúc giao thức**: Máy chủ chủ, máy khách, máy chủ và các công cụ, tài nguyên, lời nhắc mà chúng cung cấp
- **Luồng giao thức hiện hành**: Siêu dữ liệu khám phá, yêu cầu HTTP POST không trạng thái và phản hồi trong phạm vi yêu cầu
- **Phương thức truyền tải**: stdio cho các tiến trình con cục bộ và Streamable HTTP để truy cập qua mạng; luồng GET cũ là phương thức kế thừa
- **Bảo mật**: Xác thực Origin, ràng buộc cục bộ, xác thực danh tính, đầu ra công cụ không đáng tin cậy và sandbox

MCP không phụ thuộc vào kích thước hay nhà cung cấp mô hình. Việc kết nối một máy chủ không tự động khiến các công cụ của máy chủ đó trở nên an toàn; ứng dụng máy chủ phải xác thực đầu ra và kiểm soát quyền.

## Ý nghĩa chiến lược

Kết hợp lại, ba phần này xây dựng kiến thức từ nền tảng về tác nhân, qua gọi hàm, đến khả năng tương tác MCP:

- **Lựa chọn mô hình** cân bằng chất lượng thực hiện tác vụ với các giới hạn của thiết bị
- **Công cụ do ứng dụng kiểm soát** có thể mở rộng năng lực của mô hình
- **MCP** cung cấp một giao thức chung để kết nối máy khách và máy chủ
- **Các biện pháp kiểm soát bảo mật** vẫn thuộc trách nhiệm của ứng dụng và máy chủ

Các bài học sử dụng tích hợp cục bộ có tài liệu hướng dẫn khi có thể, đồng thời ghi rõ các mẫu mã chưa được xác minh chỉ mang tính khái niệm. Hãy xác nhận phiên bản gói, năng lực mô hình và hành vi bảo mật trước khi điều chỉnh ví dụ cho ứng dụng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->