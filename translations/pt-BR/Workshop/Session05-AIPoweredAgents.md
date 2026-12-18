# Sessão 5: Crie agentes com IA rapidamente usando o Foundry Local

## Resumo

Projete e orquestre agentes de IA com várias funções, aproveitando o runtime de baixa latência e que preserva a privacidade do Foundry Local. Você definirá funções de agentes, estratégias de memória, padrões de chamada de ferramentas e grafos de execução. A sessão apresenta padrões de estruturação que você pode ampliar com Chainlit ou LangGraph. O projeto inicial amplia o exemplo de arquitetura de agentes existente para adicionar persistência de memória e ganchos de avaliação.

## Objetivos de aprendizagem

- **Definir funções**: Prompts de sistema e limites de capacidade
- **Implementar memória**: Curto prazo (conversa), longo prazo (vetor / arquivo), áreas de rascunho efêmeras
- **Estruturar fluxos de trabalho**: Etapas sequenciais, ramificadas e paralelas de agentes
- **Integrar ferramentas**: Padrão leve de chamada de ferramentas por função
- **Avaliar**: Rastreamento básico e pontuação de resultados baseada em rubrica

## Pré-requisitos

- Sessões 1–4 concluídas
- Python com `foundry-local-sdk`, `openai`, opcional `chainlit`
- Modelos locais em execução (pelo menos `qwen3-0.6b`)

### Trecho de ambiente multiplataforma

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

Se estiver executando agentes no macOS em um serviço remoto de host Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Fluxo da demonstração (30 min)

### 1. Definir funções e memória dos agentes (7 min)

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

### 2. Padrão de estruturação de CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Adicionar chamada de ferramentas (7 min)

Ampliar com `samples/05-agents/tools.py`:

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

Modifique `agents_core.py` para permitir uma sintaxe simples de ferramenta: o usuário escreve `#tool:get_time` e o agente expande a saída da ferramenta no contexto antes da geração.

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

### 5. Projeto inicial: ampliar `05-agent-architecture` (7 min)

Adicionar:
1. Camada de memória persistente (por exemplo, anexar conversas em linhas JSON)
2. Rubrica simples de avaliação: factualidade / clareza / marcadores de estilo
3. Interface opcional com Chainlit (duas abas: conversa e rastreamentos)
4. Máquina de estados no estilo LangGraph, opcional (se adicionar uma dependência) para decisões de ramificação

## Lista de verificação de validação

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Espere uma saída de pipeline estruturada com uma observação sobre a injeção de ferramentas.

## Visão geral das estratégias de memória

| Camada | Finalidade | Exemplo |
|-------|---------|---------|
| Curto prazo | Continuidade do diálogo | Últimas N mensagens |
| Episódica | Recuperação da sessão | JSON por sessão |
| Semântica | Recuperação de longo prazo | Armazenamento vetorial de resumos |
| Área de rascunho | Etapas de raciocínio | Cadeia de pensamento em linha (privada) |

## Ganchos de avaliação (Conceitual)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Solução de problemas

| Problema | Causa | Solução |
|-------|------|------------|
| Respostas repetitivas | Janela de contexto grande demais/pequena | Ajuste o parâmetro da janela de memória |
| Ferramenta não invocada | Sintaxe incorreta | Use o formato `#tool:tool_name` de |
| Orquestração lenta | Vários modelos frios | Prompts de aquecimento antes da execução |

## Referências

- SDK do Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (conceito opcional): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Duração da sessão**: 30 min  
**Dificuldade**: Avançada

## Cenário de exemplo e mapeamento da oficina

| Roteiro da oficina | Cenário | Objetivo | Prompt de exemplo |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot de pesquisa de conhecimento que produz resumos adequados para executivos | Pipeline com dois agentes (pesquisa → revisão editorial) com modelos distintos opcionais | Explique por que a inferência na borda é importante para a conformidade. |
| (Estendido) `tools.py` conceito | Adicionar ferramentas de estimativa de tempo e tokens | Demonstrar um padrão leve de chamada de ferramentas | #tool:get_time |

### Narrativa do cenário
A equipe de documentação de conformidade precisa de resumos internos rápidos, baseados no conhecimento local, sem enviar rascunhos para serviços de nuvem. Um agente pesquisador reúne tópicos factuais concisos; um agente editor os reescreve com clareza para executivos. É possível atribuir aliases de modelo distintos para otimizar a latência (SLM rápido) versus refinamento estilístico (modelo maior apenas quando necessário).

### Exemplo de ambiente multimodelo
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Estrutura de rastreamento (Opcional)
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

Persista cada etapa em um arquivo JSONL para pontuação posterior por rubrica.

### Melhorias opcionais

| Tema | Melhoria | Benefício | Esboço de implementação |
|-------|------------|---------|-----------------------|
| Funções multimodelo | Modelos distintos por agente (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Especialização e velocidade | Selecione variáveis de ambiente de alias; chame `chat_once` com alias por função |
| Rastreamentos estruturados | Rastreamento JSON de cada ação(ferramenta, entrada, latência, tokens) | Depuração e avaliação | Anexe o dicionário a uma lista; grave `.jsonl` ao final |
| Persistência de memória | Contexto de diálogo recarregável | Continuidade da sessão | Despeje `Agent.memory` em `sessions/<ts>.json` |
| Registro de ferramentas | Descoberta dinâmica de ferramentas | Extensibilidade | Mantenha um dicionário e inspecione os nomes `TOOLS` descrições/descrição |
| Nova tentativa e espera progressiva | Cadeias longas robustas | Reduzir falhas transitórias | Envolva `act` com try/except e espera progressiva exponencial |
| Pontuação por rubrica | Rótulos qualitativos automatizados | Acompanhar melhorias | Segunda etapa com prompt para o modelo: "Avalie a clareza de 1 a 5" |
| Memória vetorial | Recuperação semântica | Contexto rico de longo prazo | Incorpore resumos e recupere os top-k para a mensagem de sistema |
| Respostas em fluxo | Resposta percebida mais rápida | Melhoria da experiência do usuário | Use o fluxo assim que estiver disponível e envie tokens parciais |
| Testes determinísticos | Controle de regressões | CI estável | Execute com `temperature=0`, sementes de prompt fixas |
| Ramificação paralela | Exploração mais rápida | Vazão | Use `concurrent.futures` para etapas independentes de agentes |

#### Exemplo de registro de rastreamento

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prompt simples de avaliação

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Persista (`answer`, `rating`) pares para criar um gráfico histórico de qualidade.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->