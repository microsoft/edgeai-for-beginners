# آزمایشگاه اختیاری: اجرای مدل‌های زبانی کوانتیزه‌شده روی NXP FRDM-i.MX95

در این آزمایشگاه اختیاری، از NXP FRDM-i.MX95 برای اندازه‌گیری استنتاج محلی در
لینوکس تعبیه‌شده استفاده می‌شود. هر مسیر مستقل است، بنابراین می‌توانید هرکدام را جداگانه انجام دهید.
نتایج از ثبت‌های روی برد فیزیکی به دست آمده‌اند. راه‌اندازی و نمونه‌های اجرا در
این راهنما دستورالعمل‌های بازتولید هستند. دستورالعمل‌های کامل
دوباره روی برد اجرا نشده‌اند.

- **مسیر A** llama.cpp را می‌سازد و یک GGUF از Qwen2.5-0.5B-Instruct را روی
  پردازنده ARM64 اجرا می‌کند. پردازش ورودی، تولید متن و حافظهٔ فرایند را اندازه‌گیری خواهید کرد.
- **مسیر B** همان مدل ONNX بسته‌بندی‌شدهٔ Danube-500M-q8 و مجموعهٔ پرسش‌ها را
  دو بار در NXP eIQ GenAI Flow اجرا می‌کند. تنظیمات پردازنده و
  ارائه‌دهندهٔ اجرای Neutron را مقایسه خواهید کرد.

این آزمایشگاه که جامعه در تهیهٔ آن مشارکت داشته، از [انتخاب‌های کوانتیزه‌سازی و قالب مدل](../../01.Introduce.md)
و [گردش‌کار ساخت و اجرای llama.cpp](../../02.Llamacpp.md) در لینوکس تعبیه‌شده بهره می‌برد.
درس [Olive](../../03.MicrosoftOlive.md) بهینه‌سازی ONNX و انتخاب ارائه‌دهنده را پوشش می‌دهد
این آزمایشگاه با مدلی آغاز می‌شود که NXP از پیش بسته‌بندی کرده است. از
[درس ترکیب گردش‌کار](../../06.workflow-synthesis.md) برای مرتبط‌کردن اندازه‌گیری‌ها
با نیازهای خود به تأخیر، توان عملیاتی و حافظه استفاده کنید.

![دو بارکاری استنتاج روی یک FRDM-i.MX95. llama.cpp یک Q4_K_M GGUF را روی پردازندهٔ ARM64 اجرا می‌کند. eIQ GenAI Flow یک مدل ONNX بسته‌بندی‌شدهٔ q8 را با انتخاب ارائه‌دهندهٔ اجرای پردازنده یا Neutron اجرا می‌کند.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## پیش‌نیازهای برد و پیکربندی ثبت‌شده

با FRDM-i.MX95ای شروع کنید که NXP Linux روی آن اجرا می‌شود و از طریق پوسته در دسترس است.
برای نصب یا راه‌اندازی بستهٔ پشتیبانی برد ((BSP)) روی
یک برد تازه، از راهنمای FRDM-IMX95 شرکت NXP استفاده کنید. مسیر A به یک کامپایلر C/و C++ و CMake روی برد نیاز دارد.
بایگانی منبع و مدل را می‌توان در یک ایستگاه کاری لینوکس بارگیری کرد و
به برد انتقال داد. [راهنمای شروع به کار NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| ویژگی | پیکربندی بر اساس یادداشت‌های برد و سوابق محک‌زنی مشارکت‌کننده |
| --- | --- |
| برد | NXP FRDM-IMX95 بازبینی 2.0 (AArch64) |
| توزیع لینوکس | NXP i.MX Distro 6.18-wrynose |
| هسته | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM و swap قابل مشاهده برای لینوکس | 7.5 GiB RAM، بدون swap |
| تخصیص‌دهندهٔ حافظهٔ پیوسته (CMA) | `CmaTotal: 5177344 kB` طبق نمایش لینوکس |
| دستگاه و میان‌افزار Neutron | `/dev/neutron0` موجود، میان‌افزار `3.2.1-0X0bcd547b` |
| نسخهٔ Vendor ONNX Runtime | 1.24.3، کامیت ساخت `2412fcb81` |

برای مقایسهٔ برد خود با پیکربندی ثبت‌شده، این بررسی‌های فقط‌خواندنی را انجام دهید:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### پیش‌نیازهای Neutron

NXP پشتیبانی Neutron از LLM را برای i.MX95 B0 به‌همراه BSP سازگار،
درخت دستگاه مجهز به Neutron، ONNX Runtime متعلق به BSP و CMA توسعه‌یافته مستند کرده است.
DTB دقیق و تنظیمات U-Boot استفاده‌شده در اجراهای ثبت‌شده مشخص نیستند.
`imx95-15x15-frdm-neutron.dtb` یک هدف در کد منبع هستهٔ NXP متناظر است.
نام هدف به‌تنهایی مشخص نمی‌کند برد با چه چیزی راه‌اندازی شده است. اگر تصویر فعلی برای فعال‌کردن Neutron به تنظیم نیاز دارد،
دستورالعمل‌های BSP مخصوص برد خود را دنبال کنید.
بارکاری‌های پردازنده می‌توانند مستقل از Neutron اجرا شوند.
[عیب‌یابی NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [هدف DTB هستهٔ NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## مسیر A: اجرای Qwen2.5-0.5B-Instruct با llama.cpp

### بارگیری منبع و مدل

در محک‌زنی برد از بایگانی Git مربوط به کامیت llama.cpp استفاده شده است
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`؛ باینری ثبت‌شده گزارش می‌دهد
`build_commit: "unknown"` زیرا بایگانی تاریخچهٔ Git را دربر ندارد. بایگانی منبع ثبت‌شده
دارای SHA-256 زیر است
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`بایگانی‌ای که
با نسخهٔ متفاوت Git یا فشرده‌سازی بازسازی شود، ممکن است هش فایل متفاوتی داشته باشد.
هش. [منبع llama.cpp با نسخهٔ ثابت](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

نسخهٔ جدیدتر [انتشار llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
گزینه‌های آزمایشگاه را مستند می‌کند `llama-cli` پرچم‌ها (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) و `llama-bench` پرچم‌ها (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) در مراجع
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
و [محک‌زنی](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
خود؛ اما روی برد آزمایش نشده است و نتایج آن ممکن است متفاوت باشد.

یک مدل کوچکِ تنظیم‌شده برای دستورها، نیازهای دیسک و RAM را برای
تمرین پردازنده محدود نگه می‌دارد. Q4_K_M برای بسیاری از وزن‌ها از کوانتیزه‌سازی ۴ بیتی و برای تانسورهای منتخب از دقت بالاتر استفاده می‌کند.
حجم GGUF برابر 491,400,032 بایت است. محک‌زنی
630,167,424 پارامتر و مقداری `model_size` معادل 485,452,288
بایت گزارش می‌کند که داده‌های تانسور را می‌شمارد. اندازهٔ فایل و حافظهٔ فرایند،
از جمله فرادادهٔ مدل روی دیسک و تخصیص‌های زمان اجرا در
حافظه، چیزهای متفاوتی را در نظر می‌گیرند.

GGUF آزمایش‌شدهٔ محلی با SHA-256 زیر مشخص می‌شود
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
بارگیری Qwen با نسخهٔ ثابت، همان SHA-256 و تعداد بایت را منتشر می‌کند. مسیر
توزیع‌کنندهٔ اصلی و بارگیری نسخهٔ روی برد همچنان تأییدنشده‌اند.
[فرادادهٔ فایل Qwen با نسخهٔ ثابت](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

این دستورهای دریافت، بایگانی منبع را بازسازی و مدل هم‌خوان با
چک‌سام را بارگیری می‌کنند. آن‌ها را روی ایستگاه کاری لینوکس اجرا کنید، سپس
`llama-source.tar.gz` و GGUF را در `$HOME/imx95-lab` روی برد کپی کنید.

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

### تأیید مدل و ساخت llama.cpp

روی برد، GGUF بارگیری‌شده یا انتقال‌یافته را تأیید کنید. پس از آن ادامه دهید که
`sha256sum` گزارش می‌دهد `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

دستورهای زیر ساخت Release را برای پردازنده پیکربندی می‌کنند و هدف‌های
`llama-cli` و `llama-bench` را می‌سازند. این‌ها مراحل بازتولید مبتنی بر
منبع دارای نسخهٔ ثابت هستند. فرمان اصلی ساخت در دسترس نبود.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### اجرای یک نمونهٔ ورودی

برای بقیهٔ دستورهای مسیر A، از همان پوسته و پوشهٔ کاری استفاده کنید.
این یک آزمون ابتداییِ نمونه‌ای برای CLI دارای نسخهٔ ثابت است. نتایج ثبت‌شده
از `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### اندازه‌گیری توان عملیاتی

رونوشت محک‌زنی مشارکت‌کننده ثبت می‌کند
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`، که در آن
`<local GGUF>` مخفف مسیر مدل روی برد است. نمونهٔ قابل‌اجرا در پایین
از همان گزینه‌ها با مسیرهای آزمایشگاه استفاده می‌کند. آزمون‌های ورودی ۱۲۸ توکنی و
تولید ۶۴ توکنی، دو مرحلهٔ جداگانه‌اند و هرکدام پنج بار با چهار رشته اجرا می‌شوند. [مستندات llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| مرحله | میانگین توکن بر/ثانیه | انحراف معیار، توکن بر/ثانیه |
| --- | ---: | ---: |
| پردازش ورودی، ۱۲۸ توکن | 18.389055 | 0.004735 |
| تولید، ۶۴ توکن | 11.970925 | 0.003726 |

اجرا، backend پردازنده را گزارش کرد. هر مقدار میانگین پنج تکرار
آزمون مربوط به خود است. انحراف معیار میزان تغییر نرخ در پنج تکرار را نشان می‌دهد.
این مراحل محک‌زنی شامل اندازه‌گیری تعاملی زمان تا نخستین توکن
نمی‌شوند. [JSON توان عملیاتی](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### اندازه‌گیری حافظهٔ فرایند

در یک اجرای جداگانه روی برد، برای هر مرحله یک تکرار ثبت شد و `VmHWM` نمونه‌برداری شد.
حلقهٔ نمونه‌برداری و فاصلهٔ ۰٫۲ ثانیه‌ای در ادامه بازسازی شده‌اند.
حلقه و فاصلهٔ زمانی اصلی تأیید نشده‌اند. `VmHWM` بیشینهٔ
مجموعهٔ مقیم فرایند تا آن لحظه است. لینوکس آن را `kB` می‌نامد
و بر حسب ۱٬۰۲۴ بایت گزارش می‌کند (کیبی‌بایت).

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

بالاترین نمونهٔ ثبت‌شده **758,624 KiB (740.84 MiB)**. نمونه‌برداری پایان می‌یابد
وقتی فرایند خارج می‌شود؛ بنابراین بیشینهٔ مشاهده‌شده را گزارش کنید. در این تصویر،
`/usr/bin/time -v` برای RSS مقدار صفر برگرداند و این نتیجه از
نمونه‌های `/proc` استفاده می‌کند.
[JSON اجرای حافظه](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [نمونه‌های VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## مسیر B: محک‌زنی مدل بسته‌بندی‌شدهٔ Danube-500M-q8 متعلق به NXP

### بررسی محیط فروشنده

با استفاده از دستورالعمل‌های فروشنده برای BSP خود، NXP eIQ GenAI Flow و مدل
بسته‌بندی‌شدهٔ Danube-500M-q8 آن را نصب کنید. NXP همان مدل ONNX
بسته‌بندی‌شدهٔ INT8 را برای هر دو تنظیم ارائه می‌دهد. انتشار عمومی پیوندشده، مرجعی برای راه‌اندازی است.
بازبینی بسته و چک‌سام مدل رمزگذاری‌شده در
اجراهای ثبت‌شده مشخص نیستند. نصب تازه برای این آزمایشگاه تأیید نشده است.
[راهنمای نصب NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

بررسی‌های پیش از اجرا را از پوشهٔ demonstrator نصب‌شده اجرا کنید. اگر
با `./install.sh --venv`نصب کرده‌اید، ابتدا اجرا کنید `source ./venv/bin/activate`.
برای نصب پیش‌فرض در کل سیستم، بررسی‌ها را مستقیماً اجرا کنید. اگر
نسخه‌ای از Python را با `--python`انتخاب کرده‌اید، برای بررسی ONNX Runtime از همان مفسر
استفاده کنید.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

مشارکت‌کننده هر دو مورد زیر را در `CPUExecutionProvider` و
`NeutronExecutionProvider` محیط فروشنده گزارش کرد. برای اجرای Neutron،
از ONNX Runtime ارائه‌شده توسط BSP استفاده کنید و مطمئن شوید ارائه‌دهنده را در دسترس قرار می‌دهد.
[عیب‌یابی زمان اجرای NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### اجرای پرسش‌های یکسان با هر دو ارائه‌دهنده

فایل پرسش انتخاب‌شده توسط `benchmark_questions_file` را در eIQ GenAI
Flow بررسی کنید `config.py`. اگر فایل نصب‌شده متفاوت است، آن تنظیم را برای هر دو اجرا به یک نسخهٔ محلی
از فایل دارای نسخهٔ ثابت هدایت کنید. دو گزارش ثبت‌شده از نظر متن و ترتیب پرسش‌ها با فایل دارای نسخهٔ ثابت
مطابقت داشتند. [مجموعهٔ ۲۰ پرسش دارای نسخهٔ ثابت](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

فرمان‌ها را جداگانه و در همان محیط اجرا کنید. `-i keyb` حالت ورودی صفحه‌کلید را انتخاب می‌کند،
خروجی متنی را انتخاب می‌کند، `--output-mode text` مدل را انتخاب می‌کند، و `-m` فایل پرسش‌ها را به‌طور خودکار اجرا می‌کند.
`-b` برای اجرای دوم، ارائه‌دهندهٔ `--use-neutron` Neutron را درخواست می‌کند. تولید تقویت‌شده با بازیابی
(RAG)، (تبدیل گفتار به متن و تبدیل متن به گفتار برای هر دو اجرا خاموش‌اند.),
مشارکت‌کننده رونوشتی از گزینه‌های CLI هر دو اجرا دارد، از جمله

برای اجرای Neutron. گزارش‌های بایگانی‌شده تنظیمات
`--use-neutron` و ارائه‌دهنده‌های انتخاب‌شده را تأیید می‌کنند. خطوط پوستهٔ زیر نمونه‌های بازتولید هستند
که بر اساس آن تنظیمات و نحو مستندشدهٔ CLI شرکت NXP گردآوری شده‌اند.
حالت محک‌زنی NXP [گزینهٔ NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [هر اجرا یک JSON خلاصه و یک گزارش تفصیلی تولید می‌کند. در گزارش، فیلد](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

را برای
`Actual ORT Execution Providers` در اجرای اول و `CPUExecutionProvider` در اجرای دوم بررسی کنید. اجراهای ثبت‌شده همچنین از نظر
تعداد توکن‌های ورودی و تولیدشده برای هر پرسش با هم مطابقت داشتند. تعداد پاسخ‌ها، `NeutronExecutionProvider` تکمیل‌شدن را می‌سنجد. کیفیت خروجی ارزیابی نشده است.
نتایج ثبت‌شدهٔ Danube
زمان تا نخستین توکن

### میانگین

(TTFT) (مدت‌زمان بین آغاز درخواست LLM و دریافت) نخستین توکن تولیدشده است. نرخ تولید فروشنده، تعداد توکن‌های خروجی را
بر زمان پردازش پس از TTFT تقسیم می‌کند. زمان پردازش LLM کل
پاسخ، از جمله TTFT، را در بر می‌گیرد. زمان راه‌اندازی، مدت آماده‌سازی LLM پیش از
اجرای پرسش‌هاست. میانگین حافظهٔ سیستم، کل برد را شامل می‌شود؛ از جمله
سیستم‌عامل و سایر فرایندهای در حال اجرا.
سنجه

| تنظیم پردازنده | تنظیم Neutron | پاسخ‌های تکمیل‌شده |
| --- | ---: | ---: |
| میانگین TTFT | 20/20 | 20/20 |
| 0.37 s | 0.19 s | میانگین نرخ تولید |
| 10.54 توکن | بر/ثانیه | 14.08 توکن/بر |
| میانگین زمان پردازش LLM برای هر پرسش | 9.37 s | 6.95 s |
| زمان راه‌اندازی LLM | 37.51 s | 221.14 s |
| میانگین حافظهٔ مصرف‌شدهٔ سیستم (MB، طبق گزارش NXP) | 2,269.86 | 4,118.57 |

پوشهٔ نتایج شامل پنج فایل کپی‌شده از ثبت‌های اصلی و
یک JSON مشتق‌شده برای هر پرسش است. خلاصهٔ [پردازنده](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
و [Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) خروجی
JSON فروشنده را حفظ می‌کنند. دادهٔ [مشتق‌شده برای هر پرسش](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
تعداد توکن‌های ورودی و خروجی، زمان پردازش، نرخ تولید
و TTFT را از دو گزارش، به‌ترتیب فایل پرسش‌های دارای نسخهٔ ثابت، رونویسی می‌کند.

### دامنه شواهد ثبت‌شده

گزارش‌ها ارائه‌دهندگانی را که برنامه برای دو اجرای ثبت‌شده انتخاب کرده بود تأیید می‌کنند.
بایگانی معیارسنجی، جایابی تک‌تک عملگرها و فعالیت مستقل
NPU و جزئیات تخصیص هنگام راه‌اندازی را تأییدنشده باقی می‌گذارد. پرسش‌های مشخص‌شده
و ساخت ثبت‌شده ONNX Runtime، بار کاری و زمان اجرا را مشخص می‌کنند. تکرار
نصب دقیق همچنین به بازبینی بسته فروشنده و
چک‌سام مدل رمزگذاری‌شده نیاز دارد.

## تفسیر نتایج

- در اجراهای همسان Danube، تنظیم Neutron میانگین TTFT پایین‌تر و
  توان عملیاتی میانگین تولید بالاتری داشت، اما راه‌اندازی آن طولانی‌تر بود و میانگین مصرف حافظه سیستم
  بیشتری داشت. این مشاهدات از یک اجرا برای هر تنظیم به دست آمده‌اند. هنگام برنامه‌ریزی
  برای یک برنامه تعاملی، هزینه راه‌اندازی را جدا از تأخیر هر پرسش در نظر بگیرید.
- مقایسه‌های توان عملیاتی را به همین دو تنظیم Danube محدود کنید. مراحل
  llama.cpp از مدل، قالب کوانتیزه‌سازی، زمان اجرا و بار کاری متفاوتی استفاده می‌کنند.
  میانگین حافظه کل سیستم در Danube و اوج حافظه نمونه‌برداری‌شده فرایند llama.cpp نیز
  معیارهای متفاوتی را اندازه می‌گیرند.

## تمرین اختیاری روی میزبان: تبدیل Qwen به Q4_K_M

این نمونه تبدیل مبتنی بر نسخه بالادستی، برای یک ایستگاه کاری لینوکس است. این
تبدیل برای این آزمایشگاه از ابتدا تا انتها اجرا نشد. معیارسنجی ثبت‌شده از
فایل GGUF آزمایش‌شده محلی استفاده می‌کند که SHA-256 آن در بالا آمده است. وزن‌های مشخص‌شده Qwen را آماده کنید،
وابستگی‌های تبدیل را نصب کنید و ساختِ `llama-quantize` را از
کد منبع مشخص‌شده llama.cpp با استفاده از راهنمای آن انجام دهید. فرمان‌ها را از محل
نسخه دریافت‌شده کد منبع اجرا کنید.
[وزن‌های مشخص‌شده Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [راهنمای تبدیل مشخص‌شده llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

اگر آن را روی برد خود امتحان کردید، از چک‌سام و اندازه‌گیری‌های خودِ فایل جدید استفاده کنید.

[بازگشت به ماژول ۰۴](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->