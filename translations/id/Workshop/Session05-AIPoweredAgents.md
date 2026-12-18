# Sesi 5: Bangun Agen Berdaya AI dengan Cepat menggunakan Foundry Local

## Ringkasan

Rancang dan orkestrasi agen AI dengan berbagai peran menggunakan runtime Foundry Local yang berlatensi rendah dan menjaga privasi. Anda akan menentukan peran agen, strategi memori, pola pemanggilan alat, dan graf eksekusi. Sesi ini memperkenalkan pola kerangka awal yang dapat Anda kembangkan dengan Chainlit atau LangGraph. Proyek awal mengembangkan sampel arsitektur agen yang sudah ada dengan menambahkan persistensi memori dan hook evaluasi.

## Tujuan Pembelajaran

- **Menentukan Peran**: Prompt sistem dan batas kemampuan
- **Menerapkan Memori**: Jangka pendek (percakapan), jangka panjang (vektor / berkas), scratchpad sementara
- **Menyusun Alur Kerja**: Langkah agen berurutan, bercabang, dan paralel
- **Mengintegrasikan Alat**: Pola pemanggilan alat fungsi yang ringan
- **Mengevaluasi**: Jejak dasar + penilaian hasil berbasis rubrik

## Prasyarat

- Sesi 1–4 telah diselesaikan
- Python dengan `foundry-local-sdk`, `openai`, opsional `chainlit`
- Model lokal yang berjalan (setidaknya `qwen3-0.6b`)

### Cuplikan Lingkungan Lintas Platform

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Jika menjalankan agen dari macOS dengan layanan host Windows jarak jauh:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Alur Demo (30 menit)

### 1. Menentukan Peran Agen & Memori (7 menit)

Buat `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. Pola Kerangka CLI (3 menit)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Menambahkan Pemanggilan Alat (7 menit)

Kembangkan dengan `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

Ubah `agents_core.py` agar mengizinkan sintaks alat sederhana: pengguna menulis `#tool:get_time` dan agen memasukkan keluaran alat ke dalam konteks sebelum generasi.

### 4. Alur Kerja Terorkestrasi (6 menit)

Buat `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. Proyek Awal: Kembangkan `05-agent-architecture` (7 menit)

Tambahkan:
1. Lapisan memori persisten (misalnya, percakapan ditambahkan sebagai baris JSON)
2. Rubrik evaluasi sederhana: faktualitas / kejelasan / placeholder gaya
3. Antarmuka Chainlit opsional (dua tab: percakapan & jejak)
4. Mesin status bergaya LangGraph opsional (jika menambahkan dependensi) untuk keputusan percabangan

## Daftar Periksa Validasi

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Harapkan keluaran alur pipeline terstruktur dengan catatan penyisipan alat.

## Ikhtisar Strategi Memori

| Lapisan | Tujuan | Contoh |
|-------|---------|---------|
| Jangka pendek | Kesinambungan dialog | N pesan terakhir |
| Episodik | Mengingat sesi | JSON per sesi |
| Semantik | Pengambilan jangka panjang | Penyimpanan vektor berisi ringkasan |
| Scratchpad | Langkah penalaran | Rantai pemikiran sebaris (pribadi) |

## Hook Evaluasi (Konseptual)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Pemecahan Masalah

| Masalah | Penyebab | Solusi |
|-------|------|------------|
| Jawaban berulang | Jendela konteks terlalu besar/kecil | Sesuaikan parameter jendela memori |
| Alat tidak dipanggil | Sintaks salah | Gunakan format `#tool:tool_name` format |
| Orkestrasi lambat | Beberapa model yang masih dingin | Jalankan prompt pemanasan sebelumnya |

## Referensi

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (konsep opsional): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Durasi Sesi**: 30 menit  
**Tingkat Kesulitan**: Lanjutan

## Skenario Contoh & Pemetaan Lokakarya

| Naskah Lokakarya | Skenario | Tujuan | Contoh Prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot riset pengetahuan yang menghasilkan ringkasan yang mudah dipahami eksekutif | Pipeline dua agen (riset → penyuntingan) dengan model berbeda sebagai opsi | Jelaskan mengapa inferensi edge penting untuk kepatuhan. |
| (Diperluas) `tools.py` konsep | Tambahkan alat estimasi waktu & token | Peragakan pola pemanggilan alat yang ringan | #alat:get_time |

### Narasi Skenario
Tim dokumentasi kepatuhan membutuhkan ringkasan internal dengan cepat, bersumber dari pengetahuan lokal, tanpa mengirim draf ke layanan cloud. Agen peneliti mengumpulkan butir fakta yang ringkas; agen penyunting menulis ulang agar jelas bagi eksekutif. Alias model yang berbeda dapat ditetapkan untuk mengoptimalkan latensi (SLM cepat) dibandingkan penyempurnaan gaya (model yang lebih besar hanya saat diperlukan).

### Contoh Lingkungan Multi-Model
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Struktur Jejak (Opsional)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

Simpan setiap langkah ke berkas JSONL untuk penilaian rubrik di kemudian hari.

### Penyempurnaan Opsional

| Tema | Penyempurnaan | Manfaat | Rancangan Implementasi |
|-------|------------|---------|-----------------------|
| Peran Multi-Model | Model berbeda untuk tiap agen (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Spesialisasi & kecepatan | Pilih variabel lingkungan alias, panggil `chat_once` dengan alias per peran |
| Jejak Terstruktur | Jejak JSON untuk setiap tindakan(alat, input, latensi, token) | Debug dan evaluasi | Tambahkan dict ke daftar; tulis `.jsonl` di akhir |
| Persistensi Memori | Konteks dialog yang dapat dimuat ulang | Kesinambungan sesi | Buang `Agent.memory` ke `sessions/<ts>.json` |
| Registri Alat | Penemuan alat dinamis | Kemampuan untuk dikembangkan | Kelola `TOOLS` dict & introspeksi nama/deskripsi |
| Percobaan Ulang & Backoff | Rantai panjang yang tangguh | Kurangi kegagalan sementara | Bungkus `act` dengan try/except + backoff eksponensial |
| Penilaian Rubrik | Label kualitatif otomatis | Lacak peningkatan | Prompt model pada tahap kedua: "Nilai kejelasan 1–5" |
| Memori Vektor | Pengingatan semantik | Konteks jangka panjang yang kaya | Sematkan ringkasan, ambil top-k ke dalam pesan sistem |
| Respons Streaming | Respons terasa lebih cepat | Peningkatan UX | Gunakan streaming saat tersedia dan keluarkan token parsial |
| Pengujian Deterministik | Kontrol regresi | CI stabil | Jalankan dengan `temperature=0`, seed prompt tetap |
| Percabangan Paralel | Eksplorasi lebih cepat | Throughput | Gunakan `concurrent.futures` untuk langkah agen independen |

#### Contoh Rekaman Jejak

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prompt Evaluasi Sederhana

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Simpan (`answer`, `rating`) pasangan untuk menyusun grafik kualitas historis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->