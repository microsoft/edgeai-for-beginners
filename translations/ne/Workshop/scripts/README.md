# कार्यशाला स्क्रिप्टहरू

यस डाइरेक्टरीमा Workshop सामग्रीहरूको गुणस्तर र एकरूपता कायम राख्न प्रयोग गरिने स्वचालन तथा सहायक स्क्रिप्टहरू छन्।

## सामग्रीहरू

| फाइल | उद्देश्य |
|------|---------|
| `lint_markdown_cli.py` | deprecated Foundry Local CLI आदेशका ढाँचाहरू रोक्न Markdown कोड फेन्सहरू जाँच गर्छ। |
| `export_benchmark_markdown.py` | बहु-मोडेल latency बेन्चमार्क चलाउँछ र Markdown + JSON रिपोर्टहरू तयार गर्छ। |

## १. Markdown CLI ढाँचा जाँचकर्ता

`lint_markdown_cli.py` सबै गैर-अनुवादित `.md` फाइलहरूमा अनुमति नदिइएका Foundry Local CLI ढाँचाहरू **फेन्स गरिएका कोड ब्लकहरूभित्र** (``` ... ```)ऐतिहासिक सन्दर्भका लागि व्याख्यात्मक गद्यमा deprecated आदेशहरू उल्लेख गर्न भने सकिन्छ।

### Deprecated ढाँचाहरू (कोड फेन्सहरूभित्र रोकिएका)

जाँचकर्ताले deprecated CLI ढाँचाहरू रोक्छ। यसको सट्टा आधुनिक विकल्पहरू प्रयोग गर्नुहोस्।

### आवश्यक प्रतिस्थापनहरू
| Deprecated | यसको सट्टा प्रयोग गर्नुहोस् |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | बेन्चमार्क स्क्रिप्ट + प्रणालीका उपकरणहरू (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### निकास कोडहरू
| कोड | अर्थ |
|------|---------|
| 0 | कुनै उल्लङ्घन फेला परेन |
| 1 | एक वा बढी deprecated ढाँचाहरू फेला परे |

### स्थानीय रूपमा चलाउने
रिपोजिटरीको मूल डाइरेक्टरीबाट (सिफारिस गरिएको):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-Commit Hook (ऐच्छिक)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
यसले deprecated ढाँचाहरू थप्ने कमिटहरूलाई रोक्छ।

### CI एकीकरण
GitHub Action कार्यप्रवाहले (`.github/workflows/markdown-cli-lint.yml`) हरेक push र pull request मा जाँचकर्ता चलाउँछ `main` र `Reactor` शाखाहरूमा। मर्ज गर्नुअघि असफल भएका कामहरू सच्याउनुपर्छ।

### नयाँ Deprecated ढाँचाहरू थप्ने
1. खोल्नुहोस् `lint_markdown_cli.py`.
2. एउटा टपल थप्नुहोस् `(regex, suggestion)` मा रहेको `DEPRECATED` सूचीमा। Raw string प्रयोग गर्नुहोस् र आवश्यक ठाउँमा `\b` शब्दको सीमाहरू समावेश गर्नुहोस्।
3. ढाँचा पत्ता लागेको पुष्टि गर्न जाँचकर्ता स्थानीय रूपमा चलाउनुहोस्।
4. कमिट गरेर पुश गर्नुहोस्; CI ले नयाँ नियम लागू गर्नेछ।

थपेको उदाहरण:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### व्याख्यात्मक उल्लेखहरूलाई अनुमति दिने
केवल फेन्स गरिएका कोड ब्लकहरूमा मात्र नियम लागू हुने भएकाले, तपाईंले गद्यमा deprecated आदेशहरू सुरक्षित रूपमा वर्णन गर्न सक्नुहुन्छ। यदि तपाईं *अनिवार्य रूपमा* तुलनाका लागि तिनलाई फेन्सभित्र देखाउन चाहनुहुन्छ भने, यस्तो फेन्स गरिएको ब्लक थप्नुहोस् **बिना** तीनवटा backtick (जस्तै, इन्डेन्ट गरेर वा उद्धरण चिह्नमा राखेर) वा छद्म रूपमै लेख्नुहोस्।

### विशिष्ट फाइलहरूलाई छोड्ने (उन्नत)
आवश्यक परेमा, पुराना उदाहरणहरूलाई रिपोबाहिरको छुट्टै फाइलमा राख्नुहोस् वा मस्यौदा तयार गर्दा फरक एक्सटेन्सन प्रयोग गरेर नाम परिवर्तन गर्नुहोस्। अनुवाद गरिएका प्रतिहरूका लागि जानाजानी गरिएका छुटहरू स्वतः लागू हुन्छन् (पथहरू समावेश भएका `translations`).

### समस्या निवारण
| समस्या | कारण | समाधान |
|-------|-------|-----------|
| जाँचकर्ताले तपाईंले अद्यावधिक गरेको लाइनलाई त्रुटि देखाउँछ | Regex धेरै फराकिलो छ | थप शब्द-सीमा प्रयोग गरेर ढाँचा साँघुरो बनाउनुहोस् (`\b`) वा एङ्करहरू प्रयोग गर्नुहोस् |
| CI असफल हुन्छ तर स्थानीय रूपमा सफल हुन्छ | Python को फरक संस्करण वा कमिट नगरिएका परिवर्तनहरू | स्थानीय रूपमा फेरि चलाउनुहोस्, working tree सफा छ भनी सुनिश्चित गर्नुहोस् र कार्यप्रवाहको Python संस्करण जाँच गर्नुहोस् (3.11) |
| अस्थायी रूपमा छल्नुपर्ने आवश्यकता | आपत्कालीन hotfix | त्यसपछि तुरुन्तै समाधान लागू गर्नुहोस्; अस्थायी शाखा प्रयोग गर्ने र पछि PR पठाउने विचार गर्नुहोस् (छल्ने स्विचहरू थप्नबाट बच्नुहोस्) |

### औचित्य
दस्तावेजीकरणलाई *हालको* स्थिर CLI इन्टरफेससँग मिलाएर राख्दा कार्यशालामा हुने बाधा र सिक्नेहरूमा पर्ने अन्योल कम हुन्छ। साथै, परिवर्तन भइरहने CLI उपआदेशहरूको सट्टा कायम राखिएका Python स्क्रिप्टमार्फत कार्यसम्पादन मापनलाई केन्द्रीकृत गर्छ।

---
कार्यशालाको गुणस्तर उपकरण-शृङ्खलाको अंशका रूपमा कायम राखिएको। सुधारका लागि (जस्तै, स्वतः-सुधार सुझावहरू वा HTML रिपोर्ट तयार गर्ने सुविधा), issue खोल्नुहोस् वा PR पठाउनुहोस्।

## २. नमुना प्रमाणीकरण स्क्रिप्ट

`validate_samples.py` सबै Python नमुना फाइलहरूको सिन्ट्याक्स, आयात र उत्तम अभ्यासहरूको अनुपालन जाँच गर्छ।

### प्रयोग
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### यसले के जाँच गर्छ
- ✅ Python सिन्ट्याक्सको वैधता
- ✅ आवश्यक आयातहरू समावेश छन्
- ✅ त्रुटि व्यवस्थापनको कार्यान्वयन (verbose मोड)
- ✅ Type hints को प्रयोग (verbose मोड)
- ✅ फङ्सन docstring हरू (verbose मोड)
- ✅ SDK सन्दर्भ लिङ्कहरू (verbose मोड)

### वातावरणीय चरहरू
- `SKIP_IMPORT_CHECK=1` - आयात प्रमाणीकरण छोड्नुहोस्
- `SKIP_SYNTAX_CHECK=1` - सिन्ट्याक्स प्रमाणीकरण छोड्नुहोस्

### निकास कोडहरू
- `0` - सबै नमुनाहरूको प्रमाणीकरण सफल भयो
- `1` - एक वा बढी नमुनाहरू असफल भए

## ३. नमुना परीक्षण रनर

`test_samples.py` त्रुटिबिना चल्छन् कि भनेर पुष्टि गर्न सबै नमुनाहरूमा smoke test चलाउँछ।

### प्रयोग
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### पूर्वापेक्षाहरू
- Foundry Local सेवा चलिरहेको हुनुपर्छ: `foundry server start`
- मोडेलहरू लोड गरिएका हुनुपर्छ: `foundry run phi-4-mini`
- Dependencies स्थापना गरिएका हुनुपर्छ: `pip install -r requirements.txt`

### यसले के परीक्षण गर्छ
- ✅ नमुना रनटाइम त्रुटिबिना चल्न सक्छ
- ✅ आवश्यक आउटपुट तयार हुन्छ
- ✅ असफल हुँदा उचित त्रुटि व्यवस्थापन हुन्छ
- ✅ कार्यसम्पादन (चल्ने समय)

### वातावरणीय चरहरू
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - परीक्षणका लागि प्रयोग गरिने मोडेल
- `TEST_TIMEOUT=30` - प्रत्येक नमुनाका लागि समयसीमा, सेकेन्डमा

### अपेक्षित असफलताहरू
ऐच्छिक dependencies स्थापना नगरिएको अवस्थामा केही परीक्षणहरू असफल हुन सक्छन् (जस्तै, `ragas`, `sentence-transformers`)। यसरी स्थापना गर्नुहोस्:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### निकास कोडहरू
- `0` - सबै परीक्षणहरू सफल भए
- `1` - एक वा बढी परीक्षणहरू असफल भए

## ४. बेन्चमार्क Markdown निर्यातक

स्क्रिप्ट: `export_benchmark_markdown.py`

मोडेलहरूको समूहका लागि पुनःउत्पादन गर्न सकिने कार्यसम्पादन तालिका तयार गर्छ।

### प्रयोग
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### आउटपुटहरू
| फाइल | विवरण |
|------|-------------|
| `benchmark_report.md` | Markdown तालिका (औसत, p95, टोकनहरू/सेकेन्ड, वैकल्पिक रूपमा पहिलो टोकन) |
| `benchmark_report.json` | तुलना र इतिहासका लागि कच्चा मेट्रिक्सको एरे |

### विकल्पहरू
| फ्ल्याग | विवरण | पूर्वनिर्धारित |
|------|-------------|---------|
| `--models` | अल्पविरामद्वारा छुट्याइएका मोडेल उपनामहरू | (आवश्यक) |
| `--prompt` | हरेक चरणमा प्रयोग गरिने prompt | (आवश्यक) |
| `--rounds` | प्रति मोडेल चरणहरूको संख्या | 3 |
| `--output` | Markdown आउटपुट फाइल | `benchmark_report.md` |
| `--json` | JSON आउटपुट फाइल | `benchmark_report.json` |
| `--fail-on-empty` | सबै बेन्चमार्क असफल भए शून्येतर निकास | बन्द |

वातावरणीय चर `BENCH_STREAM=1` पहिलो टोकनको latency मापन थप्छ।

### टिप्पणीहरू
- फेरि प्रयोग गर्छ `workshop_utils` मोडेलको प्रारम्भिक सेटअप र caching एकरूप बनाउन।
- फरक working directory बाट चलाउँदा, स्क्रिप्टले पत्ता लगाउन वैकल्पिक पथहरू प्रयास गर्छ `workshop_utils`.
- GPU तुलना गर्न: एकपटक चलाउनुहोस्, CLI config मार्फत acceleration सक्षम गर्नुहोस्, फेरि चलाउनुहोस् र JSON तुलना गर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->