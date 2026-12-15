# Sessão 5: Crie rapidamente agentes com IA com o Foundry Local

## Resumo

Conceba e orquestre agentes de IA com várias funções, utilizando o runtime de baixa latência e que preserva a privacidade do Foundry Local. Defina funções dos agentes, estratégias de memória, padrões de invocação de ferramentas e grafos de execução. A sessão apresenta padrões de estruturação que pode expandir com Chainlit ou LangGraph. O projeto inicial expande o exemplo de arquitetura de agentes existente, acrescentando persistência de memória e mecanismos de avaliação.

## Objetivos de aprendizagem

- **Definir funções**: Prompts de sistema e limites de capacidades
- **Implementar memória**: Curto prazo (da conversa), longo prazo (vetorial / em ficheiro), blocos de notas temporários
- **Estruturar fluxos de trabalho**: Etapas sequenciais, ramificadas e paralelas dos agentes
- **Integrar ferramentas**: Padrão leve de chamada de funções como ferramentas
- **Avaliar**: Pontuação básica de resultados com rastreio e critérios de avaliação

## Pré-requisitos

- Sessões 1–4 concluídas
- Python com `foundry-local-sdk`, `openai`, opcionalmente `chainlit`
- Modelos locais em execução (pelo menos `qwen3-0.6b`)

### Excerto de ambiente multiplataforma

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

Se estiver a executar agentes a partir do macOS, ligados a um serviço anfitrião remoto do Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Fluxo da demonstração (30 min)

### 1. Definir funções dos agentes e memória (7 min)

Criar `samples/05-agents/agents_core.py`:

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

### 2. Padrão de estruturação da CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Adicionar invocação de ferramentas (7 min)

Expandir com `samples/05-agents/tools.py`:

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

Modificar `agents_core.py` para permitir uma sintaxe simples de ferramentas: o utilizador escreve `#tool:get_time` e o agente expande o resultado da ferramenta para o contexto antes da geração.

### 4. Fluxo de trabalho orquestrado (6 min)

Criar `samples/05-agents/orchestrator.py`:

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

### 5. Projeto inicial: Expandir `05-agent-architecture` (7 min)

Adicionar:
1. Camada de memória persistente (por exemplo, acrescentar conversas a um ficheiro JSON Lines)
2. Critérios simples de avaliação: exatidão factual / clareza / marcadores de posição para o estilo
3. Interface Chainlit opcional (dois separadores: conversa e rastreios)
4. Máquina de estados ao estilo LangGraph opcional (se adicionar uma dependência) para decisões de ramificação

## Lista de verificação da validação

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Espera-se um resultado estruturado do pipeline com uma nota sobre a injeção da ferramenta.

## Descrição geral das estratégias de memória

| Camada | Finalidade | Exemplo |
|-------|---------|---------|
| Curto prazo | Continuidade do diálogo | Últimas N mensagens |
| Episódica | Recordação da sessão | JSON por sessão |
| Semântica | Recuperação a longo prazo | Arquivo vetorial de resumos |
| Bloco de notas | Etapas de raciocínio | Cadeia de pensamento em linha (privada) |

## Mecanismos de avaliação (Conceptual)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Resolução de problemas

| Problema | Causa | Solução |
|-------|------|------------|
| Respostas repetitivas | Janela de contexto demasiado grande/pequena | Ajustar o parâmetro da janela de memória |
| Ferramenta não invocada | Sintaxe incorreta | Utilizar o formato `#tool:tool_name` format |
| Orquestração lenta | Vários modelos com arranque a frio | Executar prompts de aquecimento previamente |

## Referências

- SDK do Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (conceito opcional): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Duração da sessão**: 30 min  
**Dificuldade**: Avançada

## Cenário de exemplo e correspondência com o workshop

| Guião do workshop | Cenário | Objetivo | Prompt de exemplo |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot de investigação de conhecimento que produz resumos adequados a executivos | Pipeline de dois agentes (investigação → revisão editorial) com modelos distintos opcionais | Explique por que motivo a inferência na periferia é importante para a conformidade. |
| (Expandido) `tools.py` conceito | Adicionar ferramentas de estimativa de tempo e tokens | Demonstrar um padrão leve de invocação de ferramentas | #ferramenta:get_time |

### Narrativa do cenário
A equipa de documentação de conformidade precisa de resumos internos rápidos, baseados em conhecimento local, sem enviar rascunhos para serviços na nuvem. Um agente investigador reúne tópicos factuais concisos; um agente editor reescreve-os com clareza para executivos. Podem ser atribuídos aliases de modelo distintos para otimizar a latência (SLM rápido) em vez de aperfeiçoamento estilístico (modelo maior apenas quando necessário).

### Exemplo de ambiente multimodelo
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Estrutura do rastreio (Opcional)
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

Persistir cada etapa num ficheiro JSONL para posterior avaliação segundo os critérios definidos.

### Melhorias opcionais

| Tema | Melhoria | Benefício | Esboço da implementação |
|-------|------------|---------|-----------------------|
| Funções multimodelo | Modelos distintos por agente (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Especialização e rapidez | Selecionar variáveis de ambiente de alias, chamar `chat_once` com um alias por função |
| Rastreios estruturados | Rastreio JSON de cada ação(ferramenta, entrada, latência, tokens) | Depuração e avaliação | Acrescentar o dicionário a uma lista; escrever `.jsonl` no final |
| Persistência da memória | Contexto de diálogo recarregável | Continuidade da sessão | Despejar `Agent.memory` para `sessions/<ts>.json` |
| Registo de ferramentas | Descoberta dinâmica de ferramentas | Extensibilidade | Manter `TOOLS` dicionário e inspecionar nomes/descrições |
| Repetição e espera progressiva | Cadeias longas robustas | Reduzir falhas transitórias | Envolver `act` com try/except e espera exponencial |
| Pontuação segundo critérios | Etiquetas qualitativas automatizadas | Acompanhar melhorias | Segunda passagem que pede ao modelo: «Avalie a clareza de 1 a 5» |
| Memória vetorial | Recordação semântica | Contexto rico a longo prazo | Incorporar resumos e recuperar os k principais para a mensagem de sistema |
| Respostas em fluxo contínuo | Resposta aparentemente mais rápida | Melhoria da experiência do utilizador | Utilizar o fluxo contínuo quando estiver disponível e apresentar os tokens parciais |
| Testes determinísticos | Controlo de regressões | CI estável | Executar com `temperature=0`, sementes de prompt fixas |
| Ramificação paralela | Exploração mais rápida | Débito de processamento | Utilizar `concurrent.futures` para etapas independentes dos agentes |

#### Exemplo de registo de rastreio

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prompt de avaliação simples

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Persistir (`answer`, `rating`) pares para criar um gráfico histórico de qualidade.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->