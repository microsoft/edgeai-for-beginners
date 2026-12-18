# Sesi 6: Foundry Local – Model sebagai Alat

## Ringkasan

Perlakukan model sebagai alat yang dapat dikomposisikan di dalam lapisan operasi AI lokal. Sesi ini menunjukkan cara merangkai beberapa SLM khusus/dan pemanggilan LLM, merutekan tugas secara selektif, serta mengekspos antarmuka SDK terpadu untuk aplikasi. Anda akan membangun perute model + perencana tugas yang ringan, mengintegrasikannya ke dalam skrip aplikasi, dan menguraikan jalur penskalaannya ke Azure AI Foundry untuk beban kerja produksi.

## Tujuan Pembelajaran

- **Memahami konsep** model sebagai alat atomik dengan kemampuan yang dinyatakan
- **Merutekan** permintaan berdasarkan intent / penilaian heuristik
- **Merangkai** keluaran untuk tugas bertahap (uraikan → selesaikan → sempurnakan)
- **Mengintegrasikan** API klien terpadu untuk aplikasi hilir
- **Menskalakan** desain ke cloud (kontrak kompatibel OpenAI yang sama)

## Prasyarat

- Sesi 1–5 telah diselesaikan
- Beberapa model lokal telah di-cache (misalnya, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Cuplikan Lingkungan Lintas Platform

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

Akses layanan VM jarak jauh dari/macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Alur Demo (30 menit)

### 1. Deklarasi Kemampuan Alat (5 menit)

Buat `samples/06-tools/models_catalog.py`:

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

### 2. Deteksi dan Perutean Intent (8 menit)

Buat `samples/06-tools/router.py`:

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

### 3. Perangkaian Tugas Bertahap (7 menit)

Buat `samples/06-tools/pipeline.py`:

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

### 4. Proyek Awal: Adaptasi `06-models-as-tools` (5 menit)

Penyempurnaan:
- Tambahkan dukungan token streaming (pembaruan UI progresif)
- Tambahkan penilaian keyakinan: tumpang tindih leksikal atau rubrik prompt
- Ekspor JSON jejak (intent → model → latensi → penggunaan token)
- Terapkan penggunaan ulang cache untuk sublangkah berulang

### 5. Jalur Penskalaan ke Azure (5 menit)

| Lapisan | Lokal (Foundry) | Cloud (Azure AI Foundry) | Strategi Transisi |
|-------|-----------------|--------------------------|---------------------|
| Perutean | Python heuristik | Layanan mikro yang andal | Kontainerisasi & terapkan API |
| Model | SLM yang di-cache | Deployment terkelola | Petakan nama lokal ke ID deployment |
| Observabilitas | Statistik CLI/manual | Pencatatan log & metrik terpusat | Tambahkan peristiwa jejak terstruktur |
| Keamanan | Hanya host lokal | Autentikasi Azure / jaringan | Gunakan key vault untuk rahasia |
| Biaya | Sumber daya perangkat | Penagihan berdasarkan penggunaan | Tambahkan batas pengaman anggaran |

## Daftar Periksa Validasi

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Harapkan pemilihan model berdasarkan intent dan keluaran akhir yang telah disempurnakan.

## Pemecahan Masalah

| Masalah | Penyebab | Perbaikan |
|---------|-------|-----|
| Semua tugas dirutekan ke model yang sama | Aturan lemah | Perkaya INTENT_RULES kumpulan regex |
| Pipeline gagal di tengah langkah | Model belum dimuat | Jalankan `foundry run <model>` |
| Koherensi keluaran rendah | Tidak ada tahap penyempurnaan | Tambahkan peringkasan/tahap validasi |

## Referensi

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentasi Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Pola Kualitas Prompt: Lihat Sesi 2

---

**Durasi Sesi**: 30 menit  
**Tingkat Kesulitan**: Ahli

## Pemetaan Skenario Contoh & Lokakarya

| Skrip Lokakarya / Notebook | Skenario | Tujuan | Dataset / Sumber Katalog |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Asisten pengembang yang menangani prompt dengan intent campuran (refaktor, rangkum, klasifikasikan) | Perutean intent heuristik → alias model dengan penggunaan token | Inline `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Perencanaan bertahap & penyempurnaan untuk tugas bantuan pemrograman yang kompleks | Uraikan → eksekusi khusus → langkah penyempurnaan berupa peringkasan | Sama `CATALOG`; langkah diturunkan dari keluaran rencana |

### Narasi Skenario
Alat produktivitas rekayasa menerima beragam tugas: memfaktorkan ulang kode, merangkum catatan arsitektur, dan mengklasifikasikan umpan balik. Untuk meminimalkan latensi & penggunaan sumber daya, model umum kecil membuat rencana dan merangkum, model khusus kode menangani pemfaktoran ulang, dan model ringan yang mampu melakukan klasifikasi memberi label pada umpan balik. Skrip pipeline mendemonstrasikan perangkaian + penyempurnaan; skrip perute mengisolasi perutean adaptif untuk satu prompt.

### Cuplikan Katalog
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Contoh Prompt Pengujian
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Ekstensi Jejak (Opsional)
Tambahkan baris JSON jejak per langkah untuk `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristik Eskalasi (Gagasan)
Jika rencana memuat kata kunci seperti "optimalkan", "keamanan", atau panjang langkah > 280 karakter → eskalasi ke model yang lebih besar (misalnya, `gpt-oss-20b`) hanya untuk langkah tersebut.

### Penyempurnaan Opsional

| Area | Penyempurnaan | Manfaat | Petunjuk |
|------|-------------|-------|------|
| Caching | Gunakan kembali objek pengelola + klien | Latensi lebih rendah, overhead lebih kecil | Gunakan `workshop_utils.get_client` |
| Metrik Penggunaan | Catat token & latensi per langkah | Pembuatan profil & optimisasi | Catat waktu setiap pemanggilan yang dirutekan; simpan dalam daftar jejak |
| Perutean Adaptif | Keyakinan / memperhitungkan biaya | Keseimbangan kualitas-biaya yang lebih baik | Tambahkan penilaian: jika prompt memiliki > N karakter atau regex cocok dengan domain → eskalasi ke model yang lebih besar |
| Registri Kemampuan Dinamis | Muat ulang katalog secara langsung | Tanpa memulai ulang atau melakukan deployment ulang | Muat `catalog.json` saat runtime; pantau stempel waktu file |
| Strategi Fallback | Ketahanan saat terjadi kegagalan | Ketersediaan lebih tinggi | Coba yang utama → jika terjadi pengecualian, gunakan alias fallback |
| Pipeline Streaming | Umpan balik lebih awal | Peningkatan UX | Alirkan setiap langkah dan simpan input penyempurnaan akhir dalam buffer |
| Embedding Vektor Intent | Perutean yang lebih terperinci | Akurasi intent lebih tinggi | Buat embedding prompt, kelompokkan & petakan centroid → kemampuan |
| Ekspor Jejak | Rangkaian yang dapat diaudit | Kepatuhan/pelaporan | Keluarkan baris JSON: langkah, intent, model, latency_ms, token |
| Simulasi Biaya | Estimasi sebelum cloud | Perencanaan anggaran | Tetapkan biaya perkiraan/per token untuk setiap model & agregat per tugas |
| Mode Deterministik | Reproduksibilitas yang konsisten | Benchmarking stabil | Lingkungan: `temperature=0`, jumlah langkah tetap |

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

#### Sketsa Eskalasi Adaptif

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Pemuatan Ulang Katalog Model Secara Langsung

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
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->