# Ví dụ phiên 5: Điều phối đa tác nhân

Ví dụ này minh họa mô hình bộ điều phối + các chuyên gia sử dụng endpoint tương thích với OpenAI của Foundry Local.

## Chạy (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK tải xuống và tải mô hình mặc định `qwen3-0.6b` rồi khởi chạy dịch vụ HTTP tùy chọn của nó.

## Khắc phục sự cố
- Nếu VS Code báo `import specialists` chưa được phân giải trong `coordinator.py`, hãy đảm bảo bạn chạy dưới dạng mô-đun và trình thông dịch trỏ đến `Module08/.venv`:
	- Chạy: `python -m samples.05.agents.coordinator`
	- Chọn trình thông dịch: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Tài liệu tham khảo
- Foundry Local (Tìm hiểu): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Tổng quan về Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Ví dụ gọi hàm (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->