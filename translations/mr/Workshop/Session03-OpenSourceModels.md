# सत्र 3: Foundry Local मधील मुक्त-स्रोत मॉडेल्स

## सारांश

Hugging Face आणि इतर मुक्त-स्रोत मॉडेल्स Foundry Local मध्ये कशी आणायची ते जाणून घ्या. निवड धोरणे, समुदाय योगदान कार्यप्रवाह, कार्यप्रदर्शन तुलना पद्धती आणि सानुकूल मॉडेल नोंदणीसह Foundry विस्तारित करण्याची पद्धत शिका. हे सत्र साप्ताहिक "Model Mondays" अन्वेषण विषयांशी जुळते आणि Azure वर विस्तार करण्यापूर्वी मुक्त-स्रोत मॉडेल्सचे स्थानिक पातळीवर मूल्यांकन व कार्यान्वयन करण्यास सक्षम करते.

## शिकण्याची उद्दिष्टे

सत्राच्या अखेरीस तुम्ही हे करू शकाल:

- **शोधा आणि मूल्यांकन करा**: संभाव्य मॉडेल्स ओळखा (mistral, gemma, qwen, deepseek) गुणवत्ता आणि संसाधनांमधील तडजोडींच्या आधारे.
- **लोड करा आणि चालवा**: समुदायातील मॉडेल्स डाउनलोड, कॅश आणि सुरू करण्यासाठी Foundry Local CLI वापरा.
- **बेंचमार्क करा**: विलंब + टोकन थ्रूपुट + गुणवत्ता यांसाठी सुसंगत निकष लागू करा.
- **विस्तारित करा**: SDK-सुसंगत पद्धतींनुसार सानुकूल मॉडेल रॅपरची नोंदणी करा किंवा त्यात बदल करा.
- **तुलना करा**: SLM विरुद्ध मध्यम-आकाराच्या LLM निवडीच्या निर्णयांसाठी संरचित तुलना तयार करा.

## पूर्वतयारी

- सत्रे 1 आणि 2 पूर्ण केलेली
- Python वातावरण, ज्यामध्ये `foundry-local-sdk` इंस्टॉल केलेले आहे
- एकाधिक मॉडेल कॅशसाठी किमान 15GB मोकळी डिस्क जागा

### बहु-प्लॅटफॉर्म वातावरणाची झटपट सुरुवात

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy
```

macOS वरून Windows होस्ट सेवेशी तुलना बेंचमार्क करताना हे सेट करा:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## डेमोचा क्रम (30 मिनिटे)

### 1. CLI द्वारे Hugging Face मॉडेल्स लोड करा (8 मिनिटे)

```powershell
# List catalog entries (filter manually if needed)
foundry model list

# Download a set of comparison targets
foundry model download mistral-7b-v0.2
foundry model download qwen3-1.7b
foundry model download qwen2.5-0.5b

# Verify cache
foundry cache list
```

### 2. चालवा आणि झटपट तपासणी करा (5 मिनिटे)

```powershell
foundry run qwen2.5-0.5b
foundry complete qwen2.5-0.5b "List three benefits of local inference."

foundry run mistral-7b-v0.2
foundry complete mistral-7b-v0.2 "Explain retrieval augmented generation in one paragraph."
```

### 3. बेंचमार्क स्क्रिप्ट (8 मिनिटे)

तयार करा `samples/03-oss-models/benchmark_models.py`:

```python
#!/usr/bin/env python3
"""Lightweight benchmarking for open-source models in Foundry Local.
Metrics: first token latency, total latency, tokens/sec (approx via usage), model size indicator.
Reference SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
"""

import time, statistics, json
from openai import OpenAI

MODELS = [
    "qwen2.5-0.5b",
    "qwen3-1.7b",
    "mistral-7b-v0.2",
]

PROMPT = "Explain the principle of retrieval augmented generation in 2 sentences."
ROUNDS = 3

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def run_round(model: str):
    start = time.time()
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": PROMPT}],
        max_tokens=150,
        temperature=0.2,
        stream=False
    )
    end = time.time()
    usage = getattr(resp, "usage", None)
    total_tokens = usage.total_tokens if usage else None
    return {
        "latency_sec": end - start,
        "total_tokens": total_tokens,
        "tokens_per_sec": (total_tokens / (end - start)) if (total_tokens and (end-start) > 0) else None,
        "sample_response": resp.choices[0].message.content[:160].replace("\n", " ")
    }

def benchmark_model(model: str):
    results = [run_round(model) for _ in range(ROUNDS)]
    latencies = [r["latency_sec"] for r in results]
    tps = [r["tokens_per_sec"] for r in results if r["tokens_per_sec"]]
    return {
        "model": model,
        "rounds": ROUNDS,
        "latency_avg": statistics.mean(latencies),
        "latency_p95": statistics.quantiles(latencies, n=20)[-1] if len(latencies) > 1 else latencies[0],
        "tokens_per_sec_avg": statistics.mean(tps) if tps else None,
        "sample": results[-1]["sample_response"]
    }

def main():
    summary = [benchmark_model(m) for m in MODELS]
    print(json.dumps(summary, indent=2))
    print("\nInterpretation Tips:\n- latency_avg: lower better\n- tokens_per_sec_avg: higher better\n- Compare quality manually on sample outputs.")

if __name__ == "__main__":
    main()
```

चालवा:

```powershell
python samples/03-oss-models/benchmark_models.py
```

### 4. कार्यप्रदर्शनाची तुलना करा (5 मिनिटे)

तडजोडींवर चर्चा करा: लोड वेळ, मेमरीचा वापर (Task Manager निरीक्षण करा / `nvidia-smi` / OS संसाधन निरीक्षक)आणि आउटपुटची गुणवत्ता विरुद्ध वेग. विलंब आणि थ्रूपुटसाठी Python बेंचमार्क स्क्रिप्ट वापरा (सत्र 3) GPU प्रवेग सक्षम केल्यानंतर पुन्हा चालवा.

### 5. प्रारंभिक प्रकल्प (4 मिनिटे)

मॉडेल तुलना अहवाल तयार करणारे साधन तयार करा (Markdown निर्यात जोडून बेंचमार्किंग स्क्रिप्ट विस्तारित करा).

## प्रारंभिक प्रकल्प: विस्तार `03-huggingface-models`

विद्यमान नमुना पुढीलप्रमाणे सुधारा:

1. बेंचमार्क एकत्रीकरण + CSV/आउटपुट जोडणे.
2. सोपे गुणात्मक मूल्यांकन (प्रॉम्प्ट जोड्यांचा संच + हाताने नोंदी करण्यासाठी नमुना फाइल).
3. JSON कॉन्फिगरेशन सादर करणे (`models.json`) बदलता येण्याजोग्या मॉडेल सूची आणि प्रॉम्प्ट संचासाठी.

## पडताळणी सूची

```powershell
foundry cache list
foundry run qwen2.5-0.5b
curl http://localhost:<port>/v1/models
```

सर्व लक्ष्य मॉडेल्स दिसली पाहिजेत आणि प्रोब चॅट विनंतीला प्रतिसाद दिला पाहिजे.

## नमुना परिस्थिती आणि कार्यशाळेचे मॅपिंग

| कार्यशाळेची स्क्रिप्ट | परिस्थिती | उद्दिष्ट | प्रॉम्प्ट / डेटासेटचा स्रोत |
|-----------------|----------|------|-------------------------|
| `samples/session03/benchmark_oss_models.py` / `notebooks/session03_benchmark_oss_models.ipynb` | एम्बेडेड सारांशकासाठी डीफॉल्ट SLM निवडणारा एज प्लॅटफॉर्म संघ | विलंब + p95 + टोकन्स तयार करा/उमेदवार मॉडेल्समध्ये प्रति सेकंद तुलना | इनलाइन `PROMPT` var + पर्यावरण `BENCH_MODELS` सूची |

### परिस्थितीचे वर्णन
ऑफलाइन मीटिंग-नोट्स वैशिष्ट्यासाठी उत्पादन अभियांत्रिकी संघाने डीफॉल्ट हलके सारांश मॉडेल निवडणे आवश्यक आहे. ते नियंत्रित, निर्धारक बेंचमार्क चालवतात (temperature=0) एका निश्चित प्रॉम्प्ट संचावर (खालील उदाहरण पहा) आणि GPU प्रवेग चालू व बंद असताना विलंब + थ्रूपुट मेट्रिक्स गोळा करतात.

### उदाहरणार्थ Prompt Set JSON (विस्तारता येण्याजोगे)
```json
[
    "Explain the principle of retrieval augmented generation in 2 sentences.",
    "List 3 privacy benefits of local inference.",
    "Summarize why model size impacts latency on consumer hardware.",
    "Provide two scenarios where an SLM is preferable to an LLM."
]
```

प्रत्येक मॉडेलसाठी प्रत्येक प्रॉम्प्टची पाळी चालवा, वितरण मेट्रिक्स काढण्यासाठी आणि अपवादात्मक मूल्ये ओळखण्यासाठी प्रत्येक प्रॉम्प्टचा विलंब नोंदवा.

## मॉडेल निवड चौकट

| परिमाण | मेट्रिक | हे महत्त्वाचे का आहे |
|----------|--------|----------------|
| विलंब | सरासरी / p95 | वापरकर्ता अनुभवातील सातत्य |
| थ्रूपुट | टोकन्स/सेकंद | बॅच आणि स्ट्रीमिंग स्केलेबिलिटी |
| मेमरी | मेमरीतील आकार | डिव्हाइसची अनुकूलता आणि समांतरता |
| गुणवत्ता | मूल्यांकन निकषांचे प्रॉम्प्ट | कामासाठीची उपयुक्तता |
| संसाधनांचा ठसा | डिस्क कॅश | वितरण आणि अद्यतने |
| परवाना | वापराची परवानगी | व्यावसायिक अनुपालन |

## सानुकूल मॉडेलसह विस्तार

उच्च-स्तरीय पद्धत (छद्म):

```python
# pseudo_adapter.py (conceptual)
class CustomModelAdapter:
    def load(self, weights_path: str): ...
    def generate(self, prompt: str, **params) -> str: ...

# Register with local routing (future extensibility point)
```

बदलत असलेल्या अडॅप्टर इंटरफेससाठी अधिकृत रेपो पहा:
https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## समस्यानिवारण

| समस्या | कारण | उपाय |
|-------|-------|-----|
| mistral-7b-v0.2 चालवताना OOM | अपुरी RAM/GPU | इतर मॉडेल्स थांबवा; लहान प्रकार वापरून पाहा |
| पहिला प्रतिसाद धीमा | कोल्ड लोड | नियमित हलका प्रॉम्प्ट देऊन मॉडेल सक्रिय ठेवा |
| डाउनलोड अडकतो | नेटवर्क अस्थिरता | पुन्हा प्रयत्न करा; कमी वापराच्या वेळेत आधीच डाउनलोड करा |

## संदर्भ

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Model Mondays: https://aka.ms/model-mondays
- Hugging Face मॉडेल शोध: https://huggingface.co/models

---

**सत्राचा कालावधी**: 30 मिनिटे (+ ऐच्छिक सखोल अभ्यास)  
**कठीणपणाची पातळी**: मध्यम

### ऐच्छिक सुधारणा

| सुधारणा | फायदा | कसे |
|-------------|---------|-----|
| स्ट्रीमिंगमधील पहिल्या टोकनचा विलंब | प्रतिसाद किती जलद वाटतो हे मोजते | यासह बेंचमार्क चालवा `BENCH_STREAM=1` (सुधारित स्क्रिप्टमध्ये `Workshop/samples/session03`) |
| निर्धारक मोड | स्थिर प्रतिगमन तुलना | `temperature=0`निश्चित प्रॉम्प्ट संच वापरा, JSON आउटपुट नोंदवून आवृत्ती नियंत्रणाखाली ठेवा |
| गुणवत्ता निकषांचे गुणांकन | गुणात्मक परिमाण जोडते | देखभाल करा `prompts.json` अपेक्षित पैलूंसह; गुणांची नोंद करा (1–5) हाताने किंवा दुय्यम मॉडेलद्वारे |
| CSV / Markdown निर्यात | सामायिक करता येणारा अहवाल | स्क्रिप्टमध्ये लेखनाची सुविधा जोडा `benchmark_report.md` तक्ता आणि ठळक मुद्द्यांसह |
| मॉडेल क्षमता टॅग | नंतर स्वयंचलित रूटिंगसाठी उपयुक्त | देखभाल करा `models.json` यासह `{alias: {capabilities:[], size_mb:..}}` |
| कॅश वॉर्मअप टप्पा | कोल्ड-स्टार्टचा पक्षपात कमी करा | वेळ मोजण्याच्या लूपपूर्वी एक वॉर्म फेरी चालवा (आधीच कार्यान्वित केलेले) |
| पर्सेंटाइल अचूकता | टेल विलंबासाठी मजबूत मोजमाप | numpy percentile वापरा (आधीच पुनर्रचित स्क्रिप्टमध्ये समाविष्ट) |
| टोकन खर्चाचा अंदाज | आर्थिक तुलना | अंदाजे खर्च = (टोकन्स/सेकंद * प्रति विनंती सरासरी टोकन्स) * ऊर्जा-आधारित अंदाज |
| अयशस्वी मॉडेल्स आपोआप वगळणे | बॅच रनमधील लवचिकता | प्रत्येक बेंचमार्कभोवती try वापरा/except वापरून गुंडाळा आणि स्थिती फील्ड नोंदवा |

#### किमान Markdown निर्यात स्निपेट

```python
with open("benchmark_report.md", "w") as f:
        f.write("|Model|Avg Latency|p95|TPS|\n|---|---|---|---|\n")
        for row in summary:
                f.write(f"|{row['alias']}|{row['latency_avg']:.2f}|{row['latency_p95']:.2f}|{(row.get('tokens_per_sec_avg') or 0):.1f}|\n")
```

#### निर्धारक प्रॉम्प्ट संचाचे उदाहरण

```json
[
    "Summarize retrieval augmented generation.",
    "List 3 privacy benefits of local inference.",
    "Explain when to choose an SLM over an LLM."
]
```

कमिट्समधील मेट्रिक्सची तुलना करता यावी यासाठी यादृच्छिक प्रॉम्प्टऐवजी स्थिर सूचीवर पाळी चालवा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->