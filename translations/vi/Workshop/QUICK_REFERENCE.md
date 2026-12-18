# Ví dụ hội thảo - Thẻ tham khảo nhanh

**Cập nhật lần cuối**: Ngày 8 tháng 10 năm 2025

---

## 🚀 Bắt đầu nhanh

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Tổng quan về ví dụ

| Buổi | Ví dụ | Mục đích | Thời gian |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Trò chuyện cơ bản + truyền phát | ~30 giây |
| 02 | `rag_pipeline.py` | RAG với embedding | ~45 giây |
| 02 | `rag_eval_ragas.py` | Đánh giá RAG | ~60 giây |
| 03 | `benchmark_oss_models.py` | Đánh giá hiệu năng mô hình | ~2 phút |
| 04 | `model_compare.py` | SLM so với LLM | ~45 giây |
| 05 | `agents_orchestrator.py` | Hệ thống đa tác tử | ~60 giây |
| 06 | `models_router.py` | Định tuyến ý định | ~45 giây |
| 06 | `models_pipeline.py` | Quy trình nhiều bước | ~60 giây |

---

## 🛠️ Biến môi trường

### Thiết yếu
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Riêng cho từng phiên
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Xác thực & kiểm thử

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Khắc phục sự cố

### Lỗi kết nối
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Lỗi nhập
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Không tìm thấy mô hình
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Hiệu suất chậm
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Các mẫu phổ biến

### Trò chuyện cơ bản
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Lấy client
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Xử lý lỗi
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Truyền phát
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Lựa chọn mô hình

| Mô hình | Kích thước | Phù hợp nhất cho | Tốc độ |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Phân loại nhanh | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Tạo mã nhanh | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Viết sáng tạo | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Mã, tái cấu trúc | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Tổng quát, tóm tắt | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Tổng quát, tóm tắt | ⚡⚡ |
| `qwen2.5-7b` | 7B | Suy luận phức tạp | ⚡ |

---

## 🔗 Tài nguyên

- **Tài liệu SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Tham chiếu nhanh**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Mẹo

1. **Lưu client vào bộ nhớ đệm**: `workshop_utils` sẽ lưu vào bộ nhớ đệm thay bạn
2. **Dùng mô hình nhỏ hơn**: Bắt đầu với `qwen3-0.6b` để kiểm thử
3. **Bật thống kê mức sử dụng**: Đặt `SHOW_USAGE=1` để theo dõi token
4. **Xử lý theo lô**: Xử lý tuần tự nhiều lời nhắc
5. **Giảm max_tokens**: Giúp giảm độ trễ để phản hồi nhanh

---

## 🎯 Quy trình mẫu

### Kiểm thử mọi thứ
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Đánh giá hiệu năng mô hình
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Quy trình RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Hệ thống đa tác tử
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Trợ giúp nhanh**: Chạy bất kỳ ví dụ nào bằng `--help` từ thư mục `samples` hoặc kiểm tra docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Tất cả ví dụ đã được cập nhật vào tháng 10 năm 2025 theo các phương pháp tốt nhất của Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->