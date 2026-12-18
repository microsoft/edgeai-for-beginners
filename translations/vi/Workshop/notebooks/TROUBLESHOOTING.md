# Sổ tay Workshop - Hướng dẫn khắc phục sự cố

## Mục lục

- [Các sự cố thường gặp và cách giải quyết](#common-issues-and-solutions)
- [Các sự cố riêng của Buổi 04](#session-04-specific-issues)
- [Các sự cố riêng của Buổi 05](#session-05-specific-issues)
- [Các sự cố riêng của Buổi 06](#session-06-specific-issues)
- [Các sự cố riêng theo phần cứng](#hardware-specific-issues)
- [Lệnh chẩn đoán](#diagnostic-commands)
- [Nhận trợ giúp](#getting-help)

---

## Các sự cố thường gặp và cách giải quyết

### 🔴 Hết bộ nhớ CUDA

**Thông báo lỗi:**
```
CUDA failure 2: out of memory
```

**Nguyên nhân gốc rễ:** GPU không có đủ VRAM để tải mô hình.

**Giải pháp:**

#### Tùy chọn 1: Dùng các phiên bản CPU (Được khuyến nghị)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Tùy chọn 2: Dùng mô hình nhỏ hơn trên GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Tùy chọn 3: Giải phóng bộ nhớ GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Tùy chọn 4: Tăng bộ nhớ GPU (nếu có thể)
- Đóng các tab trình duyệt, trình chỉnh sửa video hoặc ứng dụng GPU khác
- Giảm hiệu ứng hình ảnh của Windows
- Dùng GPU chuyên dụng nếu bạn có cả GPU tích hợp và GPU chuyên dụng

---

### 🔴 APIConnectionError: Lỗi kết nối

**Thông báo lỗi:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Nguyên nhân gốc rễ:** Dịch vụ Foundry Local chưa chạy hoặc không thể truy cập.

**Giải pháp:**

#### Bước 1: Kiểm tra trạng thái dịch vụ
```bash
foundry server status
```

#### Bước 2: Khởi động dịch vụ nếu đang dừng
```bash
foundry server start
```

#### Bước 3: Xác minh điểm cuối
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Bước 4: Tải các mô hình cần thiết
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Bước 5: Khởi động lại kernel notebook
Sau khi khởi động dịch vụ và tải mô hình, hãy khởi động lại kernel notebook rồi chạy lại tất cả các ô.

---

### 🔴 Không tìm thấy mô hình trong danh mục

**Thông báo lỗi:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Nguyên nhân gốc rễ:** Mô hình chưa được tải xuống hoặc nạp vào Foundry Local.

**Giải pháp:**

#### Tùy chọn 1: Tải xuống và nạp mô hình
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Tùy chọn 2: Dùng chế độ tự động chọn
Cập nhật CATALOG để dùng tên mô hình cơ sở (mà không có `-cpu` hậu tố):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK sẽ tự động chọn biến thể phù hợp nhất (CPU, GPU hoặc NPU) với phần cứng của bạn.

---

### 🔴 HttpResponseError: 500 - Tải mô hình không thành công

**Thông báo lỗi:**
```
HttpResponseError: 500 - Failed loading model
```

**Nguyên nhân gốc rễ:** Tệp mô hình bị hỏng hoặc không tương thích với phần cứng.

**Giải pháp:**

#### Tải lại mô hình
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Dùng biến thể khác
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Không tìm thấy mô-đun

**Thông báo lỗi:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Nguyên nhân gốc rễ:** Gói foundry-local-sdk chưa được cài đặt.

**Giải pháp:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Yêu cầu đầu tiên chậm

**Triệu chứng:** Lần tạo nội dung đầu tiên mất hơn 30 giây, các lần sau nhanh.

**Nguyên nhân gốc rễ:** Đây là hành vi bình thường - dịch vụ đang tải mô hình vào bộ nhớ ở yêu cầu đầu tiên.

**Giải pháp:**

#### Nạp sẵn mô hình
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Để dịch vụ luôn chạy
```bash
# Start service manually and leave it running
foundry server start
```

---

## Các sự cố riêng của Buổi 04

### Cấu hình cổng không chính xác

**Sự cố:** Notebook đang dùng điểm cuối cũ hoặc không chính xác.

**Giải pháp:**

1. Kiểm tra điểm cuối mà Foundry Local đang sử dụng:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Cập nhật Ô 10 trong notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Khởi động lại kernel và chạy lại các ô 6, 8, 10, 12, 16, 20, 22

---

### Chọn sai mô hình

**Sự cố:** Notebook hiển thị gpt-oss-20b hoặc qwen2.5-7b thay vì qwen2.5-1.5b

**Giải pháp:**

1. Khởi động lại kernel notebook (xóa trạng thái biến cũ)
2. Chạy lại Ô 10 (Đặt bí danh mô hình)
3. Chạy lại Ô 12 (Hiển thị cấu hình)
4. **Xác minh:** Ô 12 sẽ hiển thị `LLM Model: qwen2.5-1.5b`

---

### Ô chẩn đoán không hoạt động

**Sự cố:** Ô 16 hiển thị "❌ Không tìm thấy dịch vụ Foundry Local!"

**Giải pháp:**

1. Xác minh dịch vụ đang chạy:
```bash
foundry server status
```

2. Kiểm tra điểm cuối theo cách thủ công:
```bash
curl http://localhost:<port>/v1/models
```

3. Nếu curl hoạt động nhưng notebook không hoạt động:
   - Khởi động lại kernel notebook
   - Chạy lại các ô theo thứ tự: 6, 8, 10, 12, 14, 16

4. Nếu curl không hoạt động:
   - Khởi động dịch vụ: `foundry server start`
   - Tải mô hình: `foundry run phi-4-mini` và `foundry run qwen2.5-1.5b`

---

### Kiểm tra trước khi chạy không thành công

**Sự cố:** Ô 20 hiển thị lỗi kết nối dù bước chẩn đoán đã đạt

**Giải pháp:**

1. Kiểm tra các mô hình đã được nạp:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Nếu thiếu mô hình:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Chạy lại Ô 20 sau khi đã nạp mô hình

---

### So sánh không thành công với các giá trị None

**Sự cố:** Ô 22 chạy xong nhưng độ trễ hiển thị là None

**Giải pháp:**

1. Trước tiên, kiểm tra bước kiểm tra trước khi chạy đã đạt (Ô 20)
2. Chạy lại Ô 22 - các mô hình có thể cần làm nóng ở yêu cầu đầu tiên
3. Xác minh cả hai mô hình đã được nạp: `foundry model list`

---

## Các sự cố riêng của Buổi 05

### Tác tử dùng sai mô hình

**Sự cố:** Tác tử không dùng mô hình như mong đợi

**Giải pháp:**

Xác minh cấu hình:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Khởi động lại kernel nếu mô hình không chính xác.

---

### Tràn ngữ cảnh bộ nhớ

**Sự cố:** Phản hồi của tác tử giảm chất lượng theo thời gian

**Giải pháp:** Đã được xử lý tự động - tác tử chỉ giữ 6 tin nhắn gần nhất trong bộ nhớ.

---

## Các sự cố riêng của Buổi 06

### Nhầm lẫn giữa mô hình CPU và GPU

**Sự cố:** Gặp lỗi CUDA khi dùng cấu hình mặc định

**Giải pháp:** Cấu hình mặc định hiện dùng mô hình CPU. Nếu bạn gặp lỗi CUDA:

1. Xác minh bạn đang dùng danh mục CPU mặc định:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Khởi động lại kernel và chạy lại tất cả các ô

---

### Phát hiện ý định không hoạt động

**Sự cố:** Lời nhắc được chuyển đến sai mô hình

**Giải pháp:**

Kiểm tra tính năng phát hiện ý định:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Cập nhật RULES nếu cần điều chỉnh các mẫu.

---

## Các sự cố riêng theo phần cứng

### GPU NVIDIA

**Kiểm tra trạng thái GPU:**
```bash
nvidia-smi
```

**Các sự cố thường gặp:**
- **Trình điều khiển đã cũ**: Cập nhật trình điều khiển NVIDIA
- **Phiên bản CUDA không khớp**: Cài đặt lại Foundry Local
- **Bộ nhớ GPU bị phân mảnh**: Khởi động lại hệ thống

### NPU Qualcomm

**Kiểm tra trạng thái NPU:**
```bash
foundry device info
```

**Các sự cố thường gặp:**
- **Chưa cài đặt trình điều khiển NPU**: Cài đặt trình điều khiển NPU Qualcomm
- **Không có biến thể NPU**: Dùng biến thể CPU
- **Phiên bản Windows quá cũ**: Cập nhật lên Windows 11 mới nhất

### Hệ thống chỉ có CPU

**Mô hình được khuyến nghị:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Mẹo cải thiện hiệu năng:**
- Dùng mô hình nhỏ nhất
- Giảm max_tokens
- Kiên nhẫn hơn với yêu cầu đầu tiên

---

## Lệnh chẩn đoán

### Kiểm tra mọi thứ
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Trong Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Nhận trợ giúp

### 1. Kiểm tra nhật ký
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Vấn đề trên GitHub
- Tìm các vấn đề hiện có: https://github.com/microsoft/Foundry-Local/issues
- Tạo vấn đề mới kèm theo:
  - Thông báo lỗi (toàn bộ văn bản)
  - Kết quả của `foundry server status`
  - Kết quả của `foundry --version`
  - GPU/thông tin NPU (nvidia-smi, v.v.)
  - Các bước tái hiện

### 3. Tài liệu
- **Kho lưu trữ chính**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Tài liệu tham khảo CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Khắc phục sự cố**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Danh sách kiểm tra cách khắc phục nhanh

Khi gặp sự cố, hãy thử lần lượt các bước sau:

- [ ] Kiểm tra dịch vụ đang chạy: `foundry server status`
- [ ] Khởi động lại dịch vụ: `foundry server stop && foundry server start`
- [ ] Xác minh mô hình tồn tại: `foundry model list | grep phi-4-mini`
- [ ] Tải các mô hình cần thiết: `foundry run phi-4-mini`
- [ ] Kiểm tra bộ nhớ GPU: `nvidia-smi` (nếu dùng NVIDIA)
- [ ] Dùng bí danh cơ sở có hỗ trợ CPU, chẳng hạn như `qwen3-0.6b`; để danh mục tự chọn biến thể
- [ ] Khởi động lại kernel notebook
- [ ] Xóa đầu ra notebook và chạy lại tất cả các ô
- [ ] Cài đặt lại SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Khởi động lại hệ thống (biện pháp cuối cùng)

---

## Mẹo phòng tránh

### Các phương pháp tốt nhất

1. **Luôn kiểm tra dịch vụ trước:**
   ```bash
   foundry server status
   ```

2. **Mặc định dùng các biến thể CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Nạp sẵn mô hình trước khi chạy notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Để dịch vụ luôn chạy:**
   - Không dừng rồi/khởi động dịch vụ khi không cần thiết
   - Để dịch vụ chạy nền giữa các phiên làm việc

5. **Theo dõi tài nguyên:**
   - Kiểm tra bộ nhớ GPU trước khi chạy
   - Đóng các ứng dụng GPU không cần thiết
   - Dùng Trình quản lý tác vụ / nvidia-smi

6. **Cập nhật thường xuyên:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Cập nhật lần cuối:** Ngày 8 tháng 10 năm 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->