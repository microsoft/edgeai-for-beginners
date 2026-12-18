# Foundry Local บน Windows และ Mac

คู่มือนี้ช่วยให้คุณติดตั้ง เรียกใช้ และผสานรวม Microsoft Foundry Local บน Windows และ Mac ขั้นตอนและคำสั่งทั้งหมดผ่านการตรวจสอบกับเอกสาร Microsoft Learn แล้ว

- เริ่มต้นใช้งาน: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- สถาปัตยกรรม: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- เอกสารอ้างอิง CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- ผสานรวม SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- คอมไพล์โมเดล HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: ในเครื่องหรือบนคลาวด์: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ติดตั้ง / อัปเกรดบน Windows

- ติดตั้ง:
```cmd
winget install Microsoft.FoundryLocal
```
- อัปเกรด:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- ตรวจสอบเวอร์ชัน:
```cmd
foundry --version
```
     
**ติดตั้ง / Mac**

**MacOS**: 
เปิดเทอร์มินัลแล้วเรียกใช้คำสั่งต่อไปนี้:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) พื้นฐาน CLI (สามหมวดหมู่)

- โมเดล:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- บริการ:
```cmd
foundry server --help
foundry server status
foundry status
```
- แคช:
```cmd
foundry cache --help
foundry cache list
```

หมายเหตุ:
- บริการนี้เปิด REST API ที่เข้ากันได้กับ OpenAI พอร์ตของปลายทางจะถูกกำหนดแบบไดนามิก ให้ใช้ `foundry server status` เพื่อค้นหาพอร์ต
- ใช้ SDK เพื่อความสะดวก โดย SDK จะจัดการค้นหาปลายทางให้อัตโนมัติในกรณีที่รองรับ
- สำหรับ Windows Foundry Local v2.5.0 นามแฝง small-chat `qwen3-0.6b` จะจับคู่กับ `qwen3-0.6b-generic-cpu:4`. ใช้นามแฝงนี้กับ CLI และใช้ ID ตัวแปรที่จับคู่ได้ในคำขอที่เข้ากันได้กับ OpenAI รายการในแค็ตตาล็อกและตัวแปรที่ใช้งานได้จะขึ้นอยู่กับอุปกรณ์ ฮาร์ดแวร์ และความพร้อมใช้งานของแค็ตตาล็อก โปรดตรวจสอบ `foundry model list` บนเครื่องเป้าหมาย
- ดู [บันทึกประจำรุ่น Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [คู่มือเริ่มต้นใช้งาน SDK สำหรับ v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)และ [เอกสารอ้างอิง SDK ฉบับปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) ค้นหาปลายทางภายในเครื่อง (พอร์ตแบบไดนามิก)

Foundry Local กำหนดพอร์ตแบบไดนามิกทุกครั้งที่เริ่มบริการ:
```cmd
foundry server status
```
ใช้ค่าที่รายงาน `http://localhost:<PORT>` เป็น `base_url` ของคุณ โดยใช้เส้นทางที่เข้ากันได้กับ OpenAI (ตัวอย่างเช่น `/v1/chat/completions`).

## 4) ทดสอบอย่างรวดเร็วด้วย OpenAI Python SDK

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
เอกสารอ้างอิง:
- การผสานรวม SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) นำโมเดลของคุณเองมาใช้ (คอมไพล์ด้วย Olive)

หากต้องการใช้โมเดลที่ไม่มีในแค็ตตาล็อก ให้คอมไพล์โมเดลเป็น ONNX สำหรับ Foundry Local โดยใช้ Olive

ขั้นตอนโดยสรุป (ดูขั้นตอนในเอกสาร):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
เอกสาร:
- คอมไพล์ BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) การแก้ไขปัญหา

- ตรวจสอบสถานะและบันทึกของบริการ:
```cmd
foundry server status
foundry status
```
- ล้างหรือย้ายแคช:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- อัปเดตเป็นรุ่นพรีวิวล่าสุด:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) ประสบการณ์นักพัฒนาบน Windows ที่เกี่ยวข้อง

- ตัวเลือก AI ในเครื่องหรือบนคลาวด์บน Windows รวมถึง Foundry Local และ Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- ชุดเครื่องมือ AI ของ VS Code ร่วมกับ Foundry Local (ใช้ `foundry server status` เพื่อรับ URL ของปลายทางแชต):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[นักพัฒนา Windows ถัดไป](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->