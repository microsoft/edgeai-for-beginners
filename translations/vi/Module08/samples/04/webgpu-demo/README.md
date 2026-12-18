# Bản demo WebGPU + ONNX Runtime

Bản demo này cho thấy cách chạy các mô hình AI trực tiếp trong trình duyệt bằng WebGPU để tăng tốc phần cứng và ONNX Runtime Web.

## Bản demo này minh họa

- **AI chạy trên trình duyệt**: Chạy mô hình hoàn toàn trong trình duyệt
- **Tăng tốc WebGPU**: Suy luận được tăng tốc phần cứng khi khả dụng
- **Ưu tiên quyền riêng tư**: Không có dữ liệu nào rời khỏi thiết bị của bạn
- **Không cần cài đặt**: Hoạt động trên mọi trình duyệt tương thích
- **Chuyển đổi dự phòng liền mạch**: Tự động chuyển sang CPU nếu WebGPU không khả dụng

## Yêu cầu

**Khả năng tương thích của trình duyệt:**
- Chrome/Edge 113+ đã bật WebGPU
- Kiểm tra trạng thái WebGPU: `chrome://gpu`
- Bật WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Chạy bản demo

### Tùy chọn 1: Máy chủ cục bộ (Được khuyên dùng)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Tùy chọn 2: VS Code Live Server

1. Cài tiện ích mở rộng "Live Server" trong VS Code
2. Nhấp chuột phải `index.html` → "Mở bằng Live Server"
3. Bản demo sẽ tự động mở trong trình duyệt

## Những gì bạn sẽ thấy

1. **Phát hiện WebGPU**: Kiểm tra khả năng tương thích của trình duyệt
2. **Tải mô hình**: Tải xuống và khởi tạo bộ phân loại MNIST
3. **Thực thi suy luận**: Chạy dự đoán trên dữ liệu mẫu
4. **Chỉ số hiệu năng**: Hiển thị thời gian tải và tốc độ suy luận
5. **Hiển thị kết quả**: Độ tin cậy của dự đoán và đầu ra thô

## Hiệu năng dự kiến

| Nhà cung cấp thực thi | Tải mô hình | Suy luận | Ghi chú |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 giây | ~10-50 mili giây | Tăng tốc phần cứng |
| **CPU (WASM)** | ~2-5 giây | ~50-200 mili giây | Chuyển dự phòng bằng phần mềm |

## Khắc phục sự cố

**WebGPU không khả dụng:**
- Cập nhật Chrome/Edge 113+
- Bật WebGPU trong `chrome://flags`
- Kiểm tra để bảo đảm trình điều khiển GPU đã được cập nhật
- Bản demo sẽ tự động chuyển sang CPU

**Lỗi tải:**
- Đảm bảo bạn đang chạy máy chủ qua HTTP (không phải file://)
- Kiểm tra kết nối mạng để tải mô hình
- Xác minh rằng CORS không chặn mô hình ONNX

**Sự cố về hiệu năng:**
- WebGPU giúp tăng tốc đáng kể so với CPU
- Lần chạy đầu tiên có thể chậm hơn do phải tải mô hình
- Các lần chạy tiếp theo sẽ sử dụng bộ nhớ đệm của trình duyệt

## Tích hợp với Foundry Local

Bản demo WebGPU này bổ trợ cho Foundry Local bằng cách minh họa:

- **Suy luận phía máy khách** để bảo vệ quyền riêng tư tối đa
- **Khả năng ngoại tuyến** khi không có Internet  
- **Triển khai ở biên** cho các môi trường có tài nguyên hạn chế
- **Kiến trúc lai** kết hợp suy luận cục bộ và trên máy chủ

Đối với các ứng dụng dùng trong môi trường thực tế, hãy cân nhắc:
- Sử dụng Foundry Local để suy luận phía máy chủ
- Sử dụng WebGPU để tiền xử lý phía máy khách/hậu xử lý
- Triển khai định tuyến thông minh giữa suy luận cục bộ/và suy luận từ xa

## Chi tiết kỹ thuật

**Mô hình được sử dụng:**
- Bộ phân loại chữ số MNIST (Định dạng ONNX)
- Đầu vào: ảnh thang độ xám 28x28
- Đầu ra: phân phối xác suất gồm 10 lớp
- Kích thước: ~500KB (tải xuống nhanh)

**ONNX Runtime Web:**
- Nhà cung cấp thực thi WebGPU để tăng tốc GPU
- Nhà cung cấp thực thi WASM để chuyển dự phòng sang CPU
- Tối ưu hóa tự động và tối ưu hóa đồ thị

**API trình duyệt:**
- WebGPU để truy cập phần cứng
- Web Workers để xử lý nền (cải tiến trong tương lai)
- WebAssembly để tính toán hiệu quả

## Các bước tiếp theo

- Thử nghiệm với các mô hình ONNX tùy chỉnh
- Triển khai tính năng tải ảnh lên và phân loại thực tế
- Thêm suy luận truyền phát cho các mô hình lớn hơn
- Tích hợp với camera/đầu vào từ micrô

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->