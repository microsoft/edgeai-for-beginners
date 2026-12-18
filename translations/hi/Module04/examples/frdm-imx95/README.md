# वैकल्पिक प्रयोगशाला: NXP FRDM-i.MX95 पर क्वांटाइज़्ड भाषा मॉडल चलाएँ

यह वैकल्पिक प्रयोगशाला एम्बेडेड पर स्थानीय इन्फ़रेंस मापने के लिए NXP FRDM-i.MX95 का उपयोग करती है
Linux पर। प्रत्येक पथ स्वतंत्र रूप से काम करता है, इसलिए आप इनमें से कोई एक पूरा कर सकते हैं।
परिणाम भौतिक बोर्ड से लिए गए कैप्चर पर आधारित हैं। इस गाइड में दिए गए सेटअप और रन उदाहरण
दोहराने के निर्देश हैं। पूरे निर्देशों को बोर्ड पर दोबारा चलाकर सत्यापित नहीं किया गया है।
।

- **पथ A** llama.cpp बनाता है और ARM64 CPU पर Qwen2.5-0.5B-Instruct GGUF चलाता है।
  आप प्रॉम्प्ट प्रोसेसिंग, टेक्स्ट जनरेशन और प्रोसेस मेमोरी मापेंगे।
- **पथ B** NXP eIQ GenAI Flow में उसी पैकेज किए गए Danube-500M-q8 ONNX मॉडल और प्रश्न-समूह को
  दो बार चलाता है। आप CPU और Neutron
  एक्ज़िक्यूशन-प्रोवाइडर सेटिंग्स की तुलना करेंगे।

समुदाय के योगदान वाली यह प्रयोगशाला लागू करती है [क्वांटाइज़ेशन और मॉडल फ़ॉर्मैट के विकल्प](../../01.Introduce.md)
और [llama.cpp बनाने और चलाने की कार्यप्रणाली](../../02.Llamacpp.md) एम्बेडेड Linux पर।
यह [Olive पाठ](../../03.MicrosoftOlive.md) ONNX ऑप्टिमाइज़ेशन और प्रोवाइडर चयन को
समझाता है। यह प्रयोगशाला NXP द्वारा पहले से पैकेज किए गए मॉडल से शुरू होती है।
[कार्यप्रवाह संश्लेषण पाठ](../../06.workflow-synthesis.md) का उपयोग मापों को जोड़ने के लिए करें
अपनी लेटेंसी, थ्रूपुट और मेमोरी आवश्यकताओं से।

![एक FRDM-i.MX95 पर दो इन्फ़रेंस वर्कलोड। llama.cpp एक Q4_K_M GGUF को ARM64 CPU पर चलाता है। eIQ GenAI Flow पैकेज किए गए q8 ONNX मॉडल को CPU या Neutron एक्ज़िक्यूशन प्रोवाइडर चुनकर चलाता है।](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## बोर्ड की पूर्वापेक्षाएँ और दर्ज किया गया सेटअप

NXP Linux चलाने वाले FRDM-i.MX95 से शुरुआत करें, और सुनिश्चित करें कि शेल के माध्यम से उस तक पहुँचा जा सकता है।
बोर्ड पर बोर्ड सपोर्ट पैकेज स्थापित करने या बूट करने के लिए NXP की FRDM-IMX95 गाइड का उपयोग करें (BSP) को
नए बोर्ड पर। पथ A के लिए बोर्ड पर AArch64 C/C++ कंपाइलर और CMake की आवश्यकता है।
सोर्स आर्काइव और मॉडल को Linux वर्कस्टेशन पर डाउनलोड करके
बोर्ड पर स्थानांतरित किया जा सकता है। [NXP FRDM-IMX95 आरंभ करने की गाइड](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| गुण | योगदानकर्ता के बोर्ड नोट्स और बेंचमार्क रिकॉर्ड से कॉन्फ़िगरेशन |
| --- | --- |
| बोर्ड | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux वितरण | NXP i.MX Distro 6.18-wrynose |
| कर्नेल | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux को दिखाई देने वाली RAM और स्वैप | 7.5 GiB RAM, कोई स्वैप नहीं |
| कंटिग्युअस मेमोरी एलोकेटर (CMA) | `CmaTotal: 5177344 kB` जैसा Linux में दिखाया गया है |
| Neutron डिवाइस और फ़र्मवेयर | `/dev/neutron0` मौजूद, फ़र्मवेयर `3.2.1-0X0bcd547b` |
| वेंडर ONNX Runtime | 1.24.3, बिल्ड कमिट `2412fcb81` |

अपने बोर्ड की तुलना दर्ज किए गए सेटअप से करने के लिए इन केवल-पढ़ने योग्य जाँचों का उपयोग करें:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron की पूर्वापेक्षाएँ

NXP, संगत BSP वाले i.MX95 B0 के लिए Neutron LLM समर्थन का दस्तावेज़ देता है,
Neutron-सक्षम डिवाइस ट्री, BSP के ONNX Runtime और विस्तारित CMA के साथ।
दर्ज किए गए रन में उपयोग किए गए सटीक DTB और U-Boot सेटिंग्स अज्ञात हैं।
`imx95-15x15-frdm-neutron.dtb` संबंधित NXP कर्नेल स्रोत में एक लक्ष्य है।
केवल लक्ष्य का नाम यह नहीं बता सकता कि बोर्ड ने क्या बूट किया था। यदि मौजूदा इमेज में Neutron सक्षम करना आवश्यक हो, तो
अपने बोर्ड के लिए BSP निर्देशों का पालन करें।
CPU वर्कलोड Neutron से स्वतंत्र रूप से चल सकते हैं।
[NXP Neutron समस्या-निवारण](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP कर्नेल DTB लक्ष्य](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## पथ A: llama.cpp के साथ Qwen2.5-0.5B-Instruct चलाएँ

### सोर्स और मॉडल डाउनलोड करें

बोर्ड बेंचमार्क में llama.cpp कमिट का Git आर्काइव उपयोग किया गया
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. कैप्चर किए गए बाइनरी की रिपोर्ट
`build_commit: "unknown"` क्योंकि आर्काइव में Git इतिहास नहीं है। दर्ज किए गए
सोर्स आर्काइव का SHA-256 है
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. कोई आर्काइव
जिसे Git या संपीड़न के अलग संस्करण से दोबारा बनाया गया हो, उसका फ़ाइल
हैश अलग हो सकता है। [निर्धारित llama.cpp स्रोत](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

नया [llama.cpp v1.1.1 रिलीज़](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
प्रयोगशाला के `llama-cli` फ़्लैग (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) और `llama-bench` फ़्लैग (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) को अपने
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
और [बेंचमार्क](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
संदर्भों में दर्ज करता है, लेकिन बोर्ड पर इसका परीक्षण नहीं हुआ और इसके परिणाम अलग हो सकते हैं।

छोटा, निर्देशों के अनुसार फ़ाइन-ट्यून किया गया मॉडल CPU अभ्यास के लिए डिस्क और RAM की आवश्यकताएँ कम रखता है।
। Q4_K_M कई वेट के लिए 4-बिट क्वांटाइज़ेशन और चुने हुए
टेंसरों के लिए अधिक प्रिसिशन का उपयोग करता है। GGUF का आकार 491,400,032 बाइट है। बेंचमार्क
630,167,424 पैरामीटर और `model_size` 485,452,288 बाइट के
की रिपोर्ट करता है, जो टेंसर डेटा की गणना करता है। फ़ाइल आकार और प्रोसेस मेमोरी अलग-अलग चीज़ें दर्शाते हैं, जिनमें डिस्क पर मॉडल मेटाडेटा और
मेमोरी में रनटाइम एलोकेशन शामिल हैं।
।

स्थानीय रूप से परीक्षण किए गए GGUF की पहचान SHA-256 से होती है
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
निर्धारित Qwen डाउनलोड में यही SHA-256 और बाइट संख्या प्रकाशित है। बोर्ड पर मौजूद प्रति के मूल वितरक और डाउनलोड मार्ग की
पुष्टि नहीं हुई है।
[निर्धारित Qwen फ़ाइल मेटाडेटा](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

ये अधिग्रहण कमांड सोर्स आर्काइव को फिर से बनाते हैं और डाउनलोड करते हैं
चेकसम से मेल खाने वाला मॉडल। इन्हें Linux वर्कस्टेशन पर चलाएँ, फिर कॉपी करें
`llama-source.tar.gz` और GGUF को `$HOME/imx95-lab` बोर्ड पर।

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

### मॉडल की पुष्टि करें और llama.cpp बनाएँ

बोर्ड पर डाउनलोड या स्थानांतरित किए गए GGUF की पुष्टि करें। आगे तभी बढ़ें जब
`sha256sum` रिपोर्ट करे `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

नीचे दिए गए कमांड CPU के लिए Release बिल्ड कॉन्फ़िगर करते हैं और
`llama-cli` तथा `llama-bench` लक्ष्य बनाते हैं। ये
निर्धारित स्रोत पर आधारित दोहराने के चरण हैं। मूल बिल्ड कमांड उपलब्ध नहीं था।

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### एक नमूना प्रॉम्प्ट चलाएँ

पथ A के बाकी कमांड के लिए उसी शेल और कार्यशील डायरेक्टरी का उपयोग करें।
यह निर्धारित CLI के लिए एक उदाहरणात्मक स्मोक टेस्ट है। कैप्चर किए गए परिणाम
से आते हैं `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### थ्रूपुट मापें

योगदानकर्ता के बेंचमार्क ट्रांसक्रिप्ट में दर्ज है
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, जहाँ
`<local GGUF>` बोर्ड के मॉडल पथ को दर्शाता है। नीचे दिया गया चलाने योग्य उदाहरण
प्रयोगशाला के पथों के साथ उन्हीं विकल्पों का उपयोग करता है। 128-टोकन प्रॉम्प्ट और 64-टोकन जनरेशन परीक्षण अलग-अलग चरण हैं, जिन्हें चार थ्रेड पर पाँच-पाँच बार चलाया गया।
। [llama-bench दस्तावेज़](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| चरण | औसत टोकन/सेकंड | मानक विचलन, टोकन/सेकंड |
| --- | ---: | ---: |
| प्रॉम्प्ट प्रोसेसिंग, 128 टोकन | 18.389055 | 0.004735 |
| जनरेशन, 64 टोकन | 11.970925 | 0.003726 |

रन में CPU बैकएंड की रिपोर्ट आई। प्रत्येक मान अपने परीक्षण की पाँच पुनरावृत्तियों का औसत है।
मानक विचलन बताता है कि पाँचों दरों में कितना अंतर था।
इन बेंचमार्क चरणों में इंटरैक्टिव टाइम-टू-फर्स्ट-टोकन
मापन शामिल नहीं है। [थ्रूपुट JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### प्रोसेस मेमोरी मापें

बोर्ड पर एक अलग रन में प्रत्येक चरण के लिए एक पुनरावृत्ति और `VmHWM` नमूने दर्ज किए गए।
नीचे दिया गया पोलिंग लूप और 0.2-सेकंड का अंतराल पुनर्निर्मित है। मूल लूप और
अंतराल की पुष्टि नहीं हुई है। `VmHWM` अब तक प्रोसेस का अधिकतम
रेज़िडेंट सेट साइज़ है। Linux इसे `kB` लेबल देता है और इसकी इकाई
1,024 बाइट (KiB).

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

सबसे ऊँचा दर्ज किया गया नमूना **758,624 KiB (740.84 MiB)**. पर सैंपलिंग समाप्त हो जाती है
जब प्रोसेस बाहर निकलती है, इसलिए अपने द्वारा देखे गए अधिकतम मान की रिपोर्ट दें। इस इमेज पर बोर्ड के
`/usr/bin/time -v` ने RSS के लिए शून्य लौटाया, और यह परिणाम
के `/proc` नमूनों का उपयोग करता है।
[मेमोरी रन JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM नमूने](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## पथ B: NXP के पैकेज किए गए Danube-500M-q8 मॉडल का बेंचमार्क लें

### वेंडर वातावरण की जाँच करें

अपने BSP के लिए वेंडर के निर्देशों के अनुसार NXP eIQ GenAI Flow और उसका पैकेज किया गया Danube-500M-q8 मॉडल स्थापित करें।
NXP दोनों सेटिंग्स के लिए वही पैकेज किया गया INT8 ONNX मॉडल देता है।
लिंक किया गया सार्वजनिक रिलीज़ सेटअप संदर्भ है।
पैकेज संशोधन और
दर्ज किए गए रन के एन्क्रिप्टेड मॉडल चेकसम अज्ञात हैं। इस प्रयोगशाला के लिए नई स्थापना सत्यापित नहीं की गई।
[NXP स्थापना गाइड](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

स्थापित डेमॉन्स्ट्रेटर डायरेक्टरी से प्रीफ़्लाइट जाँचें चलाएँ। यदि आपने
का उपयोग करके इंस्टॉल किया है `./install.sh --venv`, तो पहले चलाएँ `source ./venv/bin/activate`.
डिफ़ॉल्ट सिस्टम-वाइड स्थापना के लिए जाँचें सीधे चलाएँ। यदि आपने
के साथ Python संस्करण चुना है `--python`, तो
ONNX Runtime जाँच के लिए उसी इंटरप्रेटर का उपयोग करें।

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

योगदानकर्ता ने वेंडर वातावरण में `CPUExecutionProvider` और
`NeutronExecutionProvider` दोनों की रिपोर्ट दी। Neutron रन के लिए,
BSP द्वारा दिया गया ONNX Runtime इस्तेमाल करें और जाँचें कि उसमें यह प्रोवाइडर उपलब्ध है।
[NXP रनटाइम समस्या-निवारण](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### दोनों प्रोवाइडर के साथ वही प्रश्न चलाएँ

eIQ GenAI Flow में `benchmark_questions_file` द्वारा चुनी गई प्रश्न फ़ाइल की जाँच करें
के `config.py`। यदि स्थापित फ़ाइल अलग है, तो दोनों रन के लिए उस सेटिंग को निर्धारित फ़ाइल की स्थानीय प्रति पर सेट करें। दोनों कैप्चर किए गए लॉग प्रश्न के पाठ और क्रम में निर्धारित फ़ाइल से मेल खाते थे।
।
। [निर्धारित 20-प्रश्न सेट](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

कमांड को अलग-अलग, उसी वातावरण में चलाएँ। `-i keyb` चुनता है कीबोर्ड
इनपुट मोड, `--output-mode text` टेक्स्ट आउटपुट चुनता है, `-m` मॉडल चुनता है, और
`-b` प्रश्न फ़ाइल को स्वचालित रूप से चलाता है। `--use-neutron` दूसरे रन के लिए Neutron
प्रोवाइडर का अनुरोध करता है। पुनर्प्राप्ति-वर्धित जनरेशन (RAG),
स्पीच-टू-टेक्स्ट और टेक्स्ट-टू-स्पीच दोनों रन में बंद हैं।

योगदानकर्ता के पास दोनों रन के CLI विकल्पों का ट्रांसक्रिप्ट है, जिसमें
`--use-neutron` Neutron रन के लिए भी शामिल है। संग्रहीत रिपोर्ट सेटिंग्स और
चुने गए प्रोवाइडरों की पुष्टि करती हैं। नीचे दी गई शेल पंक्तियाँ उन सेटिंग्स और NXP के दस्तावेज़ित CLI सिंटैक्स से बनाए गए पुनरुत्पादन उदाहरण हैं।
। [NXP बेंचमार्क मोड](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron विकल्प](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

प्रत्येक रन एक सारांश JSON और एक विस्तृत लॉग बनाता है। लॉग के
`Actual ORT Execution Providers` फ़ील्ड में जाँचें कि `CPUExecutionProvider` पहले रन में
और `NeutronExecutionProvider` दूसरे रन में है। दर्ज किए गए रन प्रत्येक प्रश्न के लिए इनपुट और जनरेट किए गए टोकन की संख्या में भी मेल खाते थे। प्रतिक्रिया गणना पूर्णता को मापती है।
आउटपुट की गुणवत्ता का मूल्यांकन नहीं किया गया है।
।

### दर्ज किए गए Danube परिणाम

पहले टोकन तक का समय (TTFT) वह विलंब है जो LLM अनुरोध शुरू करने से
पहला जनरेट किया गया टोकन मिलने तक लगता है। वेंडर की जनरेशन दर आउटपुट टोकन की संख्या को TTFT के बाद के प्रोसेसिंग समय से भाग देकर निकालती है। LLM प्रोसेसिंग समय में TTFT सहित पूरा प्रतिसाद शामिल है। प्रश्न चलाने से पहले LLM तैयार करने में लगने वाला समय इनिशियलाइज़ेशन समय है। औसत सिस्टम मेमोरी में पूरे बोर्ड का उपयोग शामिल है, जिसमें
ऑपरेटिंग सिस्टम और अन्य चल रही प्रक्रियाएँ भी शामिल हैं।
।
।
।

| मेट्रिक | CPU सेटिंग | Neutron सेटिंग |
| --- | ---: | ---: |
| पूरे हुए प्रतिसाद | 20/20 | 20/20 |
| औसत TTFT | 0.37 s | 0.19 s |
| औसत जनरेशन दर | 10.54 टोकन/सेकंड | 14.08 टोकन/सेकंड |
| प्रति प्रश्न औसत LLM प्रोसेसिंग समय | 9.37 s | 6.95 s |
| LLM इनिशियलाइज़ेशन समय | 37.51 s | 221.14 s |
| उपयोग की गई औसत सिस्टम मेमोरी (NXP द्वारा रिपोर्ट किए गए MB) | 2,269.86 | 4,118.57 |

परिणाम फ़ोल्डर में मूल कैप्चर से कॉपी की गई पाँच फ़ाइलें और
प्रति-प्रश्न से निकाला गया एक JSON है। [CPU सारांश](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
और [Neutron सारांश](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) वेंडर के
JSON आउटपुट को सुरक्षित रखते हैं। [प्रति-प्रश्न से निकाला गया डेटा](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
निर्धारित प्रश्न फ़ाइल के क्रम में दोनों लॉग से इनपुट और आउटपुट टोकन गणना, प्रोसेसिंग समय, जनरेशन दर
और TTFT को प्रतिलिपिबद्ध करता है।

### कैप्चर किए गए साक्ष्यों का दायरा

लॉग दो रिकॉर्ड किए गए रन के लिए एप्लिकेशन द्वारा चुने गए प्रोवाइडर की पुष्टि करते हैं।
बेंचमार्क आर्काइव में अलग-अलग ऑपरेटर प्लेसमेंट, स्वतंत्र
NPU गतिविधि और स्टार्टअप आवंटन के विवरणों की पुष्टि नहीं होती। पिन किए गए प्रश्न
और रिकॉर्ड किया गया ONNX Runtime बिल्ड वर्कलोड और रनटाइम की पहचान करते हैं।
ठीक वही इंस्टॉलेशन दोहराने के लिए विक्रेता पैकेज का संशोधन और
एन्क्रिप्ट किए गए मॉडल का चेकसम भी आवश्यक है।

## नतीजों की व्याख्या

- मिलान किए गए Danube रन में, Neutron सेटिंग का औसत TTFT कम और औसत
  जनरेशन थ्रूपुट अधिक था, जबकि इनिशियलाइज़ेशन अधिक लंबा और औसत सिस्टम
  मेमोरी उपयोग अधिक था। ये अवलोकन हर सेटिंग के एक रन पर आधारित हैं। किसी इंटरैक्टिव ऐप की योजना बनाते समय
  स्टार्टअप लागत को प्रति-प्रश्न विलंबता से अलग देखें।
- थ्रूपुट की तुलना केवल इन दो Danube सेटिंग के बीच करें। llama.cpp के
  चरणों में अलग मॉडल, क्वांटाइज़ेशन फ़ॉर्मैट, रनटाइम और वर्कलोड का उपयोग होता है।
  Danube की पूरे सिस्टम की औसत मेमोरी और llama.cpp की सैंपल की गई प्रोसेस पीक मेमोरी भी
  अलग-अलग चीज़ें मापती हैं।

## वैकल्पिक होस्ट अभ्यास: Qwen को Q4_K_M

यह अपस्ट्रीम-आधारित रूपांतरण उदाहरण Linux वर्कस्टेशन के लिए है। इस लैब के लिए
रूपांतरण को शुरू से अंत तक चलाकर नहीं देखा गया। कैप्चर किए गए बेंचमार्क में
ऊपर SHA-256 से पहचाना गया स्थानीय रूप से परीक्षित GGUF उपयोग किया गया है। पिन किए गए Qwen वेट तैयार करें,
रूपांतरण की निर्भरताएँ इंस्टॉल करें और बिल्ड करें `llama-quantize` से
पिन किए गए llama.cpp सोर्स का, उसकी गाइड का उपयोग करके। कमांड सोर्स
चेकआउट से चलाएँ।
[पिन किए गए Qwen वेट](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [पिन की गई llama.cpp रूपांतरण गाइड](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

यदि आप इसे अपने बोर्ड पर आज़माएँ, तो नई फ़ाइल का अपना चेकसम और माप उपयोग करें।

[मॉड्यूल 04 पर वापस जाएँ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->