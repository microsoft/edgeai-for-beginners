# Các tập lệnh Workshop

Thư mục này chứa các tập lệnh tự động hóa và hỗ trợ dùng để duy trì chất lượng và tính nhất quán trong các tài liệu Workshop.

## Nội dung

| Tệp | Mục đích |
|------|---------|
| `lint_markdown_cli.py` | Kiểm tra các khối mã Markdown để chặn những mẫu lệnh Foundry Local CLI đã lỗi thời. |
| `export_benchmark_markdown.py` | Chạy benchmark độ trễ đa mô hình và tạo báo cáo Markdown + JSON. |

## 1. Trình kiểm tra mẫu CLI trong Markdown

`lint_markdown_cli.py` quét tất cả các tệp không phải bản dịch `.md` để tìm các mẫu Foundry Local CLI không được phép **bên trong các khối mã có hàng rào** (``` ... ```). Nội dung văn xuôi mang tính thông tin vẫn có thể đề cập đến các lệnh đã lỗi thời để cung cấp bối cảnh lịch sử.

### Các mẫu đã lỗi thời (Bị chặn bên trong các khối mã có hàng rào)

Trình kiểm tra chặn các mẫu CLI đã lỗi thời. Thay vào đó, hãy dùng các phương án hiện đại.

### Các mục thay thế bắt buộc
| Đã lỗi thời | Thay bằng |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Tập lệnh benchmark + công cụ hệ thống (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Mã thoát
| Mã | Ý nghĩa |
|------|---------|
| 0 | Không phát hiện vi phạm |
| 1 | Phát hiện một hoặc nhiều mẫu đã lỗi thời |

### Chạy cục bộ
Từ thư mục gốc của kho lưu trữ (được khuyến nghị):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook tiền cam kết (Tùy chọn)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Tính năng này chặn các lần cam kết đưa vào những mẫu đã lỗi thời.

### Tích hợp CI
Một quy trình GitHub Action (`.github/workflows/markdown-cli-lint.yml`) chạy trình kiểm tra trên mỗi lần đẩy và yêu cầu kéo tới `main` và `Reactor` các nhánh. Phải khắc phục các tác vụ thất bại trước khi hợp nhất.

### Thêm mẫu đã lỗi thời mới
1. Mở `lint_markdown_cli.py`.
2. Thêm một bộ giá trị `(regex, suggestion)` vào `DEPRECATED` danh sách. Dùng chuỗi thô và thêm `\b` ranh giới từ khi phù hợp.
3. Chạy trình kiểm tra cục bộ để xác minh khả năng phát hiện.
4. Cam kết và đẩy thay đổi; CI sẽ thực thi quy tắc mới.

Ví dụ bổ sung:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Cho phép đề cập để giải thích
Vì chỉ các khối mã có hàng rào mới bị kiểm tra, bạn có thể mô tả an toàn các lệnh đã lỗi thời trong phần văn xuôi. Nếu bạn *cần* hiển thị chúng bên trong một khối để đối chiếu, hãy thêm một khối mã có hàng rào **không có** ba dấu huyền ngược (ví dụ: thụt lề hoặc trích dẫn) hoặc viết lại dưới dạng giả mã.

### Bỏ qua các tệp cụ thể (Nâng cao)
Nếu cần, hãy đặt các ví dụ cũ trong một tệp riêng bên ngoài kho lưu trữ hoặc đổi phần mở rộng trong khi soạn thảo. Các bản sao đã dịch sẽ tự động được bỏ qua (các đường dẫn có chứa `translations`).

### Khắc phục sự cố
| Sự cố | Nguyên nhân | Cách khắc phục |
|-------|-------|-----------|
| Trình kiểm tra đánh dấu một dòng bạn đã cập nhật | Biểu thức chính quy quá rộng | Thu hẹp mẫu bằng cách bổ sung ranh giới từ (`\b`) hoặc điểm neo |
| CI thất bại nhưng chạy cục bộ thì thành công | Khác phiên bản Python hoặc có thay đổi chưa được cam kết | Chạy lại cục bộ, đảm bảo cây làm việc sạch và kiểm tra phiên bản Python của quy trình (3.11) |
| Cần tạm thời bỏ qua | Bản sửa nóng khẩn cấp | Áp dụng bản sửa ngay sau đó; cân nhắc dùng một nhánh tạm thời và gửi yêu cầu kéo tiếp theo (tránh thêm các tùy chọn bỏ qua) |

### Lý do
Giữ tài liệu đồng bộ với *bề mặt CLI ổn định* hiện tại giúp tránh trở ngại trong workshop, ngăn người học nhầm lẫn và tập trung việc đo hiệu năng thông qua các tập lệnh Python được duy trì thay vì các lệnh phụ CLI dần sai lệch.

---
Được duy trì như một phần của chuỗi công cụ đảm bảo chất lượng workshop. Để đề xuất cải tiến (ví dụ: đề xuất tự động sửa hoặc tạo báo cáo HTML), hãy mở một issue hoặc gửi một PR.

## 2. Tập lệnh xác thực mẫu

`validate_samples.py` xác thực tất cả các tệp mẫu Python về cú pháp, lệnh nhập và mức độ tuân thủ các phương pháp tốt nhất.

### Cách sử dụng
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### Các nội dung được kiểm tra
- ✅ Tính hợp lệ của cú pháp Python
- ✅ Có các lệnh nhập bắt buộc
- ✅ Triển khai xử lý lỗi (chế độ chi tiết)
- ✅ Cách sử dụng gợi ý kiểu (chế độ chi tiết)
- ✅ Tài liệu chuỗi của hàm (chế độ chi tiết)
- ✅ Liên kết tham chiếu SDK (chế độ chi tiết)

### Biến môi trường
- `SKIP_IMPORT_CHECK=1` - Bỏ qua xác thực lệnh nhập
- `SKIP_SYNTAX_CHECK=1` - Bỏ qua xác thực cú pháp

### Mã thoát
- `0` - Tất cả mẫu đều vượt qua xác thực
- `1` - Một hoặc nhiều mẫu không vượt qua xác thực

## 3. Trình chạy kiểm thử mẫu

`test_samples.py` chạy kiểm thử nhanh trên tất cả các mẫu để xác minh chúng thực thi mà không gặp lỗi.

### Cách sử dụng
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### Điều kiện tiên quyết
- Dịch vụ Foundry Local đang chạy: `foundry server start`
- Đã tải các mô hình: `foundry run phi-4-mini`
- Đã cài đặt các phần phụ thuộc: `pip install -r requirements.txt`

### Các nội dung được kiểm thử
- ✅ Mẫu có thể thực thi mà không gặp lỗi khi chạy
- ✅ Đầu ra bắt buộc được tạo
- ✅ Xử lý lỗi đúng cách khi xảy ra lỗi
- ✅ Hiệu năng (thời gian thực thi)

### Biến môi trường
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Mô hình dùng để kiểm thử
- `TEST_TIMEOUT=30` - Thời gian chờ tối đa cho mỗi mẫu, tính bằng giây

### Các lỗi dự kiến
Một số kiểm thử có thể thất bại nếu chưa cài đặt các phần phụ thuộc tùy chọn (ví dụ: `ragas`, `sentence-transformers`). Cài đặt bằng:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Mã thoát
- `0` - Tất cả kiểm thử đều thành công
- `1` - Một hoặc nhiều kiểm thử thất bại

## 4. Trình xuất Markdown cho benchmark

Tập lệnh: `export_benchmark_markdown.py`

Tạo bảng hiệu năng có thể tái tạo cho một tập hợp mô hình.

### Cách sử dụng
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Đầu ra
| Tệp | Mô tả |
|------|-------------|
| `benchmark_report.md` | Bảng Markdown (trung bình, p95, số token/giây, tùy chọn độ trễ token đầu tiên) |
| `benchmark_report.json` | Mảng số liệu thô để so sánh khác biệt và lưu lịch sử |

### Tùy chọn
| Cờ | Mô tả | Mặc định |
|------|-------------|---------|
| `--models` | Bí danh mô hình, phân tách bằng dấu phẩy | (bắt buộc) |
| `--prompt` | Lời nhắc được dùng trong mỗi lượt | (bắt buộc) |
| `--rounds` | Số lượt cho mỗi mô hình | 3 |
| `--output` | Tệp đầu ra Markdown | `benchmark_report.md` |
| `--json` | Tệp đầu ra JSON | `benchmark_report.json` |
| `--fail-on-empty` | Thoát với mã khác 0 nếu tất cả benchmark đều thất bại | tắt |

Biến môi trường `BENCH_STREAM=1` thêm phép đo độ trễ token đầu tiên.

### Ghi chú
- Tái sử dụng `workshop_utils` để khởi tạo mô hình và lưu vào bộ nhớ đệm một cách nhất quán.
- Nếu chạy từ một thư mục làm việc khác, tập lệnh sẽ thử các đường dẫn dự phòng để tìm `workshop_utils`.
- Để so sánh GPU: chạy một lần, bật tăng tốc thông qua cấu hình CLI, chạy lại và so sánh khác biệt trong JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->