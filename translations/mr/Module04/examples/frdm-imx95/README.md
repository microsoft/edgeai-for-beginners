# वैकल्पिक प्रयोगशाळा: NXP FRDM-i.MX95 वर क्वांटाइझ केलेली भाषा मॉडेल्स चालवा

या वैकल्पिक प्रयोगशाळेत एम्बेडेडवरील स्थानिक इन्फरन्स मोजण्यासाठी NXP FRDM-i.MX95 वापरले आहे
Linux. प्रत्येक मार्ग स्वतंत्रपणे काम करतो, त्यामुळे तुम्ही त्यांपैकी कोणताही एक पूर्ण करू शकता.
निकाल प्रत्यक्ष बोर्डवर केलेल्या नोंदींमधून आले आहेत. या मार्गदर्शकातील सेटअप आणि रनची उदाहरणे
पुनरुत्पादनाच्या सूचना आहेत. संपूर्ण सूचनांची बोर्डवर पुन्हा अंमलबजावणी
केलेली नाही.

- **मार्ग A** llama.cpp बिल्ड करून ARM64 CPU वर Qwen2.5-0.5B-Instruct GGUF चालवतो.
  तुम्ही प्रॉम्प्ट प्रक्रिया, मजकूर निर्मिती आणि प्रक्रियेची मेमरी मोजाल.
- **मार्ग B** तोच पॅकेज केलेला Danube-500M-q8 ONNX मॉडेल आणि प्रश्नांचा संच
  NXP eIQ GenAI Flow मध्ये दोनदा चालवतो. तुम्ही CPU आणि Neutron
  एक्झिक्युशन-प्रोव्हायडर सेटिंग्जची तुलना कराल.

समुदायाने योगदान दिलेली ही प्रयोगशाळा लागू करते [क्वांटायझेशन आणि मॉडेल फॉरमॅटची निवड](../../01.Introduce.md)
आणि [llama.cpp बिल्ड व रन कार्यप्रवाह](../../02.Llamacpp.md) एम्बेडेड Linux वर.
हा [Olive धडा](../../03.MicrosoftOlive.md) ONNX ऑप्टिमायझेशन आणि प्रोव्हायडर
निवडीविषयी आहे. या प्रयोगशाळेची सुरुवात NXP ने आधीच पॅकेज केलेल्या मॉडेलने होते. वापरा
[कार्यप्रवाह संश्लेषण धडा](../../06.workflow-synthesis.md) मोजमापांचा संबंध जोडण्यासाठी
तुमच्या स्वतःच्या विलंब, थ्रूपुट आणि मेमरीच्या गरजांशी.

![एका FRDM-i.MX95 वरचे दोन इन्फरन्स वर्कलोड. llama.cpp एक Q4_K_M ARM64 CPU वर GGUF चालवतो. eIQ GenAI Flow CPU किंवा Neutron एक्झिक्युशन प्रोव्हायडर निवडून पॅकेज केलेला q8 ONNX मॉडेल चालवतो.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## बोर्डच्या पूर्वअटी आणि नोंदवलेला सेटअप

NXP Linux चालणाऱ्या आणि शेलद्वारे प्रवेशयोग्य असलेल्या FRDM-i.MX95 पासून सुरुवात करा.
बोर्ड सपोर्ट पॅकेज स्थापित करण्यासाठी किंवा बूट करण्यासाठी NXP चे FRDM-IMX95 मार्गदर्शक वापरा (BSP) नव्या बोर्डवर.
मार्ग A साठी बोर्डवर AArch64 C/C++ कंपाइलर आणि CMake आवश्यक आहेत.
स्रोत संग्रह आणि मॉडेल Linux वर्कस्टेशनवर डाउनलोड करून
बोर्डवर हस्तांतरित करता येतात. [NXP FRDM-IMX95 प्रारंभ मार्गदर्शक](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| गुणधर्म | योगदानकर्त्याच्या बोर्ड नोट्स आणि बेंचमार्क नोंदींमधील संरचना |
| --- | --- |
| बोर्ड | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux वितरण | NXP i.MX Distro 6.18-wrynose |
| कर्नल | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux ला दिसणारी RAM आणि स्वॅप | 7.5 GiB RAM, स्वॅप नाही |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` Linux ने दाखवल्याप्रमाणे |
| Neutron डिव्हाइस आणि फर्मवेअर | `/dev/neutron0` उपलब्ध, फर्मवेअर `3.2.1-0X0bcd547b` |
| विक्रेत्याचा ONNX Runtime | 1.24.3, बिल्ड कमिट `2412fcb81` |

तुमच्या बोर्डची नोंदवलेल्या सेटअपशी तुलना करण्यासाठी या केवळ-वाचन तपासण्या वापरा:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron पूर्वअटी

NXP, सुसंगत BSP,
Neutron-सक्षम डिव्हाइस ट्री, BSP चे ONNX Runtime आणि विस्तारित CMA असलेल्या i.MX95 B0 साठी Neutron LLM समर्थनाचे दस्तऐवजीकरण करते.
नोंदवलेल्या रनसाठी वापरलेले नेमके DTB आणि U-Boot सेटिंग्ज माहीत नाहीत.
`imx95-15x15-frdm-neutron.dtb` जुळणाऱ्या NXP कर्नल स्रोतामधील एक लक्ष्य आहे.
केवळ लक्ष्याच्या नावावरून बोर्डने काय बूट केले हे ओळखता येत नाही. सध्याच्या इमेजमध्ये Neutron सक्षम करायचे असल्यास
तुमच्या बोर्डसाठी असलेल्या BSP सूचनांचे पालन करा.
CPU वर्कलोड Neutron पासून स्वतंत्रपणे चालू शकतात.
[NXP Neutron समस्यानिवारण](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP कर्नल DTB लक्ष्य](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## मार्ग A: llama.cpp वापरून Qwen2.5-0.5B-Instruct चालवा

### स्रोत आणि मॉडेल डाउनलोड करा

बोर्ड बेंचमार्कमध्ये llama.cpp कमिट
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`च्या Git संग्रहाचा वापर केला. नोंदवलेल्या बायनरीमध्ये
`build_commit: "unknown"` दिसते, कारण संग्रहात Git इतिहास नाही. नोंदवलेल्या
स्रोत संग्रहाचा SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`आहे. वेगळ्या Git किंवा कॉम्प्रेशन आवृत्तीने
पुन्हा तयार केलेल्या संग्रहाचा फाइल
हॅश वेगळा असू शकतो. [निश्चित केलेला llama.cpp स्रोत](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

नवीन [llama.cpp v1.1.1 रिलीज](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
प्रयोगशाळेचे `llama-cli` फ्लॅग्ज (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) आणि `llama-bench` फ्लॅग्ज (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) यांचे दस्तऐवजीकरण त्याच्या
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
आणि [बेंचमार्क](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
संदर्भांमध्ये करते; मात्र बोर्डवर त्याची चाचणी झालेली नाही आणि त्याचे निकाल वेगळे असू शकतात.

लहान, सूचना-ट्यून केलेले मॉडेल CPU सरावासाठी डिस्क आणि RAM च्या गरजा कमी ठेवते.
CPU सरावासाठी. Q4_K_M अनेक वजनांसाठी 4-बिट क्वांटायझेशन आणि निवडक टेन्सरसाठी अधिक
अचूकता वापरते. GGUF चा आकार 491,400,032 बाइट आहे. बेंचमार्कमध्ये
630,167,424 पॅरामीटर्स आणि `model_size` 485,452,288 बाइटचा
आकार नोंदवला आहे; यात टेन्सर डेटा मोजला जातो. फाइलचा आकार आणि प्रक्रियेची मेमरी वेगवेगळ्या गोष्टींचा हिशेब करतात; त्यात डिस्कवरील मॉडेल मेटाडेटा आणि
मेमरीतील रनटाइम वाटपांचा समावेश होतो.
मेमरी.

स्थानिकरीत्या तपासलेला GGUF SHA-256 ने ओळखला जातो
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
निश्चित केलेल्या Qwen डाउनलोडमध्ये तोच SHA-256 आणि बाइट संख्या प्रकाशित केली आहे. बोर्डवरील प्रत कुणी मूळतः वितरित केली आणि ती कशी डाउनलोड केली हे
अद्याप पडताळलेले नाही.
[निश्चित केलेल्या Qwen फाइलचा मेटाडेटा](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

या मिळवण्याच्या आदेशांद्वारे स्रोत संग्रह पुन्हा तयार होतो आणि
चेकसम-जुळणारे मॉडेल डाउनलोड होते. ते Linux वर्कस्टेशनवर चालवा, नंतर
`llama-source.tar.gz` आणि GGUF बोर्डवरील `$HOME/imx95-lab` मध्ये कॉपी करा.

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

### मॉडेलची पडताळणी करून llama.cpp बिल्ड करा

बोर्डवर डाउनलोड केलेल्या किंवा हस्तांतरित केलेल्या GGUF ची पडताळणी करा. पुढे जाण्यापूर्वी
`sha256sum` यामध्ये `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

खालील आदेश CPU साठी Release बिल्ड कॉन्फिगर करतात आणि
`llama-cli` आणि `llama-bench` लक्ष्ये बिल्ड करतात. हे पुनरुत्पादनाचे टप्पे
निश्चित केलेल्या स्रोतावर आधारित आहेत. मूळ बिल्ड आदेश उपलब्ध नव्हता.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### नमुना प्रॉम्प्ट चालवा

मार्ग A मधील उर्वरित आदेशांसाठी तोच शेल आणि कार्यरत निर्देशिका वापरा.
निश्चित केलेल्या CLI साठी ही उदाहरणादाखलची प्राथमिक चाचणी आहे. नोंदवलेले निकाल
यावरून येतात `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### थ्रूपुट मोजा

योगदानकर्त्याच्या बेंचमार्क प्रतिलेखात नोंद आहे
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, जिथे
`<local GGUF>` बोर्डवरील मॉडेलचा मार्ग दर्शवतो. खाली चालवता येणारे उदाहरण
प्रयोगशाळेतील मार्गांसह तेच पर्याय वापरते. 128-टोकन प्रॉम्प्ट आणि 64-टोकन
जनरेशन चाचण्या स्वतंत्र टप्पे आहेत; प्रत्येक चार थ्रेडवर पाच वेळा चालवला जातो. [llama-bench दस्तऐवजीकरण](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| टप्पा | सरासरी टोकन्स/सेकंद | प्रमाणित विचलन, टोकन्स/सेकंद |
| --- | ---: | ---: |
| प्रॉम्प्ट प्रक्रिया, 128 टोकन्स | 18.389055 | 0.004735 |
| जनरेशन, 64 टोकन्स | 11.970925 | 0.003726 |

रनमध्ये CPU बॅकएंड नोंदवला गेला. प्रत्येक मूल्य हे त्या चाचणीच्या पाच पुनरावृत्तींची सरासरी आहे.
प्रमाणित विचलन पाच दरांमध्ये किती फरक होता हे दर्शवते.
या बेंचमार्क टप्प्यांमध्ये परस्परसंवादी पहिल्या टोकनपर्यंतचा वेळ
मोजलेला नाही. [थ्रूपुट JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### प्रक्रियेची मेमरी मोजा

बोर्डवरील स्वतंत्र रनमध्ये प्रत्येक टप्प्यासाठी एक पुनरावृत्ती आणि `VmHWM` नमुने नोंदवले.
खालील पोलिंग लूप आणि 0.2-सेकंदाचा कालावधी ही पुनर्रचना आहे.
मूळ लूप आणि कालावधीची पडताळणी झालेली नाही. `VmHWM` ही प्रक्रियेची आतापर्यंतची कमाल
रेसिडेंट सेट आकार आहे. Linux याला `kB` असे लेबल देते
आणि त्याचे एकक (1,024 बाइट).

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

नोंदवलेला सर्वोच्च नमुना **758,624 KiB (740.84 MiB)**. नमुने घेणे थांबते
प्रक्रिया संपल्यावर; म्हणून तुम्ही पाहिलेली कमाल नोंदवा. या इमेजवर बोर्डच्या
`/usr/bin/time -v` ने RSS साठी शून्य परत केले, आणि हा निकाल
त्या `/proc` नमुन्यांचा वापर करतो.
[मेमरी रन JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM नमुने](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## मार्ग B: NXP चे पॅकेज केलेले Danube-500M-q8 मॉडेल बेंचमार्क करा

### विक्रेत्याचे वातावरण तपासा

तुमच्या BSP साठी विक्रेत्याच्या सूचनांनुसार NXP eIQ GenAI Flow आणि त्याचे पॅकेज केलेले Danube-500M-q8 मॉडेल
स्थापित करा. NXP दोन्ही सेटिंग्जसाठी तेच पॅकेज केलेले INT8 ONNX
मॉडेल पुरवते. लिंक केलेला सार्वजनिक रिलीज सेटअपचा संदर्भ आहे.
नोंदवलेल्या रनमधील पॅकेजची आवृत्ती आणि एन्क्रिप्ट केलेल्या मॉडेलचा चेकसम
माहीत नाहीत. या प्रयोगशाळेसाठी नव्याने स्थापना पडताळलेली नाही.
[NXP स्थापना मार्गदर्शक](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

स्थापित डेमॉन्स्ट्रेटर निर्देशिकेतून पूर्वतपासण्या चालवा. जर तुम्ही
यासह स्थापित केले असेल `./install.sh --venv`, तर आधी चालवा `source ./venv/bin/activate`.
डीफॉल्ट सिस्टम-वाइड स्थापनेसाठी तपासण्या थेट चालवा. जर तुम्ही
यासह Python आवृत्ती निवडली असेल `--python`, तर
ONNX Runtime तपासणीसाठी तो इंटरप्रिटर वापरा.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

योगदानकर्त्याने विक्रेत्याच्या वातावरणात `CPUExecutionProvider` आणि
`NeutronExecutionProvider` दोन्ही नोंदवले. Neutron रनसाठी,
BSP ने पुरवलेले ONNX Runtime वापरा आणि त्यात हा प्रोव्हायडर उपलब्ध असल्याची खात्री करा.
[NXP रनटाइम समस्यानिवारण](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### दोन्ही प्रोव्हायडर वापरून तेच प्रश्न चालवा

ने निवडलेली प्रश्न फाइल तपासा `benchmark_questions_file` eIQ GenAI
Flow च्या `config.py`मध्ये. स्थापित केलेली फाइल वेगळी असल्यास, दोन्ही रनसाठी ती सेटिंग निश्चित केलेल्या स्थानिक
फाइलच्या प्रतीकडे निर्देशित करा. नोंदवलेल्या दोन्ही लॉगमध्ये प्रश्नांचा मजकूर आणि क्रम निश्चित केलेल्या
फाइलशी जुळला. [निश्चित केलेला 20-प्रश्नांचा संच](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

तेच वातावरण वापरून आदेश स्वतंत्रपणे चालवा. `-i keyb` कीबोर्ड
इनपुट मोड निवडतो, `--output-mode text` मजकूर आउटपुट निवडतो, `-m` मॉडेल निवडतो आणि
`-b` प्रश्नांची फाइल स्वयंचलितपणे चालवतो. `--use-neutron` दुसऱ्या रनसाठी Neutron
प्रोव्हायडरची विनंती करतो. पुनर्प्राप्ती-वर्धित निर्मिती (RAG),
वाणी-ते-मजकूर आणि मजकूर-ते-वाणी दोन्ही रनसाठी बंद आहेत.

योगदानकर्त्याकडे दोन्ही रनसाठी CLI पर्यायांचा प्रतिलेख आहे; त्यात
`--use-neutron` Neutron रनसाठीचा पर्यायही आहे. संग्रहित अहवाल सेटिंग्ज
आणि निवडलेले प्रोव्हायडर यांची पुष्टी करतात. खालील शेल आदेश हे पुनरुत्पादनाचे उदाहरण आहेत; ते
त्या सेटिंग्ज आणि NXP च्या दस्तऐवजीकरणातील CLI सिंटॅक्सवरून तयार केले आहेत. [NXP बेंचमार्क मोड](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron पर्याय](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

प्रत्येक रनमध्ये सारांश JSON आणि तपशीलवार लॉग तयार होतो. लॉगमधील
`Actual ORT Execution Providers` फील्ड तपासा `CPUExecutionProvider` पहिल्या
रनमध्ये आणि `NeutronExecutionProvider` दुसऱ्यामध्ये. नोंदवलेल्या रनमध्ये प्रत्येक प्रश्नासाठी इनपुट आणि तयार केलेल्या टोकन्सची संख्याही
जुळली. प्रतिसादांची संख्या पूर्णत्व मोजते. आउटपुटच्या गुणवत्तेचे मूल्यांकन
केलेले नाही.

### नोंदवलेले Danube निकाल

पहिल्या टोकनपर्यंतचा वेळ (TTFT) हा LLM विनंती सुरू केल्यापासून
पहिले तयार झालेले टोकन मिळेपर्यंतचा विलंब आहे. विक्रेत्याचा जनरेशन दर आउटपुट टोकन
संख्येला TTFT नंतरच्या प्रक्रिया वेळेने भागून काढतो. LLM प्रक्रिया वेळेत TTFT सह संपूर्ण प्रतिसादाचा समावेश होतो.
प्रश्न चालण्यापूर्वी LLM तयार करण्यासाठी लागणारा वेळ म्हणजे प्रारंभ वेळ. सरासरी सिस्टम मेमरीमध्ये
ऑपरेटिंग सिस्टम आणि इतर चालू प्रक्रिया यांसह संपूर्ण बोर्डचा समावेश होतो.
म्हणजे संपूर्ण बोर्डची सरासरी मेमरी.

| मेट्रिक | CPU सेटिंग | Neutron सेटिंग |
| --- | ---: | ---: |
| पूर्ण झालेले प्रतिसाद | 20/20 | 20/20 |
| सरासरी TTFT | 0.37 सेकंद | 0.19 सेकंद |
| सरासरी जनरेशन दर | 10.54 टोकन्स/सेकंद | 14.08 टोकन्स/सेकंद |
| प्रश्नामागील सरासरी LLM प्रक्रिया वेळ | 9.37 सेकंद | 6.95 सेकंद |
| LLM प्रारंभ वेळ | 37.51 सेकंद | 221.14 सेकंद |
| वापरलेली सरासरी सिस्टम मेमरी (NXP ने नोंदवल्याप्रमाणे MB) | 2,269.86 | 4,118.57 |

निकालांच्या फोल्डरमध्ये मूळ नोंदींमधून कॉपी केलेल्या पाच फाइल्स आणि
प्रति-प्रश्न तयार केलेली एक JSON फाइल आहे. येथे [CPU सारांश](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
आणि [Neutron सारांश](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) विक्रेत्याचे
JSON आउटपुट जसेच्या तसे ठेवतात. येथे [प्रति-प्रश्न तयार केलेला डेटा](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
इनपुट आणि आउटपुट टोकन संख्या, प्रक्रिया वेळ, जनरेशन दर,
आणि निश्चित केलेल्या प्रश्न फाइलच्या क्रमाने दोन्ही लॉगमधील TTFT नोंदवतो.

### नोंदवलेल्या पुराव्याची व्याप्ती

नोंदींवरून दोन्ही नोंदवलेल्या रनमध्ये अॅप्लिकेशनने निवडलेले providers निश्चित होतात.
बेंचमार्क संग्रहातून प्रत्येक operator कुठे चालवला गेला, स्वतंत्र
NPU क्रियाकलाप आणि स्टार्टअपवेळी केलेले allocation तपशील पडताळता येत नाहीत. निश्चित केलेले प्रश्न
आणि नोंदवलेली ONNX Runtime बिल्ड यांमुळे workload आणि runtime ओळखता येतात. तीच
इन्स्टॉलेशन अचूकपणे पुन्हा करण्यासाठी विक्रेत्याच्या पॅकेजची revision आणि
एन्क्रिप्ट केलेल्या मॉडेलचा checksum देखील आवश्यक आहे.

## निकालांचा अर्थ लावा

- तुलनायोग्य Danube रनमध्ये, Neutron सेटिंगचा सरासरी TTFT कमी आणि सरासरी
  जनरेशन throughput जास्त होता; मात्र initialization अधिक वेळ घेणारे आणि सरासरी system
  मेमरीचा वापर जास्त होता. ही निरीक्षणे प्रत्येक सेटिंगसाठी केलेल्या एका रनमधून आली आहेत. परस्परसंवादी अॅपचे नियोजन करताना
  प्रत्येक प्रश्नाच्या latency पासून स्टार्टअपचा खर्च वेगळा विचारात घ्या.
- throughput ची तुलना या दोन Danube सेटिंगपुरतीच ठेवा. llama.cpp चे
  टप्पे वेगळे मॉडेल, quantization format, runtime आणि workload वापरतात.
  Danube ची संपूर्ण system ची सरासरी मेमरी आणि llama.cpp ची नमुना-आधारित process peak मेमरीदेखील
  वेगवेगळ्या गोष्टी मोजतात.

## पर्यायी होस्ट सराव: Qwen चे रूपांतर करा Q4_K_M

हा upstream-आधारित रूपांतरणाचा नमुना Linux workstation साठी आहे. या लॅबसाठी
रूपांतरण सुरुवातीपासून शेवटपर्यंत चालवले नव्हते. नोंदवलेल्या बेंचमार्कमध्ये
वर SHA-256 ने ओळखलेला स्थानिकरीत्या तपासलेला GGUF वापरला आहे. निश्चित केलेले Qwen weights तयार करा,
रूपांतरणासाठीच्या dependencies इन्स्टॉल करा आणि `llama-quantize` याचा build करा
मार्गदर्शिकेतील सूचनांनुसार निश्चित केलेल्या llama.cpp source मधून. source
checkout मधून commands चालवा.
[निश्चित केलेले Qwen weights](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [निश्चित केलेली llama.cpp रूपांतरण मार्गदर्शिका](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

तुम्ही तुमच्या बोर्डवर हे करून पाहिल्यास, नव्या फाइलचा स्वतःचा checksum आणि मोजमाप वापरा.

[मॉड्यूल 04 कडे परत जा](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->