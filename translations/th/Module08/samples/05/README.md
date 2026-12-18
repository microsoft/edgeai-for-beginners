# ตัวอย่างเซสชันที่ 5: การประสานงานหลายเอเจนต์

ตัวอย่างนี้สาธิตรูปแบบผู้ประสานงาน + ผู้เชี่ยวชาญ โดยใช้ปลายทางที่เข้ากันได้กับ OpenAI ของ Foundry Local

## เรียกใช้ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK จะดาวน์โหลดและโหลด `qwen3-0.6b` โมเดลเริ่มต้น จากนั้นเริ่มบริการ HTTP เสริมของ SDK

## การแก้ไขปัญหา
- หาก VS Code แจ้งว่า `import specialists` ไม่สามารถแก้ไขได้ใน `coordinator.py`ให้ตรวจสอบว่าคุณเรียกใช้เป็นโมดูล และตัวแปลภาษาชี้ไปที่ `Module08/.venv`:
	- เรียกใช้: `python -m samples.05.agents.coordinator`
	- เลือกตัวแปลภาษา: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## เอกสารอ้างอิง
- Foundry Local (เรียนรู้): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ภาพรวม Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- ตัวอย่างการเรียกใช้ฟังก์ชัน (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->