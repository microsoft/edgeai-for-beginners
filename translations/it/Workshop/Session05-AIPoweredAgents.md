# Sessione 5: crea rapidamente agenti basati sull’IA con Foundry Local

## Panoramica

Progetta e orchestra agenti IA con ruoli diversi sfruttando il runtime a bassa latenza e con tutela della privacy di Foundry Local. Definirai i ruoli degli agenti, le strategie di memoria, i modelli di invocazione degli strumenti e i grafi di esecuzione. La sessione introduce modelli di scaffolding che potrai estendere con Chainlit o LangGraph. Il progetto iniziale estende l’esempio di architettura degli agenti esistente, aggiungendo la persistenza della memoria e hook di valutazione.

## Obiettivi di apprendimento

- **Definire i ruoli**: Prompt di sistema e limiti delle capacità
- **Implementare la memoria**: A breve termine (conversazione), a lungo termine (vettoriale / file), blocchi temporanei di appunti
- **Creare workflow**: Passaggi sequenziali, ramificati e paralleli degli agenti
- **Integrare strumenti**: Modello leggero di chiamata degli strumenti tramite funzioni
- **Valutare**: Traccia di base e valutazione dei risultati basata su rubriche

## Prerequisiti

- Sessioni 1–4 completate
- Python con `foundry-local-sdk`, `openai`, facoltativo `chainlit`
- Modelli locali in esecuzione (almeno `qwen3-0.6b`)

### Frammento di ambiente multipiattaforma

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

Se esegui gli agenti da macOS connettendoti a un servizio host Windows remoto:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Flusso della demo (30 min)

### 1. Definire ruoli e memoria degli agenti (7 min)

Crea `samples/05-agents/agents_core.py`:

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

### 2. Modello di scaffolding CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Aggiungere l’invocazione degli strumenti (7 min)

Estendi con `samples/05-agents/tools.py`:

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

Modifica `agents_core.py` per consentire una sintassi semplice per gli strumenti: l’utente scrive `#tool:get_time` e l’agente inserisce l’output dello strumento nel contesto prima della generazione.

### 4. Workflow orchestrato (6 min)

Crea `samples/05-agents/orchestrator.py`:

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

### 5. Progetto iniziale: estendere `05-agent-architecture` (7 min)

Aggiungi:
1. Livello di memoria persistente (ad es., aggiunta delle conversazioni in formato JSON Lines)
2. Rubrica di valutazione semplice: accuratezza fattuale / chiarezza / segnaposto per lo stile
3. Interfaccia front-end Chainlit facoltativa (due schede: conversazione e tracce)
4. Macchina a stati in stile LangGraph, facoltativa (se si aggiunge una dipendenza) per le decisioni di ramificazione

## Elenco di controllo della convalida

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

È previsto un output strutturato della pipeline con una nota sull’iniezione dello strumento.

## Panoramica delle strategie di memoria

| Livello | Scopo | Esempio |
|-------|---------|---------|
| A breve termine | Continuità del dialogo | Ultimi N messaggi |
| Episodica | Richiamo della sessione | JSON per sessione |
| Semantica | Recupero a lungo termine | Archivio vettoriale di riepiloghi |
| Blocco appunti | Passaggi di ragionamento | Catena di pensiero inline (privato) |

## Hook di valutazione (Concettuale)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Risoluzione dei problemi

| Problema | Causa | Soluzione |
|-------|------|------------|
| Risposte ripetitive | Finestra di contesto troppo grande/piccola | Regola il parametro della finestra di memoria |
| Strumento non invocato | Sintassi errata | Usa il formato `#tool:tool_name` corretto |
| Orchestrazione lenta | Più modelli non inizializzati | Esegui prompt di riscaldamento in anticipo |

## Riferimenti

- SDK Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (concetto facoltativo): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Durata della sessione**: 30 min  
**Difficoltà**: Avanzata

## Scenario di esempio e mappatura del workshop

| Copione del workshop | Scenario | Obiettivo | Prompt di esempio |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot di ricerca della conoscenza che produce riepiloghi adatti ai dirigenti | Pipeline con due agenti (ricerca → revisione editoriale) con modelli distinti facoltativi | Spiega perché l’inferenza edge è importante per la conformità. |
| (Esteso) `tools.py` concetto | Aggiungi strumenti per stimare tempo e token | Mostra il modello leggero di invocazione degli strumenti | #strumento:get_time |

### Narrazione dello scenario
Il team di documentazione sulla conformità ha bisogno di brevi informative interne, preparate rapidamente e basate su conoscenze locali, senza inviare bozze ai servizi cloud. Un agente ricercatore raccoglie brevi punti fattuali; un agente editor riscrive il testo per renderlo chiaro ai dirigenti. È possibile assegnare alias di modelli distinti per ottimizzare la latenza (SLM veloce) rispetto alla revisione stilistica (modello più grande solo quando serve).

### Esempio di ambiente multimodello
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Struttura della traccia (Facoltativo)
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

Salva ogni passaggio in un file JSONL per valutarlo successivamente con una rubrica.

### Miglioramenti facoltativi

| Tema | Miglioramento | Vantaggio | Schema di implementazione |
|-------|------------|---------|-----------------------|
| Ruoli multimodello | Modelli distinti per ogni agente (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specializzazione e velocità | Seleziona gli alias dalle variabili d’ambiente, chiama `chat_once` con un alias per ogni ruolo |
| Tracce strutturate | Traccia JSON di ogni azione(strumento, input, latenza, token) | Debug e valutazione | Aggiungi il dizionario a un elenco; scrivi `.jsonl` alla fine |
| Persistenza della memoria | Contesto di dialogo ricaricabile | Continuità della sessione | Scarica `Agent.memory` in `sessions/<ts>.json` |
| Registro degli strumenti | Individuazione dinamica degli strumenti | Estensibilità | Mantieni `TOOLS` un dizionario e ispeziona i nomi/descr |
| Nuovo tentativo e backoff | Catene lunghe più robuste | Riduzione degli errori transitori | Avvolgi `act` con try/except e backoff esponenziale |
| Valutazione con rubrica | Etichette qualitative automatizzate | Monitora i miglioramenti | Prompt di un modello in un passaggio secondario: «Valuta la chiarezza da 1 a 5» |
| Memoria vettoriale | Richiamo semantico | Contesto ricco a lungo termine | Incorpora i riepiloghi e recupera i top-k nel messaggio di sistema |
| Risposte in streaming | Risposta percepita più rapida | Miglioramento dell’esperienza utente | Usa lo streaming quando disponibile e invia i token parziali |
| Test deterministici | Controllo delle regressioni | CI stabile | Esegui con `temperature=0`, seed di prompt fissi |
| Ramificazione parallela | Esplorazione più rapida | Throughput | Usa `concurrent.futures` per passaggi indipendenti degli agenti |

#### Esempio di record di traccia

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prompt di valutazione semplice

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Salva le coppie (`answer`, `rating`) per creare un grafico storico della qualità.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->