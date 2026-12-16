# Sesiunea 5: Creați rapid agenți cu inteligență artificială folosind Foundry Local

## Rezumat

Proiectați și orchestrați agenți IA cu roluri multiple, folosind mediul de execuție Foundry Local, cu latență redusă și protejarea confidențialității. Veți defini rolurile agenților, strategiile de memorie, tiparele de invocare a instrumentelor și grafurile de execuție. Sesiunea prezintă tipare de structurare pe care le puteți extinde cu Chainlit sau LangGraph. Proiectul de pornire extinde exemplul existent de arhitectură a agenților pentru a adăuga persistența memoriei și puncte de extensie pentru evaluare.

## Obiective de învățare

- **Definirea rolurilor**: Instrucțiuni de sistem și limite de capabilitate
- **Implementarea memoriei**: Pe termen scurt (conversație), pe termen lung (vectorial / fișier), blocnotesuri temporare
- **Structurarea fluxurilor de lucru**: Pași secvențiali, ramificați și paraleli ai agenților
- **Integrarea instrumentelor**: Tipar simplu de apelare a instrumentelor prin funcții
- **Evaluare**: Urmărire de bază și evaluarea rezultatelor pe baza unei grile

## Cerințe preliminare

- Sesiunile 1–4 parcurse
- Python cu `foundry-local-sdk`, `openai`, opțional `chainlit`
- Modele locale în execuție (cel puțin `qwen3-0.6b`)

### Fragment de configurare multiplatformă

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

Dacă rulați agenți din macOS către un serviciu gazdă Windows la distanță:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Fluxul demonstrației (30 min)

### 1. Definirea rolurilor agenților și a memoriei (7 min)

Creați `samples/05-agents/agents_core.py`:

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

### 2. Tipar de structurare prin CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Adăugarea invocării instrumentelor (7 min)

Extindeți cu `samples/05-agents/tools.py`:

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

Modificați `agents_core.py` pentru a permite o sintaxă simplă a instrumentelor: utilizatorul scrie `#tool:get_time` iar agentul adaugă rezultatul instrumentului în context înainte de generare.

### 4. Flux de lucru orchestrat (6 min)

Creați `samples/05-agents/orchestrator.py`:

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

### 5. Proiect de pornire: extinderea `05-agent-architecture` (7 min)

Adăugați:
1. Strat de memorie persistentă (de ex., adăugarea conversațiilor în format JSON Lines)
2. Grilă simplă de evaluare: acuratețe factuală / claritate / substituenți de stil
3. Interfață Chainlit opțională (două file: conversație și urmăriri)
4. Mașină de stări în stil LangGraph, opțională (dacă adăugați o dependență) pentru decizii de ramificare

## Listă de verificare a validării

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Așteptați-vă la un rezultat de flux structurat, cu o notă despre inserarea instrumentelor.

## Prezentare generală a strategiilor de memorie

| Strat | Scop | Exemplu |
|-------|---------|---------|
| Pe termen scurt | Continuitatea dialogului | Ultimele N mesaje |
| Episodică | Reamintirea sesiunii | JSON pentru fiecare sesiune |
| Semantică | Regăsire pe termen lung | Magazin vectorial cu rezumate |
| Blocnotes | Pași de raționament | Lanț de gândire în linie (privat) |

## Puncte de extensie pentru evaluare (Conceptual)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Depanare

| Problemă | Cauză | Soluție |
|-------|------|------------|
| Răspunsuri repetitive | Fereastra de context este prea mare/mică | Ajustați parametrul ferestrei de memorie |
| Instrumentul nu a fost invocat | Sintaxă greșită | Folosiți `#tool:tool_name` formatul |
| Orchestrare lentă | Mai multe modele pornite la rece | Rulați în prealabil solicitări de încălzire |

## Referințe

- SDK Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (concept opțional): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Durata sesiunii**: 30 min  
**Dificultate**: Avansat

## Scenariu demonstrativ și corespondența cu atelierul

| Scenariul atelierului | Scenariu | Obiectiv | Exemplu de solicitare |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot de cercetare a cunoștințelor, care produce rezumate potrivite pentru directori | Flux cu doi agenți (cercetare → rafinare editorială) cu modele distincte opționale | Explicați de ce contează inferența la margine pentru conformitate. |
| (Extins) `tools.py` concept | Adăugați instrumente pentru estimarea timpului și a numărului de tokenuri | Demonstrați tiparul simplu de invocare a instrumentelor | #instrument:get_time |

### Descrierea scenariului
Echipa de documentație privind conformitatea are nevoie de rezumate interne rapide, bazate pe cunoștințe locale, fără a trimite ciornele către servicii cloud. Un agent de cercetare adună puncte concise și factuale; un agent editor le reformulează pentru claritate adresată directorilor. Se pot atribui aliasuri distincte modelelor pentru a optimiza latența (SLM rapid) față de rafinarea stilistică (un model mai mare doar când este necesar).

### Exemplu de mediu cu mai multe modele
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Structura urmăririi (Opțional)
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

Salvați fiecare pas într-un fișier JSONL pentru evaluarea ulterioară pe baza grilei.

### Îmbunătățiri opționale

| Temă | Îmbunătățire | Beneficiu | Schiță de implementare |
|-------|------------|---------|-----------------------|
| Roluri cu mai multe modele | Modele distincte pentru fiecare agent (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specializare și viteză | Selectați aliasul din variabilele de mediu, apelați `chat_once` cu aliasul corespunzător rolului |
| Urmăriri structurate | Urmărire JSON pentru fiecare acțiune(instrument, intrare, latență, tokenuri) | Depanare și evaluare | Adăugați dicționarul într-o listă; scrieți `.jsonl` la final |
| Persistența memoriei | Context de dialog reîncărcabil | Continuitatea sesiunii | Salvați `Agent.memory` în `sessions/<ts>.json` |
| Registru de instrumente | Descoperirea dinamică a instrumentelor | Extensibilitate | Mențineți `TOOLS` dicționarul și inspectați numele/descriere |
| Reîncercări și pauze progresive | Lanțuri lungi robuste | Reducerea erorilor tranzitorii | Încadrați `act` cu try/except + pauză exponențială |
| Evaluare pe baza grilei | Etichete calitative automatizate | Urmărirea îmbunătățirilor | Solicitarea unui model într-o a doua etapă: „Evaluați claritatea de la 1 la 5” |
| Memorie vectorială | Reamintire semantică | Context bogat pe termen lung | Încorporați rezumatele și preluați primele k rezultate în mesajul de sistem |
| Răspunsuri în flux | Răspuns perceput mai rapid | Îmbunătățirea experienței utilizatorului | Folosiți fluxul de date când devine disponibil și transmiteți tokenurile parțiale |
| Teste deterministe | Controlul regresiilor | CI stabilă | Rulați cu `temperature=0`, semințe fixe pentru solicitări |
| Ramificare paralelă | Explorare mai rapidă | Debit | Folosiți `concurrent.futures` pentru pașii independenți ai agenților |

#### Exemplu de înregistrare a urmăririi

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Solicitare simplă de evaluare

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Salvați (`answer`, `rating`) perechi pentru a construi un grafic istoric al calității.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->