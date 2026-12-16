# ตัวอย่างเซสชัน 6: โมเดลในฐานะเครื่องมือ

ตัวอย่างนี้ใช้เราเตอร์และรีจิสทรีเครื่องมือแบบพื้นฐานเพื่อเลือกโมเดลตามพรอมป์ต์ของผู้ใช้ และเรียกใช้ปลายทางที่เข้ากันได้กับ OpenAI ของ Foundry Local

## ไฟล์
- `router.py`: รีจิสทรีแบบง่ายและการกำหนดเส้นทางด้วยฮิวริสติก; การค้นหาปลายทางและการตรวจสอบสถานะ

## เรียกใช้ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## หมายเหตุ
- เราเตอร์จะโหลดโมเดลแต่ละรายการที่กำหนดค่าไว้ในแค็ตตาล็อก ระบุ variant ID ของโมเดลนั้น เริ่มบริการเว็บ SDK ที่เป็นตัวเลือก และกำหนดเส้นทางคำขอโดยใช้ ID เหล่านั้น
- กำหนดค่าผ่านตัวแปรสภาพแวดล้อม:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## เอกสารอ้างอิง
- Foundry Local (เรียนรู้): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ผสานการทำงานกับ SDK สำหรับการอนุมาน: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->