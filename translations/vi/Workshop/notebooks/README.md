# Sổ tay Workshop

> **Sổ tay Jupyter tương tác để học AI biên thực hành**
>
> Các hướng dẫn tự học theo tiến trình, từ hoàn thành trò chuyện cơ bản đến hệ thống đa tác tử nâng cao bằng Microsoft Foundry Local và các mô hình ngôn ngữ nhỏ.

---

## 📖 Giới thiệu

Chào mừng bạn đến với bộ sưu tập **Sổ tay Workshop EdgeAI cho người mới bắt đầu** . Những sổ tay Jupyter tương tác này mang đến trải nghiệm học tập thực hành, trong đó bạn sẽ viết, chạy và thử nghiệm mã AI biên theo thời gian thực.

### Vì sao nên dùng sổ tay Jupyter?

Khác với các hướng dẫn truyền thống, những sổ tay này cung cấp:

- **Học tập tương tác**: Chạy các ô mã và xem kết quả ngay lập tức
- **Thử nghiệm**: Điều chỉnh tham số và quan sát thay đổi theo thời gian thực
- **Tài liệu**: Giải thích nội tuyến và các ô Markdown hướng dẫn bạn tìm hiểu khái niệm
- **Khả năng tái lập**: Các ví dụ hoạt động hoàn chỉnh để bạn tham khảo và tái sử dụng
- **Trực quan hóa**: Xem chỉ số hiệu suất, embedding và kết quả ngay trong sổ tay

### Điều gì làm nên sự đặc biệt của những sổ tay này?

Mỗi sổ tay được thiết kế theo **các phương pháp hay nhất, sẵn sàng cho môi trường sản xuất**:

✅ **Xử lý lỗi toàn diện** - Giảm cấp nhẹ nhàng và thông báo lỗi hữu ích  
✅ **Gợi ý kiểu và tài liệu** - Chữ ký hàm và docstring rõ ràng  
✅ **Giám sát hiệu suất** - Theo dõi mức sử dụng token và đo độ trễ  
✅ **Thiết kế mô-đun** - Các mẫu có thể tái sử dụng và điều chỉnh cho dự án của bạn  
✅ **Độ phức tạp tăng dần** - Xây dựng có hệ thống dựa trên các buổi trước

---

## 🎯 Mục tiêu học tập

### Các kỹ năng cốt lõi bạn sẽ phát triển

Thông qua các sổ tay này, bạn sẽ thành thạo:

1. **Quản lý dịch vụ AI cục bộ**
   - Cấu hình và quản lý các dịch vụ Microsoft Foundry Local
   - Chọn và tải các mô hình phù hợp với phần cứng của bạn
   - Giám sát mức sử dụng tài nguyên và tối ưu hóa hiệu suất
   - Xử lý việc khám phá dịch vụ và kiểm tra tình trạng hoạt động

2. **Phát triển ứng dụng AI**
   - Triển khai hoàn thành trò chuyện tương thích OpenAI tại môi trường cục bộ
   - Xây dựng giao diện truyền phát để cải thiện trải nghiệm người dùng
   - Thiết kế prompt hiệu quả cho các mô hình ngôn ngữ nhỏ
   - Tích hợp mô hình cục bộ vào ứng dụng

3. **Tạo sinh tăng cường truy xuất (RAG)**
   - Tạo tìm kiếm ngữ nghĩa bằng embedding vector
   - Neo câu trả lời của LLM vào tài liệu thuộc lĩnh vực cụ thể
   - Đánh giá chất lượng RAG bằng các chỉ số RAGAS
   - Mở rộng từ nguyên mẫu đến môi trường sản xuất

4. **Tối ưu hóa hiệu suất**
   - Đánh giá chuẩn nhiều mô hình một cách có hệ thống
   - Đo độ trễ, thông lượng và thời gian tạo token đầu tiên
   - So sánh mô hình ngôn ngữ nhỏ với mô hình ngôn ngữ lớn
   - Chọn mô hình tối ưu dựa trên hiệu suất/và sự đánh đổi về chất lượng

5. **Điều phối đa tác tử**
   - Thiết kế các tác tử chuyên biệt cho từng tác vụ
   - Triển khai bộ nhớ tác tử và quản lý ngữ cảnh
   - Điều phối nhiều tác tử trong quy trình làm việc phức tạp
   - Xây dựng mẫu điều phối viên để cộng tác giữa các tác tử

6. **Định tuyến mô hình thông minh**
   - Triển khai phát hiện ý định và so khớp mẫu
   - Tự động định tuyến truy vấn đến mô hình phù hợp
   - Xây dựng quy trình nhiều bước (lập kế hoạch → thực thi → tinh chỉnh)
   - Thiết kế kiến trúc mô hình dưới dạng công cụ có khả năng mở rộng

---

## 🎓 Kết quả học tập

### Bạn sẽ xây dựng

| Sổ tay | Sản phẩm đầu ra | Kỹ năng thể hiện | Độ khó |
|----------|-------------|---------------------|------------|
| **Buổi 01** | Ứng dụng trò chuyện có truyền phát | Thiết lập dịch vụ, hoàn thành cơ bản, trải nghiệm người dùng khi truyền phát | ⭐ Người mới bắt đầu |
| **Buổi 02 (RAG)** | Quy trình RAG kèm đánh giá | Embedding, tìm kiếm ngữ nghĩa, chỉ số chất lượng | ⭐⭐ Trung cấp |
| **Buổi 02 (Đánh giá)** | Bộ đánh giá chất lượng RAG | Chỉ số RAGAS, đánh giá có hệ thống | ⭐⭐ Trung cấp |
| **Buổi 03** | Đánh giá chuẩn đa mô hình | Đo hiệu suất, so sánh mô hình | ⭐⭐ Trung cấp |
| **Buổi 04** | Công cụ so sánh SLM với LLM | Phân tích sự đánh đổi, chiến lược tối ưu hóa | ⭐⭐⭐ Nâng cao |
| **Buổi 05** | Bộ điều phối đa tác tử | Thiết kế tác tử, bộ nhớ, điều phối | ⭐⭐⭐ Nâng cao |
| **Buổi 06 (Bộ định tuyến)** | Hệ thống định tuyến thông minh | Phát hiện ý định, lựa chọn mô hình | ⭐⭐⭐ Nâng cao |
| **Buổi 06 (Quy trình)** | Quy trình nhiều bước | Lập kế hoạch/thực thi/tinh chỉnh quy trình làm việc | ⭐⭐⭐ Nâng cao |

### Tiến trình phát triển năng lực

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Lịch Workshop

### 🚀 Workshop nửa ngày (3,5 giờ)

**Phù hợp với: Buổi đào tạo nhóm, hackathon, workshop hội nghị**

| Thời gian | Thời lượng | Buổi | Chủ đề | Hoạt động |
|------|----------|---------|--------|------------|
| **0:00** | 30 phút | Thiết lập & giới thiệu | Thiết lập môi trường, cài đặt Foundry Local | Cài đặt các phần phụ thuộc, xác minh thiết lập |
| **0:30** | 30 phút | Buổi 01 | Hoàn thành trò chuyện cơ bản, truyền phát | Chạy sổ tay, điều chỉnh prompt |
| **1:00** | 45 phút | Buổi 02 | Quy trình RAG, embedding, đánh giá | Xây dựng hệ thống RAG, thử truy vấn |
| **1:45** | 15 phút | Giải lao | ☕ Cà phê & hỏi đáp | — |
| **2:00** | 30 phút | Buổi 03 | Đánh giá chuẩn đa mô hình | So sánh từ 3 mô hình trở lên |
| **2:30** | 30 phút | Buổi 04 | Sự đánh đổi giữa SLM và LLM | Phân tích hiệu suất/chất lượng |
| **3:00** | 30 phút | Buổi 05-06 | Hệ thống đa tác tử & định tuyến | Khám phá các mẫu nâng cao |

**Kết quả**: Người tham dự sẽ hoàn thành workshop với 6 ứng dụng AI biên hoạt động và các mẫu mã sẵn sàng cho môi trường sản xuất.

---

### 🎓 Workshop cả ngày (6 giờ)

**Phù hợp với: Đào tạo chuyên sâu, bootcamp, khóa học đại học**

| Thời gian | Thời lượng | Buổi | Chủ đề | Hoạt động |
|------|----------|---------|--------|------------|
| **0:00** | 45 phút | Thiết lập & lý thuyết | Thiết lập môi trường, kiến thức nền tảng về AI biên | Cài đặt, xác minh, thảo luận các trường hợp sử dụng |
| **0:45** | 45 phút | Buổi 01 | Tìm hiểu sâu về hoàn thành trò chuyện | Triển khai trò chuyện cơ bản và truyền phát |
| **1:30** | 30 phút | Giải lao | ☕ Cà phê & giao lưu | — |
| **2:00** | 60 phút | Buổi 02 (Cả hai) | Quy trình RAG + đánh giá RAGAS | Xây dựng hệ thống RAG hoàn chỉnh |
| **3:00** | 30 phút | Thực hành trong phòng lab 1 | RAG tùy chỉnh cho lĩnh vực của bạn | Áp dụng cho tài liệu của riêng bạn |
| **3:30** | 30 phút | Ăn trưa | 🍽️ | — |
| **4:00** | 45 phút | Buổi 03 | Phương pháp đánh giá chuẩn | So sánh mô hình có hệ thống |
| **4:45** | 45 phút | Buổi 04 | Chiến lược tối ưu hóa | Phân tích SLM so với LLM |
| **5:30** | 60 phút | Buổi 05-06 | Điều phối nâng cao | Hệ thống đa tác tử, định tuyến |
| **6:30** | 30 phút | Thực hành trong phòng lab 2 | Xây dựng hệ thống tác tử tùy chỉnh | Thiết kế bộ điều phối của riêng bạn |

**Kết quả**: Hiểu sâu các mẫu AI biên cùng với 2 dự án tùy chỉnh.

---

### 📚 Học theo tiến độ riêng (2 tuần)

**Phù hợp với: Người học cá nhân, khóa học trực tuyến, tự học**

#### Tuần 1: Nền tảng (6 giờ)

| Ngày | Trọng tâm | Thời lượng | Sổ tay | Bài tập về nhà |
|-----|-------|----------|-----------|----------|
| **Thứ Hai** | Thiết lập & kiến thức cơ bản | 1,5 giờ | Buổi 01 | Điều chỉnh prompt, thử truyền phát |
| **Thứ Tư** | Nền tảng RAG | 2 giờ | Buổi 02 (cả hai) | Thêm tài liệu của riêng bạn |
| **Thứ Sáu** | Đánh giá chuẩn | 1,5 giờ | Buổi 03 | So sánh thêm các mô hình |
| **Thứ Bảy** | Ôn tập & thực hành | 1 giờ | Toàn bộ tuần 1 | Hoàn thành bài tập, gỡ lỗi |

#### Tuần 2: Nâng cao (5 giờ)

| Ngày | Trọng tâm | Thời lượng | Sổ tay | Bài tập về nhà |
|-----|-------|----------|-----------|----------|
| **Thứ Hai** | Tối ưu hóa | 1,5 giờ | Buổi 04 | Ghi lại các sự đánh đổi |
| **Thứ Tư** | Hệ thống đa tác tử | 2 giờ | Buổi 05 | Thiết kế tác tử tùy chỉnh |
| **Thứ Sáu** | Định tuyến thông minh | 1,5 giờ | Buổi 06 (cả hai) | Xây dựng logic định tuyến |
| **Thứ Bảy** | Dự án cuối khóa | 2 giờ | Tích hợp | Kết hợp nhiều mẫu |

**Kết quả**: Thành thạo các mẫu AI biên và có thêm dự án đưa vào hồ sơ năng lực.

---

## 📔 Mô tả sổ tay

### 📘 Buổi 01: Khởi động trò chuyện
**Tệp**: `session01_chat_bootstrap.ipynb`  
**Thời lượng**: 20-30 phút  
**Điều kiện tiên quyết**: Không có  
**Độ khó**: ⭐ Người mới bắt đầu

**Bạn sẽ học được**:
- Cài đặt và cấu hình Foundry Local Python SDK
- Sử dụng `FoundryLocalManager` để tự động khám phá dịch vụ
- Triển khai hoàn thành trò chuyện cơ bản bằng API tương thích OpenAI
- Xây dựng phản hồi truyền phát để cải thiện trải nghiệm người dùng
- Xử lý lỗi và tình trạng dịch vụ không khả dụng một cách linh hoạt

**Khái niệm chính**: Quản lý dịch vụ, hoàn thành trò chuyện, truyền phát, xử lý lỗi

**Bạn sẽ xây dựng**: Ứng dụng trò chuyện tương tác có hỗ trợ truyền phát

---

### 📗 Buổi 02: Quy trình RAG
**Tệp**: `session02_rag_pipeline.ipynb`  
**Thời lượng**: 30-45 phút  
**Điều kiện tiên quyết**: Buổi 01  
**Độ khó**: ⭐⭐ Trung cấp

**Bạn sẽ học được**:
- Triển khai Tạo sinh tăng cường truy xuất (RAG) mẫu
- Tạo embedding vector bằng sentence-transformers
- Xây dựng tìm kiếm ngữ nghĩa bằng độ tương đồng cosine
- Neo câu trả lời của LLM vào tài liệu lĩnh vực cụ thể
- Xử lý các phần phụ thuộc tùy chọn bằng cơ chế bảo vệ lệnh import

**Khái niệm chính**: Kiến trúc RAG, embedding, tìm kiếm ngữ nghĩa, độ tương đồng vector

**Bạn sẽ xây dựng**: Hệ thống hỏi đáp dựa trên tài liệu

---

### 📗 Buổi 02: Đánh giá RAG bằng RAGAS
**Tệp**: `session02_rag_eval_ragas.ipynb`  
**Thời lượng**: 30-45 phút  
**Điều kiện tiên quyết**: Buổi 02: Quy trình RAG  
**Độ khó**: ⭐⭐ Trung cấp

**Bạn sẽ học được**:
- Đánh giá chất lượng RAG bằng các chỉ số tiêu chuẩn trong ngành
- Đo mức độ liên quan của ngữ cảnh, mức độ liên quan của câu trả lời và tính trung thực
- Sử dụng framework RAGAS để đánh giá có hệ thống
- Xác định và khắc phục vấn đề về chất lượng RAG
- Xây dựng bộ dữ liệu đánh giá cho lĩnh vực của bạn

**Khái niệm chính**: Đánh giá RAG, chỉ số RAGAS, đo lường chất lượng, kiểm thử có hệ thống

**Bạn sẽ xây dựng**: Framework đánh giá chất lượng RAG

---

### 📙 Buổi 03: Đánh giá chuẩn các mô hình OSS
**Tệp**: `session03_benchmark_oss_models.ipynb`  
**Thời lượng**: 30-45 phút  
**Điều kiện tiên quyết**: Buổi 01  
**Độ khó**: ⭐⭐ Trung cấp

**Bạn sẽ học được**:
- Đánh giá chuẩn nhiều mô hình một cách có hệ thống
- Đo độ trễ, thông lượng và thời gian tạo token đầu tiên
- Triển khai cơ chế giảm cấp nhẹ nhàng khi mô hình gặp lỗi
- So sánh hiệu suất giữa các dòng mô hình
- Trực quan hóa và phân tích kết quả đánh giá chuẩn

**Khái niệm chính**: Đánh giá chuẩn hiệu suất, đo độ trễ, so sánh mô hình, phân tích thống kê

**Bạn sẽ xây dựng**: Bộ công cụ đánh giá chuẩn đa mô hình

---

### 📙 Buổi 04: So sánh mô hình (SLM so với LLM)
**Tệp**: `session04_model_compare.ipynb`  
**Thời lượng**: 30-45 phút  
**Điều kiện tiên quyết**: Buổi 01, 03  
**Độ khó**: ⭐⭐⭐ Nâng cao

**Bạn sẽ học được**:
- So sánh mô hình ngôn ngữ nhỏ với mô hình ngôn ngữ lớn
- Phân tích sự đánh đổi giữa hiệu suất và chất lượng
- Đo các chỉ số về mức độ phù hợp với thiết bị biên
- Chọn mô hình tối ưu theo các ràng buộc triển khai
- Ghi lại tiêu chí quyết định khi lựa chọn mô hình

**Khái niệm chính**: Lựa chọn mô hình, phân tích sự đánh đổi, chiến lược tối ưu hóa, lập kế hoạch triển khai

**Bạn sẽ xây dựng**: Framework so sánh SLM với LLM

---

### 📕 Buổi 05: Bộ điều phối đa tác tử
**Tệp**: `session05_agents_orchestrator.ipynb`  
**Thời lượng**: 45-60 phút  
**Điều kiện tiên quyết**: Buổi 01-02  
**Độ khó**: ⭐⭐⭐ Nâng cao

**Bạn sẽ học được**:
- Thiết kế các tác tử chuyên biệt cho từng tác vụ
- Triển khai bộ nhớ tác tử và quản lý ngữ cảnh
- Xây dựng mẫu điều phối viên để cộng tác giữa các tác tử
- Xử lý giao tiếp và bàn giao giữa các tác tử
- Giám sát hiệu suất hệ thống đa tác tử

**Khái niệm chính**: Kiến trúc tác tử, mẫu điều phối viên, quản lý bộ nhớ, điều phối tác tử

**Bạn sẽ xây dựng**: Hệ thống đa tác tử với bộ điều phối viên và các tác tử chuyên biệt

---

### 📕 Buổi 06: Bộ định tuyến mô hình
**Tệp**: `session06_models_router.ipynb`  
**Thời lượng**: 30-45 phút  
**Điều kiện tiên quyết**: Buổi 01, 03  
**Độ khó**: ⭐⭐⭐ Nâng cao

**Bạn sẽ học được**:
- Triển khai phát hiện ý định và so khớp mẫu
- Xây dựng định tuyến mô hình dựa trên từ khóa
- Tự động định tuyến truy vấn đến mô hình phù hợp
- Cấu hình danh mục nhiều mô hình
- Giám sát quyết định định tuyến và hiệu suất

**Khái niệm chính**: Phát hiện ý định, định tuyến mô hình, so khớp mẫu, lựa chọn thông minh

**Bạn sẽ xây dựng**: Hệ thống định tuyến mô hình thông minh

---

### 📕 Buổi 06: Quy trình nhiều bước
**Tệp**: `session06_models_pipeline.ipynb`  
**Thời lượng**: 30-45 phút  
**Điều kiện tiên quyết**: Buổi 01, Buổi 06: Bộ định tuyến  
**Độ khó**: ⭐⭐⭐ Nâng cao

**Bạn sẽ học được**:
- Xây dựng quy trình AI nhiều bước (lập kế hoạch → thực thi → tinh chỉnh)
- Tích hợp bộ định tuyến để lựa chọn mô hình thông minh
- Triển khai xử lý và phục hồi lỗi quy trình
- Giám sát hiệu suất và các giai đoạn của quy trình
- Thiết kế kiến trúc mô hình dưới dạng công cụ có khả năng mở rộng

**Khái niệm chính**: Kiến trúc quy trình, xử lý nhiều giai đoạn, phục hồi lỗi, mẫu khả năng mở rộng

**Bạn sẽ xây dựng**: Quy trình thông minh nhiều bước có định tuyến

---

## 🚀 Bắt đầu

### Điều kiện tiên quyết

**Yêu cầu hệ thống**:
- **Hệ điều hành**: Windows 10/11, macOS 11+ hoặc Linux (Ubuntu 20.04+)
- **RAM**: Tối thiểu 8GB, khuyến nghị 16GB trở lên
- **Dung lượng lưu trữ**: Còn trống từ 10GB trở lên cho các mô hình
- **Phần cứng**: CPU có AVX2; GPU (CUDA, Qualcomm NPU) không bắt buộc

**Yêu cầu phần mềm**:
- **Python 3.11+** có pip
- **Jupyter Notebook** hoặc **VS Code** có tiện ích mở rộng Jupyter
- **Microsoft Foundry Local** đã cài đặt và cấu hình
- **Git** (để sao chép kho lưu trữ)

### Các bước cài đặt

#### 1. Cài đặt Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Xác minh cài đặt**:
```bash
foundry --version
```

#### 2. Thiết lập môi trường Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Khởi động Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Khởi chạy Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Xác minh nhanh

Chạy đoạn này trong một ô Python để xác minh thiết lập:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Kết quả mong đợi**: Phản hồi lời chào từ mô hình cục bộ.

---

## 📝 Các phương pháp tốt nhất cho buổi thực hành

### Dành cho người hướng dẫn

**Trước buổi thực hành**:
- ✅ Gửi hướng dẫn cài đặt trước 1 tuần
- ✅ Kiểm tra tất cả sổ tay trên phần cứng mục tiêu
- ✅ Chuẩn bị hướng dẫn khắc phục sự cố thường gặp
- ✅ Chuẩn bị sẵn các mô hình dự phòng (phi-3.5-mini nếu phi-4-mini gặp lỗi)
- ✅ Thiết lập kênh trò chuyện chung để giải đáp thắc mắc

**Trong buổi thực hành**:
- ✅ Bắt đầu bằng bước kiểm tra nhanh môi trường (5 phút)
- ✅ Chia sẻ ngay tài liệu khắc phục sự cố
- ✅ Khuyến khích thử nghiệm và điều chỉnh
- ✅ Sắp xếp giờ nghỉ hợp lý (sau mỗi 2 phiên)
- ✅ Bố trí trợ giảng hỗ trợ riêng từng người

**Sau buổi thực hành**:
- ✅ Chia sẻ đầy đủ các sổ tay và lời giải đã hoàn thiện
- ✅ Cung cấp liên kết đến các tài liệu bổ sung
- ✅ Tạo khảo sát phản hồi để cải thiện
- ✅ Tổ chức giờ tư vấn để giải đáp câu hỏi tiếp theo

### Dành cho người học

**Tối đa hóa hiệu quả học tập**:
- ✅ Hoàn tất thiết lập trước khi buổi thực hành bắt đầu
- ✅ Tự chạy từng ô mã (đừng chỉ đọc)
- ✅ Thử nghiệm với các tham số và câu lệnh
- ✅ Ghi chú những điều hữu ích và các điểm cần lưu ý
- ✅ Đặt câu hỏi khi gặp khó khăn (có thể những người khác cũng đang thắc mắc điều tương tự)

**Các lỗi thường gặp cần tránh**:
- ❌ Bỏ qua thứ tự chạy các ô (chạy lần lượt theo thứ tự)
- ❌ Không đọc kỹ thông báo lỗi
- ❌ Làm quá nhanh mà không hiểu
- ❌ Bỏ qua phần giải thích bằng Markdown
- ❌ Không lưu các sổ tay đã chỉnh sửa

**Mẹo gỡ lỗi**:
1. **Dịch vụ không chạy**: Kiểm tra `foundry server status`
2. **Lỗi nhập**: Xác minh môi trường ảo đã được kích hoạt
3. **Không tìm thấy mô hình**: Chạy `foundry model list` để liệt kê các mô hình đã tải
4. **Hiệu suất chậm**: Kiểm tra mức sử dụng RAM, đóng các ứng dụng khác
5. **Kết quả không như mong đợi**: Khởi động lại kernel và chạy tất cả ô từ đầu

---

## 🔗 Tài liệu bổ sung

### Tài liệu buổi thực hành

- **[Hướng dẫn chính của buổi thực hành](../Readme.md)** - Tổng quan, mục tiêu học tập, kết quả nghề nghiệp
- **[Ví dụ Python](../../../../Workshop/samples)** - Các tập lệnh Python tương ứng với từng phiên
- **[Hướng dẫn từng phiên](../../../../Workshop)** - Hướng dẫn chi tiết bằng Markdown (Session01-06)
- **[Tập lệnh](../../../../Workshop/scripts)** - Tiện ích xác thực và kiểm thử
- **[Khắc phục sự cố](./TROUBLESHOOTING.md)** - Các vấn đề thường gặp và giải pháp
- **[Bắt đầu nhanh](./quickstart.md)** - Hướng dẫn bắt đầu nhanh

### Tài liệu

- **[Tài liệu Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Tài liệu chính thức của Microsoft
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Tài liệu tham khảo về OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Tài liệu về mô hình nhúng
- **[RAGAS Framework](https://docs.ragas.io/)** - Các chỉ số đánh giá RAG

### Cộng đồng

- **[Thảo luận trên GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Đặt câu hỏi, chia sẻ dự án
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Hỗ trợ cộng đồng theo thời gian thực
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Hỏi đáp kỹ thuật

---

## 🎯 Đề xuất lộ trình học tập

### Lộ trình cho người mới bắt đầu (Bắt đầu tại đây)

1. **Session 01** - Khởi tạo trò chuyện
2. **Session 02** - Quy trình RAG
3. **Session 03** - Đánh giá chuẩn các mô hình

**Thời lượng**: ~2 giờ | **Trọng tâm**: Các mẫu nền tảng

---

### Lộ trình trung cấp

1. Hoàn thành lộ trình cho người mới bắt đầu
2. **Session 02** - Đánh giá RAG
3. **Session 04** - So sánh mô hình

**Thời lượng**: ~4 giờ | **Trọng tâm**: Chất lượng và tối ưu hóa

---

### Lộ trình nâng cao (Toàn bộ buổi thực hành)

1. Hoàn thành lộ trình trung cấp
2. **Session 05** - Bộ điều phối đa tác tử
3. **Session 06** - Bộ định tuyến mô hình
4. **Session 06** - Quy trình nhiều bước

**Thời lượng**: ~6 giờ | **Trọng tâm**: Các mẫu triển khai thực tế

---

### Lộ trình dự án tùy chỉnh

1. Hoàn thành lộ trình cho người mới bắt đầu (Sessions 01-03)
2. Chọn MỘT phiên nâng cao phù hợp với mục tiêu của bạn:
   - **Xây dựng ứng dụng RAG?** → Đánh giá ở Session 02
   - **Tối ưu hóa hiệu suất?** → So sánh ở Session 04
   - **Quy trình làm việc phức tạp?** → Bộ điều phối ở Session 05
   - **Kiến trúc có khả năng mở rộng?** → Bộ định tuyến + Quy trình ở Session 06

**Thời lượng**: ~3 giờ | **Trọng tâm**: Kỹ năng dành riêng cho dự án

---

## 📊 Các chỉ số thành công

Theo dõi tiến độ của bạn bằng các cột mốc sau:

- [ ] **Hoàn tất thiết lập** - Foundry Local đang chạy, đã cài đặt tất cả phần phụ thuộc
- [ ] **Trò chuyện đầu tiên** - Hoàn thành Session 01, trò chuyện truyền phát đang hoạt động
- [ ] **Đã xây dựng RAG** - Hoàn thành Session 02, hệ thống hỏi đáp tài liệu hoạt động bình thường
- [ ] **Đã đánh giá chuẩn các mô hình** - Hoàn thành Session 03, đã thu thập dữ liệu hiệu suất
- [ ] **Đã phân tích các đánh đổi** - Hoàn thành Session 04, đã lập tài liệu về tiêu chí lựa chọn mô hình
- [ ] **Đã điều phối các tác tử** - Hoàn thành Session 05, hệ thống đa tác tử đang hoạt động
- [ ] **Đã triển khai định tuyến** - Hoàn thành Session 06, tính năng lựa chọn mô hình thông minh hoạt động bình thường
- [ ] **Dự án tùy chỉnh** - Áp dụng các mẫu trong buổi thực hành vào trường hợp sử dụng của riêng bạn

---

## 🤝 Đóng góp

Bạn phát hiện vấn đề hoặc có đề xuất? Chúng tôi hoan nghênh mọi đóng góp!

- **Báo cáo vấn đề**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Đề xuất cải tiến**: [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Gửi PR**: Xem [Hướng dẫn đóng góp](../../AGENTS.md)

---

## 📄 Giấy phép

Buổi thực hành này là một phần của [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) kho lưu trữ và được cấp phép theo [MIT License](../../../../LICENSE).

---

**Sẵn sàng xây dựng các ứng dụng Edge AI đạt tiêu chuẩn triển khai thực tế?**  
**Bắt đầu với [Session 01: Khởi tạo trò chuyện](./session01_chat_bootstrap.ipynb) →**

---

*Cập nhật lần cuối: ngày 8 tháng 10 năm 2025 | Phiên bản buổi thực hành: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->