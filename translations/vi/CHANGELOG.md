# Nhật ký thay đổi

Tất cả thay đổi đáng chú ý đối với EdgeAI for Beginners được ghi lại tại đây. Dự án này sử dụng các mục dựa trên ngày và định dạng Keep a Changelog (Đã thêm, Đã thay đổi, Đã sửa, Đã xóa, Tài liệu, Đã di chuyển).

## 2026-12-13

### Đã thay đổi
- Đã chuyển các ví dụ đám mây Azure từ `2024-08-01-preview` endpoint có ngày cụ thể sang API Microsoft Foundry Models v1 được cung cấp rộng rãi tại `/openai/v1/`.
- Đã cập nhật phiên bản tối thiểu của Python OpenAI SDK lên 3.68.0 trong các yêu cầu khóa học và ví dụ cài đặt.
- Đã ghi rõ Foundry Local là sản phẩm GA, trong khi gói Python SDK hiện tại vẫn là Alpha trên PyPI và CLI vẫn là Preview; khóa học giữ phiên bản ghim mới nhất của gói Python vì chưa xác minh được bản phát hành Python SDK GA nào.
- Đã cập nhật các phiên bản ghim phụ thuộc của Workshop lên những bản mới nhất hỗ trợ yêu cầu tối thiểu Python 3.11 của khóa học: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 và Rich 15.0.0. NumPy 2.5 và scikit-learn 1.10 yêu cầu Python 3.12.
- Đã cập nhật `requests` phiên bản ghim thành 2.34.2.
- Đã chuyển mẫu RAGAS và notebook của Workshop Session 2 khỏi `ragas.metrics` các phiên bản `evaluate()` và lệnh gọi `ragas.metrics.collections` sang `llm_factory`.
- Đã cập nhật các ví dụ LangChain và Semantic Kernel của mẫu 10 trong Module08 để dùng LangChain 1.x `create_agent` và các đối số `async_client` và từ khóa của Semantic Kernel `kernel.invoke` đồng thời nâng các phiên bản tối thiểu tương ứng trong yêu cầu.

### Đã xóa
- Đã xóa `asyncio` bản chuyển ngược PyPI không còn được khuyến nghị khỏi các mẫu 09 và 10 của Module08; `asyncio` được tích hợp với Python.
- Đã xóa `langchain-community` phụ thuộc không được sử dụng khỏi mẫu 10 của Module08.

## 2026-12-12

### Đã thay đổi
- Đã cập nhật các ví dụ Foundry Local CLI để dùng các lệnh hiện hành `foundry run`, `foundry server`, cùng các lệnh/bộ nhớ đệm mô hình.
- Đã làm rõ Foundry Local gán cổng động và các mẫu nên sử dụng endpoint được hiển thị bởi `foundry server status`.
- Đã xóa các tuyên bố không có căn cứ về tổng thời lượng khóa học và hiệu năng Phi Silica.
- Đã cập nhật hướng dẫn Gemma và Qwen để phân biệt trọng số mô hình hiện có với điều khoản cấp phép, đồng thời tham chiếu các thẻ mô hình hiện hành.

### Đã sửa
- Đã sửa việc khớp lệnh import trong tập lệnh xác thực Workshop và lỗi cú pháp Python.
- Đã cập nhật trình chạy kiểm tra nhanh Workshop để chạy các mẫu dưới dạng mô-đun và dùng các lệnh trạng thái Foundry Local hiện hành.
- Đã sửa bộ kiểm tra CLI Markdown để cho phép các lệnh `foundry model info`, `download`được hỗ trợ và `unload` khôi phục ví dụ tiếng Anh của chúng, đồng thời thêm các kiểm thử hồi quy.
- Đã cập nhật phần phụ thuộc Chainlit của mẫu chat Module08 lên một bản phát hành hiện hành đã vá.

## 2025-10-30

### Đã thêm - Cải tiến toàn diện AI Agents trong Module06
- **Tích hợp Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Phần hoàn chỉnh về Microsoft Agent Framework để phát triển agent sẵn sàng cho môi trường sản xuất
  - Các mẫu tích hợp chi tiết với Foundry Local cho triển khai biên
  - Ví dụ điều phối đa agent với các mô hình SLM chuyên biệt
  - Các mẫu triển khai doanh nghiệp với quản lý tài nguyên và giám sát
  - Các tính năng bảo mật và tuân thủ cho hệ thống agent biên
  - Ví dụ triển khai thực tế (bán lẻ, chăm sóc sức khỏe, dịch vụ khách hàng)

- **Chiến lược triển khai SLM trong môi trường sản xuất**:
  - **Foundry Local**: Tài liệu đầy đủ về môi trường chạy AI biên cấp doanh nghiệp, bao gồm cài đặt, cấu hình và các mẫu triển khai sản xuất
  - **Ollama**: Nâng cao khả năng triển khai hướng đến cộng đồng với tính năng giám sát toàn diện và quản lý mô hình
  - **VLLM**: Công cụ suy luận hiệu năng cao với các kỹ thuật tối ưu hóa tiên tiến và tính năng dành cho doanh nghiệp
  - Danh sách kiểm tra triển khai sản xuất và bảng so sánh cho cả ba nền tảng

- **Cải tiến các Framework SLM được tối ưu hóa cho biên**:
  - **ONNX Runtime**: Phần mới toàn diện về triển khai agent SLM đa nền tảng
  - Các mẫu triển khai phổ quát trên Windows, Linux, macOS, iOS và Android
  - Các tùy chọn tăng tốc phần cứng (CPU, GPU, NPU) với khả năng tự động phát hiện
  - Các tính năng sẵn sàng cho sản xuất và tối ưu hóa riêng cho agent
  - Ví dụ triển khai đầy đủ với tích hợp Microsoft Agent Framework

- **Tài liệu tham khảo và đọc thêm**:
  - Thư viện tài nguyên toàn diện với hơn 100 nguồn đáng tin cậy
  - Các bài nghiên cứu cốt lõi về AI agent và Small Language Models
  - Tài liệu chính thức cho tất cả framework và công cụ lớn
  - Báo cáo ngành, phân tích thị trường và điểm chuẩn kỹ thuật
  - Tài nguyên giáo dục, hội nghị và diễn đàn cộng đồng
  - Tiêu chuẩn, đặc tả và framework tuân thủ

### Đã thay đổi - Hiện đại hóa nội dung Module06
- **Mục tiêu học tập được nâng cao**: Bổ sung năng lực thành thạo Microsoft Agent Framework và triển khai biên
- **Tập trung vào sản xuất**: Chuyển từ hướng dẫn khái niệm sang hướng dẫn sẵn sàng triển khai với các ví dụ sản xuất
- **Ví dụ mã**: Cập nhật tất cả ví dụ để sử dụng các mẫu SDK hiện đại và thực tiễn tốt nhất
- **Các mẫu kiến trúc**: Bổ sung kiến trúc agent phân cấp và khả năng phối hợp giữa biên với đám mây
- **Tối ưu hóa hiệu năng**: Nâng cao với các đề xuất quản lý tài nguyên và tự động mở rộng quy mô

### Tài liệu - Nâng cấp cấu trúc Module06
- **Phạm vi bao quát toàn diện Agent Framework**: Từ khái niệm cơ bản đến triển khai doanh nghiệp
- **Chiến lược triển khai sản xuất**: Hướng dẫn đầy đủ cho Foundry Local, Ollama và VLLM
- **Tối ưu hóa đa nền tảng**: Bổ sung ONNX Runtime để triển khai phổ quát
- **Thư viện tài nguyên**: Tài liệu tham khảo phong phú để tiếp tục học tập và triển khai

### Đã thêm - Cập nhật tài liệu Model Context Protocol cho Module06 (MCP) Cập nhật tài liệu
- **Hiện đại hóa phần giới thiệu MCP** (`Module06/03.IntroduceMCP.md`):
  - Cập nhật theo các đặc tả MCP mới nhất từ modelcontextprotocol.io (phiên bản 2025-06-18)
  - Bổ sung phép so sánh USB-C chính thức cho các kết nối ứng dụng AI được chuẩn hóa
  - Cập nhật phần kiến trúc với thiết kế hai lớp chính thức (Lớp dữ liệu + Lớp truyền tải)
  - Nâng cao tài liệu về các thành phần nguyên thủy cốt lõi với các thành phần nguyên thủy của máy chủ (Công cụ, Tài nguyên, Lời nhắc) và các thành phần nguyên thủy của máy khách (Lấy mẫu, Gợi mở, Ghi nhật ký)

- **Tài liệu tham khảo và tài nguyên MCP toàn diện**:
  - Đã thêm **MCP cho người mới bắt đầu** liên kết (https://aka.ms/mcp-for-beginners) 
  - Tài liệu và đặc tả MCP chính thức (modelcontextprotocol.io)
  - Tài nguyên phát triển, bao gồm MCP Inspector và các bản triển khai tham chiếu
  - Tiêu chuẩn kỹ thuật (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Đã thêm - Tích hợp Qualcomm QNN cho Module04
- **Phần 7 mới: Bộ tối ưu hóa Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Hướng dẫn toàn diện hơn 400 dòng về framework suy luận AI hợp nhất của Qualcomm
  - Nội dung chi tiết về điện toán không đồng nhất (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Tối ưu hóa dựa trên phần cứng cho nền tảng Snapdragon với khả năng phân phối khối lượng công việc thông minh
  - Các kỹ thuật lượng tử hóa nâng cao (INT8, INT16, độ chính xác hỗn hợp) cho triển khai trên thiết bị di động
  - Tối ưu hóa suy luận tiết kiệm điện cho thiết bị dùng pin và ứng dụng thời gian thực
  - Hướng dẫn cài đặt đầy đủ với thiết lập QNN SDK và cấu hình môi trường
  - Ví dụ thực tiễn: chuyển đổi PyTorch sang QNN, tối ưu hóa đa backend, tạo tệp nhị phân ngữ cảnh
  - Các mẫu sử dụng nâng cao: cấu hình backend tùy chỉnh, lượng tử hóa động, lập hồ sơ hiệu năng
  - Phần khắc phục sự cố toàn diện và tài nguyên cộng đồng

- **Cấu trúc Module04 được nâng cao**:
  - Cập nhật README.md để bao gồm 7 phần theo lộ trình (trước đây là 6)
  - Bổ sung Qualcomm QNN vào bảng điểm chuẩn hiệu năng (Tăng tốc độ 5-15 lần, giảm mức sử dụng bộ nhớ 50-80%)
  - Kết quả học tập toàn diện về triển khai AI di động và tối ưu hóa điện năng

### Đã thay đổi - Cập nhật tài liệu Module04
- **Nâng cao tài liệu Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Bổ sung phần toàn diện “Kho công thức Olive” bao gồm hơn 100 công thức tối ưu hóa dựng sẵn
  - Nội dung chi tiết về các họ mô hình được hỗ trợ (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Ví dụ thực tiễn về tùy chỉnh công thức và đóng góp cho cộng đồng
  - Nâng cao với các điểm chuẩn hiệu năng và hướng dẫn tích hợp

- **Sắp xếp lại các phần trong Module04**:
  - Apple MLX chuyển sang Phần 5 (trước đây là Phần 6)
  - Workflow Synthesis chuyển sang Phần 6 (trước đây là Phần 7)  
  - Qualcomm QNN được đặt ở Phần 7 (chuyên biệt cho thiết bị di động/tập trung vào điện toán biên)
  - Cập nhật tất cả tham chiếu tệp và liên kết điều hướng tương ứng

### Đã sửa - Xác thực mẫu Workshop
- **chat_bootstrapxác thực và sửa chữa .py**:
  - Đã sửa câu lệnh import bị hỏng (`util.util.workshop_utils` → `util.workshop_utils`)
  - Đã tạo tệp còn thiếu `__init__.py` trong gói util để phân giải mô-đun Python chính xác
  - Đã cài đặt các phần phụ thuộc cần thiết (openai, foundry-local-sdk) trong môi trường conda
  - Đã xác thực thành công quá trình thực thi mẫu với cả lời nhắc mặc định lẫn lời nhắc tùy chỉnh
  - Đã xác nhận tích hợp với dịch vụ Foundry Local và tải mô hình (phi-4-mini với tối ưu hóa CUDA)

### Tài liệu - Cập nhật hướng dẫn toàn diện
- **Tái cấu trúc hoàn toàn README.md của Module04**:
  - Bổ sung Qualcomm QNN làm framework tối ưu hóa lớn bên cạnh OpenVINO, Olive, MLX
  - Cập nhật kết quả học tập của chương để bao gồm triển khai AI di động và tối ưu hóa điện năng
  - Nâng cao bảng so sánh hiệu năng với các chỉ số QNN và trường hợp sử dụng/di động và điện toán biên
  - Duy trì trình tự hợp lý từ giải pháp doanh nghiệp đến tối ưu hóa riêng cho nền tảng

- **Liên kết chéo và điều hướng**:
  - Cập nhật tất cả liên kết nội bộ và tham chiếu tệp theo cách đánh số phần mới
  - Nâng cao mô tả Workflow Synthesis để bao gồm môi trường di động, máy tính để bàn và đám mây
  - Bổ sung liên kết tài nguyên toàn diện cho hệ sinh thái nhà phát triển Qualcomm

## 2025-10-08

### Đã thêm - Cập nhật toàn diện Workshop
- **Viết lại hoàn toàn README.md của Workshop**:
  - Bổ sung phần giới thiệu toàn diện giải thích giá trị của Edge AI (quyền riêng tư, hiệu năng, chi phí)
  - Tạo 6 mục tiêu học tập cốt lõi cùng các năng lực chi tiết
  - Bổ sung bảng kết quả học tập với sản phẩm bàn giao và ma trận năng lực
  - Đưa vào phần kỹ năng sẵn sàng cho nghề nghiệp để phù hợp với ngành
  - Bổ sung hướng dẫn bắt đầu nhanh với các điều kiện tiên quyết và thiết lập 3 bước
  - Tạo bảng tài nguyên cho các mẫu Python (8 tệp kèm thời gian chạy)
  - Bổ sung bảng notebook Jupyter (8 notebook kèm đánh giá độ khó)
  - Tạo bảng tài liệu (7 tài liệu chính kèm hướng dẫn “Dùng khi nào”)
  - Bổ sung đề xuất lộ trình học cho các trình độ khác nhau

- **Hạ tầng xác thực và kiểm thử Workshop**:
  - Đã tạo `scripts/validate_samples.py` - Công cụ xác thực toàn diện cho cú pháp, import và thực tiễn tốt nhất
  - Đã tạo `scripts/test_samples.py` - Trình chạy kiểm thử nhanh cho tất cả mẫu Python
  - Bổ sung tài liệu xác thực vào `scripts/README.md`

- **Tài liệu toàn diện**:
  - Đã tạo `SAMPLES_UPDATE_SUMMARY.md` - Hướng dẫn chi tiết hơn 400 dòng về tất cả cải tiến
  - Đã tạo `UPDATE_COMPLETE.md` - Tóm tắt điều hành về việc hoàn tất cập nhật
  - Đã tạo `QUICK_REFERENCE.md` - Thẻ tham khảo nhanh cho Workshop

### Đã thay đổi - Hiện đại hóa các mẫu Python của Workshop
- **Cập nhật cả 8 mẫu Python theo các thực tiễn tốt nhất**:
  - Nâng cao khả năng xử lý lỗi bằng các khối try-except quanh mọi thao tác I/O
  - Bổ sung gợi ý kiểu và docstring toàn diện
  - Triển khai mẫu [INFO]/[ERROR]/[RESULT] ghi nhật ký nhất quán
  - Bảo vệ các import tùy chọn bằng hướng dẫn cài đặt
  - Cải thiện phản hồi cho người dùng trong tất cả mẫu

- **session01/chat_bootstrap.py**:
  - Nâng cao khởi tạo máy khách với thông báo lỗi toàn diện
  - Cải thiện xử lý lỗi luồng dữ liệu với xác thực từng phần
  - Bổ sung xử lý ngoại lệ tốt hơn khi dịch vụ không khả dụng

- **session02/rag_pipeline.py**:
  - Bổ sung cơ chế bảo vệ import cho sentence-transformers kèm hướng dẫn cài đặt
  - Nâng cao xử lý lỗi cho các thao tác nhúng và tạo nội dung
  - Cải thiện định dạng đầu ra với kết quả có cấu trúc

- **session02/rag_eval_ragas.py**:
  - Bảo vệ các import tùy chọn (ragas, datasets) bằng thông báo lỗi thân thiện với người dùng
  - Bổ sung xử lý lỗi cho các chỉ số đánh giá
  - Nâng cao định dạng đầu ra cho kết quả đánh giá

- **session03/benchmark_oss_models.py**:
  - Triển khai cơ chế suy giảm chức năng mềm dẻo (tiếp tục chạy khi mô hình gặp lỗi)
  - Bổ sung báo cáo tiến độ chi tiết và xử lý lỗi riêng cho từng mô hình
  - Nâng cao tính toán thống kê với khả năng phục hồi lỗi toàn diện

- **session04/model_compare.py**:
  - Bổ sung gợi ý kiểu (kiểu trả về Tuple)
  - Nâng cao định dạng đầu ra với kết quả JSON có cấu trúc
  - Triển khai xử lý lỗi riêng cho từng mô hình kèm khả năng phục hồi

- **session05/agents_orchestrator.py**:
  - Nâng cao Agent.act() với docstring toàn diện
  - Bổ sung xử lý lỗi pipeline cùng ghi nhật ký theo từng giai đoạn
  - Cải thiện quản lý bộ nhớ và theo dõi trạng thái

- **session06/models_router.py**:
  - Nâng cao tài liệu hàm cho tất cả thành phần định tuyến
  - Bổ sung ghi nhật ký chi tiết trong hàm route() hàm
  - Cải thiện đầu ra kiểm thử với kết quả có cấu trúc

- **session06/models_pipeline.py**:
  - Bổ sung xử lý lỗi cho chat() hàm trợ giúp
  - Nâng cao pipeline() với ghi nhật ký theo giai đoạn và báo cáo tiến độ
  - Cải thiện main() với khả năng phục hồi lỗi toàn diện

### Tài liệu - Nâng cao tài liệu Workshop
- Cập nhật README.md chính với phần Workshop, nêu bật lộ trình học thực hành
- Nâng cao STUDY_GUIDE.md với phần Workshop toàn diện bao gồm:
  - Mục tiêu học tập và các lĩnh vực trọng tâm
  - Câu hỏi tự đánh giá
  - Bài tập thực hành kèm thời lượng ước tính
  - Phân bổ thời gian cho việc học tập tập trung và bán thời gian
  - Bổ sung Workshop vào mẫu theo dõi tiến độ
- Cập nhật hướng dẫn phân bổ thời gian từ 20 giờ lên 30 giờ (bao gồm Workshop)
- Bổ sung mô tả mẫu Workshop và kết quả học tập vào README

### Đã sửa
- Đã khắc phục các mẫu xử lý lỗi không nhất quán trong các mẫu Workshop
- Đã sửa lỗi import phụ thuộc tùy chọn bằng các cơ chế bảo vệ phù hợp
- Đã sửa các gợi ý kiểu còn thiếu trong những hàm quan trọng
- Khắc phục phản hồi chưa đầy đủ cho người dùng trong các tình huống lỗi
- Đã sửa các vấn đề xác thực bằng hạ tầng kiểm thử toàn diện

---

## 2025-09-23

### Đã thay đổi – Hiện đại hóa toàn diện Module 08
- **Căn chỉnh toàn diện với các mẫu trong kho lưu trữ Microsoft Foundry-Local**
  - Cập nhật tất cả ví dụ mã để sử dụng `FoundryLocalManager` hiện đại và tích hợp OpenAI SDK
  - Thay các lệnh gọi thủ công đã lỗi thời `requests` bằng cách sử dụng SDK phù hợp
  - Căn chỉnh các mẫu triển khai với tài liệu và ví dụ chính thức của Microsoft

- **Hiện đại hóa 05.AIPoweredAgents.md**:
  - Cập nhật điều phối đa tác tử để sử dụng các mẫu SDK hiện đại
  - Nâng cao cách triển khai bộ điều phối với các tính năng nâng cao (vòng lặp phản hồi, giám sát hiệu suất)
  - Bổ sung khả năng xử lý lỗi toàn diện và kiểm tra tình trạng dịch vụ
  - Tích hợp các tham chiếu phù hợp đến các ví dụ cục bộ (`samples/05/multi_agent_orchestration.ipynb`)
  - Cập nhật các ví dụ gọi hàm để sử dụng `tools` làm tham số thay vì `functions`
  - Bổ sung các mẫu sẵn sàng cho môi trường sản xuất, có giám sát và theo dõi thống kê

- **Viết lại hoàn chỉnh 06.ModelsAsTools.md**:
  - Thay thế sổ đăng ký công cụ cơ bản bằng bộ định tuyến mô hình thông minh
  - Bổ sung tính năng chọn mô hình dựa trên từ khóa cho các loại tác vụ khác nhau (tổng quát, suy luận, mã, sáng tạo)
  - Tích hợp cấu hình dựa trên môi trường với khả năng gán mô hình linh hoạt
  - Nâng cao khả năng giám sát toàn diện tình trạng dịch vụ và xử lý lỗi
  - Bổ sung các mẫu triển khai sản xuất với tính năng giám sát yêu cầu và theo dõi hiệu suất
  - Căn chỉnh với cách triển khai cục bộ trong `samples/06/router.py` và `samples/06/model_router.ipynb`

- **Cải thiện cấu trúc tài liệu**:
  - Bổ sung các phần tổng quan nêu bật quá trình hiện đại hóa và sự căn chỉnh SDK
  - Cải thiện bằng biểu tượng cảm xúc và định dạng rõ ràng hơn để dễ đọc
  - Bổ sung các tham chiếu phù hợp đến tệp ví dụ cục bộ trong toàn bộ tài liệu
  - Đưa vào hướng dẫn triển khai và các phương pháp hay nhất sẵn sàng cho môi trường sản xuất

### Đã bổ sung
- Các phần tổng quan toàn diện trong các tệp Module 08, nêu bật khả năng tích hợp SDK hiện đại
- Các điểm nổi bật về kiến trúc thể hiện những tính năng nâng cao (hệ thống đa tác tử, định tuyến thông minh)
- Tham chiếu trực tiếp đến các ví dụ triển khai cục bộ để thực hành
- Hướng dẫn triển khai sản xuất với các mẫu giám sát và xử lý lỗi
- Ví dụ sổ tay Jupyter tương tác với các tính năng nâng cao và điểm chuẩn

### Đã khắc phục
- Sự không khớp giữa tài liệu và các ví dụ triển khai thực tế
- Các mẫu sử dụng SDK lỗi thời trong toàn bộ Module 08
- Thiếu tham chiếu đến thư viện ví dụ cục bộ toàn diện
- Các phương pháp triển khai không nhất quán giữa các phần

---

## 2025-09-18

### Đã bổ sung
- Module 08: Microsoft Foundry Local – Bộ công cụ dành cho nhà phát triển hoàn chỉnh
  - Sáu buổi: thiết lập, tích hợp Azure AI Foundry, mô hình nguồn mở, bản trình diễn tiên tiến, tác tử và mô hình dưới dạng công cụ
  - Các ví dụ có thể chạy nằm trong `Module08/samples/01`–`06` kèm hướng dẫn cho Windows cmd
    - `01` Trò chuyện nhanh qua REST (`chat_quickstart.py`)
    - `02` Bắt đầu nhanh với SDK dùng OpenAI/hỗ trợ Foundry Local và Azure OpenAI (`sdk_quickstart.py`)
    - `03` Liệt kê và đo điểm chuẩn qua CLI (`list_and_bench.cmd`)
    - `04` Bản trình diễn Chainlit (`app.py`)
    - `05` Điều phối đa tác tử (`python -m samples.05.agents.coordinator`)
    - `06` Bộ định tuyến mô hình dưới dạng công cụ (`router.py`)
- Hỗ trợ Azure OpenAI trong ví dụ SDK của Buổi 2, với cấu hình biến môi trường
- `.vscode/settings.json` để trỏ đến `Module08/.venv` và cải thiện khả năng phân tích Python
- `.env` với `PYTHONPATH` gợi ý cho VS Code/để Pylance nhận biết

### Đã thay đổi
- Mô hình mặc định được cập nhật thành `phi-4-mini` trong tài liệu và ví dụ Module 08; loại bỏ các `phi-3.5` lượt đề cập còn lại trong Module 08
- Bộ định tuyến (`Module08/samples/06/router.py`) được cải tiến:
  - Phát hiện điểm cuối thông qua `foundry service status` với khả năng phân tích bằng biểu thức chính quy
  - `/v1/models` kiểm tra tình trạng khi khởi động
  - Danh mục mô hình có thể cấu hình qua biến môi trường (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Các yêu cầu được cập nhật: `Module08/requirements.txt` hiện bao gồm `openai` (cùng với `requests`, `chainlit`)
- Làm rõ hướng dẫn cho ví dụ Chainlit và bổ sung khắc phục sự cố; phân giải lệnh nhập thông qua cài đặt workspace

### Đã khắc phục
- Đã xử lý các vấn đề về lệnh nhập:
  - Bộ định tuyến không còn phụ thuộc vào `utils` mô-đun không tồn tại; các hàm được tích hợp trực tiếp
  - Bộ điều phối sử dụng lệnh nhập tương đối (`from .specialists import ...`) và được gọi thông qua đường dẫn mô-đun
  - VS Code/Cấu hình Pylance để phân giải `chainlit` và các lệnh nhập gói
- Đã sửa lỗi đánh máy nhỏ trong `STUDY_GUIDE.md` và bổ sung phạm vi bao phủ cho Module 08

### Đã xóa
- Đã xóa `Module08/infra/obs.py` và loại bỏ thư mục `infra/` trống; các mẫu quan sát vẫn được giữ lại dưới dạng tùy chọn trong tài liệu

### Đã chuyển
- Hợp nhất các bản trình diễn Module 08 trong `Module08/samples` với các thư mục được đánh số theo buổi
  - Đã chuyển ứng dụng Chainlit sang `samples/04`
  - Đã chuyển các tác tử sang `samples/05` và bổ sung các tệp `__init__.py` để phân giải gói

### Tài liệu
- Tài liệu các buổi Module 08 và tất cả README của ví dụ được bổ sung tham chiếu đến Microsoft Learn và các nhà cung cấp đáng tin cậy
- `Module08/README.md` được cập nhật với phần Tổng quan ví dụ, cấu hình bộ định tuyến và mẹo xác thực
- `Module07/README.md` Phần Foundry Local trên Windows đã được xác thực theo tài liệu Learn
- `STUDY_GUIDE.md` được cập nhật:
  - Bổ sung Module 08 vào phần tổng quan, lịch trình và bộ theo dõi tiến độ
  - Bổ sung phần Tài liệu tham khảo toàn diện (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Lịch sử (tóm tắt)
- Đã thiết lập kiến trúc khóa học và các mô-đun (Các mô-đun 01–07)
- Hiện đại hóa nội dung theo từng bước, chuẩn hóa định dạng và bổ sung các nghiên cứu tình huống
- Mở rộng phạm vi bao phủ các khung tối ưu hóa (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Chưa phát hành / Danh sách công việc tồn đọng (đề xuất)
- Các bài kiểm tra nhanh tùy chọn cho từng ví dụ để xác thực khả năng truy cập Foundry Local
- Rà soát bản dịch để thống nhất cách đề cập đến mô hình (ví dụ: `phi-4-mini`) khi phù hợp
- Bổ sung cấu hình pyright tối thiểu nếu các nhóm muốn áp dụng chế độ nghiêm ngặt trên toàn workspace

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->