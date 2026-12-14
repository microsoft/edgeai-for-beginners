# Scripts d’atelier

Ce répertoire contient des scripts d’automatisation et d’assistance utilisés pour maintenir la qualité et la cohérence des ressources de l’atelier.

## Sommaire

| Fichier | Rôle |
|------|---------|
| `lint_markdown_cli.py` | Vérifie les blocs de code Markdown pour bloquer les motifs de commande obsolètes de Foundry Local CLI. |
| `export_benchmark_markdown.py` | Exécute un benchmark de latence multi-modèle et génère des rapports Markdown et JSON. |

## 1. Vérificateur des motifs de commande Markdown

`lint_markdown_cli.py` analyse tous les fichiers non traduits `.md` pour repérer les motifs de commande Foundry Local CLI interdits **dans les blocs de code délimités** (``` ... ```). Les textes explicatifs peuvent néanmoins mentionner des commandes obsolètes à titre de contexte historique.

### Motifs obsolètes (Bloqués dans les blocs de code)

Le vérificateur bloque les motifs de commande CLI obsolètes. Utilisez plutôt les solutions modernes.

### Remplacements requis
| Obsolète | À utiliser à la place |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Script de benchmark + outils système (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Codes de sortie
| Code | Signification |
|------|---------|
| 0 | Aucune violation détectée |
| 1 | Un ou plusieurs motifs obsolètes détectés |

### Exécution en local
Depuis la racine du dépôt (recommandé):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux :
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook de pré-commit (Facultatif)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Cela bloque les commits qui introduisent des motifs obsolètes.

### Intégration CI
Un workflow GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) exécute le vérificateur à chaque push et pull request vers les branches `main` et `Reactor` . Les tâches en échec doivent être corrigées avant la fusion.

### Ajouter de nouveaux motifs obsolètes
1. Ouvrez `lint_markdown_cli.py`.
2. Ajoutez un tuple `(regex, suggestion)` à la `DEPRECATED` . Utilisez une chaîne brute et ajoutez `\b` des limites de mot là où c’est pertinent.
3. Exécutez le vérificateur localement pour vérifier la détection.
4. Effectuez un commit et un push ; CI appliquera la nouvelle règle.

Exemple d’ajout :
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Autoriser les mentions explicatives
Comme seuls les blocs de code délimités sont contrôlés, vous pouvez décrire sans risque les commandes obsolètes dans le texte courant. Si vous *devez* les afficher dans un bloc délimité pour les comparer, ajoutez un bloc délimité **sans** triple accent grave (par exemple, en indentant ou en citant le texte) ou reformulez en pseudo-code.

### Ignorer certains fichiers (Avancé)
Si nécessaire, placez les exemples anciens dans un fichier séparé, hors du dépôt, ou donnez-leur une autre extension pendant la rédaction. Les exclusions intentionnelles pour les copies traduites sont automatiques (les chemins contenant `translations`).

### Dépannage
| Problème | Cause | Solution |
|-------|-------|-----------|
| Le vérificateur signale une ligne que vous avez modifiée | Expression régulière trop large | Limitez le motif avec une limite de mot supplémentaire (`\b`) ou des ancres |
| La CI échoue, mais pas l’exécution locale | Version différente de Python ou modifications non validées | Relancez localement, vérifiez que l’arbre de travail est propre et contrôlez la version de Python du workflow (3.11) |
| Besoin d’un contournement temporaire | Correctif d’urgence | Appliquez le correctif immédiatement après ; envisagez d’utiliser une branche temporaire et de soumettre une PR de suivi (évitez d’ajouter des options de contournement) |

### Justification
Le fait de maintenir la documentation alignée sur la *surface CLI stable actuelle* évite les difficultés pendant les ateliers et la confusion des apprenants, et centralise les mesures de performance dans des scripts Python maintenus plutôt que dans des sous-commandes CLI susceptibles de diverger.

---
Maintenu dans le cadre de la chaîne d’outils de qualité de l’atelier. Pour proposer des améliorations (par exemple, des suggestions de correction automatique ou la génération de rapports HTML), ouvrez un ticket ou soumettez une PR.

## 2. Script de validation des exemples

`validate_samples.py` valide la syntaxe, les imports et le respect des bonnes pratiques de tous les fichiers d’exemple Python.

### Utilisation
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### Vérifications effectuées
- ✅ Validité de la syntaxe Python
- ✅ Présence des imports requis
- ✅ Mise en œuvre de la gestion des erreurs (mode détaillé)
- ✅ Utilisation des annotations de type (mode détaillé)
- ✅ Docstrings des fonctions (mode détaillé)
- ✅ Liens de référence du SDK (mode détaillé)

### Variables d’environnement
- `SKIP_IMPORT_CHECK=1` - Ignorer la validation des imports
- `SKIP_SYNTAX_CHECK=1` - Ignorer la validation de la syntaxe

### Codes de sortie
- `0` - Tous les exemples ont passé la validation
- `1` - Un ou plusieurs exemples ont échoué

## 3. Exécuteur de tests des exemples

`test_samples.py` exécute des tests rapides sur tous les exemples pour vérifier qu’ils s’exécutent sans erreur.

### Utilisation
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### Prérequis
- Service Foundry Local en cours d’exécution : `foundry server start`
- Modèles chargés : `foundry run phi-4-mini`
- Dépendances installées : `pip install -r requirements.txt`

### Vérifications effectuées
- ✅ L’exemple s’exécute sans erreur à l’exécution
- ✅ La sortie requise est générée
- ✅ Gestion appropriée des erreurs en cas d’échec
- ✅ Performances (temps d’exécution)

### Variables d’environnement
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modèle à utiliser pour les tests
- `TEST_TIMEOUT=30` - Délai d’expiration par exemple, en secondes

### Échecs attendus
Certains tests peuvent échouer si des dépendances facultatives ne sont pas installées (par ex., `ragas`, `sentence-transformers`). Installez avec :
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Codes de sortie
- `0` - Tous les tests ont réussi
- `1` - Un ou plusieurs tests ont échoué

## 4. Exportateur Markdown de benchmarks

Script : `export_benchmark_markdown.py`

Génère un tableau de performances reproductible pour un ensemble de modèles.

### Utilisation
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Sorties
| Fichier | Description |
|------|-------------|
| `benchmark_report.md` | Tableau Markdown (moyenne, p95, jetons/s, premier jeton facultatif) |
| `benchmark_report.json` | Tableau des métriques brutes pour comparaison et historique |

### Options
| Option | Description | Valeur par défaut |
|------|-------------|---------|
| `--models` | Alias de modèles séparés par des virgules | (requis) |
| `--prompt` | Prompt utilisé à chaque tour | (requis) |
| `--rounds` | Nombre de tours par modèle | 3 |
| `--output` | Fichier de sortie Markdown | `benchmark_report.md` |
| `--json` | Fichier de sortie JSON | `benchmark_report.json` |
| `--fail-on-empty` | Code de sortie non nul si tous les benchmarks échouent | désactivé |

La variable d’environnement `BENCH_STREAM=1` ajoute la mesure de latence du premier jeton.

### Remarques
- Réutilise `workshop_utils` pour assurer une initialisation et une mise en cache cohérentes des modèles.
- Si le script est exécuté depuis un autre répertoire de travail, il tente différents chemins de repli pour trouver `workshop_utils`.
- Pour comparer les performances GPU : exécutez une première fois, activez l’accélération via la configuration CLI, puis relancez et comparez les fichiers JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->