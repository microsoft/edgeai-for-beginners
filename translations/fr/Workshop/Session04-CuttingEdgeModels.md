# Session 4 : Explorer des modèles de pointe – LLMs, SLMs et inférence sur appareil

## Résumé

Comparez les Large Language Models (LLMs) et les Small Language Models (SLMs) pour des scénarios d'inférence locale ou dans le cloud. Découvrez les modèles de déploiement utilisant l'accélération ONNX Runtime, l'exécution WebGPU et des expériences hybrides RAG. Inclut une démonstration Chainlit RAG avec un modèle local et une exploration optionnelle d'OpenWebUI. Vous adapterez un starter d'inférence WebGPU et évaluerez les compromis entre capacité et coût/performance de Phi et GPT-OSS-20B.

## Objectifs d'apprentissage

- **Comparer** SLM et LLM sur les axes de latence, mémoire et qualité
- **Déployer** des modèles avec ONNXRuntime et (là où c'est pris en charge) WebGPU
- **Exécuter** une inférence dans le navigateur (démonstration interactive respectant la vie privée)
- **Intégrer** une pipeline Chainlit RAG avec un backend SLM local
- **Évaluer** en utilisant des heuristiques légères de qualité et de coût

## Prérequis

- Sessions 1–3 terminées
- `chainlit` installé (déjà dans `requirements.txt` pour Module08)
- navigateur compatible WebGPU (Edge / dernière version de Chrome sur Windows 11)
- Foundry Local en cours d’exécution (`foundry server status`)

### Notes multiplateformes

Windows reste l'environnement cible principal. Pour les développeurs macOS en attente de binaires natifs :
1. Exécuter Foundry Local dans une machine virtuelle Windows 11 (Parallels / UTM) OU une station de travail Windows distante.
2. Exposez le service uniquement sur un réseau de confiance, utilisez l’URL indiquée par `foundry server status`, et définissez le point de terminaison sur macOS :
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```
3. Utilisez les mêmes étapes de configuration de l'environnement virtuel Python que pour les sessions précédentes.

Installation de Chainlit (les deux plateformes) :
```bash
pip install chainlit
```

## Déroulement de la démonstration (30 min)

### 1. Comparer Phi (SLM) et GPT-OSS-20B (LLM) (6 min)

```powershell
foundry run phi-4-mini
foundry run gpt-oss-20b

# Quick capability probes (one-shot non-interactive)
foundry complete phi-4-mini "Summarize retrieval augmented generation in 2 sentences."
foundry complete gpt-oss-20b "Summarize retrieval augmented generation in 2 sentences."

# Basic token / latency test (repeat a few times for intuition)
foundry complete phi-4-mini "List 5 creative IoT edge AI ideas."
foundry complete gpt-oss-20b "List 5 creative IoT edge AI ideas."
```

Suivez : profondeur des réponses, précision factuelle, richesse stylistique, latence.

Observez les changements de débit après activation du GPU par rapport au mode CPU uniquement.

### 3. Inférence WebGPU dans le navigateur (6 min)

Adaptez le starter `04-webgpu-inference` (créez `samples/04-cutting-edge/webgpu_demo.html`) :

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Foundry Local WebGPU Demo</title>
  <style>body{font-family:system-ui;margin:2rem;max-width:820px;} textarea{width:100%;height:120px;} pre{background:#111;color:#eee;padding:1rem;} .resp{white-space:pre-wrap;margin-top:1rem;border:1px solid #444;padding:1rem;border-radius:6px;}</style>
</head>
<body>
  <h1>WebGPU Inference (Experimental)</h1>
  <p>Demonstration placeholder for a WebGPU-backed transformer (concept). Replace with actual JS runtime once exposed by Foundry Local or associated runtime libs.</p>
  <textarea id="prompt" placeholder="Enter your prompt..."></textarea>
  <button id="run">Generate</button>
  <div id="out" class="resp"></div>
  <script>
    document.getElementById('run').onclick = async () => {
      const p = document.getElementById('prompt').value.trim();
      if(!p) return;
      document.getElementById('out').textContent = 'Running (simulated)...';
      // Placeholder: in a real implementation you'd call into a WASM/WebGPU pipeline or local gateway endpoint.
      const resp = await fetch('http://localhost:<port>/v1/chat/completions', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          model: 'qwen3-0.6b-generic-cpu:4',
          messages: [ { role: 'user', content: p } ],
          max_tokens: 200, temperature: 0.5
        })
      }).then(r=>r.json()).catch(e=>({error:e.toString()}));
      if(resp.error){
        document.getElementById('out').textContent = 'Error: '+resp.error;
      } else {
        document.getElementById('out').textContent = resp.choices?.[0]?.message?.content || JSON.stringify(resp,null,2);
      }
    };
  </script>
</body>
</html>
```

Ouvrez le fichier dans un navigateur ; observez le faible temps de latence pour un aller-retour local.

### 4. Application de chat Chainlit RAG (7 min)

`samples/04-cutting-edge/chainlit_app.py` minimal :

```python
#!/usr/bin/env python3
"""Chainlit RAG demo using Foundry Local SLM as backend."""
import chainlit as cl
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."  
]

FoundryLocalManager.initialize(
    Configuration(
        app_name="edgeai-workshop-session04",
        web=Configuration.WebService(urls="http://127.0.0.1:0"),
    )
)
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise ValueError("Model 'qwen3-0.6b' was not found in the Foundry Local catalog")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none",
)

def build_context(query: str):
    # Naive lexical scoring
    scored = sorted(DOCS, key=lambda d: sum(w in d.lower() for w in query.lower().split()), reverse=True)
    return "\n".join(scored[:2])

@cl.on_message
async def main(message: cl.Message):
    ctx = build_context(message.content)
    resp = client.chat.completions.create(
        model=model.id,
        messages=[
            {"role": "system", "content": "Answer using ONLY the provided context. If insufficient, say so."},
            {"role": "user", "content": f"Context:\n{ctx}\n\nQuestion: {message.content}"}
        ],
        max_tokens=300,
        temperature=0.3
    )
    await cl.Message(content=resp.choices[0].message.content).send()
```

Exécutez :

```powershell
chainlit run samples/04-cutting-edge/chainlit_app.py -w
```

### 5. Projet de démarrage : Adapter `04-webgpu-inference` (6 min)

Livrables :
- Remplacez la logique de récupération par défaut par des jetons en streaming (utilisez la variante de point de terminaison `stream=True` une fois activée)
- Ajoutez un graphique de latence (côté client) pour les bascules entre phi et gpt-oss-20b
- Intégrez le contexte RAG en ligne (zone de texte pour les documents de référence)

## Heuristiques d'évaluation

| Catégorie | Phi-4-mini | GPT-OSS-20B | Observation |
|-----------|------------|-------------|-------------|
| Latence (à froid) | Rapide | Plus lent | SLM se réchauffe rapidement |
| Mémoire | Faible | Élevée | Faisabilité sur appareil |
| Adhérence au contexte | Bonne | Forte | Modèle plus grand peut être plus verbeux |
| Coût (local) | Minime | Plus élevé (ressources) | Compromis énergie/temps |
| Meilleur cas d'utilisation | Applications Edge | Raisonnement approfondi | Pipeline hybride possible |

## Validation de l'environnement

```powershell
# List catalog (no --running flag; loaded models are those you have previously run)
foundry model list

# For runtime metrics use the Python benchmark script (Session 3) and OS tools (Task Manager / nvidia-smi) instead of 'model stats'
# Example:
#   cd Workshop/samples
#   set BENCH_MODELS=phi-4-mini,gpt-oss-20b
#   python -m session03.benchmark_oss_models
```

## Dépannage

| Symptôme | Cause | Action |
|----------|-------|--------|
| Échec de récupération de la page web | CORS ou service hors ligne | Utilisez `curl` pour vérifier le point de terminaison ; activez un proxy CORS si nécessaire |
| Page blanche Chainlit | Environnement non actif | Activez l'environnement virtuel et réinstallez les dépendances |
| Latence élevée | Modèle juste chargé | Réchauffez avec une petite séquence de prompts |

## Références

- SDK Foundry Local : https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Documentation Chainlit : https://docs.chainlit.io
- Évaluation RAG (Ragas) : https://docs.ragas.io

---

**Durée de la session** : 30 min  
**Difficulté** : Avancé

## Scénario d'exemple et cartographie de l'atelier

| Artefacts de l'atelier | Scénario | Objectif | Source de données / prompts |
|-------------------------|----------|----------|-----------------------------|
| `samples/session04/model_compare.py` / `notebooks/session04_model_compare.ipynb` | Équipe d'architecture évaluant SLM vs LLM pour un générateur de résumé exécutif | Quantifier la latence + différence d'utilisation des jetons | Variable d'environnement unique `COMPARE_PROMPT` |
| `chainlit_app.py` (démo RAG) | Prototype d'assistant de connaissances interne | Réponses courtes basées sur une récupération lexicale minimale | Liste `DOCS` en ligne dans le fichier |
| `webgpu_demo.html` | Aperçu futuriste de l'inférence dans le navigateur sur appareil | Montrer un aller-retour local à faible latence + narration UX | Prompt utilisateur en direct uniquement |

### Narration du scénario
L'organisation produit souhaite un générateur de briefing exécutif. Un SLM léger (phi‑4‑mini) rédige des résumés ; un LLM plus grand (gpt‑oss‑20b) peut affiner uniquement les rapports prioritaires. Les scripts de session capturent des métriques empiriques de latence et de jetons pour justifier un design hybride, tandis que la démo Chainlit illustre comment une récupération ancrée maintient les réponses du petit modèle factuelles. La page concept WebGPU fournit une voie de vision pour un traitement entièrement côté client lorsque l'accélération du navigateur mûrit.

### Contexte RAG minimal (Chainlit)
```python
DOCS = [
  "Foundry Local enables local model execution with OpenAI-compatible APIs.",
  "RAG combines retrieval and generation for grounded answers.",
  "SLMs provide efficiency advantages on constrained hardware."
]
```

### Flux hybride Brouillon→Affinage (Pseudo)
```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":prompt}], max_tokens=280)
if len(draft) < 600:  # heuristic: escalate only for longer briefs or flagged topics
    final = draft
else:
    final, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Refine and polish:\n{draft}"}], max_tokens=220)
```

Suivez les deux composants de latence pour rapporter le coût moyen combiné.

### Améliorations optionnelles

| Focus | Amélioration | Pourquoi | Indice de mise en œuvre |
|-------|-------------|----------|-------------------------|
| Métriques comparatives | Suivre l'utilisation des jetons + latence du premier jeton | Vue globale des performances | Utilisez le script de benchmark amélioré (Session 3) avec `BENCH_STREAM=1` |
| Pipeline hybride | Brouillon SLM → Affinage LLM | Réduire latence et coût | Générer avec phi-4-mini, affiner le résumé avec gpt-oss-20b |
| UI en streaming | Meilleure UX dans Chainlit | Feedback incrémental | Utilisez `stream=True` une fois le streaming local exposé ; accumulez les morceaux |
| Mise en cache WebGPU | Initialisation JS plus rapide | Réduire les frais de recompilation | Cachez les artefacts de shader compilés (capacité future du runtime) |
| Ensemble QA déterministe | Comparaison équitable des modèles | Éliminer la variance | Liste de prompts fixe + `temperature=0` pour les exécutions d'évaluation |
| Évaluation des sorties | Lens de qualité structurée | Aller au-delà des anecdotes | Rubrique simple : cohérence / factualité / concision (1–5) |
| Notes sur énergie / ressources | Discussion en classe | Montrer les compromis | Utilisez les moniteurs OS (Gestionnaire de tâches, `nvidia-smi`) + sorties de script de benchmark |
| Émulation de coût | Justification pré-cloud | Planifier l'échelle | Mappez les jetons à une tarification cloud hypothétique pour une narration TCO |
| Décomposition de latence | Identifier les goulots d'étranglement | Cibler les optimisations | Mesurez la préparation des prompts, l'envoi de requêtes, le premier jeton, la complétion totale |
| RAG + LLM en secours | Filet de sécurité qualité | Améliorer les requêtes difficiles | Si la longueur de réponse SLM < seuil ou faible confiance → escalade |

#### Exemple de modèle hybride Brouillon/Affinage

```python
draft, _ = chat_once('phi-4-mini', messages=[{"role":"user","content":task}], max_tokens=300, temperature=0.4)
refine, _ = chat_once('gpt-oss-20b', messages=[{"role":"user","content":f"Improve clarity but keep facts:\n{draft}"}], max_tokens=220, temperature=0.3)
```

#### Schéma de décomposition de latence

```python
import time
t0 = time.time(); # build messages
prep_ms = (time.time()-t0)*1000
t1 = time.time(); text,_ = chat_once(alias, messages=msgs, max_tokens=180)
full_ms = (time.time()-t1)*1000
print({"prep_ms": prep_ms, "full_gen_ms": full_ms})
```

Utilisez une structure de mesure cohérente entre les modèles pour des comparaisons équitables.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->