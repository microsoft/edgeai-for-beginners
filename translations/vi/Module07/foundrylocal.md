# Foundry Local trên Windows và Mac

Hướng dẫn này giúp bạn cài đặt, chạy và tích hợp Microsoft Foundry Local trên Windows và Mac. Tất cả các bước và lệnh đều đã được kiểm chứng theo tài liệu Microsoft Learn.

- Bắt đầu: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Kiến trúc: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Tham khảo CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Tích hợp SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Biên dịch mô hình HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Cục bộ so với đám mây: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Cài đặt / Nâng cấp trên Windows

- Cài đặt:
```cmd
winget install Microsoft.FoundryLocal
```
- Nâng cấp:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Kiểm tra phiên bản:
```cmd
foundry --version
```
     
**Cài đặt / Mac**

**macOS**: 
Mở terminal và chạy lệnh sau:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Các kiến thức cơ bản về CLI (Ba danh mục)

- Mô hình:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Dịch vụ:
```cmd
foundry server --help
foundry server status
foundry status
```
- Bộ nhớ đệm:
```cmd
foundry cache --help
foundry cache list
```

Lưu ý:
- Dịch vụ cung cấp REST API tương thích với OpenAI. Cổng endpoint được cấp phát động; hãy dùng `foundry server status` để tìm cổng đó.
- Hãy dùng SDK để thuận tiện hơn; SDK tự động tìm endpoint khi được hỗ trợ.
- Với Foundry Local v2.5.0 trên Windows, bí danh small-chat `qwen3-0.6b` được phân giải thành `qwen3-0.6b-generic-cpu:4`. Dùng bí danh với CLI và ID biến thể đã phân giải trong các yêu cầu tương thích với OpenAI. Các mục trong danh mục và biến thể có thể sử dụng tùy thuộc vào thiết bị, phần cứng và tình trạng sẵn có của danh mục; hãy kiểm tra `foundry model list` trên máy đích.
- Xem [ghi chú phát hành Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [hướng dẫn bắt đầu nhanh SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), và [tài liệu tham khảo SDK hiện tại](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Tìm endpoint cục bộ (Cổng động)

Foundry Local cấp phát một cổng động mỗi khi dịch vụ khởi động:
```cmd
foundry server status
```
Dùng `http://localhost:<PORT>` được báo cáo làm `base_url` với các đường dẫn tương thích với OpenAI (ví dụ: `/v1/chat/completions`).

## 4) Kiểm tra nhanh bằng OpenAI Python SDK

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Tài liệu tham khảo:
- Tích hợp SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Sử dụng mô hình của riêng bạn (Biên dịch bằng Olive)

Nếu cần một mô hình không có trong danh mục, hãy biên dịch mô hình đó sang ONNX cho Foundry Local bằng Olive.

Quy trình tổng quan (xem tài liệu để biết các bước):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Tài liệu:
- Biên dịch BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Khắc phục sự cố

- Kiểm tra trạng thái dịch vụ và nhật ký:
```cmd
foundry server status
foundry status
```
- Xóa hoặc di chuyển bộ nhớ đệm:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Cập nhật lên bản xem trước mới nhất:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Trải nghiệm nhà phát triển Windows liên quan

- Các lựa chọn AI cục bộ và đám mây trên Windows, bao gồm Foundry Local và Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Bộ công cụ AI của VS Code với Foundry Local (dùng `foundry server status` để lấy URL endpoint trò chuyện):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Nhà phát triển Windows tiếp theo](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->