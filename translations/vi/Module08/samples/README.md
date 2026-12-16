# Mẫu Module 08: Hướng dẫn phát triển Foundry Local

## Tổng quan

Bộ sưu tập toàn diện này trình bày cả hai phương pháp **Foundry Local SDK** và **Lệnh Shell** để xây dựng các ứng dụng AI sẵn sàng cho môi trường sản xuất. Mỗi mẫu minh họa các khía cạnh khác nhau của quá trình phát triển AI biên, từ tích hợp REST cơ bản đến các hệ thống đa tác tử nâng cao.

Các ví dụ Python sử dụng Foundry Local Python SDK 2.5.0. Chúng khởi tạo
`FoundryLocalManager`, tải xuống tường minh/mô hình trong catalog, khởi động
dịch vụ HTTP tùy chọn và sử dụng `manager.urls[0]` cho các yêu cầu tương thích với OpenAI.
Các ứng dụng khách bên ngoài có thể sử dụng điểm cuối do `foundry server status`.

## Phương pháp phát triển: SDK và lệnh Shell

### Sử dụng Foundry Local SDK khi:

- **Kiểm soát theo chương trình**: Bạn cần toàn quyền kiểm soát vòng đời tác tử, quy trình đánh giá hoặc triển khai
- **Công cụ tùy chỉnh**: Xây dựng quy trình tự động hóa xoay quanh Foundry Local (CI/tích hợp CD, điều phối đa tác tử)
- **Quyền truy cập chi tiết**: Cần siêu dữ liệu tác tử chi tiết, quản lý phiên bản hoặc kiểm soát trình chạy đánh giá
- **Tích hợp Python**: Làm việc trong môi trường chủ yếu sử dụng Python hoặc nhúng logic Foundry vào các ứng dụng rộng hơn
- **Quy trình doanh nghiệp**: Triển khai quy trình mô-đun và đường ống đánh giá có thể tái tạo, phù hợp với kiến trúc tham chiếu của Microsoft

### Sử dụng lệnh Shell khi:

- **Kiểm thử nhanh**: Thực hiện kiểm thử nhanh tại máy cục bộ, khởi chạy tác tử thủ công hoặc xác minh thiết lập
- **CLI đơn giản**: Cần các thao tác CLI đơn giản để khởi động/và dừng tác tử, kiểm tra nhật ký hoặc thực hiện đánh giá cơ bản
- **Tự động hóa gọn nhẹ**: Viết tập lệnh tự động hóa đơn giản mà không cần tích hợp SDK đầy đủ
- **Lặp lại nhanh**: Các chu kỳ gỡ lỗi và phát triển, đặc biệt trong môi trường hạn chế hoặc khi triển khai ở cấp nhóm tài nguyên
- **Thiết lập và xác thực**: Cấu hình môi trường ban đầu và các tác vụ xác minh nhanh

## Các phương pháp hay nhất và quy trình làm việc được đề xuất

Dựa trên các nguyên tắc quản lý vòng đời tác tử, theo dõi phần phụ thuộc và khả năng tái tạo với quyền tối thiểu:

### Giai đoạn 1: Nền tảng và thiết lập
1. **Bắt đầu với lệnh Shell** để thiết lập ban đầu và xác thực nhanh
2. **Xác minh môi trường** bằng công cụ CLI và triển khai mô hình cơ bản
3. **Kiểm tra kết nối** bằng các lệnh gọi REST đơn giản và kiểm tra tình trạng hoạt động

### Giai đoạn 2: Phát triển và tích hợp
1. **Chuyển sang SDK** để xây dựng quy trình có khả năng mở rộng và truy vết
2. **Triển khai kiểm soát theo chương trình** cho các tương tác tác tử phức tạp
3. **Xây dựng công cụ tùy chỉnh** cho các mẫu sẵn sàng chia sẻ với cộng đồng và tích hợp Azure OpenAI

### Giai đoạn 3: Sản xuất và mở rộng quy mô
1. **Phương pháp kết hợp** kết hợp CLI cho hoạt động vận hành và SDK cho logic ứng dụng
2. **Tích hợp doanh nghiệp** với các quy trình giám sát, ghi nhật ký và triển khai
3. **Đóng góp cho cộng đồng** thông qua các mẫu có thể tái sử dụng và phương pháp hay nhất

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->