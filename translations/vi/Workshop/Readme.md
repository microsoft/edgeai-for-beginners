# EdgeAI cho người mới bắt đầu - Hội thảo thực hành

> **Lộ trình học thực hành để xây dựng ứng dụng Edge AI sẵn sàng cho môi trường sản xuất**
>
> Nắm vững cách triển khai AI cục bộ với Microsoft Foundry Local, từ lần hoàn tất cuộc trò chuyện đầu tiên đến điều phối đa tác tử qua 6 buổi học tăng dần độ khó.

---

## 🎯 Giới thiệu

Chào mừng bạn đến với **Hội thảo EdgeAI cho người mới bắt đầu** - hướng dẫn thực hành giúp bạn xây dựng các ứng dụng thông minh chạy hoàn toàn trên phần cứng cục bộ. Hội thảo này biến các khái niệm Edge AI lý thuyết thành kỹ năng thực tế thông qua những bài tập tăng dần độ thử thách, sử dụng Microsoft Foundry Local và các mô hình ngôn ngữ nhỏ (SLM).

### Tại sao nên tham gia hội thảo này?

**Cuộc cách mạng Edge AI đã bắt đầu**

Các tổ chức trên khắp thế giới đang chuyển từ AI phụ thuộc vào đám mây sang điện toán biên vì ba lý do quan trọng:

1. **Quyền riêng tư và tuân thủ** - Xử lý dữ liệu nhạy cảm tại chỗ mà không truyền lên đám mây (HIPAA, GDPR, quy định tài chính)
2. **Hiệu năng** - Loại bỏ độ trễ mạng (50–500 ms tại chỗ so với 500–2000 ms cho một lượt khứ hồi qua đám mây)
3. **Kiểm soát chi phí** - Loại bỏ chi phí API tính theo token và mở rộng quy mô mà không phát sinh chi phí đám mây

**Nhưng Edge AI có những điểm khác biệt**

Chạy AI tại chỗ đòi hỏi những kỹ năng mới:
- Lựa chọn và tối ưu hóa mô hình phù hợp với giới hạn tài nguyên
- Quản lý dịch vụ cục bộ và tăng tốc phần cứng
- Thiết kế prompt cho các mô hình nhỏ hơn
- Các mẫu triển khai sản xuất cho thiết bị biên

**Hội thảo này trang bị những kỹ năng đó**

Qua sáu buổi học tập trung, bạn sẽ tiến từ một ví dụ trò chuyện cục bộ cơ bản đến so sánh mô hình, truy xuất và các mẫu đa tác tử. Hãy chọn bài tập tùy chọn phù hợp với thiết lập và thời gian bạn có.

---

## 📚 Mục tiêu học tập

Sau khi hoàn thành hội thảo này, bạn sẽ có thể:

### Năng lực cốt lõi
1. **Triển khai và quản lý dịch vụ AI cục bộ**
   - Cài đặt và cấu hình Microsoft Foundry Local
   - Chọn mô hình phù hợp để triển khai ở biên
   - Quản lý vòng đời mô hình (tải xuống, nạp, lưu vào bộ nhớ đệm)
   - Theo dõi mức sử dụng tài nguyên và tối ưu hóa hiệu năng

2. **Xây dựng ứng dụng ứng dụng AI**
   - Triển khai tính năng hoàn tất cuộc trò chuyện tương thích với OpenAI tại chỗ
   - Thiết kế prompt hiệu quả cho các mô hình ngôn ngữ nhỏ
   - Xử lý phản hồi truyền liên tục để cải thiện trải nghiệm người dùng
   - Tích hợp mô hình cục bộ vào các ứng dụng hiện có

3. **Tạo hệ thống RAG (Retrieval Augmented Generation) (Tạo sinh tăng cường truy xuất)**
   - Xây dựng tìm kiếm ngữ nghĩa bằng embedding
   - Dựa trên kiến thức chuyên ngành để tạo phản hồi cho LLM
   - Đánh giá chất lượng RAG bằng các chỉ số tiêu chuẩn trong ngành
   - Mở rộng từ nguyên mẫu đến môi trường sản xuất

4. **Tối ưu hóa hiệu năng mô hình**
   - Đánh giá nhiều mô hình cho trường hợp sử dụng của bạn
   - Đo độ trễ, thông lượng và thời gian tạo token đầu tiên
   - Chọn mô hình tối ưu dựa trên tốc độ/và chất lượng
   - So sánh các đánh đổi giữa SLM và LLM trong những tình huống thực tế

5. **Điều phối hệ thống đa tác tử**
   - Thiết kế các tác tử chuyên biệt cho những nhiệm vụ khác nhau
   - Triển khai bộ nhớ tác tử và quản lý ngữ cảnh
   - Điều phối tác tử trong các quy trình làm việc phức tạp
   - Định tuyến yêu cầu một cách thông minh qua nhiều mô hình

6. **Triển khai giải pháp sẵn sàng cho môi trường sản xuất**
   - Triển khai xử lý lỗi và logic thử lại
   - Theo dõi mức sử dụng token và tài nguyên hệ thống
   - Xây dựng kiến trúc có khả năng mở rộng với mẫu model-as-tools
   - Lập kế hoạch chuyển đổi từ biên sang mô hình lai (biên + đám mây)

---

## 🎓 Kết quả học tập

### Bạn sẽ xây dựng gì

Đến cuối hội thảo này, bạn sẽ tạo được:

| Buổi học | Sản phẩm bàn giao | Kỹ năng thể hiện |
|---------|-------------|---------------------|
| **1** | Ứng dụng trò chuyện có truyền liên tục | Thiết lập dịch vụ, hoàn tất cơ bản, trải nghiệm truyền liên tục |
| **2** | Hệ thống RAG có đánh giá | Embedding, tìm kiếm ngữ nghĩa, chỉ số chất lượng |
| **3** | Bộ công cụ đánh giá đa mô hình | Đo hiệu năng, so sánh mô hình |
| **4** | Công cụ so sánh SLM và LLM | Phân tích đánh đổi, chiến lược tối ưu hóa |
| **5** | Bộ điều phối đa tác tử | Thiết kế tác tử, quản lý bộ nhớ, điều phối |
| **6** | Hệ thống định tuyến thông minh | Phát hiện ý định, lựa chọn mô hình, khả năng mở rộng |

### Ma trận năng lực

| Trình độ kỹ năng | Buổi 1–2 | Buổi 3–4 | Buổi 5–6 |
|-------------|-------------|-------------|-------------|
| **Người mới bắt đầu** | ✅ Thiết lập và kiến thức cơ bản | ⚠️ Thử thách | ❌ Quá nâng cao |
| **Trung cấp** | ✅ Ôn tập nhanh | ✅ Nội dung học cốt lõi | ⚠️ Mục tiêu mở rộng |
| **Nâng cao** | ✅ Hoàn thành dễ dàng | ✅ Tinh chỉnh | ✅ Các mẫu triển khai sản xuất |

### Kỹ năng sẵn sàng cho sự nghiệp

**Sau hội thảo này, bạn sẽ sẵn sàng để:**

✅ **Xây dựng ứng dụng ưu tiên quyền riêng tư**
- Ứng dụng y tế xử lý PHI/PII tại chỗ
- Dịch vụ tài chính đáp ứng yêu cầu tuân thủ
- Hệ thống chính phủ cần chủ quyền dữ liệu

✅ **Tối ưu hóa cho môi trường biên**
- Thiết bị IoT có tài nguyên hạn chế
- Ứng dụng di động ưu tiên hoạt động ngoại tuyến
- Hệ thống thời gian thực có độ trễ thấp

✅ **Thiết kế kiến trúc thông minh**
- Hệ thống đa tác tử cho quy trình làm việc phức tạp
- Triển khai kết hợp biên và đám mây
- Hạ tầng AI tối ưu chi phí

✅ **Dẫn dắt các sáng kiến Edge AI**
- Đánh giá tính khả thi của Edge AI cho dự án
- Chọn mô hình và khung công tác phù hợp
- Thiết kế kiến trúc giải pháp AI cục bộ có khả năng mở rộng

---

## 🗺️ Cấu trúc hội thảo

### Tổng quan các buổi học (6 buổi × 30 phút = 3 giờ)

| Buổi học | Chủ đề | Trọng tâm | Thời lượng |
|---------|-------|-------|----------|
| **1** | Bắt đầu với Foundry Local | Cài đặt, xác thực, lần hoàn tất đầu tiên | 30 phút |
| **2** | Xây dựng giải pháp AI với RAG | Kỹ thuật prompt, embedding, đánh giá | 30 phút |
| **3** | Mô hình mã nguồn mở | Khám phá, đánh giá, lựa chọn mô hình | 30 phút |
| **4** | Mô hình tiên tiến | SLM và LLM, tối ưu hóa, khung công tác | 30 phút |
| **5** | Tác tử ứng dụng AI | Thiết kế tác tử, điều phối, bộ nhớ | 30 phút |
| **6** | Mô hình làm công cụ | Định tuyến, kết hợp chuỗi, chiến lược mở rộng | 30 phút |

---

## 🚀 Bắt đầu nhanh

### Điều kiện tiên quyết

**Yêu cầu hệ thống:**
- **Hệ điều hành**: Windows 10/11, macOS 11+ hoặc Linux (Ubuntu 20.04+)
- **RAM**: Tối thiểu 8GB, khuyến nghị 16GB trở lên
- **Dung lượng lưu trữ**: Còn trống từ 10GB để lưu mô hình
- **CPU**: Bộ xử lý hiện đại hỗ trợ AVX2
- **GPU** (tùy chọn): tương thích với CUDA hoặc NPU Qualcomm để tăng tốc

**Yêu cầu phần mềm:**
- **Python 3.11+** ([Tải xuống](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Hướng dẫn cài đặt](#1-install-foundry-local))
- **Git** ([Tải xuống](https://git-scm.com/downloads))
- **Visual Studio Code** (khuyến nghị) ([Tải xuống](https://code.visualstudio.com/))

### Thiết lập trong 3 bước

#### 1. Cài đặt Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Xác minh cài đặt:**
```bash
foundry --version
foundry server status
```

**Khởi động Foundry Local cho ví dụ này bằng một cổng được chỉ định rõ ràng**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Xác minh dịch vụ đang hoạt động:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Tìm các mô hình hiện có**
Để xem những mô hình nào có trong phiên bản Foundry Local của bạn, hãy truy vấn điểm cuối models:

```bash
# cmd/bash/powershell
foundry model list
```

Sử dụng điểm cuối web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Sao chép kho lưu trữ và cài đặt các phần phụ thuộc

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Chạy ví dụ đầu tiên

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Thành công!** Bạn sẽ thấy phản hồi truyền liên tục về Edge AI.

---

## 📦 Tài nguyên hội thảo

### Ví dụ Python

Các ví dụ thực hành theo từng bước minh họa từng khái niệm:

| Buổi học | Ví dụ | Mô tả | Thời gian chạy |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Trò chuyện cơ bản và truyền liên tục | ~30 giây |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG với embedding | ~45 giây |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Đánh giá chất lượng RAG | ~60 giây |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Đánh giá đa mô hình | ~2–3 phút |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | So sánh SLM và LLM | ~45 giây |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Hệ thống đa tác tử | ~60 giây |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Định tuyến dựa trên ý định | ~45 giây |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Quy trình nhiều bước | ~60 giây |

### Sổ tay Jupyter

Khám phá tương tác kèm giải thích và hình ảnh trực quan:

| Buổi học | Sổ tay | Mô tả | Độ khó |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Kiến thức cơ bản về trò chuyện và truyền liên tục | ⭐ Người mới bắt đầu |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Xây dựng hệ thống RAG | ⭐⭐ Trung cấp |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Đánh giá chất lượng RAG | ⭐⭐ Trung cấp |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Đánh giá mô hình | ⭐⭐ Trung cấp |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | So sánh mô hình | ⭐⭐ Trung cấp |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Điều phối tác tử | ⭐⭐⭐ Nâng cao |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Định tuyến ý định | ⭐⭐⭐ Nâng cao |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Điều phối quy trình | ⭐⭐⭐ Nâng cao |

### Tài liệu

Hướng dẫn và tài liệu tham khảo toàn diện:

| Tài liệu | Mô tả | Dùng khi nào |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Hướng dẫn thiết lập nhanh | Bắt đầu từ đầu |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Bảng tra cứu nhanh lệnh và API | Cần câu trả lời nhanh |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Mẫu và ví dụ về SDK | Khi viết mã |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Hướng dẫn biến môi trường | Khi cấu hình các ví dụ |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Các sự cố thường gặp và cách khắc phục | Khi gỡ lỗi |

---

## 🎓 Đề xuất lộ trình học tập

### Dành cho người mới bắt đầu (3–4 giờ)
1. ✅ Buổi 1: Bắt đầu (tập trung vào thiết lập và trò chuyện cơ bản)
2. ✅ Buổi 2: Kiến thức cơ bản về RAG (ban đầu có thể bỏ qua phần đánh giá)
3. ✅ Buổi 3: Đánh giá mô hình cơ bản (chỉ 2 mô hình)
4. ⏭️ Tạm thời bỏ qua Buổi 4–6
5. 🔄 Quay lại Buổi 4–6 sau khi xây dựng ứng dụng đầu tiên

### Dành cho nhà phát triển trình độ trung cấp (3 giờ)
1. ⚡ Buổi 1: Xác thực nhanh thiết lập
2. ✅ Buổi 2: Hoàn thiện quy trình RAG kèm đánh giá
3. ✅ Buổi 3: Bộ công cụ đánh giá đầy đủ
4. ✅ Buổi 4: Tối ưu hóa mô hình
5. ✅ Buổi 5–6: Tập trung vào các mẫu kiến trúc

### Dành cho người thực hành nâng cao (2–3 giờ)
1. ⚡ Buổi 1–3: Ôn tập và xác thực nhanh
2. ✅ Buổi 4: Đi sâu vào tối ưu hóa
3. ✅ Buổi 5: Kiến trúc đa tác tử
4. ✅ Buổi 6: Các mẫu triển khai sản xuất và mở rộng quy mô
5. 🚀 Mở rộng: Xây dựng logic định tuyến tùy chỉnh và triển khai kết hợp

---

## Bộ tài liệu các buổi hội thảo (Các buổi thực hành tập trung 30 phút)

Nếu bạn theo định dạng hội thảo rút gọn gồm 6 buổi, hãy sử dụng các hướng dẫn chuyên biệt này (mỗi hướng dẫn tương ứng và bổ trợ cho các tài liệu mô-đun tổng quát ở trên):

| Buổi hội thảo | Hướng dẫn | Trọng tâm chính |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Cài đặt, xác thực, chạy phi và GPT-OSS-20B, tăng tốc |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Kỹ thuật prompt, mẫu RAG, tạo cơ sở dữ liệu từ CSV và tài liệu, chuyển đổi |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Tích hợp Hugging Face, đánh giá, lựa chọn mô hình |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM và LLM, WebGPU, RAG với Chainlit, tăng tốc ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Vai trò tác tử, bộ nhớ, công cụ, điều phối |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Định tuyến, kết hợp chuỗi, lộ trình mở rộng lên Azure |

Mỗi tệp phiên bao gồm: phần tóm tắt, mục tiêu học tập, quy trình demo 30 phút, dự án khởi đầu, danh sách kiểm tra xác thực, khắc phục sự cố và tài liệu tham khảo về Foundry Local Python SDK chính thức.

### Script mẫu

Cài đặt các phần phụ thuộc của hội thảo (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Nếu chạy dịch vụ Foundry Local trên một máy (Windows) khác hoặc máy ảo với macOS, hãy xuất endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Phiên | Tập lệnh((các)) | Mô tả |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Khởi tạo dịch vụ và chat truyền phát |
| 2 | `samples/session02/rag_pipeline.py` | RAG tối giản (embedding trong bộ nhớ) |
|   | `samples/session02/rag_eval_ragas.py` | Đánh giá RAG bằng các chỉ số ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Đánh giá chuẩn độ trễ và thông lượng đa mô hình |
| 4 | `samples/session04/model_compare.py` | So sánh SLM với LLM (độ trễ và đầu ra mẫu) |
| 5 | `samples/session05/agents_orchestrator.py` | Quy trình nghiên cứu → biên tập với hai tác nhân |
| 6 | `samples/session06/models_router.py` | Bản demo định tuyến dựa trên ý định |
|   | `samples/session06/models_pipeline.py` | Lập kế hoạch nhiều bước/thực thi/chuỗi tinh chỉnh |

### Biến môi trường (Dùng chung trong các mẫu)

| Biến | Mục đích | Ví dụ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Bí danh mô hình đơn mặc định cho các mẫu cơ bản | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM tường minh so với mô hình lớn hơn để so sánh | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Danh sách bí danh phân tách bằng dấu phẩy để đánh giá chuẩn | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Số lần lặp đánh giá chuẩn cho mỗi mô hình | `3` |
| `BENCH_PROMPT` | Prompt dùng trong quá trình đánh giá chuẩn | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Mô hình embedding sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Ghi đè truy vấn kiểm thử cho quy trình RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Ghi đè truy vấn cho quy trình tác nhân | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Bí danh mô hình cho tác nhân nghiên cứu | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Bí danh mô hình cho tác nhân biên tập (có thể khác nhau) | `gpt-oss-20b` |
| `SHOW_USAGE` | Khi `1`, in mức sử dụng token cho mỗi lần hoàn tất | `1` |
| `RETRY_ON_FAIL` | Khi `1`, thử lại một lần nếu gặp lỗi chat tạm thời | `1` |
| `RETRY_BACKOFF` | Số giây chờ trước khi thử lại | `1.0` |

Nếu không đặt biến, các script sẽ dùng những giá trị mặc định hợp lý. Với bản demo một mô hình, thông thường bạn chỉ cần `FOUNDRY_LOCAL_ALIAS`.

### Mô-đun tiện ích

Tất cả mẫu hiện dùng chung một trình trợ giúp `samples/workshop_utils.py` cung cấp:

* Đã lưu vào bộ nhớ đệm `FoundryLocalManager` + tạo ứng dụng OpenAI
* `chat_once()` trình trợ giúp có tùy chọn thử lại và in mức sử dụng
* Báo cáo mức sử dụng token đơn giản (bật bằng `SHOW_USAGE=1`)

Điều này giảm trùng lặp và làm nổi bật các phương pháp hay nhất để điều phối mô hình cục bộ hiệu quả.

## Các cải tiến tùy chọn (Dùng chung cho các phiên)

| Chủ đề | Cải tiến | Phiên | Biến môi trường / Bật/tắt |
|-------|-------------|----------|--------------|
| Tính xác định | Nhiệt độ cố định + bộ prompt ổn định | 1–6 | Đặt `temperature=0`, `top_p=1` |
| Khả năng quan sát mức sử dụng token | Chi phí nhất quán/giảng dạy về hiệu quả | 1–6 | `SHOW_USAGE=1` |
| Token đầu tiên dạng truyền phát | Chỉ số độ trễ cảm nhận | 1,3,4,6 | `BENCH_STREAM=1` (đánh giá chuẩn) |
| Khả năng phục hồi khi thử lại | Xử lý khởi động nguội tạm thời | Tất cả | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Tác nhân đa mô hình | Chuyên môn hóa vai trò không đồng nhất | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Định tuyến thích ứng | Ý định + tiêu chí chi phí | 6 | Mở rộng bộ định tuyến với logic nâng cấp |
| Bộ nhớ vector | Gợi nhớ ngữ nghĩa dài hạn | 2,5,6 | Tích hợp FAISS/Chỉ mục embedding Chroma |
| Xuất dấu vết | Kiểm tra và đánh giá | 2,5,6 | Thêm từng bước dưới dạng JSON lines |
| Thang đánh giá chất lượng | Theo dõi định tính | 3–6 | Prompt chấm điểm thứ cấp |
| Kiểm thử nhanh | Xác thực nhanh trước hội thảo | Tất cả | `python Workshop/tests/smoke.py` |

### Bắt đầu nhanh có tính xác định

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Kỳ vọng số lượng token ổn định khi lặp lại các đầu vào giống hệt nhau.

### Đánh giá RAG (Phiên 2)

Dùng `rag_eval_ragas.py` để tính mức độ liên quan của câu trả lời, tính trung thực và độ chính xác ngữ cảnh trên một tập dữ liệu tổng hợp nhỏ:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Mở rộng bằng cách cung cấp JSONL lớn hơn gồm câu hỏi, ngữ cảnh và câu trả lời chuẩn, sau đó chuyển đổi sang Hugging Face `Dataset`.

## Phụ lục về độ chính xác lệnh CLI

Hội thảo cố ý chỉ sử dụng các lệnh CLI Foundry Local / ổn định hiện được tài liệu hóa.

### Các lệnh ổn định được tham chiếu

| Danh mục | Lệnh | Mục đích |
|----------|---------|---------|
| Cốt lõi | `foundry --version` | Hiển thị phiên bản đã cài đặt |
| Dịch vụ | `foundry server start` | Khởi động dịch vụ cục bộ (nếu không tự động) |
| Dịch vụ | `foundry server status` | Hiển thị trạng thái dịch vụ |
| Mô hình | `foundry model list` | Liệt kê danh mục / các mô hình khả dụng |
| Mô hình | `foundry model download <alias>` | Tải trọng số mô hình xuống bộ nhớ đệm |
| Mô hình | `foundry run <alias>` | Chạy một mô hình; CLI sẽ tải xuống nếu cần |
| Mô hình | `foundry model unload <alias>` | Gỡ mô hình khỏi bộ nhớ |
| Mô hình | `foundry complete <model> "<prompt>"` | Gửi prompt một lần |
| Dịch vụ | `foundry server stop` | Dừng máy chủ Foundry Local |
| Bộ nhớ đệm | `foundry cache remove <alias>` | Xóa mô hình đã lưu trong bộ nhớ đệm |
| Bộ nhớ đệm | `foundry cache list` | Liệt kê các mô hình đã lưu (đã tải xuống) mô hình |

### Mẫu prompt một lần

Thay vì dùng một lệnh con `model chat` đã bị khai tử, hãy dùng:

```powershell
foundry complete <alias> "Your question here"
```

Lệnh này thực hiện một chu kỳ/phản hồi cho một prompt duy nhất rồi thoát.

### Đã loại bỏ / Các mẫu cần tránh

| Không còn được khuyến nghị / Không được tài liệu hóa | Thay thế / Hướng dẫn |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Dùng lệnh `foundry model list` |
| `foundry model list --cached` | Dùng `foundry cache list` |
| `foundry model stats <model>` | Dùng script Python đánh giá chuẩn + công cụ hệ điều hành (Trình quản lý tác vụ / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Đánh giá chuẩn và đo từ xa

- Độ trễ, p95, token/giây: `samples/session03/benchmark_oss_models.py`
- Độ trễ token đầu tiên (truyền phát): đặt `BENCH_STREAM=1`
- Mức sử dụng tài nguyên: công cụ giám sát hệ điều hành (Trình quản lý tác vụ, Activity Monitor, `nvidia-smi`).

Khi các lệnh đo từ xa CLI mới ổn định ở dự án upstream, có thể tích hợp chúng với những chỉnh sửa tối thiểu vào tài liệu Markdown của các phiên.

### Bộ bảo vệ kiểm tra lint tự động

Một công cụ lint tự động ngăn các mẫu CLI đã bị khai tử xuất hiện trở lại trong các khối mã có hàng rào của tệp Markdown:

Script: `Workshop/scripts/lint_markdown_cli.py`

Các mẫu đã bị khai tử sẽ bị chặn bên trong các hàng rào mã.

Các phương án thay thế được đề xuất:
| Không còn được khuyến nghị | Thay thế |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Script đánh giá chuẩn + công cụ hệ thống |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Chạy cục bộ:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` chạy mỗi khi có lần đẩy mã và PR.

Hook pre-commit tùy chọn:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Bảng chuyển đổi nhanh từ CLI sang SDK

| Tác vụ | Lệnh CLI một dòng | Tương đương trong SDK (Python) tương đương | Ghi chú |
|------|---------------|-------------------------|-------|
| Chạy mô hình một lần (prompt) | `foundry complete qwen3-0.6b "Hello"` | Khởi tạo `FoundryLocalManager` bằng `Configuration`, dùng `manager.catalog.get_model("qwen3-0.6b")`, tải xuống/tải mô hình, gọi `manager.start_web_service()`, sau đó dùng `manager.urls[0] + "/v1"` | Mẫu singleton SDK 2.5.0 và dịch vụ web tùy chọn |
| Tải xuống (bộ nhớ đệm) mô hình | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Tìm mô hình trong danh mục SDK |
| Liệt kê danh mục | `foundry model list` | `# use manager for each alias or maintain known list` | CLI tổng hợp kết quả; SDK hiện khởi tạo riêng từng bí danh |
| Liệt kê các mô hình đã lưu trong bộ nhớ đệm | `foundry cache list` | Dùng Foundry Local CLI để kiểm tra các mô hình đã tải xuống | SDK 2.5.0 quản lý mô hình thông qua danh mục |
| Lấy URL endpoint | (ngầm định) | `manager.urls[0] + "/v1"` | Yêu cầu cấu hình dịch vụ web tùy chọn |
| Làm nóng mô hình | `foundry run <alias>` sau đó là prompt đầu tiên | `chat_once(alias, messages=[...])` (tiện ích) | Các tiện ích xử lý bước làm nóng độ trễ nguội ban đầu |
| Đo độ trễ | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (hoặc script xuất mới) | Ưu tiên dùng script để có chỉ số nhất quán |
| Dừng / gỡ mô hình | `foundry model unload <alias>` | (Không hỗ trợ – khởi động lại dịch vụ / tiến trình) | Thông thường không cần thiết cho quy trình hội thảo |
| Lấy mức sử dụng token | (xem đầu ra) | `resp.usage.total_tokens` | Được cung cấp nếu phần phụ trợ trả về đối tượng usage |

## Xuất Markdown đánh giá chuẩn

Dùng script `Workshop/scripts/export_benchmark_markdown.py` để chạy một lượt đánh giá chuẩn mới (cùng logic với `samples/session03/benchmark_oss_models.py`) và xuất bảng Markdown thân thiện với GitHub cùng JSON thô.

### Ví dụ

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Các tệp được tạo:
| Tệp | Nội dung |
|------|----------|
| `benchmark_report.md` | Bảng Markdown + gợi ý diễn giải |
| `benchmark_report.json` | Mảng chỉ số thô (để so sánh khác biệt / theo dõi xu hướng) |

Đặt `BENCH_STREAM=1` trong môi trường để đưa độ trễ token đầu tiên vào nếu được hỗ trợ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->