# Sesi 5: Bina Ejen Berkuasa AI dengan Pantas menggunakan Foundry Local

## Abstrak

Reka bentuk dan atur ejen AI berbilang peranan dengan memanfaatkan masa jalan Foundry Local yang mempunyai kependaman rendah dan melindungi privasi. Anda akan menentukan peranan ejen, strategi memori, corak pemanggilan alat dan graf pelaksanaan. Sesi ini memperkenalkan corak rangka asas yang boleh anda lanjutkan dengan Chainlit atau LangGraph. Projek permulaan memperluas sampel seni bina ejen sedia ada dengan menambahkan pengekalan memori dan cangkuk penilaian.

## Objektif Pembelajaran

- **Tentukan Peranan**: Prompt sistem dan sempadan keupayaan
- **Laksanakan Memori**: Jangka pendek (perbualan), jangka panjang (vektor / fail), pad lakaran sementara
- **Rangka Aliran Kerja**: Langkah ejen berjujukan, bercabang dan selari
- **Sepadukan Alat**: Corak pemanggilan alat fungsi yang ringan
- **Nilai**: Jejak asas dan pemarkahan hasil berasaskan rubrik

## Prasyarat

- Sesi 1–4 telah diselesaikan
- Python dengan `foundry-local-sdk`, `openai`, pilihan `chainlit`
- Model setempat sedang berjalan (sekurang-kurangnya `qwen3-0.6b`)

### Petikan Persekitaran Merentas Platform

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

Jika menjalankan ejen daripada macOS terhadap perkhidmatan hos Windows jauh:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Aliran Demo (30 minit)

### 1. Tentukan Peranan Ejen & Memori (7 minit)

Cipta `samples/05-agents/agents_core.py`:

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

### 2. Corak Rangka CLI (3 minit)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Tambah Pemanggilan Alat (7 minit)

Lanjutkan dengan `samples/05-agents/tools.py`:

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

Ubah suai `agents_core.py` untuk membolehkan sintaks alat yang ringkas: pengguna menulis `#tool:get_time` dan ejen memasukkan output alat ke dalam konteks sebelum penjanaan.

### 4. Aliran Kerja Teratur (6 minit)

Cipta `samples/05-agents/orchestrator.py`:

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

### 5. Projek Permulaan: Lanjutkan `05-agent-architecture` (7 minit)

Tambah:
1. Lapisan memori kekal (cth., penambahan perbualan dalam format JSON Lines)
2. Rubrik penilaian ringkas: ketepatan fakta / kejelasan / pemegang tempat gaya
3. Antara muka hadapan Chainlit pilihan (dua tab: perbualan & jejak)
4. Mesin keadaan gaya LangGraph pilihan (jika menambah kebergantungan) untuk keputusan percabangan

## Senarai Semak Pengesahan

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Jangkakan output saluran paip berstruktur dengan nota suntikan alat.

## Gambaran Keseluruhan Strategi Memori

| Lapisan | Tujuan | Contoh |
|-------|---------|---------|
| Jangka pendek | Kesinambungan dialog | N mesej terakhir |
| Episodik | Imbas kembali sesi | JSON bagi setiap sesi |
| Semantik | Pengambilan semula jangka panjang | Gedung vektor bagi ringkasan |
| Pad lakaran | Langkah penaakulan | Rantaian pemikiran sebaris (peribadi) |

## Cangkuk Penilaian (Konseptual)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Penyelesaian Masalah

| Isu | Punca | Penyelesaian |
|-------|------|------------|
| Jawapan berulang-ulang | Tetingkap konteks terlalu besar/kecil | Laraskan parameter tetingkap memori |
| Alat tidak dipanggil | Sintaks salah | Gunakan `#tool:tool_name` format |
| Pengaturan perlahan | Berbilang model yang dimulakan dari keadaan sejuk | Jalankan prompt pemanasan awal |

## Rujukan

- SDK Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (konsep pilihan): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Tempoh Sesi**: 30 minit  
**Tahap Kesukaran**: Lanjutan

## Contoh Senario & Pemetaan Bengkel

| Skrip Bengkel | Senario | Objektif | Contoh Prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot penyelidikan pengetahuan yang menghasilkan ringkasan mesra eksekutif | Saluran paip dua ejen (penyelidikan → penggilapan editorial) dengan model berbeza sebagai pilihan | Terangkan sebab inferens pada peranti penting untuk pematuhan. |
| (Lanjutan) `tools.py` konsep | Tambah alat anggaran masa dan token | Tunjukkan corak pemanggilan alat yang ringan | #alat:get_time |

### Naratif Senario
Pasukan dokumentasi pematuhan memerlukan taklimat dalaman pantas yang bersumberkan pengetahuan setempat tanpa menghantar draf kepada perkhidmatan awan. Ejen penyelidik mengumpulkan butiran fakta yang ringkas; ejen penyunting menulis semula agar lebih jelas untuk pihak eksekutif. Alias model yang berbeza boleh ditetapkan untuk mengoptimumkan kependaman (SLM pantas) berbanding penghalusan gaya (model yang lebih besar hanya apabila diperlukan).

### Contoh Persekitaran Berbilang Model
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Struktur Jejak (Pilihan)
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

Kekalkan setiap langkah dalam fail JSONL untuk pemarkahan rubrik kemudian.

### Penambahbaikan Pilihan

| Tema | Penambahbaikan | Manfaat | Rangka Pelaksanaan |
|-------|------------|---------|-----------------------|
| Peranan Berbilang Model | Model berbeza bagi setiap ejen (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Pengkhususan & kelajuan | Pilih alias pemboleh ubah persekitaran, panggil `chat_once` dengan alias mengikut peranan |
| Jejak Berstruktur | Jejak JSON bagi setiap tindakan(alat, input, kependaman, token) | Penyahpepijatan & penilaian | Tambahkan kamus pada senarai; tulis `.jsonl` pada penghujungnya |
| Pengekalan Memori | Konteks dialog yang boleh dimuatkan semula | Kesinambungan sesi | Buang `Agent.memory` ke `sessions/<ts>.json` |
| Pendaftaran Alat | Penemuan alat dinamik | Kebolehlanjutan | Kekalkan `TOOLS` kamus & periksa nama secara introspektif/penerangan |
| Percubaan Semula & Jeda | Rantaian panjang yang teguh | Kurangkan kegagalan sementara | Balut `act` dengan try/except + jeda eksponen |
| Pemarkahan Rubrik | Label kualitatif automatik | Jejaki penambahbaikan | Peringkat kedua yang meminta model: "Nilai kejelasan 1–5" |
| Memori Vektor | Imbas kembali semantik | Konteks jangka panjang yang kaya | Benamkan ringkasan, dapatkan semula top-k ke dalam mesej sistem |
| Balasan Penstriman | Respons yang dirasakan lebih pantas | Penambahbaikan UX | Gunakan penstriman apabila tersedia dan keluarkan token separa |
| Ujian Deterministik | Kawalan regresi | CI stabil | Jalankan dengan `temperature=0`, benih prompt tetap |
| Percabangan Selari | Penerokaan lebih pantas | Daya pemprosesan | Gunakan `concurrent.futures` untuk langkah ejen yang bebas |

#### Contoh Rekod Jejak

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prompt Penilaian Ringkas

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Kekalkan (`answer`, `rating`) pasangan untuk membina graf kualiti sejarah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->