# Chương 03: Triển khai các mô hình ngôn ngữ nhỏ (SLM)

Chương toàn diện này khám phá toàn bộ vòng đời của các mô hình ngôn ngữ nhỏ (SLM) từ triển khai, bao quát nền tảng lý thuyết, chiến lược triển khai thực tế và các giải pháp đóng gói trong container sẵn sàng cho môi trường sản xuất. Chương được cấu trúc thành ba phần theo trình tự, đưa người đọc từ các khái niệm cơ bản đến những tình huống triển khai nâng cao.

## Cấu trúc chương và lộ trình học tập

### **[Phần 1: Học tập nâng cao về SLM – Nền tảng và tối ưu hóa](./01.SLMAdvancedLearning.md)**
Phần mở đầu đặt nền tảng lý thuyết để tìm hiểu các mô hình ngôn ngữ nhỏ và tầm quan trọng chiến lược của chúng trong triển khai AI biên. Phần này bao gồm:

- **Khung phân loại tham số**: Khám phá chi tiết các danh mục SLM, từ SLM siêu nhỏ (100M–1,4B tham số) đến SLM cỡ trung (14B–30B tham số), tập trung cụ thể vào các mô hình như Phi-4-mini-3.8B, dòng Qwen3 và Google Gemma3, đồng thời phân tích yêu cầu phần cứng và mức sử dụng bộ nhớ của từng phân khúc mô hình
- **Các kỹ thuật tối ưu hóa nâng cao**: Trình bày toàn diện các phương pháp lượng tử hóa sử dụng những khung Llama.cpp, Microsoft Olive và Apple MLX, bao gồm kỹ thuật lượng tử hóa BitNET 1-bit tiên tiến cùng các ví dụ mã thực tế minh họa quy trình lượng tử hóa và kết quả đo điểm chuẩn
- **Chiến lược thu thập mô hình**: Phân tích chuyên sâu hệ sinh thái Hugging Face và Azure AI Foundry Model Catalog để triển khai SLM cấp doanh nghiệp, kèm các ví dụ mã tải mô hình theo chương trình, xác thực và chuyển đổi định dạng
- **API dành cho nhà phát triển**: Ví dụ mã bằng Python, C++ và C# minh họa cách tải mô hình, thực hiện suy luận và tích hợp với các khung phổ biến như PyTorch, TensorFlow và ONNX Runtime

Phần nền tảng này nhấn mạnh sự cân bằng giữa hiệu quả vận hành, tính linh hoạt khi triển khai và hiệu quả chi phí, những yếu tố khiến SLM trở nên lý tưởng cho các tình huống điện toán biên; đồng thời cung cấp các ví dụ mã thực tế để nhà phát triển có thể áp dụng trực tiếp vào dự án của mình.

### **[Phần 2: Triển khai trong môi trường cục bộ – Giải pháp ưu tiên quyền riêng tư](./02.DeployingSLMinLocalEnv.md)**
Phần thứ hai chuyển từ lý thuyết sang triển khai thực tế, tập trung vào các chiến lược triển khai cục bộ ưu tiên chủ quyền dữ liệu và tính độc lập trong vận hành. Các nội dung chính bao gồm:

- **Nền tảng đa năng Ollama**: Khám phá toàn diện việc triển khai đa nền tảng, chú trọng quy trình làm việc thân thiện với nhà phát triển, quản lý vòng đời mô hình và tùy chỉnh thông qua Modelfile, bao gồm các ví dụ tích hợp REST API hoàn chỉnh và tập lệnh tự động hóa CLI
- **Microsoft Foundry Local**: Giải pháp triển khai cấp doanh nghiệp với tối ưu hóa dựa trên ONNX, tích hợp Windows ML và các tính năng bảo mật toàn diện, kèm theo mã C# và Python minh họa cách tích hợp với ứng dụng gốc
- **Phân tích so sánh**: So sánh chi tiết các khung, bao quát kiến trúc kỹ thuật, đặc điểm hiệu năng và hướng dẫn tối ưu hóa theo trường hợp sử dụng, kèm mã đo điểm chuẩn để đánh giá tốc độ suy luận và mức sử dụng bộ nhớ trên các phần cứng khác nhau
- **Tích hợp API**: Các ứng dụng mẫu minh họa cách xây dựng dịch vụ web, ứng dụng trò chuyện và quy trình xử lý dữ liệu bằng các triển khai SLM cục bộ, với ví dụ mã bằng Node.js, Python Flask/FastAPI và ASP.NET Core
- **Khung kiểm thử**: Các phương pháp kiểm thử tự động để đảm bảo chất lượng mô hình, bao gồm ví dụ kiểm thử đơn vị và kiểm thử tích hợp cho các triển khai SLM

Phần này cung cấp hướng dẫn thực tế cho các tổ chức muốn triển khai giải pháp AI bảo vệ quyền riêng tư mà vẫn duy trì toàn quyền kiểm soát môi trường triển khai, cùng các mẫu mã sẵn dùng để nhà phát triển điều chỉnh theo yêu cầu cụ thể.

### **[Phần 3: Triển khai đám mây bằng container – Giải pháp quy mô sản xuất](./03.DeployingSLMinCloud.md)**
Phần cuối tập trung vào các chiến lược triển khai bằng container nâng cao, với Phi-4-mini-instruct của Microsoft là nghiên cứu tình huống chính. Phần này bao gồm:

- **Triển khai vLLM**: Tối ưu hóa suy luận hiệu năng cao với API tương thích OpenAI, tăng tốc GPU nâng cao và cấu hình cấp sản xuất, bao gồm Dockerfile hoàn chỉnh, tệp kê khai Kubernetes và các tham số tinh chỉnh hiệu năng
- **Điều phối container Ollama**: Quy trình triển khai đơn giản hóa với Docker Compose, các biến thể tối ưu hóa mô hình và tích hợp giao diện web, kèm ví dụ CI/CD để tự động hóa triển khai và kiểm thử
- **Triển khai ONNX Runtime**: Triển khai tối ưu cho biên với khả năng chuyển đổi mô hình toàn diện, chiến lược lượng tử hóa và khả năng tương thích đa nền tảng, bao gồm các mẫu mã chi tiết để tối ưu hóa và triển khai mô hình
- **Cân bằng tải và khả năng quan sát**: Triển khai Prometheus/bảng điều khiển Grafana với các chỉ số tùy chỉnh để giám sát hiệu năng SLM, bao gồm cấu hình cảnh báo và tập hợp nhật ký
- **Cân bằng tải và mở rộng quy mô**: Các ví dụ thực tế về chiến lược mở rộng theo chiều ngang và chiều dọc, cùng cấu hình tự động mở rộng dựa trên CPU/mức sử dụng GPU và mẫu yêu cầu
- **Tăng cường bảo mật**: Các phương pháp bảo mật container tốt nhất, bao gồm giảm quyền đặc quyền, chính sách mạng và quản lý bí mật cho khóa API cũng như thông tin xác thực truy cập mô hình

Mỗi phương pháp triển khai đều đi kèm các ví dụ cấu hình đầy đủ, quy trình kiểm thử, danh sách kiểm tra mức độ sẵn sàng cho môi trường sản xuất và mẫu cơ sở hạ tầng dưới dạng mã mà nhà phát triển có thể áp dụng trực tiếp vào quy trình triển khai của mình.

## Kết quả học tập chính

Sau khi hoàn thành chương này, người đọc sẽ thành thạo:

1. **Lựa chọn mô hình có chiến lược**: Hiểu các ngưỡng tham số và chọn SLM phù hợp dựa trên giới hạn tài nguyên cũng như yêu cầu hiệu năng
2. **Thành thạo tối ưu hóa**: Triển khai các kỹ thuật lượng tử hóa nâng cao trên nhiều khung khác nhau để đạt được sự cân bằng tối ưu giữa hiệu năng và hiệu quả
3. **Tính linh hoạt trong triển khai**: Lựa chọn giữa giải pháp cục bộ chú trọng quyền riêng tư và triển khai bằng container có khả năng mở rộng, dựa trên nhu cầu của tổ chức
4. **Sẵn sàng cho môi trường sản xuất**: Cấu hình hệ thống giám sát, bảo mật và mở rộng cho các triển khai SLM cấp doanh nghiệp

## Trọng tâm thực tiễn và ứng dụng trong thực tế

Chương này luôn định hướng thực tiễn rõ nét, với các nội dung:

- **Ví dụ thực hành**: Tệp cấu hình hoàn chỉnh, quy trình kiểm thử API và tập lệnh triển khai
- **Đo điểm chuẩn hiệu năng**: So sánh chi tiết tốc độ suy luận, mức sử dụng bộ nhớ và yêu cầu tài nguyên
- **Các cân nhắc về bảo mật**: Các phương pháp bảo mật cấp doanh nghiệp, khung tuân thủ và chiến lược bảo vệ dữ liệu
- **Các phương pháp tốt nhất**: Hướng dẫn đã được kiểm chứng trong môi trường sản xuất về giám sát, mở rộng quy mô và bảo trì

## Định hướng sẵn sàng cho tương lai

Chương kết thúc bằng những nhận định hướng tới tương lai về các xu hướng mới nổi, bao gồm:

- Kiến trúc mô hình nâng cao với tỷ lệ hiệu quả được cải thiện
- Tích hợp sâu hơn với phần cứng thông qua các bộ tăng tốc AI chuyên dụng
- Hệ sinh thái phát triển theo hướng tiêu chuẩn hóa và khả năng tương tác
- Các xu hướng áp dụng trong doanh nghiệp được thúc đẩy bởi yêu cầu về quyền riêng tư và tuân thủ

Cách tiếp cận toàn diện này giúp người đọc được trang bị đầy đủ để ứng phó với cả những thách thức hiện tại trong triển khai SLM lẫn các tiến bộ công nghệ tương lai, đồng thời đưa ra quyết định sáng suốt phù hợp với yêu cầu và giới hạn riêng của tổ chức.

Chương này vừa là hướng dẫn thực tiễn để triển khai ngay, vừa là tài liệu chiến lược phục vụ hoạch định triển khai AI dài hạn; chương nhấn mạnh sự cân bằng thiết yếu giữa năng lực, hiệu quả và tính xuất sắc trong vận hành, yếu tố quyết định thành công của các triển khai SLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->