# Sesja 5: Szybkie tworzenie agentów AI za pomocą Foundry Local

## Streszczenie

Zaprojektuj i zorkiestruj wielorole agentów AI, wykorzystując środowisko uruchomieniowe Foundry Local o niskich opóźnieniach i chroniące prywatność. Zdefiniujesz role agentów, strategie pamięci, wzorce wywoływania narzędzi i grafy wykonania. Podczas sesji poznasz wzorce szkieletowe, które możesz rozbudować za pomocą Chainlit lub LangGraph. Projekt startowy rozszerza istniejący przykład architektury agentów o trwałe przechowywanie pamięci i mechanizmy ewaluacji.

## Cele szkoleniowe

- **Zdefiniuj role**: Prompty systemowe i granice możliwości
- **Zaimplementuj pamięć**: Krótkoterminowa (konwersacja), długoterminowa (wektorowa / plikowa), tymczasowe notatniki robocze
- **Przygotuj szkielet przepływów pracy**: Sekwencyjne, rozgałęzione i równoległe kroki agentów
- **Zintegruj narzędzia**: Lekki wzorzec wywoływania narzędzi funkcyjnych
- **Oceń**: Podstawowe śledzenie i ocena wyników według rubryki

## Wymagania wstępne

- Ukończone sesje 1–4
- Python z `foundry-local-sdk`, `openai`, opcjonalnie `chainlit`
- Uruchomione modele lokalne (co najmniej `qwen3-0.6b`)

### Fragment konfiguracji środowiska wieloplatformowego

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

Jeśli agenci uruchamiani w systemie macOS łączą się ze zdalną usługą hostowaną w systemie Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Przebieg demonstracji (30 min)

### 1. Definiowanie ról agentów i pamięci (7 min)

Utwórz `samples/05-agents/agents_core.py`:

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

### 2. Wzorzec tworzenia szkieletu za pomocą CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Dodawanie wywoływania narzędzi (7 min)

Rozszerz za pomocą `samples/05-agents/tools.py`:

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

Zmodyfikuj `agents_core.py` aby umożliwić prostą składnię narzędzi: użytkownik wpisuje `#tool:get_time` a agent przed wygenerowaniem odpowiedzi dodaje wynik działania narzędzia do kontekstu.

### 4. Orkiestracja przepływu pracy (6 min)

Utwórz `samples/05-agents/orchestrator.py`:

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

### 5. Projekt startowy: Rozszerzenie `05-agent-architecture` (7 min)

Dodaj:
1. Warstwę trwałej pamięci (np. dopisywanie konwersacji w formacie JSON Lines)
2. Prostą rubrykę ewaluacyjną: zgodność z faktami / jasność / pola zastępcze stylu
3. Opcjonalny interfejs Chainlit (dwie karty: konwersacja i ślady)
4. Opcjonalna maszyna stanów w stylu LangGraph (jeśli dodajesz zależność) na potrzeby decyzji o rozgałęzieniu

## Lista kontrolna walidacji

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Oczekiwany wynik to ustrukturyzowane dane wyjściowe potoku z adnotacją o wstrzyknięciu narzędzia.

## Przegląd strategii pamięci

| Warstwa | Cel | Przykład |
|-------|---------|---------|
| Krótkoterminowa | Ciągłość dialogu | Ostatnie N wiadomości |
| Epizodyczna | Przywoływanie sesji | JSON dla każdej sesji |
| Semantyczna | Długoterminowe wyszukiwanie | Wektorowa baza podsumowań |
| Notatnik roboczy | Kroki rozumowania | Wbudowany łańcuch myśli (prywatny) |

## Mechanizmy ewaluacji (Koncepcyjnie)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Rozwiązywanie problemów

| Problem | Przyczyna | Rozwiązanie |
|-------|------|------------|
| Powtarzające się odpowiedzi | Zbyt duże okno kontekstu/małe | Dostosuj parametr okna pamięci |
| Narzędzie nie zostało wywołane | Nieprawidłowa składnia | Użyj formatu `#tool:tool_name` format |
| Powolna orkiestracja | Wiele nieocieplonych modeli | Wstępne rozgrzewanie promptami |

## Materiały referencyjne

- SDK Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (koncepcja opcjonalna): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Czas trwania sesji**: 30 min  
**Poziom trudności**: Zaawansowany

## Przykładowy scenariusz i mapowanie warsztatów

| Scenariusz warsztatów | Scenariusz | Cel | Przykładowy prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot do wyszukiwania informacji, tworzący podsumowania przyjazne dla kadry kierowniczej | Potok złożony z dwóch agentów (wyszukiwanie → redakcja) z opcjonalnym wykorzystaniem różnych modeli | Wyjaśnij, dlaczego wnioskowanie na brzegu sieci ma znaczenie dla zgodności z przepisami. |
| (Rozszerzony) `tools.py` koncept | Dodaj narzędzia do szacowania czasu i liczby tokenów | Zademonstruj lekki wzorzec wywoływania narzędzi | #narzędzie:get_time |

### Opis scenariusza
Zespół ds. dokumentacji zgodności potrzebuje szybko przygotowywanych wewnętrznych materiałów, opartych na lokalnej wiedzy, bez wysyłania wersji roboczych do usług chmurowych. Agent badawczy zbiera zwięzłe, zgodne z faktami informacje w punktach; agent redakcyjny przeredagowuje je, dbając o klarowność dla kadry kierowniczej. Można przypisać różne aliasy modeli, aby zoptymalizować opóźnienia (szybki SLM) w porównaniu z dopracowaniem stylistycznym (większy model tylko w razie potrzeby).

### Przykładowe środowisko z wieloma modelami
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Struktura śladu (Opcjonalnie)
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

Zapisuj każdy krok w pliku JSONL, aby później ocenić go według rubryki.

### Opcjonalne ulepszenia

| Obszar | Ulepszenie | Korzyść | Zarys implementacji |
|-------|------------|---------|-----------------------|
| Role wielu modeli | Różne modele dla poszczególnych agentów (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Specjalizacja i szybkość | Wybierz alias w zmiennych środowiskowych, wywołaj `chat_once` z aliasem przypisanym do danej roli |
| Ustrukturyzowane ślady | Ślad JSON każdego działania(narzędzie, dane wejściowe, opóźnienie, tokeny) | Debugowanie i ewaluacja | Dodaj słownik do listy; zapisz `.jsonl` na końcu |
| Trwałe przechowywanie pamięci | Kontekst dialogu możliwy do ponownego wczytania | Ciągłość sesji | Zrzuć `Agent.memory` do `sessions/<ts>.json` |
| Rejestr narzędzi | Dynamiczne wykrywanie narzędzi | Możliwość rozbudowy | Utrzymuj `TOOLS` słownik i pobieraj nazwy przez introspekcję/opis |
| Ponawianie prób i wycofywanie | Odporne długie łańcuchy | Ograniczenie przejściowych błędów | Owiń `act` w try/except i wykładnicze zwiększanie opóźnienia |
| Ocena według rubryki | Automatyczne etykiety jakościowe | Śledzenie postępów | Drugi przebieg z promptem dla modelu: „Oceń jasność w skali 1–5” |
| Pamięć wektorowa | Wyszukiwanie semantyczne | Bogaty kontekst długoterminowy | Osadzaj podsumowania, pobieraj top-k do wiadomości systemowej |
| Odpowiedzi strumieniowe | Szybsza odpowiedź w odczuciu użytkownika | Ulepszenie UX | Użyj przesyłania strumieniowego, gdy będzie dostępne, i wysyłaj tokeny częściowe |
| Testy deterministyczne | Kontrola regresji | Stabilne CI | Uruchom z `temperature=0`, ustalonymi ziarnami promptów |
| Rozgałęzienia równoległe | Szybsze eksplorowanie | Przepustowość | Użyj `concurrent.futures` dla niezależnych kroków agentów |

#### Przykładowy rekord śladu

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prosty prompt ewaluacyjny

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Zapisuj (`answer`, `rating`) pary, aby utworzyć historyczny wykres jakości.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->