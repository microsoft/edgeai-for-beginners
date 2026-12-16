# แล็บเสริม: เรียกใช้โมเดลภาษาที่ผ่านการควอนไทซ์บน NXP FRDM-i.MX95

แล็บเสริมนี้ใช้ NXP FRDM-i.MX95 เพื่อวัดการอนุมานภายในเครื่องบน
Linux แบบฝังตัว แต่ละแนวทางทำงานแยกจากกัน คุณจึงทำแนวทางใดแนวทางหนึ่งให้เสร็จได้
ผลลัพธ์มาจากการบันทึกบนบอร์ดจริง ส่วนการตั้งค่าและตัวอย่างการเรียกใช้ใน
คู่มือนี้เป็นคำแนะนำสำหรับทำซ้ำ ยังไม่มีการดำเนินการตามคำแนะนำทั้งหมด
บนบอร์ด

- **เส้นทาง A** สร้าง llama.cpp และเรียกใช้ Qwen2.5-0.5B-Instruct GGUF บน
  CPU ARM64 คุณจะวัดการประมวลผลพรอมป์ต์ การสร้างข้อความ และหน่วยความจำของโปรเซส
- **เส้นทาง B** เรียกใช้โมเดล ONNX Danube-500M-q8 ที่จัดแพ็กเกจมาแล้วและชุดคำถามเดียวกัน
  สองครั้งใน NXP eIQ GenAI Flow คุณจะเปรียบเทียบการตั้งค่า
  ตัวดำเนินการ CPU และ Neutron

แล็บนี้จัดทำโดยชุมชนและนำ [ตัวเลือกการควอนไทซ์และรูปแบบโมเดล](../../01.Introduce.md)
และ [เวิร์กโฟลว์การสร้างและเรียกใช้ llama.cpp](../../02.Llamacpp.md) มาใช้กับ Linux แบบฝังตัว
บทเรียน [Olive](../../03.MicrosoftOlive.md) กล่าวถึงการปรับแต่ง ONNX และการเลือกตัวดำเนินการ
แล็บนี้เริ่มจากโมเดลที่ NXP จัดแพ็กเกจไว้แล้ว ใช้
[บทเรียนการสังเคราะห์เวิร์กโฟลว์](../../06.workflow-synthesis.md) เพื่อเชื่อมโยงผลการวัด
กับข้อกำหนดด้านเวลาแฝง ปริมาณงาน และหน่วยความจำของคุณเอง

![เวิร์กโหลดการอนุมานสองแบบบน FRDM-i.MX95 เครื่องเดียว llama.cpp เรียกใช้ Q4_K_M GGUF บน CPU ARM64 ส่วน eIQ GenAI Flow เรียกใช้โมเดล ONNX q8 ที่จัดแพ็กเกจมาแล้ว โดยเลือกตัวดำเนินการ CPU หรือ Neutron](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## ข้อกำหนดเบื้องต้นของบอร์ดและการตั้งค่าที่บันทึกไว้

เริ่มจาก FRDM-i.MX95 ที่ใช้ NXP Linux และเข้าถึงได้ผ่านเชลล์
ใช้คู่มือ FRDM-IMX95 ของ NXP เพื่อติดตั้งหรือบูตแพ็กเกจสนับสนุนบอร์ด (BSP) บน
บอร์ดใหม่ เส้นทาง A ต้องใช้คอมไพเลอร์ C/C++ และ CMake บนบอร์ด
ดาวน์โหลดไฟล์เก็บถาวรซอร์สและโมเดลบนเวิร์กสเตชัน Linux แล้ว
ถ่ายโอนไปยังบอร์ด [คู่มือเริ่มต้นใช้งาน NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| คุณสมบัติ | การกำหนดค่าจากบันทึกบอร์ดและข้อมูลการวัดประสิทธิภาพของผู้ร่วมจัดทำ |
| --- | --- |
| บอร์ด | NXP FRDM-IMX95 rev2.0 (AArch64) |
| ดิสทริบิวชัน Linux | NXP i.MX Distro 6.18-wrynose |
| เคอร์เนล | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM และ swap ที่ Linux มองเห็น | RAM 7.5 GiB ไม่มี swap |
| ตัวจัดสรรหน่วยความจำแบบต่อเนื่อง (CMA) | `CmaTotal: 5177344 kB` ตามที่ Linux แสดง |
| อุปกรณ์และเฟิร์มแวร์ Neutron | `/dev/neutron0` มีอยู่ เฟิร์มแวร์ `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3, คอมมิตบิลด์ `2412fcb81` |

ใช้การตรวจสอบแบบอ่านอย่างเดียวเหล่านี้เพื่อเปรียบเทียบบอร์ดของคุณกับการตั้งค่าที่บันทึกไว้:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### ข้อกำหนดเบื้องต้นของ Neutron

NXP ระบุว่า Neutron รองรับ LLM บน i.MX95 B0 เมื่อใช้ BSP ที่เข้ากันได้
device tree ที่เปิดใช้ Neutron, ONNX Runtime ของ BSP และ CMA ที่ขยายแล้ว
ไม่ทราบ DTB และการตั้งค่า U-Boot ที่ใช้กับการเรียกใช้ที่บันทึกไว้โดยแน่ชัด
`imx95-15x15-frdm-neutron.dtb` เป็นเป้าหมายในซอร์สเคอร์เนล NXP รุ่นที่ตรงกัน
ชื่อเป้าหมายเพียงอย่างเดียวไม่สามารถระบุได้ว่าบอร์ดบูตด้วยอะไร ให้ทำตาม
คำแนะนำ BSP สำหรับบอร์ดของคุณ หากอิมเมจปัจจุบันต้องเปิดใช้ Neutron
เวิร์กโหลด CPU สามารถทำงานได้โดยไม่ต้องใช้ Neutron
[การแก้ไขปัญหา NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [เป้าหมาย DTB ของเคอร์เนล NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## เส้นทาง A: เรียกใช้ Qwen2.5-0.5B-Instruct ด้วย llama.cpp

### ดาวน์โหลดซอร์สและโมเดล

การทดสอบประสิทธิภาพบนบอร์ดใช้ไฟล์เก็บถาวร Git ของคอมมิต llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. ไบนารีที่บันทึกไว้รายงาน
`build_commit: "unknown"` เนื่องจากไฟล์เก็บถาวรไม่มีประวัติ Git ไฟล์เก็บถาวรซอร์สที่บันทึกไว้
มี SHA-256 เป็น
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. ไฟล์เก็บถาวร
ที่สร้างซ้ำด้วย Git หรือเวอร์ชันการบีบอัดที่ต่างออกไปอาจมีค่าแฮชของไฟล์
แตกต่างกัน [ซอร์ส llama.cpp ที่ระบุเวอร์ชันไว้](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

รุ่นที่ใหม่กว่า [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
อธิบาย `llama-cli` แฟล็ก (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) และ `llama-bench` แฟล็ก (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) ของแล็บไว้ในเอกสารอ้างอิง
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
และ [การทดสอบประสิทธิภาพ](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
แต่ไม่ได้ทดสอบบนบอร์ด และผลลัพธ์อาจแตกต่างกัน

โมเดลขนาดเล็กที่ปรับแต่งด้วยคำสั่งช่วยให้ข้อกำหนดด้านพื้นที่ดิสก์และ RAM ไม่สูงมากสำหรับ
การทดลองใช้ CPU Q4_K_M ใช้การควอนไทซ์ 4 บิตกับน้ำหนักจำนวนมาก และใช้ความแม่นยำสูงกว่า
กับเทนเซอร์ที่เลือกไว้ ไฟล์ GGUF มีขนาด 491,400,032 ไบต์ การทดสอบประสิทธิภาพ
รายงานพารามิเตอร์ 630,167,424 ตัว และ `model_size` ขนาด 485,452,288
ไบต์ ซึ่งนับเฉพาะข้อมูลเทนเซอร์ ขนาดไฟล์และหน่วยความจำของโปรเซสครอบคลุม
สิ่งต่างกัน รวมถึงข้อมูลเมตาของโมเดลบนดิสก์และการจัดสรรหน่วยความจำขณะรัน
ในหน่วยความจำ

ระบุไฟล์ GGUF ที่ทดสอบในเครื่องด้วยค่า SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
ไฟล์ดาวน์โหลด Qwen ที่ระบุเวอร์ชันไว้เผยแพร่ค่า SHA-256 และจำนวนไบต์เดียวกัน ส่วน
ผู้แจกจ่ายต้นฉบับและช่องทางดาวน์โหลดของไฟล์ที่ใช้กับบอร์ดยังไม่ได้รับการยืนยัน
[ข้อมูลเมตาของไฟล์ Qwen ที่ระบุเวอร์ชันไว้](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

คำสั่งจัดหาเหล่านี้สร้างไฟล์เก็บถาวรซอร์สขึ้นใหม่และดาวน์โหลด
โมเดลที่ตรงกับ checksum ให้เรียกใช้บนเวิร์กสเตชัน Linux แล้วคัดลอก
`llama-source.tar.gz` และไฟล์ GGUF ไปยัง `$HOME/imx95-lab` บนบอร์ด

```bash
mkdir -p "$HOME/imx95-lab"
cd "$HOME/imx95-lab"

llama_commit=4ed88da2ea2a51edc158efe0ee2a1e452d75644d
git clone --filter=blob:none --no-checkout https://github.com/ggml-org/llama.cpp.git llama-git
git -C llama-git archive --format=tar.gz "$llama_commit" > llama-source.tar.gz

model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_revision=872f8a96064a1242ac3a3359cad77c3042548405
gguf_repo=https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
curl --fail --location --output "$model" "$gguf_repo/resolve/$gguf_revision/$model"
```

### ตรวจสอบโมเดลและสร้าง llama.cpp

บนบอร์ด ให้ตรวจสอบไฟล์ GGUF ที่ดาวน์โหลดหรือถ่ายโอนมา ดำเนินการต่อเมื่อ
`sha256sum` รายงาน `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

คำสั่งด้านล่างกำหนดค่าบิลด์ Release สำหรับ CPU และสร้างเป้าหมาย
`llama-cli` และ `llama-bench` ขั้นตอนเหล่านี้เป็นคำแนะนำสำหรับทำซ้ำโดยอิงจาก
ซอร์สที่ระบุเวอร์ชันไว้ ไม่พบคำสั่งบิลด์ต้นฉบับ

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### เรียกใช้พรอมป์ต์ตัวอย่าง

ใช้เชลล์และไดเรกทอรีทำงานเดิมสำหรับคำสั่งที่เหลือของเส้นทาง A
นี่คือตัวอย่างทดสอบเบื้องต้นสำหรับ CLI ที่ระบุเวอร์ชันไว้ ผลที่บันทึกไว้
มาจาก `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### วัดปริมาณงาน

บันทึกการทดสอบประสิทธิภาพของผู้ร่วมจัดทำระบุ
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, โดยที่
`<local GGUF>` หมายถึงพาธโมเดลบนบอร์ด ตัวอย่างที่เรียกใช้ได้ด้านล่าง
ใช้ตัวเลือกเดียวกันกับพาธของแล็บ การทดสอบพรอมป์ต์ 128 โทเค็นและการสร้างข้อความ 64 โทเค็นเป็นคนละช่วง โดยแต่ละช่วงรันห้าครั้งด้วยสี่เธรด
การทดสอบทั้งสองช่วงแยกจากกัน โดยแต่ละช่วงรันห้าครั้งด้วยสี่เธรด [เอกสาร llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| ช่วง | จำนวนโทเค็นเฉลี่ย/วินาที | ค่าเบี่ยงเบนมาตรฐาน โทเค็น/วินาที |
| --- | ---: | ---: |
| การประมวลผลพรอมป์ต์ 128 โทเค็น | 18.389055 | 0.004735 |
| การสร้างข้อความ 64 โทเค็น | 11.970925 | 0.003726 |

การเรียกใช้รายงานแบ็กเอนด์ CPU แต่ละค่าเป็นค่าเฉลี่ยจากการทดสอบของตัวเองห้าครั้ง
ค่าเบี่ยงเบนมาตรฐานแสดงระดับความแปรผันของอัตราทั้งห้าครั้ง
ช่วงทดสอบประสิทธิภาพเหล่านี้ไม่รวมการวัดเวลาไปจนถึงโทเค็นแรกแบบโต้ตอบ
การวัดผล [JSON ปริมาณงาน](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### วัดหน่วยความจำของโปรเซส

การเรียกใช้บนบอร์ดอีกครั้งหนึ่งบันทึกการทำซ้ำหนึ่งครั้งต่อช่วง และ `VmHWM` ตัวอย่าง
ลูปการสุ่มตัวอย่างและช่วงเวลา 0.2 วินาทีด้านล่างเป็นการสร้างขึ้นใหม่ ส่วน
ลูปและช่วงเวลาเดิมยังไม่ได้รับการยืนยัน `VmHWM` คือค่าสูงสุดของชุดหน่วยความจำประจำตัว
ของโปรเซส ณ ขณะนั้น Linux เรียกค่านี้ว่า `kB` และรายงานเป็นหน่วย
1,024 ไบต์ (KiB).

```bash
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 1 -o json \
  > my-results/qwen2.5-0.5b-llama-memory-run.json &
bench_pid=$!

while kill -0 "$bench_pid" 2>/dev/null; do
  awk '/^VmHWM:/ { print $2 }' "/proc/$bench_pid/status" 2>/dev/null || break
  sleep 0.2
done > my-results/qwen2.5-0.5b-llama-memory-kib.txt

wait "$bench_pid" && awk '
  { if ($1 > peak) peak = $1 }
  END {
    if (NR == 0) exit 1
    printf "Maximum observed VmHWM: %d KiB (%.2f MiB)\n", peak, peak / 1024
  }' my-results/qwen2.5-0.5b-llama-memory-kib.txt
```

ตัวอย่างที่บันทึกได้สูงสุดคือ **758,624 KiB (740.84 MiB)**. การสุ่มตัวอย่างสิ้นสุด
เมื่อโปรเซสออกจากการทำงาน ดังนั้นให้รายงานค่าสูงสุดที่สังเกตได้ บนบอร์ด
`/usr/bin/time -v` คืนค่า RSS เป็นศูนย์ในอิมเมจนี้ และผลลัพธ์นี้ใช้
ตัวอย่าง `/proc` ตัวอย่าง
[JSON การวัดหน่วยความจำ](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [ตัวอย่าง VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## เส้นทาง B: ทดสอบประสิทธิภาพโมเดล Danube-500M-q8 ที่ NXP จัดแพ็กเกจ

### ตรวจสอบสภาพแวดล้อมของผู้จำหน่าย

ติดตั้ง NXP eIQ GenAI Flow และโมเดล Danube-500M-q8 ที่จัดแพ็กเกจมาแล้วตาม
คำแนะนำของผู้จำหน่ายสำหรับ BSP ของคุณ NXP จัดหาโมเดล ONNX INT8 ที่จัดแพ็กเกจเดียวกัน
สำหรับการตั้งค่าทั้งสอง การเผยแพร่สาธารณะที่ลิงก์ไว้อ้างอิงการตั้งค่า
ไม่ทราบรุ่นแพ็กเกจและ checksum ของโมเดลที่เข้ารหัสจาก
การเรียกใช้ที่บันทึกไว้ ไม่มีการตรวจสอบการติดตั้งใหม่สำหรับแล็บนี้
[คู่มือการติดตั้ง NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

เรียกใช้การตรวจสอบก่อนเริ่มจากไดเรกทอรีตัวสาธิตที่ติดตั้งไว้ หากคุณ
ติดตั้งด้วย `./install.sh --venv`, ให้เรียกใช้ก่อน `source ./venv/bin/activate`.
สำหรับการติดตั้งทั่วทั้งระบบตามค่าเริ่มต้น ให้เรียกใช้การตรวจสอบโดยตรง หากคุณ
เลือกเวอร์ชัน Python ด้วย `--python`, ให้ใช้ตัวแปลภาษานั้นสำหรับการตรวจสอบ
ONNX Runtime

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

ผู้ร่วมจัดทำรายงานว่าทั้ง `CPUExecutionProvider` และ
`NeutronExecutionProvider` อยู่ในสภาพแวดล้อมของผู้จำหน่าย สำหรับการเรียกใช้ Neutron
ให้ใช้ ONNX Runtime ที่ BSP จัดหาให้ และตรวจสอบว่ามีตัวดำเนินการนี้
[การแก้ไขปัญหา NXP runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### เรียกใช้คำถามชุดเดิมด้วยตัวดำเนินการทั้งสองแบบ

ตรวจสอบไฟล์คำถามที่เลือกโดย `benchmark_questions_file` ใน eIQ GenAI
Flow `config.py`. หากไฟล์ที่ติดตั้งไว้แตกต่างกัน ให้ตั้งค่านั้นให้ชี้ไปยังสำเนาในเครื่อง
ของไฟล์ที่ระบุเวอร์ชันไว้สำหรับการเรียกใช้ทั้งสองครั้ง บันทึกทั้งสองชุดตรงกับไฟล์
ในข้อความและลำดับของคำถาม [ชุดคำถาม 20 ข้อที่ระบุเวอร์ชันไว้](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

เรียกใช้คำสั่งแยกกันในสภาพแวดล้อมเดียวกัน `-i keyb` เลือกโหมดป้อนข้อมูลจากแป้นพิมพ์
, `--output-mode text` เลือกเอาต์พุตข้อความ `-m` , เลือกโมเดล และ
`-b` เรียกใช้ไฟล์คำถามโดยอัตโนมัติ `--use-neutron` ร้องขอตัวดำเนินการ
Neutron สำหรับการเรียกใช้ครั้งที่สอง การสร้างแบบเสริมด้วยการดึงข้อมูล (RAG),
ปิด speech-to-text และ text-to-speech สำหรับการเรียกใช้ทั้งสองครั้ง

ผู้ร่วมจัดทำมีบันทึกตัวเลือก CLI สำหรับการเรียกใช้ทั้งสองครั้ง รวมถึง
`--use-neutron` สำหรับการเรียกใช้ Neutron รายงานที่เก็บถาวรยืนยันการตั้งค่า
และตัวดำเนินการที่เลือกไว้ บรรทัดเชลล์ด้านล่างเป็นตัวอย่างสำหรับทำซ้ำ
ซึ่งประกอบขึ้นจากการตั้งค่าเหล่านั้นและรูปแบบไวยากรณ์ CLI ที่ NXP ระบุไว้ [โหมดทดสอบประสิทธิภาพของ NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [ตัวเลือก Neutron ของ NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

การเรียกใช้แต่ละครั้งสร้าง JSON สรุปและบันทึกรายละเอียด ตรวจสอบฟิลด์
`Actual ORT Execution Providers` ในบันทึกสำหรับ `CPUExecutionProvider` การเรียกใช้ครั้งแรก
และ `NeutronExecutionProvider` ในการเรียกใช้ครั้งที่สอง การเรียกใช้ที่บันทึกไว้ยังตรงกันใน
จำนวนโทเค็นขาเข้าและโทเค็นที่สร้างขึ้นสำหรับแต่ละคำถาม จำนวนคำตอบใช้วัด
การทำงานจนเสร็จสิ้น แต่ยังไม่ได้ประเมินคุณภาพเอาต์พุต

### ผลลัพธ์ Danube ที่บันทึกไว้

เวลาจนถึงโทเค็นแรก (TTFT) คือช่วงหน่วงตั้งแต่เริ่มคำขอ LLM จนได้รับ
โทเค็นแรกที่สร้างขึ้น อัตราการสร้างของผู้จำหน่ายคำนวณโดยหารจำนวนโทเค็นเอาต์พุต
ด้วยเวลาประมวลผลหลัง TTFT เวลาประมวลผล LLM ครอบคลุมการตอบกลับทั้งหมด รวมถึง TTFT
เวลาเริ่มต้นคือเวลาที่ใช้เตรียม LLM ก่อนเริ่มเรียกใช้คำถาม
หน่วยความจำระบบเฉลี่ยครอบคลุมทั้งบอร์ด รวมถึง
ระบบปฏิบัติการและโปรเซสอื่นที่กำลังทำงาน

| เมตริก | การตั้งค่า CPU | การตั้งค่า Neutron |
| --- | ---: | ---: |
| จำนวนคำตอบที่เสร็จสมบูรณ์ | 20/20 | 20/20 |
| TTFT เฉลี่ย | 0.37 วินาที | 0.19 วินาที |
| อัตราการสร้างเฉลี่ย | 10.54 โทเค็น/วินาที | 14.08 โทเค็น/วินาที |
| เวลาประมวลผล LLM เฉลี่ยต่อคำถาม | 9.37 วินาที | 6.95 วินาที |
| เวลาเริ่มต้น LLM | 37.51 วินาที | 221.14 วินาที |
| หน่วยความจำระบบเฉลี่ยที่ใช้ (MB ตามที่ NXP รายงาน) | 2,269.86 | 4,118.57 |

โฟลเดอร์ผลลัพธ์มีไฟล์ห้าไฟล์ที่คัดลอกจากบันทึกต้นฉบับ และ
JSON รายคำถามที่ได้จากการประมวลผลหนึ่งไฟล์ [สรุป CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
และ [สรุป Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) คงเอาต์พุต
JSON ของผู้จำหน่ายไว้ ส่วน [ข้อมูลรายคำถามที่ได้จากการประมวลผล](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
ถอดจำนวนโทเค็นขาเข้าและขาออก เวลาประมวลผล อัตราการสร้าง
และ TTFT จากบันทึกทั้งสองชุดตามลำดับในไฟล์คำถามที่ระบุเวอร์ชันไว้

### ขอบเขตของหลักฐานที่บันทึกไว้

บันทึกยืนยันผู้ให้บริการที่แอปพลิเคชันเลือกใช้สำหรับการรันทดสอบทั้งสองครั้ง
คลังเก็บผลการทดสอบไม่ได้ยืนยันการจัดวางตัวดำเนินการแต่ละรายการ กิจกรรม
ของ NPU ที่ทำงานแยกต่างหาก และรายละเอียดการจัดสรรหน่วยความจำตอนเริ่มต้น คำถามที่ระบุไว้
และบิลด์ ONNX Runtime ที่บันทึกไว้ช่วยระบุเวิร์กโหลดและรันไทม์ การติดตั้งซ้ำให้เหมือนเดิมทุกประการ
ยังต้องใช้หมายเลขรุ่นของแพ็กเกจจากผู้จำหน่ายและ
checksum ของโมเดลที่เข้ารหัส

## การตีความผลลัพธ์

- ในการรันทดสอบ Danube แบบจับคู่ การตั้งค่า Neutron มีค่า TTFT เฉลี่ยต่ำกว่าและมีอัตราการสร้างข้อความเฉลี่ยสูงกว่า
  แต่ใช้เวลาเริ่มต้นนานกว่าและมีการใช้หน่วยความจำระบบเฉลี่ยสูงกว่า
  ข้อสังเกตเหล่านี้มาจากการรันอย่างละหนึ่งครั้ง พิจารณาต้นทุนช่วงเริ่มต้น
  แยกจากเวลาแฝงต่อคำถามเมื่อต้องวางแผนแอปแบบโต้ตอบ
- เปรียบเทียบอัตราการประมวลผลเฉพาะระหว่างการตั้งค่า Danube ทั้งสองแบบนี้ ส่วนเฟสของ llama.cpp
  ใช้โมเดล รูปแบบ quantization รันไทม์ และเวิร์กโหลดที่แตกต่างกัน
  ค่าเฉลี่ยหน่วยความจำโดยรวมของระบบสำหรับ Danube และค่าสูงสุดของหน่วยความจำโปรเซสที่สุ่มตัวอย่างของ llama.cpp
  ยังเป็นการวัดคนละอย่างกัน

## แบบฝึกหัดเสริมบนเครื่องโฮสต์: แปลง Qwen เป็น Q4_K_M

ตัวอย่างการแปลงนี้อิงจากซอร์สต้นทางและจัดทำขึ้นสำหรับเวิร์กสเตชัน Linux การแปลงนี้
ไม่ได้รันจนจบสำหรับแล็บนี้ การทดสอบที่บันทึกไว้ใช้
ไฟล์ GGUF ที่ทดสอบในเครื่องและระบุด้วย SHA-256 ด้านบน เตรียมน้ำหนัก Qwen ที่ระบุเวอร์ชันไว้
ติดตั้ง dependencies สำหรับการแปลง แล้ว build `llama-quantize` จาก
ซอร์ส llama.cpp เวอร์ชันที่ระบุไว้ โดยใช้คู่มือ รันคำสั่งจากไดเรกทอรี
ที่ checkout ซอร์สไว้
[น้ำหนัก Qwen เวอร์ชันที่ระบุไว้](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [คู่มือการแปลง llama.cpp เวอร์ชันที่ระบุไว้](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

หากลองใช้บนบอร์ดของคุณ ให้ใช้ checksum และผลการวัดของไฟล์ใหม่โดยเฉพาะ

[กลับไปยังโมดูล 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->