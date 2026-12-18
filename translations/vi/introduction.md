# Giới thiệu về Edge AI cho người mới bắt đầu

![Giới thiệu về Edge AI](../../translated_images/vi/cover.eb18d1b9605d754b.webp)

Chào mừng bạn bắt đầu hành trình khám phá **Trí tuệ nhân tạo biên** – một phương pháp mang tính cách mạng, đưa sức mạnh của AI trực tiếp đến nơi dữ liệu được tạo ra và các quyết định cần được đưa ra. Phần giới thiệu này sẽ đặt nền tảng giúp bạn hiểu vì sao Edge AI là tương lai của điện toán thông minh và cách làm chủ việc triển khai công nghệ này.

## Edge AI là gì?

Edge AI đánh dấu sự chuyển đổi căn bản từ xử lý AI truyền thống dựa trên đám mây sang **trí tuệ cục bộ, ngay trên thiết bị**. Thay vì gửi dữ liệu đến các máy chủ ở xa, Edge AI xử lý thông tin trực tiếp trên các thiết bị biên – điện thoại thông minh, cảm biến IoT, thiết bị công nghiệp, xe tự hành và hệ thống nhúng.

### Mô hình Edge AI

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Khi một ứng dụng thực hiện suy luận cục bộ thay vì gọi dịch vụ đám mây, ứng dụng có thể tránh được độ trễ của một lượt truyền dữ liệu qua mạng:
- **Độ trễ thấp hơn** khi mô hình và dữ liệu cần thiết có sẵn tại chỗ; thời gian phản hồi thực tế còn tùy thuộc vào thiết bị và khối lượng công việc
- **Kiểm soát dữ liệu tốt hơn** vì ứng dụng có thể xử lý dữ liệu cục bộ thay vì gửi đến dịch vụ đám mây
- **Hoạt động ngoại tuyến** khi ứng dụng, mô hình và các thành phần phụ thuộc không cần kết nối mạng
- **Truyền ít dữ liệu hơn** và có thể giảm mức sử dụng tài nguyên điện toán đám mây, nhưng cần cân nhắc chi phí phần cứng cục bộ, năng lượng và bảo trì

## Vì sao Edge AI quan trọng vào thời điểm này

### Sự hội tụ hoàn hảo của đổi mới

Ba xu hướng công nghệ đã hội tụ, khiến Edge AI không chỉ khả thi mà còn thiết yếu:

1. **Cuộc cách mạng phần cứng**: Các chipset hiện đại (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) giờ đây tích hợp khả năng tăng tốc AI trong các gói sản phẩm nhỏ gọn, tiết kiệm điện
2. **Tối ưu hóa mô hình**: Mô hình ngôn ngữ nhỏ (SLM) có thể giảm yêu cầu triển khai, nhưng chất lượng và mức sử dụng tài nguyên tùy thuộc vào mô hình, tác vụ, phần cứng và phương pháp tối ưu hóa
3. **Nhu cầu thực tế**: Các ngành cần AI tức thời, riêng tư và đáng tin cậy mà các giải pháp đám mây không thể đáp ứng

### Các động lực kinh doanh then chốt

**Quyền riêng tư và tuân thủ**
- Y tế: Bảo vệ thông tin bệnh nhân và tuân thủ các yêu cầu áp dụng cho tổ chức và hoạt động triển khai
- Tài chính: Áp dụng các yêu cầu về quản trị và lưu trú dữ liệu cho quá trình xử lý giao dịch
- Sản xuất: Bảo vệ dữ liệu vận hành và dữ liệu độc quyền khỏi truy cập trái phép

**Yêu cầu về hiệu năng**
- Xe tự hành: Đưa ra quyết định quan trọng đối với tính mạng chỉ trong vài mili giây
- Tự động hóa công nghiệp: Kiểm soát chất lượng và giám sát an toàn theo thời gian thực
- Trò chơi điện tử và AR/VR: Trải nghiệm nhập vai đòi hỏi độ trễ không thể nhận biết

**Hiệu quả kinh tế**
- Viễn thông: Xử lý cục bộ hàng triệu kết quả đọc từ cảm biến IoT
- Bán lẻ: Phân tích tại cửa hàng mà không tốn chi phí băng thông khổng lồ
- Thành phố thông minh: Trí tuệ phân tán trên hàng nghìn thiết bị

## Các ngành được Edge AI chuyển đổi

### 🏭 **Sản xuất và Công nghiệp 4.0**
- **Bảo trì dự đoán**: Các mô hình AI trên thiết bị công nghiệp dự đoán sự cố trước khi chúng xảy ra
- **Kiểm soát chất lượng**: Phát hiện lỗi theo thời gian thực trên dây chuyền sản xuất
- **Giám sát an toàn**: Phát hiện và ứng phó nguy cơ tức thời
- **Chuỗi cung ứng**: Quản lý hàng tồn kho thông minh tại mọi mắt xích

**Ví dụ ứng dụng**: Một mô hình cục bộ có thể phân tích dữ liệu cảm biến thiết bị và giúp phát hiện các dấu hiệu để nhóm bảo trì kiểm tra.

### 🏥 **Y tế và thiết bị y tế**
- **Chẩn đoán hình ảnh**: Phân tích X-quang và MRI bằng AI ngay tại điểm chăm sóc
- **Theo dõi bệnh nhân**: Đánh giá sức khỏe liên tục thông qua thiết bị đeo
- **Hỗ trợ phẫu thuật**: Hướng dẫn theo thời gian thực trong quá trình thực hiện thủ thuật
- **Khám phá thuốc**: Xử lý cục bộ các mô phỏng phân tử

**Ví dụ ứng dụng**: Quy trình chẩn đoán hình ảnh có thể chạy mô hình gần thiết bị để giúp ưu tiên hình ảnh cần được đánh giá lâm sàng. Mọi ứng dụng lâm sàng đều cần được thẩm định và giám sát phù hợp.

### 🚗 **Hệ thống tự hành và giao thông vận tải**
- **Xe tự lái**: Đưa ra quyết định trong tích tắc để điều hướng và đảm bảo an toàn
- **Quản lý giao thông**: Điều khiển giao lộ thông minh và tối ưu hóa lưu lượng
- **Hoạt động đội xe**: Tối ưu hóa lộ trình và giám sát tình trạng phương tiện theo thời gian thực
- **Hậu cần**: Robot kho hàng và hệ thống giao hàng tự hành

**Ví dụ ứng dụng**: Một phương tiện có thể xử lý dữ liệu cảm biến cục bộ để hỗ trợ tính năng điều hướng và hỗ trợ người lái. Các hệ thống trọng yếu về an toàn cần được thẩm định nghiêm ngặt.

### 🏙️ **Thành phố và cơ sở hạ tầng thông minh**
- **An toàn công cộng**: Phát hiện mối đe dọa và ứng phó khẩn cấp theo thời gian thực
- **Quản lý năng lượng**: Tối ưu hóa lưới điện thông minh và tích hợp năng lượng tái tạo
- **Giám sát môi trường**: Theo dõi chất lượng không khí, ô nhiễm tiếng ồn và khí hậu
- **Quy hoạch đô thị**: Phân tích lưu lượng giao thông và tối ưu hóa cơ sở hạ tầng

**Ví dụ ứng dụng**: Một hệ thống giao thông có thể xử lý dữ liệu camera hoặc cảm biến cục bộ và chỉ chia sẻ thông tin cần thiết cho việc quản lý giao thông.

### 📱 **Công nghệ tiêu dùng và thiết bị di động**
- **AI trên điện thoại thông minh**: Nâng cao chất lượng ảnh, trợ lý giọng nói và cá nhân hóa
- **Nhà thông minh**: Hệ thống tự động hóa và bảo mật thông minh
- **Thiết bị đeo**: Theo dõi sức khỏe và tối ưu hóa thể chất
- **Trò chơi điện tử**: Nâng cao đồ họa và tối ưu hóa lối chơi theo thời gian thực

**Ví dụ ứng dụng**: Điện thoại và PC có thể chạy mô hình hình ảnh và ngôn ngữ cục bộ để cung cấp các tính năng như cải thiện hình ảnh hoặc dịch thuật.

## Mô hình ngôn ngữ nhỏ: Động lực của Edge AI

### Mô hình ngôn ngữ nhỏ là gì (SLM)?

Mô hình ngôn ngữ nhỏ (SLM) là các mô hình ngôn ngữ được thiết kế hoặc điều chỉnh để sử dụng ít tài nguyên hơn nhiều mô hình ngôn ngữ lớn. Kích thước và năng lực khác nhau tùy theo mô hình:

- **Phi-4**: Một thành viên trong dòng mô hình 14B tham số, được thiết kế cho các tác vụ suy luận và ngôn ngữ
- **Gemma 3**: Dòng mô hình của Google, với kích thước và năng lực khác nhau tùy từng phiên bản
- **Mistral**: Một dòng mô hình ngôn ngữ; hãy kiểm tra giấy phép và yêu cầu triển khai của mô hình được chọn
- **Qwen**: Dòng mô hình đa ngôn ngữ với năng lực và giấy phép khác nhau tùy phiên bản

### Ưu thế của SLM

| Đặc tính | Mô hình ngôn ngữ lớn | Mô hình ngôn ngữ nhỏ |
|------------|----------------------|----------------------|
| **Kích thước** | Thường lớn, nhưng thay đổi tùy mô hình | Thường nhỏ hơn, nhưng thay đổi tùy mô hình |
| **Bộ nhớ** | Tùy thuộc vào mô hình, ngữ cảnh và cấu hình phục vụ | Tùy thuộc vào mô hình, lượng tử hóa, ngữ cảnh và môi trường chạy |
| **Tốc độ suy luận** | Đo lường theo mô hình và khối lượng công việc | Đo lường trên thiết bị đích và với khối lượng công việc thực tế |
| **Triển khai** | Thường được lưu trữ trên máy chủ | Có thể chạy trên PC, điện thoại hoặc thiết bị nhúng đáp ứng các yêu cầu của mô hình |
| **Chi phí** | Có thể bao gồm chi phí lưu trữ và sử dụng định kỳ | Tránh được một số chi phí suy luận trên đám mây nhưng vẫn sử dụng phần cứng và năng lượng tại chỗ |
| **Quyền riêng tư** | Cách xử lý dữ liệu tùy thuộc vào dịch vụ và cấu hình | Xử lý cục bộ có thể giữ dữ liệu trên thiết bị nếu ứng dụng được cấu hình như vậy |

### Kiểm chứng hiệu năng thực tế

SLM có thể thực hiện các tác vụ hữu ích trên phần cứng hạn chế, nhưng không có một chỉ số hiệu năng duy nhất áp dụng cho mọi mô hình và tác vụ. Hãy so sánh các lựa chọn bằng những câu lệnh đại diện và đo độ trễ, chất lượng cũng như mức sử dụng tài nguyên trên phần cứng dự định triển khai.

Tùy thuộc vào mô hình và môi trường chạy, ứng dụng SLM có thể hỗ trợ hội thoại, trợ giúp lập trình, dịch thuật và tóm tắt tài liệu.

## Mục tiêu học tập

Sau khi hoàn thành khóa học EdgeAI cho người mới bắt đầu này, bạn sẽ có thể:

### 🎯 **Kiến thức nền tảng**
- Hiểu các động lực kỹ thuật và kinh doanh thúc đẩy việc ứng dụng Edge AI
- So sánh kiến trúc AI biên với AI đám mây và các trường hợp sử dụng phù hợp cho từng loại
- Nhận diện đặc điểm và năng lực của các dòng SLM khác nhau
- Phân tích yêu cầu phần cứng để triển khai AI biên

### 🛠️ **Kỹ năng kỹ thuật**
- Triển khai SLM trên nhiều nền tảng (Windows, thiết bị di động, hệ thống nhúng, môi trường kết hợp biên–đám mây)
- Tối ưu hóa mô hình cho các giới hạn của thiết bị biên bằng lượng tử hóa, cắt tỉa và nén
- Triển khai ứng dụng Edge AI sẵn sàng cho môi trường sản xuất, có giám sát và khả năng mở rộng
- Xây dựng hệ thống đa tác tử và khung gọi hàm cho các quy trình phức tạp

### 🏗️ **Triển khai thực tiễn**
- Tạo ứng dụng trò chuyện có khả năng chuyển đổi mô hình cục bộ và quản lý hội thoại
- Phát triển RAG (Sinh tăng cường truy xuất) với khả năng xử lý tài liệu cục bộ
- Xây dựng bộ định tuyến mô hình có khả năng chọn thông minh giữa các mô hình AI chuyên biệt
- Thiết kế khung API hỗ trợ truyền dữ liệu liên tục, giám sát tình trạng và xử lý lỗi

### 🚀 **Triển khai trong môi trường sản xuất**
- Thiết lập quy trình SLMOps để quản lý phiên bản, kiểm thử và triển khai mô hình
- Áp dụng các phương pháp bảo mật tốt nhất cho ứng dụng AI biên
- Thiết kế kiến trúc có khả năng mở rộng, cân bằng giữa xử lý ở biên và trên đám mây
- Xây dựng chiến lược giám sát và bảo trì cho các hệ thống AI biên trong môi trường sản xuất

## Kết quả học tập

Sau khi hoàn thành khóa học, bạn sẽ có đủ năng lực để:

### **Thành thạo kỹ thuật**
✅ **Triển khai các giải pháp Edge AI sẵn sàng cho môi trường sản xuất** trên nền tảng Windows, thiết bị di động và hệ thống nhúng  
✅ **Đánh giá việc tối ưu hóa mô hình cho các giới hạn của thiết bị biên**, bao gồm tác động đến kích thước, độ trễ và chất lượng tác vụ
✅ **Xây dựng hệ thống tác tử thông minh** với chức năng gọi hàm và điều phối nhiều mô hình  
✅ **Tạo kiến trúc kết hợp biên–đám mây có khả năng mở rộng** cho các ứng dụng doanh nghiệp

### **Ứng dụng trong ngành**
✅ **Thiết kế giải pháp sản xuất** cho bảo trì dự đoán và kiểm soát chất lượng  
✅ **Phát triển ứng dụng y tế** với khả năng xử lý dữ liệu bệnh nhân tuân thủ các quy định về quyền riêng tư  
✅ **Xây dựng hệ thống ô tô** để đưa ra quyết định theo thời gian thực và đảm bảo an toàn  
✅ **Tạo cơ sở hạ tầng thành phố thông minh** phục vụ giám sát giao thông, an toàn và môi trường

### **Phát triển sự nghiệp**
✅ **Kiến trúc sư giải pháp EdgeAI**: Thiết kế chiến lược Edge AI toàn diện  
✅ **Kỹ sư ML (Chuyên môn về thiết bị biên)**: Tối ưu hóa và triển khai mô hình trong môi trường biên  
✅ **Nhà phát triển AI IoT**: Tạo hệ thống IoT thông minh có khả năng xử lý cục bộ  
✅ **Nhà phát triển AI di động**: Xây dựng ứng dụng di động tích hợp AI với suy luận cục bộ

## Cấu trúc khóa học

Khóa học này áp dụng **phương pháp làm chủ kiến thức theo từng bước**:

### **Giai đoạn 1: Nền tảng** (Mô-đun 01-02)
Xây dựng hiểu biết khái niệm và tìm hiểu các dòng mô hình

### **Giai đoạn 2: Triển khai** (Mô-đun 03-04) 
Nắm vững kỹ thuật triển khai và tối ưu hóa

### **Giai đoạn 3: Môi trường sản xuất** (Mô-đun 05-06)
Tìm hiểu SLMOps và các khung tác tử nâng cao

### **Giai đoạn 4: Chuyên môn hóa** (Mô-đun 07-08)
Triển khai theo từng nền tảng và tìm hiểu các ví dụ toàn diện

## Tiêu chí đánh giá thành công

Theo dõi tiến độ bằng các kết quả cụ thể sau:

- **Dự án trong hồ sơ năng lực**: Hoàn thành và ghi chép một hoặc nhiều ứng dụng mẫu
- **Đo chuẩn hiệu năng**: Đo độ trễ của mô hình và mức sử dụng tài nguyên trên thiết bị biên bạn chọn
- **Nền tảng triển khai**: Ứng dụng chạy trên nền tảng Windows, thiết bị di động và hệ thống nhúng
- **Mức độ sẵn sàng cho doanh nghiệp**: Giải pháp có khung giám sát, mở rộng quy mô và bảo mật

## Bắt đầu

Bạn đã sẵn sàng thay đổi cách hiểu của mình về triển khai AI chưa? Hành trình của bạn bắt đầu với **[Mô-đun 01: Kiến thức cơ bản về EdgeAI](./Module01/README.md)**, nơi bạn sẽ tìm hiểu nền tảng kỹ thuật giúp Edge AI trở nên khả thi và khám phá các nghiên cứu tình huống thực tế từ những doanh nghiệp hàng đầu.

**Bước tiếp theo**: [📚 Mô-đun 01 - Kiến thức cơ bản về EdgeAI →](./Module01/README.md)

---

**Tương lai của AI là cục bộ, tức thời và riêng tư. Hãy làm chủ Edge AI để xây dựng thế hệ ứng dụng thông minh tiếp theo.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->