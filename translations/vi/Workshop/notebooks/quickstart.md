# Sổ tay Workshop - Hướng dẫn bắt đầu nhanh

## Mục lục

- [Điều kiện tiên quyết](#prerequisites)
- [Thiết lập ban đầu](#initial-setup)
- [Buổi 04: So sánh mô hình](#session-04-model-comparison)
- [Buổi 05: Bộ điều phối đa tác tử](#session-05-multi-agent-orchestrator)
- [Buổi 06: Định tuyến mô hình dựa trên ý định](#session-06-intent-based-model-routing)
- [Biến môi trường](#environment-variables)
- [Các lệnh thường dùng](#common-commands)

---

## Điều kiện tiên quyết

### 1. Cài đặt Foundry Local

**Windows:**
```bash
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
```

### 2. Cài đặt các phần phụ thuộc Python

```bash
cd Workshop
pip install -r requirements.txt
```

Hoặc cài đặt riêng từng gói:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Thiết lập ban đầu

### Khởi động dịch vụ Foundry Local

**Bắt buộc trước khi chạy bất kỳ notebook nào:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Đầu ra dự kiến:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Tải xuống và nạp mô hình

Notebook mặc định sử dụng các mô hình sau:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Xác minh thiết lập

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Buổi 04: So sánh mô hình

### Mục đích
So sánh hiệu năng giữa các mô hình ngôn ngữ nhỏ (SLM) và mô hình ngôn ngữ lớn (LLM).

### Thiết lập nhanh

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Chạy Notebook

1. **Mở** `session04_model_compare.ipynb` trong VS Code hoặc Jupyter
2. **Khởi động lại kernel** (Kernel → Khởi động lại Kernel)
3. **Chạy tất cả các ô** theo thứ tự

### Cấu hình chính

**Mô hình mặc định:**
- **SLM:** `phi-4-mini` (~RAM 4GB, nhanh hơn)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM, tối ưu bộ nhớ)

**Biến môi trường (không bắt buộc):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Đầu ra dự kiến

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Tùy chỉnh

**Sử dụng các mô hình khác:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Lời nhắc tùy chỉnh:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Danh sách kiểm tra xác thực

- [ ] Ô 12 hiển thị đúng mô hình (phi-4-mini, qwen2.5-1.5b)
- [ ] Ô 12 hiển thị đúng điểm cuối (cổng <port>)
- [ ] Chẩn đoán ở ô 16 đạt yêu cầu (✅ Dịch vụ đang chạy)
- [ ] Kiểm tra trước khi chạy ở ô 20 đạt yêu cầu (cả hai mô hình đều ổn)
- [ ] Phép so sánh ở ô 22 hoàn tất và hiển thị độ trễ
- [ ] Xác thực ở ô 24 hiển thị 🎉 TẤT CẢ KIỂM TRA ĐỀU ĐẠT!

### Thời gian ước tính
- **Lần chạy đầu tiên:** 5-10 phút (bao gồm thời gian tải mô hình)
- **Các lần chạy tiếp theo:** 1-2 phút

---

## Buổi 05: Bộ điều phối đa tác tử

### Mục đích
Minh họa sự cộng tác đa tác tử bằng Foundry Local SDK - các tác tử phối hợp để tạo ra kết quả hoàn thiện hơn.

### Thiết lập nhanh

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Chạy Notebook

1. **Mở** `session05_agents_orchestrator.ipynb`
2. **Khởi động lại kernel**
3. **Chạy tất cả các ô** theo thứ tự

### Cấu hình chính

**Thiết lập mặc định (Cùng một mô hình cho cả hai tác tử):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Thiết lập nâng cao (Các mô hình khác nhau):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Kiến trúc

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Đầu ra dự kiến

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Mở rộng

**Thêm tác tử:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Kiểm thử hàng loạt:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Thời gian ước tính
- **Lần chạy đầu tiên:** 3-5 phút
- **Các lần chạy tiếp theo:** 1-2 phút cho mỗi câu hỏi

---

## Buổi 06: Định tuyến mô hình dựa trên ý định

### Mục đích
Định tuyến thông minh lời nhắc đến các mô hình chuyên biệt dựa trên ý định được phát hiện.

### Thiết lập nhanh

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Lưu ý:** Buổi 06 mặc định sử dụng các mô hình CPU để đảm bảo khả năng tương thích tối đa.

### Chạy Notebook

1. **Mở** `session06_models_router.ipynb`
2. **Khởi động lại kernel**
3. **Chạy tất cả các ô** theo thứ tự

### Cấu hình chính

**Danh mục mặc định (Mô hình CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Lựa chọn thay thế (Mô hình GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Phát hiện ý định

Bộ định tuyến sử dụng các mẫu regex để phát hiện ý định:

| Ý định | Ví dụ về mẫu | Định tuyến đến |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Các trường hợp khác | qwen3-0.6b |

### Đầu ra dự kiến

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Tùy chỉnh

**Thêm ý định tùy chỉnh:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Bật theo dõi token:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Chuyển sang mô hình GPU

Nếu bạn có VRAM từ 8GB trở lên:

1. Trong **Ô #6**, hãy chú thích danh mục CPU
2. Bỏ chú thích danh mục GPU
3. Nạp các mô hình GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Khởi động lại kernel và chạy lại notebook

### Thời gian ước tính
- **Lần chạy đầu tiên:** 5-10 phút (tải mô hình)
- **Các lần chạy tiếp theo:** 30-60 giây cho mỗi lần kiểm tra

---

## Biến môi trường

### Cấu hình toàn cục

Thiết lập trước khi khởi động Jupyter/VS Code:

**Windows (Dấu nhắc lệnh):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Cấu hình trong Notebook

Thiết lập ở phần đầu của bất kỳ notebook nào:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Các lệnh thường dùng

### Quản lý dịch vụ

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Quản lý mô hình

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Kiểm tra điểm cuối

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Lệnh chẩn đoán

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Các phương pháp tối ưu

### Trước khi bắt đầu bất kỳ notebook nào

1. **Kiểm tra dịch vụ đang chạy:**
   ```bash
   foundry server status
   ```

2. **Xác minh các mô hình đã được nạp:**
   ```bash
   foundry model list
   ```

3. **Khởi động lại kernel notebook** nếu chạy lại

4. **Xóa tất cả đầu ra** để chạy sạch

### Quản lý tài nguyên

1. **Mặc định sử dụng mô hình CPU** để đảm bảo khả năng tương thích
2. **Chuyển sang mô hình GPU** chỉ khi bạn có VRAM từ 8GB trở lên
3. **Đóng các ứng dụng GPU khác** trước khi chạy
4. **Giữ dịch vụ luôn chạy** giữa các phiên notebook
5. **Theo dõi mức sử dụng tài nguyên** bằng Task Manager / nvidia-smi

### Khắc phục sự cố

1. **Luôn kiểm tra dịch vụ trước tiên** trước khi gỡ lỗi mã
2. **Khởi động lại kernel** nếu thấy cấu hình cũ
3. **Chạy lại các ô chẩn đoán** sau mọi thay đổi
4. **Kiểm tra tên mô hình** đảm bảo khớp với mô hình đã nạp
5. **Xác minh cổng điểm cuối** đảm bảo khớp với trạng thái dịch vụ

---

## Tham khảo nhanh: Bí danh mô hình

### Các mô hình thường dùng

| Bí danh | Kích thước | Phù hợp nhất cho | RAM/VRAM | Biến thể |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Trò chuyện tổng quát, tóm tắt | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Tạo mã, tái cấu trúc mã | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Tác vụ tổng quát, hiệu quả | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Nhanh, ít tốn tài nguyên | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Phân loại, ít tốn tài nguyên | 1-2GB | `-cpu`, `-cuda-gpu` |

### Tên biến thể

- **Tên cơ sở** (ví dụ: `phi-4-mini`): Tự động chọn biến thể phù hợp nhất với phần cứng của bạn
- **`-cpu`**: Tối ưu cho CPU, hoạt động ở mọi nơi
- **`-cuda-gpu`**: Tối ưu cho GPU NVIDIA, yêu cầu VRAM từ 8GB trở lên
- **`-npu`**: Tối ưu cho NPU Qualcomm, yêu cầu trình điều khiển NPU

**Khuyến nghị:** Sử dụng tên cơ sở (không có hậu tố) và để Foundry Local tự động chọn biến thể phù hợp nhất.

---

## Dấu hiệu thành công

Bạn đã sẵn sàng khi thấy:

✅ `foundry server status` hiển thị "running"
✅ `foundry model list` hiển thị các mô hình bạn cần
✅ Dịch vụ có thể truy cập tại điểm cuối chính xác
✅ Kiểm tra tình trạng trả về 200 OK
✅ Các ô chẩn đoán notebook đều đạt
✅ Không có lỗi kết nối trong đầu ra

---

## Nhận trợ giúp

### Tài liệu
- **Kho lưu trữ chính**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Tài liệu tham khảo CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Khắc phục sự cố**: Xem `troubleshooting.md` trong thư mục này

### Các vấn đề trên GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Cập nhật lần cuối:** Ngày 8 tháng 10 năm 2025
**Phiên bản:** Sổ tay Workshop 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->