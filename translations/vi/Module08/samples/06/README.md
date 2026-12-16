# Mẫu phiên 6: Mô hình dưới dạng công cụ

Mẫu này triển khai một bộ định tuyến tối giản cùng registry công cụ, chọn mô hình dựa trên lời nhắc của người dùng và gọi endpoint tương thích với OpenAI của Foundry Local.

## Tệp
- `router.py`: registry đơn giản và định tuyến theo heuristic; khám phá endpoint và kiểm tra tình trạng hoạt động.

## Chạy (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Ghi chú
- Bộ định tuyến tải từng mô hình trong danh mục đã cấu hình, xác định ID biến thể của mô hình, khởi chạy dịch vụ web SDK tùy chọn và định tuyến các yêu cầu bằng những ID đó.
- Cấu hình thông qua các biến môi trường:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Tài liệu tham khảo
- Foundry Local (Tìm hiểu): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Tích hợp với các SDK suy luận: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->