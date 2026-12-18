# Sessão 6: Foundry Local – Modelos como ferramentas

## Resumo

Trate os modelos como ferramentas componíveis dentro de uma camada local de operação de IA. Esta sessão mostra como encadear várias chamadas especializadas a SLM/e LLM, encaminhar tarefas seletivamente e expor uma interface SDK unificada às aplicações. Vai criar um encaminhador de modelos leve e um planeador de tarefas, integrá-los num script de aplicação e delinear o percurso de escalabilidade para o Azure AI Foundry, para cargas de trabalho de produção.

## Objetivos de aprendizagem

- **Conceptualizar** os modelos como ferramentas atómicas com capacidades declaradas
- **Encaminhar** pedidos com base na intenção / pontuação heurística
- **Encadear** resultados em tarefas com várias etapas (decompor → resolver → refinar)
- **Integrar** uma API de cliente unificada para aplicações a jusante
- **Escalar** a conceção para a cloud (o mesmo contrato compatível com OpenAI)

## Pré-requisitos

- Sessões 1–5 concluídas
- Vários modelos locais em cache (por exemplo, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Excerto de ambiente multiplataforma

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

Remoto/acesso ao serviço da VM a partir do macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Fluxo da demonstração (30 min)

### 1. Declaração das capacidades das ferramentas (5 min)

Criar `samples/06-tools/models_catalog.py`:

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

### 2. Deteção e encaminhamento da intenção (8 min)

Criar `samples/06-tools/router.py`:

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

### 3. Encadeamento de tarefas com várias etapas (7 min)

Criar `samples/06-tools/pipeline.py`:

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

### 4. Projeto inicial: adaptar `06-models-as-tools` (5 min)

Melhorias:
- Adicionar suporte para tokens em fluxo (atualização progressiva da interface)
- Adicionar pontuação de confiança: sobreposição lexical ou grelha de avaliação do prompt
- Exportar JSON de rastreio (intenção → modelo → latência → utilização de tokens)
- Implementar reutilização da cache para subetapas repetidas

### 5. Percurso de escalabilidade para o Azure (5 min)

| Camada | Local (Foundry) | Cloud (Azure AI Foundry) | Estratégia de transição |
|-------|-----------------|--------------------------|---------------------|
| Encaminhamento | Python heurístico | Microsserviço duradouro | Conteinerizar e implementar a API |
| Modelos | SLM em cache | Implementações geridas | Mapear nomes locais para IDs de implementação |
| Observabilidade | Estatísticas da CLI/manual | Registo e métricas centralizados | Adicionar eventos de rastreio estruturados |
| Segurança | Apenas no anfitrião local | Autenticação do Azure / rede | Introduzir um cofre de chaves para segredos |
| Custo | Recursos do dispositivo | Faturação baseada no consumo | Adicionar limites de orçamento |

## Lista de verificação da validação

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Espere uma seleção de modelos baseada na intenção e um resultado final refinado.

## Resolução de problemas

| Problema | Causa | Solução |
|---------|-------|-----|
| Todas as tarefas encaminhadas para o mesmo modelo | Regras fracas | Enriquecer INTENT_RULES conjunto de regex |
| O pipeline falha a meio de uma etapa | Modelo não carregado | Executar `foundry run <model>` |
| Baixa coesão do resultado | Sem etapa de refinamento | Adicionar sumarização/etapa de validação |

## Referências

- SDK do Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Documentação do Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Padrões de qualidade de prompts: consulte a Sessão 2

---

**Duração da sessão**: 30 min  
**Dificuldade**: Especialista

## Cenário de exemplo e mapeamento do workshop

| Scripts do workshop / Notebooks | Cenário | Objetivo | Conjunto de dados / Origem do catálogo |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Assistente de programação que processa prompts com intenções variadas (refatorar, resumir, classificar) | Encaminhamento heurístico da intenção → alias do modelo com utilização de tokens | Em linha `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planeamento em várias etapas e refinamento para uma tarefa complexa de assistência à programação | Decomposição → execução especializada → etapa de refinamento por sumarização | O mesmo `CATALOG`; etapas derivadas do resultado do plano |

### Narrativa do cenário
Uma ferramenta de produtividade de engenharia recebe tarefas heterogéneas: refatorar código, resumir notas de arquitetura e classificar comentários. Para minimizar a latência e a utilização de recursos, um pequeno modelo de uso geral planeia e resume, um modelo especializado em código trata da refatoração e um modelo leve com capacidade de classificação rotula os comentários. O script do pipeline demonstra o encadeamento e o refinamento; o script do encaminhador isola o encaminhamento adaptativo de prompts individuais.

### Instantâneo do catálogo
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Prompts de teste de exemplo
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Extensão do rastreio (Opcional)
Adicionar linhas JSON de rastreio por etapa para `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heurística de escalada (Ideia)
Se o plano contiver palavras-chave como "optimize", "security" ou se o comprimento da etapa > for superior a 280 caracteres → escalar para um modelo maior (por exemplo, `gpt-oss-20b`) apenas para essa etapa.

### Melhorias opcionais

| Área | Melhoria | Valor | Sugestão |
|------|-------------|-------|------|
| Colocação em cache | Reutilizar o gestor e os objetos de cliente | Menor latência, menos sobrecarga | Utilizar `workshop_utils.get_client` |
| Métricas de utilização | Registar tokens e latência por etapa | Criação de perfis e otimização | Medir o tempo de cada chamada encaminhada; armazenar na lista de rastreio |
| Encaminhamento adaptativo | Confiança / com ponderação do custo | Melhor equilíbrio entre qualidade e custo | Adicionar pontuação: se o prompt tiver > N caracteres ou corresponder a uma regex do domínio → escalar para um modelo maior |
| Registo dinâmico de capacidades | Recarregar o catálogo em tempo real | Sem reiniciar nem voltar a implementar | Carregar `catalog.json` em tempo de execução; monitorizar a data/hora do ficheiro |
| Estratégia de contingência | Robustez perante falhas | Maior disponibilidade | Tentar o principal → em caso de exceção, recorrer ao alias de contingência |
| Pipeline em fluxo | Feedback imediato | Melhoria da experiência do utilizador | Transmitir cada etapa em fluxo e colocar em buffer a entrada do refinamento final |
| Embeddings vetoriais da intenção | Encaminhamento mais matizado | Maior precisão na deteção da intenção | Criar um embedding do prompt, agrupar e mapear o centróide → capacidade |
| Exportação do rastreio | Cadeia auditável | Conformidade/relatórios | Emitir linhas JSON: etapa, intenção, modelo, latency_ms, tokens |
| Simulação de custos | Estimativa antes da migração para a cloud | Planeamento orçamental | Atribuir um custo indicativo/por token para cada modelo e agregar por tarefa |
| Modo determinístico | Reprodutibilidade | Testes de desempenho consistentes | Ambiente: `temperature=0`, número fixo de etapas |

#### Exemplo de estrutura de rastreio

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Esquema de escalada adaptativa

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Recarga dinâmica do catálogo de modelos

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
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->