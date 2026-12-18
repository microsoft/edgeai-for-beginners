# Session 6 : Foundry Local – Les modèles comme outils

## Résumé

Considérez les modèles comme des outils composables au sein d’une couche d’IA locale. Cette session montre comment chaîner plusieurs appels de SLM spécialisés/et de LLM, acheminer sélectivement les tâches et exposer une surface SDK unifiée aux applications. Vous allez créer un routeur de modèles léger et un planificateur de tâches, les intégrer à un script d’application et présenter le parcours de mise à l’échelle vers Azure AI Foundry pour les charges de travail en production.

## Objectifs d’apprentissage

- **Conceptualiser** les modèles comme des outils atomiques aux capacités déclarées
- **Acheminer** les requêtes en fonction de l’intention / et d’un score heuristique
- **Chaîner** les résultats de tâches en plusieurs étapes (décomposer → résoudre → affiner)
- **Intégrer** une API client unifiée pour les applications en aval
- **Adapter** la conception au cloud (avec le même contrat compatible avec OpenAI)

## Prérequis

- Sessions 1 à 5 terminées
- Plusieurs modèles locaux mis en cache (par exemple, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Extrait d’environnement multiplateforme

Windows PowerShell :
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux :
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Accès au service de la/VM distante depuis macOS :
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Déroulement de la démonstration (30 min)

### 1. Déclaration des capacités des outils (5 min)

Créer `samples/06-tools/models_catalog.py`:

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

### 2. Détection de l’intention et acheminement (8 min)

Créer `samples/06-tools/router.py`:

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

### 3. Chaînage de tâches en plusieurs étapes (7 min)

Créer `samples/06-tools/pipeline.py`:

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

### 4. Projet de démarrage : adapter `06-models-as-tools` (5 min)

Améliorations :
- Ajouter la prise en charge de la diffusion des jetons (mise à jour progressive de l’interface utilisateur)
- Ajouter un score de confiance : chevauchement lexical ou grille d’évaluation du prompt
- Exporter une trace JSON (intention → modèle → latence → utilisation des jetons)
- Mettre en œuvre la réutilisation du cache pour les sous-étapes répétées

### 5. Parcours de mise à l’échelle vers Azure (5 min)

| Couche | Local (Foundry) | Cloud (Azure AI Foundry) | Stratégie de transition |
|-------|-----------------|--------------------------|---------------------|
| Acheminement | Heuristique Python | Microservice durable | Conteneuriser et déployer l’API |
| Modèles | SLM mis en cache | Déploiements gérés | Associer les noms locaux aux ID de déploiement |
| Observabilité | Statistiques de l’interface de ligne de commande/manuelles | Journalisation et métriques centralisées | Ajouter des événements de trace structurés |
| Sécurité | Hôte local uniquement | Authentification Azure / et réseau | Introduire un coffre de clés pour les secrets |
| Coût | Ressources de l’appareil | Facturation à la consommation | Ajouter des garde-fous budgétaires |

## Liste de vérification de validation

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Attendez-vous à une sélection de modèles fondée sur l’intention et à un résultat final affiné.

## Dépannage

| Problème | Cause | Correctif |
|---------|-------|-----|
| Toutes les tâches sont acheminées vers le même modèle | Règles insuffisantes | Enrichir INTENT_RULES l’ensemble regex |
| Le pipeline échoue en cours d’exécution | Modèle non chargé | Exécuter `foundry run <model>` |
| Faible cohésion des résultats | Aucune phase d’affinage | Ajouter une étape de résumé/et de validation |

## Références

- SDK Foundry Local : https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Documentation Azure AI Foundry : https://learn.microsoft.com/azure/ai-foundry
- Modèles de qualité des prompts : voir la session 2

---

**Durée de la session**: 30 min  
**Difficulté**: Expert

## Exemple de scénario et correspondance avec l’atelier

| Scripts de l’atelier / Notebooks | Scénario | Objectif | Jeu de données / Source du catalogue |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Assistant de développement traitant des prompts aux intentions mixtes (refactoriser, résumer, classer) | Acheminement heuristique de l’intention vers un alias de modèle avec utilisation des jetons | Intégré `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planification et affinage en plusieurs étapes pour une tâche complexe d’assistance au codage | Décomposition → exécution spécialisée → étape d’affinage par résumé | Identique `CATALOG`; étapes dérivées du résultat du plan |

### Récit du scénario
Un outil de productivité pour l’ingénierie reçoit des tâches variées : refactoriser du code, résumer des notes d’architecture et classer des commentaires. Pour réduire la latence et l’utilisation des ressources, un petit modèle généraliste planifie et résume, un modèle spécialisé en code prend en charge la refactorisation, et un modèle léger capable de classification étiquette les commentaires. Le script de pipeline illustre le chaînage et l’affinage ; le script du routeur isole l’acheminement adaptatif d’un prompt unique.

### Aperçu du catalogue
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Exemples de prompts de test
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Extension de trace (Facultatif)
Ajouter des lignes JSON de trace par étape pour `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristique d’escalade (Idée)
Si le plan contient des mots-clés comme « optimiser », « sécurité » ou si la longueur de l’étape > dépasse 280 caractères → passer à un modèle plus puissant (par exemple, `gpt-oss-20b`) pour cette étape uniquement.

### Améliorations facultatives

| Domaine | Amélioration | Valeur | Indication |
|------|-------------|-------|------|
| Mise en cache | Réutiliser le gestionnaire et les objets client | Latence réduite, surcharge moindre | Utiliser `workshop_utils.get_client` |
| Mesures d’utilisation | Capturer les jetons et la latence par étape | Profilage et optimisation | Chronométrer chaque appel acheminé ; stocker dans la liste de traces |
| Acheminement adaptatif | Confiance / sensibilisé aux coûts | Meilleur compromis qualité-coût | Ajouter un score : si le prompt > contient N caractères ou correspond à une regex du domaine → passer à un modèle plus puissant |
| Registre dynamique des capacités | Recharger le catalogue à chaud | Sans redémarrage ni redéploiement | Charger `catalog.json` à l’exécution ; surveiller l’horodatage du fichier |
| Stratégie de secours | Robustesse en cas de défaillance | Disponibilité accrue | Essayer le modèle principal → en cas d’exception, utiliser l’alias de secours |
| Pipeline de diffusion en continu | Retour rapide | Amélioration de l’UX | Diffuser chaque étape et mettre en mémoire tampon l’entrée finale d’affinage |
| Intégrations vectorielles d’intention | Acheminement plus nuancé | Précision accrue de l’intention | Vectoriser le prompt, regrouper et associer le centroïde → capacité |
| Export de trace | Chaîne vérifiable | Conformité/et rapports | Émettre des lignes JSON : étape, intention, modèle, latency_ms, jetons |
| Simulation des coûts | Estimation avant le cloud | Planification budgétaire | Attribuer un coût théorique/par jeton et par modèle, puis agréger par tâche |
| Mode déterministe | Reproductibilité | Étalonnage stable | Environnement : `temperature=0`, nombre d’étapes fixe |

#### Exemple de structure de trace

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Ébauche d’escalade adaptative

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Rechargement à chaud du catalogue de modèles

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
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->