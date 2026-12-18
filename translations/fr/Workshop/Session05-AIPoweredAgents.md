# Session 5 : Créer rapidement des agents alimentés par l’IA avec Foundry Local

## Résumé

Concevez et orchestrez des agents IA aux rôles multiples en tirant parti de l’environnement d’exécution à faible latence et respectueux de la confidentialité de Foundry Local. Vous définirez les rôles des agents, les stratégies de mémoire, les modèles d’invocation d’outils et les graphes d’exécution. La session présente des modèles de structure que vous pouvez étendre avec Chainlit ou LangGraph. Le projet de démarrage étend l’exemple d’architecture d’agent existant pour ajouter la persistance de la mémoire et des points d’ancrage pour l’évaluation.

## Objectifs d’apprentissage

- **Définir les rôles**: Invites système et limites des capacités
- **Mettre en œuvre la mémoire**: À court terme (de conversation), à long terme (vectorielle / fichier), blocs-notes temporaires
- **Structurer les flux de travail**: Étapes d’agent séquentielles, avec embranchements et parallèles
- **Intégrer des outils**: Modèle léger d’appel de fonctions comme outils
- **Évaluer**: Suivi de base et notation des résultats selon une grille d’évaluation

## Prérequis

- Sessions 1 à 4 terminées
- Python avec `foundry-local-sdk`, `openai`, en option `chainlit`
- Modèles locaux en cours d’exécution (au moins `qwen3-0.6b`)

### Extrait d’environnement multiplateforme

Windows :
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS :
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Si vous exécutez des agents depuis macOS en utilisant un service hôte Windows distant :
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Déroulement de la démonstration (30 min)

### 1. Définir les rôles des agents et la mémoire (7 min)

Créer `samples/05-agents/agents_core.py`:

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

### 2. Modèle de structuration avec CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Ajouter l’invocation d’outils (7 min)

Étendre avec `samples/05-agents/tools.py`:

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

Modifier `agents_core.py` pour permettre une syntaxe simple d’outil : l’utilisateur écrit `#tool:get_time` et l’agent ajoute le résultat de l’outil au contexte avant la génération.

### 4. Flux de travail orchestré (6 min)

Créer `samples/05-agents/orchestrator.py`:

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

### 5. Projet de démarrage : étendre `05-agent-architecture` (7 min)

Ajouter :
1. Couche de mémoire persistante (par exemple, ajout des conversations au format JSON Lines)
2. Grille d’évaluation simple : exactitude factuelle / clarté / placeholders de style
3. Interface frontale Chainlit facultative (deux onglets : conversation et traces)
4. Machine à états de type LangGraph facultative (en cas d’ajout d’une dépendance) pour les décisions d’embranchement

## Liste de vérification

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Attendez-vous à obtenir la sortie d’un pipeline structuré avec une note sur l’injection d’outils.

## Aperçu des stratégies de mémoire

| Couche | Objectif | Exemple |
|-------|---------|---------|
| À court terme | Continuité du dialogue | N derniers messages |
| Épisodique | Rappel des sessions | JSON par session |
| Sémantique | Récupération à long terme | Magasin vectoriel de résumés |
| Bloc-notes temporaire | Étapes de raisonnement | Chaîne de pensée intégrée (privée) |

## Points d’ancrage pour l’évaluation (Conceptuel)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Dépannage

| Problème | Cause | Solution |
|-------|------|------------|
| Réponses répétitives | Fenêtre de contexte trop grande/petite | Ajuster le paramètre de fenêtre mémoire |
| Outil non invoqué | Syntaxe incorrecte | Utiliser le format `#tool:tool_name` format |
| Orchestration lente | Plusieurs modèles à froid | Prompts de préchauffage avant l’exécution |

## Références

- SDK Foundry Local : https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (concept facultatif): https://github.com/langchain-ai/langgraph
- Chainlit : https://docs.chainlit.io

---

**Durée de la session**: 30 min  
**Difficulté**: Avancée

## Scénario d’exemple et correspondance avec l’atelier

| Déroulé de l’atelier | Scénario | Objectif | Exemple de prompt |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot de recherche documentaire produisant des synthèses adaptées aux dirigeants | Pipeline à deux agents (recherche → révision éditoriale) avec des modèles distincts en option | Expliquer pourquoi l’inférence en périphérie est importante pour la conformité. |
| (Étendu) `tools.py` concept | Ajouter des outils d’estimation du temps et des jetons | Démontrer le modèle léger d’invocation d’outils | #outil :get_time |

### Récit du scénario
L’équipe chargée de la documentation de conformité a besoin de notes de synthèse internes rapides, fondées sur des connaissances locales, sans envoyer de brouillons à des services infonuagiques. Un agent de recherche recueille des points factuels concis ; un agent de révision les reformule pour les rendre plus clairs à l’intention des dirigeants. Des alias de modèle distincts peuvent être attribués pour optimiser la latence (SLM rapide) par rapport à l’amélioration stylistique (modèle plus grand uniquement lorsque nécessaire).

### Exemple d’environnement multimodèle
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Structure des traces (Facultatif)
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

Enregistrer chaque étape dans un fichier JSONL pour évaluer ultérieurement les résultats selon une grille d’évaluation.

### Améliorations facultatives

| Thème | Amélioration | Avantage | Esquisse de mise en œuvre |
|-------|------------|---------|-----------------------|
| Rôles multimodèles | Modèles distincts pour chaque agent (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Spécialisation et rapidité | Sélectionner l’alias dans les variables d’environnement, appeler `chat_once` avec un alias propre à chaque rôle |
| Traces structurées | Trace JSON de chaque action(outil, entrée, latence, jetons) | Débogage et évaluation | Ajouter le dictionnaire à une liste ; écrire `.jsonl` à la fin |
| Persistance de la mémoire | Contexte de dialogue rechargeable | Continuité des sessions | Vider `Agent.memory` vers `sessions/<ts>.json` |
| Registre d’outils | Découverte dynamique des outils | Extensibilité | Gérer `TOOLS` le dictionnaire et inspecter les noms/description |
| Nouvelle tentative et temporisation progressive | Chaînes longues robustes | Réduire les défaillances transitoires | Encapsuler `act` avec try/except et temporisation exponentielle |
| Notation selon une grille d’évaluation | Étiquettes qualitatives automatisées | Suivre les améliorations | Deuxième passe avec le prompt du modèle : « Évaluez la clarté de 1 à 5 » |
| Mémoire vectorielle | Rappel sémantique | Contexte riche à long terme | Intégrer les résumés, récupérer les k meilleurs résultats dans le message système |
| Réponses en continu | Réponse perçue plus rapide | Amélioration de l’expérience utilisateur | Utiliser le flux continu dès qu’il est disponible et transmettre les jetons partiels |
| Tests déterministes | Contrôle des régressions | Intégration continue stable | Exécuter avec `temperature=0`, des graines de prompt fixes |
| Embranchement parallèle | Exploration plus rapide | Débit | Utiliser `concurrent.futures` pour les étapes indépendantes des agents |

#### Exemple d’enregistrement de trace

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prompt d’évaluation simple

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Enregistrer les (`answer`, `rating`) paires pour construire un graphique historique de la qualité.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->