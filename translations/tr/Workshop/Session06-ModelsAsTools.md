# Oturum 6: Foundry Local – Araç Olarak Modeller

## Özet

Modelleri, yerel bir yapay zekâ işletim katmanında birleştirilebilir araçlar olarak ele alın. Bu oturum, birden fazla uzmanlaşmış SLM/LLM çağrısını nasıl zincirleyeceğinizi, görevleri seçici biçimde nasıl yönlendireceğinizi ve uygulamalara birleşik bir SDK arayüzü nasıl sunacağınızı gösterir. Hafif bir model yönlendirici + görev planlayıcı oluşturacak, bunu bir uygulama betiğine entegre edecek ve üretim iş yükleri için Azure AI Foundry'ye ölçeklendirme yolunu belirleyeceksiniz.

## Öğrenme Hedefleri

- **Kavramlaştırma** modelleri, yetenekleri beyan edilmiş atomik araçlar olarak ele alma
- **Yönlendirme** istekleri amaca göre / sezgisel puanlama
- **Zincirleme** çok adımlı görevler boyunca çıktıları (ayrıştır → çöz → iyileştir)
- **Entegrasyon** sonraki uygulamalar için birleşik bir istemci API'si
- **Ölçeklendirme** tasarımı buluta (aynı OpenAI uyumlu sözleşme)

## Ön Koşullar

- 1–5. oturumlar tamamlandı
- Birden fazla yerel model önbelleğe alındı (örn. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Çapraz Platform Ortam Parçası

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Uzak/macOS'tan VM hizmetine erişim:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demo Akışı (30 dk)

### 1. Araç Yeteneklerini Bildirme (5 dk)

Oluşturun `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. Amaç Algılama ve Yönlendirme (8 dk)

Oluşturun `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. Çok Adımlı Görev Zincirleme (7 dk)

Oluşturun `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. Başlangıç Projesini Uyarlama `06-models-as-tools` (5 dk)

İyileştirmeler:
- Akışlı belirteç desteği ekleyin (kademeli arayüz güncellemesi)
- Güven puanlaması ekleyin: sözcüksel örtüşme veya istem ölçütü
- İz JSON'unu dışa aktarın (amaç → model → gecikme → belirteç kullanımı)
- Tekrarlanan alt adımlar için önbelleğin yeniden kullanımını uygulayın

### 5. Azure'a Ölçeklendirme Yolu (5 dk)

| Katman | Yerel (Foundry) | Bulut (Azure AI Foundry) | Geçiş Stratejisi |
|-------|-----------------|--------------------------|---------------------|
| Yönlendirme | Sezgisel Python | Kalıcı mikro hizmet | Kapsayıcıya al ve API'yi dağıt |
| Modeller | SLM'ler önbelleğe alındı | Yönetilen dağıtımlar | Yerel adları dağıtım kimliklerine eşle |
| Gözlemlenebilirlik | CLI istatistikleri/manuel | Merkezi günlük kaydı ve ölçümler | Yapılandırılmış iz olayları ekle |
| Güvenlik | Yalnızca yerel ana bilgisayar | Azure kimlik doğrulaması / ağ iletişimi | Gizli bilgiler için anahtar kasası ekle |
| Maliyet | Cihaz kaynakları | Kullanıma dayalı faturalandırma | Bütçe korumaları ekle |

## Doğrulama Kontrol Listesi

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Amaca dayalı model seçimi ve son iyileştirilmiş çıktıyı bekleyin.

## Sorun Giderme

| Sorun | Neden | Çözüm |
|---------|-------|-----|
| Tüm görevler aynı modele yönlendiriliyor | Zayıf kurallar | Genişletin INTENT_RULES regex kümesini |
| İşlem hattı ortada başarısız oluyor | Model yüklenmemiş | Çalıştırın `foundry run <model>` |
| Çıktı tutarlılığı düşük | İyileştirme aşaması yok | Özetleme ekleyin/doğrulama aşaması |

## Kaynaklar

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry Belgeleri: https://learn.microsoft.com/azure/ai-foundry
- İstem Kalitesi Örüntüleri: 2. Oturuma bakın

---

**Oturum Süresi**: 30 dk  
**Zorluk**: Uzman

## Örnek Senaryo ve Atölye Eşlemesi

| Atölye Betikleri / Not Defterleri | Senaryo | Amaç | Veri Kümesi / Katalog Kaynağı |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Karma amaçlı istemleri ele alan geliştirici asistanı (yeniden düzenleme, özetleme, sınıflandırma) | Sezgisel amaç → model diğer adı yönlendirmesi; belirteç kullanımı | Satır içi `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Karmaşık bir kodlama desteği görevi için çok adımlı planlama ve iyileştirme | Ayrıştırma → uzmanlaşmış yürütme → özetleme iyileştirme adımı | Aynı `CATALOG`; adımlar plan çıktısından türetilir |

### Senaryo Anlatısı
Bir mühendislik verimliliği aracı çeşitli görevler alır: kodu yeniden düzenleme, mimari notları özetleme ve geri bildirimleri sınıflandırma. Gecikmeyi ve kaynak kullanımını en aza indirmek için küçük, genel amaçlı bir model planlama ve özetleme yapar; kod konusunda uzmanlaşmış bir model yeniden düzenlemeyi, sınıflandırma yeteneği olan hafif bir model ise geri bildirimleri etiketlemeyi üstlenir. İşlem hattı betiği zincirleme + iyileştirmeyi gösterirken yönlendirici betiği, tek istemin uyarlanabilir biçimde yönlendirilmesini sağlar.

### Katalog Anlık Görüntüsü
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Örnek Test İstemleri
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### İz Genişletmesi (İsteğe bağlı)
Her adım için iz JSON satırları ekleyin: `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Yükseltme Sezgiseli (Fikir)
Plan "optimize et", "güvenlik" gibi anahtar sözcükler içeriyorsa veya adımın uzunluğu > 280 karakter → daha büyük modele yükselt (örn. `gpt-oss-20b`) yalnızca ilgili adım için.

### İsteğe Bağlı İyileştirmeler

| Alan | İyileştirme | Değer | İpucu |
|------|-------------|-------|------|
| Önbelleğe Alma | Yönetici + istemci nesnelerini yeniden kullan | Daha düşük gecikme, daha az ek yük | Kullanın `workshop_utils.get_client` |
| Kullanım Ölçümleri | Belirteçleri ve adım başına gecikmeyi yakala | Profilleme ve optimizasyon | Yönlendirilen her çağrıyı zamanla; iz listesinde sakla |
| Uyarlanabilir Yönlendirme | Güven / maliyete duyarlı | Daha iyi kalite-maliyet dengesi | Puanlama ekleyin: istem > N karakterse veya regex alanla eşleşiyorsa → daha büyük modele yükselt |
| Dinamik Yetenek Kaydı | Kataloğu yeniden başlatmadan yükle | Yeniden dağıtım gerekmez | Yükle `catalog.json` çalışma zamanında; dosya zaman damgasını izle |
| Yedek Strateji | Arızalara karşı dayanıklılık | Daha yüksek kullanılabilirlik | Birincil modeli dene → istisna durumunda yedek ada geç |
| Akışlı İşlem Hattı | Erken geri bildirim | Kullanıcı deneyiminde iyileşme | Her adımı akış olarak ilet ve son iyileştirme girdisini arabelleğe al |
| Vektör Amaç Gömüleri | Daha incelikli yönlendirme | Daha yüksek amaç doğruluğu | İstemi göm, kümelendir ve merkez noktayı yetenekle eşle |
| İz Dışa Aktarımı | Denetlenebilir zincir | Uyumluluk/raporlama | JSON satırları üret: adım, amaç, model, latency_ms, belirteçler |
| Maliyet Simülasyonu | Bulut öncesi tahmin | Bütçe planlama | Varsayımsal maliyeti ata/model başına belirteç ve görev başına toplam |
| Belirleyici Mod | Yeniden üretilebilirlik | Kararlı kıyaslama | Ortam: `temperature=0`, sabit adım sayısı |

#### İz Yapısı Örneği

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Uyarlanabilir Yükseltme Taslağı

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Model Kataloğunu Sıcak Yeniden Yükleme

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->