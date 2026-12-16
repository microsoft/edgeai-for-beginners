# Hướng dẫn bắt đầu nhanh Workshop

## Điều kiện tiên quyết

### 1. Cài đặt Foundry Local

Làm theo hướng dẫn cài đặt chính thức:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Cài đặt các phần phụ thuộc Python

Từ thư mục Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Chạy các mẫu Workshop

### Buổi 01: Trò chuyện cơ bản

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Biến môi trường:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Buổi 02: Quy trình RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Biến môi trường:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Buổi 02: Đánh giá RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Lưu ý**: Yêu cầu cài đặt thêm các phần phụ thuộc bằng `requirements.txt`

### Buổi 03: Đo điểm chuẩn

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Biến môi trường:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Đầu ra**: JSON gồm các chỉ số độ trễ, thông lượng và thời gian đến token đầu tiên

### Buổi 04: So sánh mô hình

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Biến môi trường:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Buổi 05: Điều phối đa tác tử

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Biến môi trường:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Buổi 06: Bộ định tuyến mô hình

```bash
cd Workshop/samples
python -m session06.models_router
```

**Kiểm thử logic định tuyến** với nhiều ý định (mã, tóm tắt, phân loại)

### Buổi 06: Quy trình

```bash
python -m session06.models_pipeline
```

**Quy trình nhiều bước phức tạp** với lập kế hoạch, thực thi và tinh chỉnh

## Tập lệnh

### Xuất báo cáo đo điểm chuẩn

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Đầu ra**: Bảng Markdown + các chỉ số JSON

### Kiểm tra các mẫu CLI trong Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Mục đích**: Phát hiện các mẫu CLI không còn được khuyến nghị trong tài liệu

## Kiểm thử

### Kiểm thử nhanh

```bash
cd Workshop
python -m tests.smoke
```

**Kiểm thử**: Chức năng cơ bản của các mẫu chính

## Khắc phục sự cố

### Dịch vụ không chạy

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Lỗi nhập mô-đun

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Lỗi kết nối

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Không tìm thấy mô hình

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Tham chiếu biến môi trường

### Cấu hình cốt lõi
| Biến | Mặc định | Mô tả |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Thay đổi tùy trường hợp | Bí danh mô hình cần sử dụng |
| `FOUNDRY_LOCAL_ENDPOINT` | (trống) | Kết nối với dịch vụ tương thích OpenAI hiện có |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL liên kết dịch vụ SDK cục bộ tùy chọn |
| `SHOW_USAGE` | `0` | Hiển thị thống kê mức sử dụng token |
| `RETRY_ON_FAIL` | `1` | Bật logic thử lại |
| `RETRY_BACKOFF` | `1.0` | Độ trễ ban đầu trước khi thử lại (giây) |

### Theo từng buổi
| Biến | Mặc định | Mô tả |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Mô hình embedding |
| `RAG_QUESTION` | Xem mẫu | Câu hỏi kiểm thử RAG |
| `BENCH_MODELS` | Thay đổi tùy trường hợp | Các mô hình, phân tách bằng dấu phẩy |
| `BENCH_ROUNDS` | `3` | Số lần lặp đo điểm chuẩn |
| `BENCH_PROMPT` | Xem mẫu | Lời nhắc đo điểm chuẩn |
| `BENCH_STREAM` | `0` | Đo độ trễ đến token đầu tiên |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Mô hình tác tử chính |
| `AGENT_MODEL_EDITOR` | Chính | Mô hình tác tử biên tập |
| `SLM_ALIAS` | `qwen3-0.6b` | Mô hình ngôn ngữ nhỏ |
| `LLM_ALIAS` | `qwen2.5-7b` | Mô hình ngôn ngữ lớn |
| `COMPARE_PROMPT` | Xem mẫu | Lời nhắc so sánh |

## Các mô hình được đề xuất

### Phát triển và kiểm thử
- **qwen3-0.6b** - Điểm khởi đầu nhỏ, có thể chạy trên CPU
- **phi-4-mini** - Cân bằng giữa chất lượng và tốc độ
- **qwen2.5-0.5b** - Rất nhanh khi phân loại
- **qwen3-1.7b** - Tùy chọn Qwen 3 lớn hơn

### Các tình huống sản xuất
- **phi-4-mini** - Mục đích chung
- **qwen2.5-coder-0.5b** - Tạo mã
- **qwen2.5-7b** - Phản hồi chất lượng cao

## Tài liệu SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Nhận trợ giúp

1. Kiểm tra trạng thái dịch vụ: `foundry server status`
2. Xem nhật ký: Kiểm tra nhật ký dịch vụ Foundry Local
3. Xem tài liệu SDK: https://github.com/microsoft/Foundry-Local
4. Xem lại mã mẫu: Tất cả các mẫu đều có docstring chi tiết

## Các bước tiếp theo

1. Hoàn thành lần lượt tất cả các buổi Workshop
2. Thử nghiệm với các mô hình khác nhau
3. Điều chỉnh các mẫu cho phù hợp với trường hợp sử dụng của bạn

---

**Cập nhật lần cuối**: 2025-01-08  
**Phiên bản Workshop**: Mới nhất  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->