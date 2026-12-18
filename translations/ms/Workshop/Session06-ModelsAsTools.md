# Sesi 6: Foundry Local – Model sebagai Alat

## Abstrak

Anggap model sebagai alat boleh gubah dalam lapisan operasi AI setempat. Sesi ini menunjukkan cara merangkaikan berbilang panggilan SLM khusus/LLM, menghala tugas secara terpilih dan mendedahkan permukaan SDK bersatu kepada aplikasi. Anda akan membina penghala model + perancang tugas yang ringan, menyepadukannya ke dalam skrip aplikasi dan menggariskan laluan penskalaan ke Azure AI Foundry untuk beban kerja pengeluaran.

## Objektif Pembelajaran

- **Fahami konsep** model sebagai alat atomik dengan keupayaan yang diisytiharkan
- **Halakan** permintaan berdasarkan niat / pemarkahan heuristik
- **Rangkaikan** output merentas tugas berbilang langkah (uraikan → selesaikan → perhalus)
- **Sepadukan** API klien bersatu untuk aplikasi hiliran
- **Skalakan** reka bentuk ke awan (kontrak serasi OpenAI yang sama)

## Prasyarat

- Sesi 1–5 telah selesai
- Berbilang model setempat telah dicache (cth., `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Petikan Persekitaran Merentas Platform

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

Akses perkhidmatan VM jauh dari macOS:/Akses perkhidmatan VM jauh dari macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Aliran Demo (30 min)

### 1. Pengisytiharan Keupayaan Alat (5 min)

Cipta `samples/06-tools/models_catalog.py`:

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

### 2. Pengesanan Niat & Penghalaan (8 min)

Cipta `samples/06-tools/router.py`:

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

### 3. Perangkaian Tugas Berbilang Langkah (7 min)

Cipta `samples/06-tools/pipeline.py`:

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

### 4. Projek Permulaan: Sesuaikan `06-models-as-tools` (5 min)

Penambahbaikan:
- Tambahkan sokongan token penstriman (kemas kini UI berperingkat)
- Tambahkan pemarkahan keyakinan: pertindihan leksikal atau rubrik prompt
- Eksport JSON jejak (niat → model → kependaman → penggunaan token)
- Laksanakan penggunaan semula cache untuk sublangkah berulang

### 5. Laluan Penskalaan ke Azure (5 min)

| Lapisan | Setempat (Foundry) | Awan (Azure AI Foundry) | Strategi Peralihan |
|-------|-----------------|--------------------------|---------------------|
| Penghalaan | Python heuristik | Perkhidmatan mikro tahan lama | Bekunkan dalam kontena & gunakan API |
| Model | SLM dicache | Penggunaan terurus | Petakan nama setempat kepada ID penggunaan |
| Kebolehcerapan | Statistik CLI/manual | Pengelogan & metrik berpusat | Tambahkan peristiwa jejak berstruktur |
| Keselamatan | Hos setempat sahaja | Pengesahan Azure / rangkaian | Perkenalkan peti kunci untuk rahsia |
| Kos | Sumber peranti | Pengebilan berdasarkan penggunaan | Tambahkan perlindungan belanjawan |

## Senarai Semak Pengesahan

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Jangkakan pemilihan model berasaskan niat dan output akhir yang diperhalus.

## Penyelesaian Masalah

| Masalah | Punca | Penyelesaian |
|---------|-------|-----|
| Semua tugas dihalakan kepada model yang sama | Peraturan lemah | Perkayakan INTENT_RULES set regex |
| Saluran paip gagal di pertengahan langkah | Model belum dimuatkan | Jalankan `foundry run <model>` |
| Kesepaduan output rendah | Tiada fasa perhalusan | Tambahkan pemeringkasan/laluan pengesahan |

## Rujukan

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumen Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Corak Kualiti Prompt: Lihat Sesi 2

---

**Tempoh Sesi**: 30 min  
**Tahap Kesukaran**: Pakar

## Pemetaan Senario Contoh & Bengkel

| Skrip Bengkel / Buku Nota | Senario | Objektif | Set Data / Sumber Katalog |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Pembantu pembangun yang mengendalikan prompt dengan niat bercampur (pemfaktoran semula, pemeringkasan, pengelasan) | Penghalaan niat heuristik → alias model dengan penggunaan token | Sebaris `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Perancangan berbilang langkah & perhalusan untuk tugas bantuan pengekodan yang kompleks | Uraikan → pelaksanaan khusus → langkah perhalusan pemeringkasan | Sama `CATALOG`; langkah diterbitkan daripada output rancangan |

### Naratif Senario
Alat produktiviti kejuruteraan menerima pelbagai tugas: memfaktorkan semula kod, meringkaskan nota seni bina dan mengelaskan maklum balas. Untuk meminimumkan kependaman & penggunaan sumber, model umum kecil merancang dan meringkaskan, model khusus kod mengendalikan pemfaktoran semula, dan model ringan yang mampu mengelaskan melabel maklum balas. Skrip saluran paip menunjukkan perangkaian + perhalusan; skrip penghala mengasingkan penghalaan adaptif prompt tunggal.

### Petikan Katalog
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Contoh Prompt Ujian
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Sambungan Jejak (Pilihan)
Tambahkan baris JSON jejak bagi setiap langkah untuk `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristik Eskalasi (Idea)
Jika rancangan mengandungi kata kunci seperti "optimize", "security" atau panjang langkah > 280 aksara → eskalasi kepada model yang lebih besar (cth., `gpt-oss-20b`) untuk langkah itu sahaja.

### Penambahbaikan Pilihan

| Bidang | Penambahbaikan | Nilai | Petunjuk |
|------|-------------|-------|------|
| Pengecachingan | Gunakan semula objek pengurus + klien | Kependaman lebih rendah, overhed lebih sedikit | Gunakan `workshop_utils.get_client` |
| Metrik Penggunaan | Rekod token & kependaman bagi setiap langkah | Pemprofilan & pengoptimuman | Catat masa setiap panggilan yang dihalakan; simpan dalam senarai jejak |
| Penghalaan Adaptif | Keyakinan / peka kos | Keseimbangan kualiti-kos yang lebih baik | Tambahkan pemarkahan: jika prompt > N aksara atau regex sepadan dengan domain → eskalasi kepada model yang lebih besar |
| Pendaftaran Keupayaan Dinamik | Muat semula katalog secara langsung | Tiada penggunaan semula selepas mula semula | Muatkan `catalog.json` semasa masa jalan; pantau cap masa fail |
| Strategi Sandaran | Keteguhan semasa kegagalan | Ketersediaan lebih tinggi | Cuba yang utama → jika berlaku pengecualian, gunakan alias sandaran |
| Saluran Paip Penstriman | Maklum balas awal | Penambahbaikan UX | Strim setiap langkah dan tampan input perhalusan akhir |
| Benaman Vektor Niat | Penghalaan yang lebih terperinci | Ketepatan niat lebih tinggi | Benamkan prompt, kelompokkan & petakan sentroid → keupayaan |
| Eksport Jejak | Rantaian yang boleh diaudit | Pematuhan/pelaporan | Pancarkan baris JSON: langkah, niat, model, latency_ms, token |
| Simulasi Kos | Anggaran sebelum awan | Perancangan belanjawan | Tetapkan kos anggaran/token bagi setiap model & agregat bagi setiap tugas |
| Mod Deterministik | Kebolehulangan yang boleh dihasilkan semula | Penanda aras yang stabil | Persekitaran: `temperature=0`, bilangan langkah tetap |

#### Contoh Struktur Jejak

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Gambaran Eskalasi Adaptif

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Muat Semula Katalog Model Secara Langsung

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
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->