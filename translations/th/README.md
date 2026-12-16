# EdgeAI สำหรับผู้เริ่มต้น 


![ภาพปกหลักสูตร](../../translated_images/th/cover.eb18d1b9605d754b.webp)

[![ผู้ร่วมให้ข้อมูลบน GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![ปัญหาใน GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![คำขอ pull ใน GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![ยินดีรับ PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![การ fork บน GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

ทำตามขั้นตอนเหล่านี้เพื่อเริ่มใช้แหล่งข้อมูลเหล่านี้:

1. **Fork ที่เก็บข้อมูล**: คลิก [![การ fork บน GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **โคลนที่เก็บข้อมูล**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**เข้าร่วม Azure AI Foundry Discord เพื่อพบปะผู้เชี่ยวชาญและนักพัฒนาคนอื่น ๆ**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 รองรับหลายภาษา

#### การแปลที่ดูแลโดย [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[อาหรับ](../ar/README.md) | [เบงกาลี](../bn/README.md) | [บัลแกเรีย](../bg/README.md) | [พม่า (เมียนมา)](../my/README.md) | [จีน (ตัวย่อ)](../zh-CN/README.md) | [จีน (ตัวเต็ม ฮ่องกง)](../zh-HK/README.md) | [จีน (ตัวเต็ม มาเก๊า)](../zh-MO/README.md) | [จีน (ตัวเต็ม ไต้หวัน)](../zh-TW/README.md) | [โครเอเชีย](../hr/README.md) | [เช็ก](../cs/README.md) | [เดนมาร์ก](../da/README.md) | [ดัตช์](../nl/README.md) | [เอสโตเนีย](../et/README.md) | [ฟินแลนด์](../fi/README.md) | [ฝรั่งเศส](../fr/README.md) | [เยอรมัน](../de/README.md) | [กรีก](../el/README.md) | [ฮีบรู](../he/README.md) | [ฮินดี](../hi/README.md) | [ฮังการี](../hu/README.md) | [อินโดนีเซีย](../id/README.md) | [อิตาลี](../it/README.md) | [ญี่ปุ่น](../ja/README.md) | [กันนาดา](../kn/README.md) | [เขมร](../km/README.md) | [เกาหลี](../ko/README.md) | [ลิทัวเนีย](../lt/README.md) | [มาเลย์](../ms/README.md) | [มาลายาลัม](../ml/README.md) | [มราฐี](../mr/README.md) | [เนปาล](../ne/README.md) | [ไนจีเรียนพิดจิน](../pcm/README.md) | [นอร์เวย์](../no/README.md) | [เปอร์เซีย (ฟาร์ซี)](../fa/README.md) | [โปแลนด์](../pl/README.md) | [โปรตุเกส (บราซิล)](../pt-BR/README.md) | [โปรตุเกส (โปรตุเกส)](../pt-PT/README.md) | [ปัญจาบี (คุรมุขี)](../pa/README.md) | [โรมาเนีย](../ro/README.md) | [รัสเซีย](../ru/README.md) | [เซอร์เบีย (ซีริลลิก)](../sr/README.md) | [สโลวัก](../sk/README.md) | [สโลวีเนีย](../sl/README.md) | [สเปน](../es/README.md) | [สวาฮีลี](../sw/README.md) | [สวีเดน](../sv/README.md) | [ตากาล็อก (ฟิลิปปินส์)](../tl/README.md) | [ทมิฬ](../ta/README.md) | [เตลูกู](../te/README.md) | [ไทย](./README.md) | [ตุรกี](../tr/README.md) | [ยูเครน](../uk/README.md) | [อูรดู](../ur/README.md) | [เวียดนาม](../vi/README.md)

> **ต้องการโคลนไว้ในเครื่องหรือไม่?**
>
> ที่เก็บข้อมูลนี้มีคำแปลมากกว่า 50 ภาษา ซึ่งทำให้ขนาดดาวน์โหลดเพิ่มขึ้นอย่างมาก หากต้องการโคลนโดยไม่รวมคำแปล ให้ใช้ sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> วิธีนี้จะช่วยให้คุณได้รับทุกสิ่งที่จำเป็นสำหรับการเรียนจบหลักสูตร พร้อมดาวน์โหลดได้รวดเร็วยิ่งขึ้น
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**หากต้องการให้รองรับภาษาอื่น ๆ เพิ่มเติม ภาษาที่มีให้เลือกแสดงไว้ [ที่นี่](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## บทนำ

ยินดีต้อนรับสู่ **EdgeAI สำหรับผู้เริ่มต้น** — เส้นทางการเรียนรู้ที่ครอบคลุมของคุณสู่โลกแห่งปัญญาประดิษฐ์ที่ขอบเครือข่ายอันพลิกโฉมวงการ หลักสูตรนี้เชื่อมช่องว่างระหว่างขีดความสามารถอันทรงพลังของ AI กับการนำไปใช้งานจริงบนอุปกรณ์ Edge เพื่อให้คุณใช้ศักยภาพของ AI ได้โดยตรง ณ จุดที่สร้างข้อมูลและจำเป็นต้องตัดสินใจ

### สิ่งที่คุณจะได้เรียนรู้

หลักสูตรนี้จะพาคุณจากแนวคิดพื้นฐานไปสู่การนำไปใช้งานจริงระดับโปรดักชัน โดยครอบคลุม:
- **โมเดลภาษาขนาดเล็ก (SLM)** ที่ปรับให้เหมาะสำหรับการใช้งานบน Edge
- **การเพิ่มประสิทธิภาพที่คำนึงถึงฮาร์ดแวร์** บนแพลตฟอร์มหลากหลายรูปแบบ
- **การอนุมานแบบเรียลไทม์** พร้อมความสามารถในการรักษาความเป็นส่วนตัว
- **การนำไปใช้งานจริง** กลยุทธ์สำหรับแอปพลิเคชันระดับองค์กร

### เหตุใด EdgeAI จึงสำคัญ

Edge AI แสดงถึงการเปลี่ยนแปลงกระบวนทัศน์ที่ช่วยแก้ไขความท้าทายสำคัญในยุคปัจจุบัน:
- **ความเป็นส่วนตัวและความปลอดภัย**: ประมวลผลข้อมูลที่ละเอียดอ่อนในเครื่องโดยไม่ต้องส่งไปยังคลาวด์
- **ประสิทธิภาพแบบเรียลไทม์**: ขจัดความหน่วงของเครือข่ายสำหรับแอปพลิเคชันที่ต้องการความรวดเร็ว
- **ประหยัดค่าใช้จ่าย**: ลดค่าใช้จ่ายด้านแบนด์วิดท์และการประมวลผลบนคลาวด์
- **การทำงานที่ยืดหยุ่น**: ยังคงทำงานได้เมื่อเครือข่ายขัดข้อง
- **การปฏิบัติตามข้อกำหนด**: เป็นไปตามข้อกำหนดด้านอธิปไตยของข้อมูล

### Edge AI

Edge AI หมายถึงการเรียกใช้อัลกอริทึม AI และโมเดลภาษาในเครื่องบนฮาร์ดแวร์ที่อยู่ใกล้กับจุดสร้างข้อมูล โดยไม่พึ่งพาทรัพยากรคลาวด์ในการอนุมาน ช่วยลดความหน่วง เพิ่มความเป็นส่วนตัว และทำให้ตัดสินใจได้แบบเรียลไทม์

### หลักการสำคัญ:
- **การอนุมานบนอุปกรณ์**: โมเดล AI ทำงานบนอุปกรณ์ Edge (โทรศัพท์ เราเตอร์ ไมโครคอนโทรลเลอร์ และพีซีอุตสาหกรรม)
- **ความสามารถในการทำงานออฟไลน์**: ทำงานได้โดยไม่ต้องเชื่อมต่ออินเทอร์เน็ตอย่างต่อเนื่อง
- **ความหน่วงต่ำ**: ตอบสนองได้ทันที เหมาะกับระบบเรียลไทม์
- **อธิปไตยของข้อมูล**: เก็บข้อมูลละเอียดอ่อนไว้ในเครื่อง ช่วยเพิ่มความปลอดภัยและการปฏิบัติตามข้อกำหนด

### โมเดลภาษาขนาดเล็ก (SLM)

SLM เช่น Phi-4, Mistral-7B และ Gemma เป็นโมเดล LLM ขนาดใหญ่ที่ได้รับการปรับให้เหมาะสม โดยฝึกหรือกลั่นความรู้เพื่อให้:
- **ใช้หน่วยความจำน้อยลง**: ใช้หน่วยความจำที่มีจำกัดของอุปกรณ์ Edge ได้อย่างมีประสิทธิภาพ
- **ต้องการกำลังประมวลผลน้อยลง**: ปรับให้เหมาะกับประสิทธิภาพของ CPU และ GPU บนอุปกรณ์ Edge
- **เริ่มต้นทำงานได้เร็วขึ้น**: เริ่มต้นใช้งานได้อย่างรวดเร็วเพื่อให้แอปพลิเคชันตอบสนองได้ดี

ช่วยให้ใช้ความสามารถด้าน NLP อันทรงพลังได้ พร้อมตอบโจทย์ข้อจำกัดของ:
- **ระบบฝังตัว**: อุปกรณ์ IoT และตัวควบคุมอุตสาหกรรม
- **อุปกรณ์เคลื่อนที่**: สมาร์ตโฟนและแท็บเล็ตที่ใช้งานออฟไลน์ได้
- **อุปกรณ์ IoT**: เซ็นเซอร์และอุปกรณ์อัจฉริยะที่มีทรัพยากรจำกัด
- **เซิร์ฟเวอร์ Edge**: หน่วยประมวลผลในเครื่องที่มีทรัพยากร GPU จำกัด
- **คอมพิวเตอร์ส่วนบุคคล**: สถานการณ์การใช้งานบนเดสก์ท็อปและแล็ปท็อป

## โมดูลหลักสูตรและการนำทาง

| โมดูล | หัวข้อ | ประเด็นที่เน้น | เนื้อหาสำคัญ | ระดับ | ระยะเวลา |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [รู้จัก EdgeAI](./introduction.md) | พื้นฐานและบริบท | ภาพรวม EdgeAI • แอปพลิเคชันในอุตสาหกรรม • แนะนำ SLM • วัตถุประสงค์การเรียนรู้ | ผู้เริ่มต้น | 1-2 ชั่วโมง |
| [📚 01](../../Module01) | [พื้นฐาน EdgeAI](./Module01/README.md) | เปรียบเทียบ Cloud AI กับ Edge AI | พื้นฐาน EdgeAI • กรณีศึกษาในโลกจริง • คู่มือการนำไปใช้ • การติดตั้งใช้งานบน Edge | ผู้เริ่มต้น | 3-4 ชั่วโมง |
| [🧠 02](../../Module02) | [พื้นฐานโมเดล SLM](./Module02/README.md) | ตระกูลโมเดลและสถาปัตยกรรม | ตระกูล Phi • ตระกูล Qwen • ตระกูล Gemma • BitNET • μModel • Phi-Silica | ผู้เริ่มต้น | 4-5 ชั่วโมง |
| [🚀 03](../../Module03) | [ฝึกปฏิบัติการติดตั้งใช้งาน SLM](./Module03/README.md) | การติดตั้งใช้งานในเครื่องและบนคลาวด์ | การเรียนรู้ขั้นสูง • สภาพแวดล้อมในเครื่อง • การติดตั้งใช้งานบนคลาวด์ | ระดับกลาง | 4-5 ชั่วโมง |
| [⚙️ 04](../../Module04) | [ชุดเครื่องมือเพิ่มประสิทธิภาพโมเดล](./Module04/README.md) | การเพิ่มประสิทธิภาพข้ามแพลตฟอร์ม | บทนำ • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • สังเคราะห์เวิร์กโฟลว์ | ระดับกลาง | 5-6 ชั่วโมง |
| [🔧 05](../../Module05) | [การดำเนินงาน SLMOps ในโปรดักชัน](./Module05/README.md) | การดำเนินงานในโปรดักชัน | แนะนำ SLMOps • การกลั่นโมเดล • การปรับแต่งอย่างละเอียด • การติดตั้งใช้งานจริง | ขั้นสูง | 5-6 ชั่วโมง |
| [🤖 06](../../Module06) | [เอเจนต์ AI และการเรียกใช้ฟังก์ชัน](./Module06/README.md) | เฟรมเวิร์กเอเจนต์และ MCP | แนะนำเอเจนต์ • การเรียกใช้ฟังก์ชัน • Model Context Protocol | ขั้นสูง | 4-5 ชั่วโมง |
| [💻 07](../../Module07) | [การนำไปใช้บนแพลตฟอร์ม](./Module07/README.md) | ตัวอย่างข้ามแพลตฟอร์ม | AI Toolkit • Foundry Local • การพัฒนาบน Windows | ขั้นสูง | 3-4 ชั่วโมง |
| [🏭 08](../../Module08) | [ชุดเครื่องมือ Foundry Local](./Module08/README.md) | ตัวอย่างพร้อมใช้งานจริง | แอปพลิเคชันตัวอย่าง (ดูรายละเอียดด้านล่าง) | ผู้เชี่ยวชาญ | แตกต่างกันไป ดูค่าประมาณในแต่ละส่วน |

### 🏭 **โมดูล 08: แอปพลิเคชันตัวอย่าง**

- [01: เริ่มต้นใช้งานแชต REST](./Module08/samples/01/README.md)
- [02: การผสานรวม OpenAI SDK](./Module08/samples/02/README.md)
- [03: การค้นหาโมเดลและการเปรียบเทียบประสิทธิภาพ](./Module08/samples/03/README.md)
- [04: แอปพลิเคชัน RAG ด้วย Chainlit](./Module08/samples/04/README.md)
- [05: การประสานงานหลายเอเจนต์](./Module08/samples/05/README.md)
- [06: เราเตอร์ Models-as-Tools](./Module08/samples/06/README.md)
- [07: ไคลเอ็นต์ API โดยตรง](./Module08/samples/07/README.md)
- [08: แอปแชต Windows 11](./Module08/samples/08/README.md)
- [09: ระบบหลายเอเจนต์ขั้นสูง](./Module08/samples/09/README.md)
- [10: เฟรมเวิร์ก Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **เวิร์กช็อป: เส้นทางการเรียนรู้ภาคปฏิบัติ**

เอกสารเวิร์กช็อปภาคปฏิบัติที่ครอบคลุม พร้อมการนำไปใช้งานจริงระดับโปรดักชัน:

- **[คู่มือเวิร์กช็อป](./Workshop/Readme.md)** - วัตถุประสงค์การเรียนรู้ ผลลัพธ์ และการนำทางไปยังแหล่งข้อมูลอย่างครบถ้วน
- **ตัวอย่าง Python** (6 เซสชัน) - ปรับปรุงด้วยแนวทางปฏิบัติที่ดีที่สุด การจัดการข้อผิดพลาด และเอกสารประกอบที่ครอบคลุม
- **Jupyter Notebooks** (แบบโต้ตอบ 8 รายการ) - บทแนะนำทีละขั้นตอน พร้อมการเปรียบเทียบประสิทธิภาพและการติดตามตรวจสอบประสิทธิภาพ
- **คู่มือเซสชัน** - คู่มือ Markdown โดยละเอียดสำหรับแต่ละเซสชันของเวิร์กช็อป
- **เครื่องมือตรวจสอบความถูกต้อง** - สคริปต์สำหรับตรวจสอบคุณภาพโค้ดและเรียกใช้การทดสอบเบื้องต้น

**สิ่งที่คุณจะสร้าง:**
- แอปแชต AI ในเครื่องที่รองรับการสตรีม
- ไปป์ไลน์ RAG พร้อมการประเมินคุณภาพ (RAGAS)
- เครื่องมือเปรียบเทียบและทดสอบประสิทธิภาพหลายโมเดล
- ระบบประสานงานหลายเอเจนต์
- การกำหนดเส้นทางโมเดลอัจฉริยะโดยเลือกตามงาน

### 🎙️ **เวิร์กช็อป Agentic ภาคปฏิบัติ - สตูดิโอพอดแคสต์ AI**

สร้างไปป์ไลน์การผลิตพอดแคสต์ที่ขับเคลื่อนด้วย AI ตั้งแต่เริ่มต้น! เวิร์กช็อปที่ลงมือทำจริงนี้จะสอนให้คุณสร้างระบบหลายเอเจนต์ที่สมบูรณ์ ซึ่งเปลี่ยนไอเดียให้กลายเป็นตอนพอดแคสต์ระดับมืออาชีพ

**[🎬 เริ่มเวิร์กช็อปสตูดิโอพอดแคสต์ AI](./WorkshopForAgentic/README.md)**

**ภารกิจของคุณ**: เปิดตัว “Future Bytes” — พอดแคสต์เทคโนโลยีที่ขับเคลื่อนด้วยเอเจนต์ AI ซึ่งคุณจะสร้างขึ้นเองทั้งหมด ไม่ต้องพึ่งคลาวด์ ไม่มีค่าใช้จ่าย API ทุกอย่างทำงานในเครื่องของคุณ

**สิ่งที่ทำให้เวิร์กช็อปนี้ไม่เหมือนใคร:**
- **🤖 การประสานงานหลายเอเจนต์จริง** - สร้างเอเจนต์ AI เฉพาะทางเพื่อค้นคว้า เขียน และผลิตเสียง
- **🎯 ไปป์ไลน์การผลิตครบวงจร** - ตั้งแต่การเลือกหัวข้อไปจนถึงไฟล์เสียงพอดแคสต์ฉบับสมบูรณ์
- **💻 ติดตั้งใช้งานในเครื่อง 100%** - ใช้ Ollama และโมเดลในเครื่อง (Qwen-3-8B) เพื่อความเป็นส่วนตัวและการควบคุมอย่างเต็มที่
- **🎤 การผสานการแปลงข้อความเป็นเสียงพูด** - เปลี่ยนสคริปต์ให้เป็นบทสนทนาหลายผู้พูดที่ฟังเป็นธรรมชาติ
- **✋ เวิร์กโฟลว์ที่มีมนุษย์ร่วมตรวจสอบ** - ขั้นตอนอนุมัติช่วยรับประกันคุณภาพโดยยังคงระบบอัตโนมัติไว้

**เส้นทางการเรียนรู้สามองก์:**

| องก์ | จุดเน้น | ทักษะสำคัญ | ระยะเวลา |
|-----|-------|------------|----------|
| **[องก์ 1: พบกับผู้ช่วย AI ของคุณ](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | สร้างเอเจนต์ AI ตัวแรกของคุณ | การผสานรวมเครื่องมือ • การค้นหาเว็บ • การแก้ปัญหา • การให้เหตุผลแบบเอเจนต์ | 2-3 ชม. |
| **[องก์ 2: จัดทีมสำหรับงานจริง](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | ประสานงานเอเจนต์หลายตัว | การประสานงานในทีม • เวิร์กโฟลว์การอนุมัติ • อินเทอร์เฟซ DevUI • การกำกับดูแลโดยมนุษย์ | 3-4 ชม. |
| **[องก์ 3: ทำพอดแคสต์ของคุณให้มีชีวิต](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | สร้างเสียงพอดแคสต์ | การแปลงข้อความเป็นเสียงพูด • การสังเคราะห์เสียงหลายผู้พูด • เสียงรูปแบบยาว • ระบบอัตโนมัติเต็มรูปแบบ | 2-3 ชม. |

**เทคโนโลยีที่ใช้:**
- **Microsoft Agent Framework** - การประสานและจัดการเอเจนต์หลายตัว
- **Ollama** - รันไทม์สำหรับโมเดล AI ภายในเครื่อง (ไม่ต้องใช้คลาวด์)
- **Qwen-3-8B** - โมเดลภาษาซอร์สโค้ดเปิดที่ปรับแต่งมาสำหรับงานแบบเอเจนต์
- **API การแปลงข้อความเป็นเสียงพูด** - การสังเคราะห์เสียงพูดที่เป็นธรรมชาติสำหรับสร้างพอดแคสต์

**การรองรับฮาร์ดแวร์:**
- ✅ **โหมด CPU** - ใช้งานได้กับคอมพิวเตอร์สมัยใหม่ทุกเครื่อง (แนะนำ RAM 8GB ขึ้นไป)
- 🚀 **การเร่งความเร็วด้วย GPU** - การอนุมานที่เร็วขึ้นอย่างมากด้วย GPU ของ NVIDIA/GPU ของ AMD
- ⚡ **รองรับ NPU** - การเร่งความเร็วด้วยหน่วยประมวลผลประสาทเทียมยุคใหม่

**เหมาะสำหรับ:**
- นักพัฒนาที่กำลังเรียนรู้ระบบ AI แบบหลายเอเจนต์
- ผู้ที่สนใจระบบอัตโนมัติและเวิร์กโฟลว์ AI
- ผู้สร้างเนื้อหาที่ต้องการสำรวจการผลิตโดยมี AI ช่วย
- นักศึกษาที่ศึกษารูปแบบการประสานงาน AI ในทางปฏิบัติ

**เริ่มสร้าง**: [🎙️ เวิร์กช็อป AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **สรุปเส้นทางการเรียนรู้**
- **เส้นทางสำหรับผู้เริ่มต้น**: โมดูล 01-02 ครอบคลุมพื้นฐาน Edge AI และกลุ่มโมเดล SLM
- **เส้นทางระดับกลาง**: โมดูล 03-04 ครอบคลุมการนำไปใช้งานในเครื่องและบนคลาวด์ รวมถึงการปรับแต่งโมเดล
- **เส้นทางขั้นสูง**: โมดูล 05-07 ครอบคลุม SLMOps เอเจนต์ AI และการติดตั้งใช้งานแพลตฟอร์ม
- **เส้นทางผู้เชี่ยวชาญ**: โมดูล 08 พร้อมตัวอย่าง Foundry Local สิบรายการ

## สิ่งที่คุณจะสร้าง

### 🎯 สมรรถนะหลัก
- **สถาปัตยกรรม Edge AI**: ออกแบบระบบ AI ที่ให้ความสำคัญกับการทำงานในเครื่องและผสานรวมกับคลาวด์
- **การปรับแต่งโมเดล**: ทำควอนไทซ์และบีบอัดโมเดลสำหรับการติดตั้งใช้งานที่เอดจ์ จากนั้นวัดคุณภาพและประสิทธิภาพบนอุปกรณ์เป้าหมาย
- **การติดตั้งใช้งานหลายแพลตฟอร์ม**: ระบบ Windows อุปกรณ์เคลื่อนที่ ระบบฝังตัว และระบบไฮบริดคลาวด์-เอดจ์
- **การดำเนินงานระบบจริง**: การตรวจสอบ การปรับขนาด และการบำรุงรักษา Edge AI ในระบบใช้งานจริง

### 🏗️ โปรเจกต์ภาคปฏิบัติ
- **แอปแชต Foundry Local**: แอปพลิเคชันเนทีฟสำหรับ Windows 11 ที่สลับโมเดลได้
- **ระบบหลายเอเจนต์**: ตัวประสานงานพร้อมเอเจนต์เฉพาะทางสำหรับเวิร์กโฟลว์ที่ซับซ้อน  
- **แอปพลิเคชัน RAG**: ประมวลผลเอกสารในเครื่องด้วยการค้นหาเวกเตอร์
- **ตัวกำหนดเส้นทางโมเดล**: เลือกโมเดลอย่างชาญฉลาดตามการวิเคราะห์งาน
- **เฟรมเวิร์ก API**: ไคลเอ็นต์พร้อมใช้งานจริงที่รองรับการสตรีมและการตรวจสอบสถานะ
- **เครื่องมือข้ามแพลตฟอร์ม**: LangChain/รูปแบบการผสานรวม Semantic Kernel

### 🏢 การประยุกต์ใช้ในอุตสาหกรรม
**การผลิต** • **สาธารณสุข** • **ยานยนต์ไร้คนขับ** • **เมืองอัจฉริยะ** • **แอปบนอุปกรณ์เคลื่อนที่**

## เริ่มต้นอย่างรวดเร็ว

**เส้นทางการเรียนรู้ที่แนะนำ** (ระยะเวลาขึ้นอยู่กับโมดูล ตัวอย่าง และแบบฝึกหัดที่คุณเลือก):

0. **📖 บทนำ** ([Introduction.md](./introduction.md)): พื้นฐาน EdgeAI + บริบทอุตสาหกรรม + กรอบการเรียนรู้
1. **📚 พื้นฐาน** (โมดูล 01-02): แนวคิด EdgeAI + กลุ่มโมเดล SLM
2. **⚙️ การปรับให้เหมาะสม** (โมดูล 03-04): เฟรมเวิร์กการติดตั้งใช้งาน + การทำควอนไทซ์  
3. **🚀 การใช้งานจริง** (โมดูล 05-06): SLMOps + เอเจนต์ AI + การเรียกใช้ฟังก์ชัน
4. **💻 การนำไปใช้งาน** (โมดูล 07-08): ตัวอย่างแพลตฟอร์ม + ชุดเครื่องมือ Foundry Local

แต่ละโมดูลประกอบด้วยทฤษฎี แบบฝึกหัดภาคปฏิบัติ และตัวอย่างโค้ดที่พร้อมใช้งานจริง

## ผลต่ออาชีพ

**บทบาททางเทคนิค**: สถาปนิกโซลูชัน EdgeAI • วิศวกร ML (เอดจ์) • นักพัฒนา AI สำหรับ IoT • นักพัฒนา AI สำหรับอุปกรณ์เคลื่อนที่

**ภาคอุตสาหกรรม**: การผลิต 4.0 • เทคโนโลยีสาธารณสุข • ระบบไร้คนขับ • FinTech • อุปกรณ์อิเล็กทรอนิกส์สำหรับผู้บริโภค

**โปรเจกต์สำหรับแฟ้มผลงาน**: ระบบหลายเอเจนต์ • แอป RAG ที่พร้อมใช้งานจริง • การติดตั้งใช้งานข้ามแพลตฟอร์ม • การปรับประสิทธิภาพให้เหมาะสม

## โครงสร้างที่เก็บโค้ด

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## จุดเด่นของหลักสูตร

✅ **การเรียนรู้แบบเป็นลำดับ**: ทฤษฎี → ลงมือปฏิบัติ → ติดตั้งใช้งานจริง  
✅ **กรณีศึกษาจริง**: Microsoft, Japan Airlines และการนำไปใช้ในองค์กร  
✅ **ตัวอย่างภาคปฏิบัติ**: ตัวอย่าง Foundry Local 10 รายการ เซสชัน Python ในเวิร์กช็อป 6 รายการ และโน้ตบุ๊ก 8 รายการ
✅ **เน้นประสิทธิภาพ**: วัดคุณภาพโมเดล เวลาแฝง และการใช้ทรัพยากรบนอุปกรณ์เป้าหมายของคุณ
✅ **หลายแพลตฟอร์ม**: Windows อุปกรณ์เคลื่อนที่ ระบบฝังตัว และระบบไฮบริดคลาวด์-เอดจ์  
✅ **พร้อมใช้งานจริง**: การตรวจสอบ การปรับขนาด ความปลอดภัย และเฟรมเวิร์กการปฏิบัติตามข้อกำหนด

📖 **[มีคู่มือการเรียน](STUDY_GUIDE.md)**: เส้นทางการเรียนรู้ที่เป็นระบบและเครื่องมือประเมินตนเอง เลือกกิจกรรมให้เหมาะกับเวลาที่คุณมี

---

**EdgeAI คืออนาคตของการนำ AI ไปใช้งาน**: ให้ความสำคัญกับการทำงานในเครื่อง รักษาความเป็นส่วนตัว และมีประสิทธิภาพ เชี่ยวชาญทักษะเหล่านี้เพื่อสร้างแอปพลิเคชันอัจฉริยะยุคใหม่

## หลักสูตรอื่น ๆ

ทีมของเราจัดทำหลักสูตรอื่น ๆ ด้วย! ลองดู:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / เอดจ์ / MCP / เอเจนต์
[![AZD สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP สำหรับผู้เริ่มต้น](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![เอเจนต์ AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ซีรีส์ Generative AI
[![Generative AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### การเรียนรู้พื้นฐาน
[![ML สำหรับผู้เริ่มต้น](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![วิทยาการข้อมูลสำหรับผู้เริ่มต้น](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ความปลอดภัยทางไซเบอร์สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![การพัฒนาเว็บสำหรับผู้เริ่มต้น](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT สำหรับผู้เริ่มต้น](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![การพัฒนา XR สำหรับผู้เริ่มต้น](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ซีรีส์ Copilot
[![Copilot สำหรับการเขียนโปรแกรมแบบทำงานร่วมกับ AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot สำหรับ C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![การผจญภัยกับ Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## ขอความช่วยเหลือ

หากติดขัดหรือมีคำถามเกี่ยวกับการสร้างแอป AI เข้าร่วมได้ที่:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

หากมีข้อเสนอแนะเกี่ยวกับผลิตภัณฑ์หรือพบข้อผิดพลาดระหว่างการสร้าง โปรดไปที่:

[![ฟอรัม Microsoft Foundry Developer](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->