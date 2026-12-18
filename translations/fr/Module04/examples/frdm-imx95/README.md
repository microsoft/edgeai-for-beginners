# Atelier facultatif : exécuter des modèles de langage quantifiés sur la NXP FRDM-i.MX95

Cet atelier facultatif utilise la NXP FRDM-i.MX95 pour mesurer l’inférence locale sur un système embarqué
Linux. Chaque parcours est indépendant : vous pouvez donc en suivre un seul.
Les résultats proviennent de mesures effectuées sur une carte physique. La configuration et les exemples d’exécution de
ce guide sont des instructions de reproduction. Les instructions complètes n’ont pas
été rejouées sur la carte.

- **Parcours A** compile llama.cpp et exécute un GGUF Qwen2.5-0.5B-Instruct sur le
  CPU ARM64. Vous mesurerez le traitement des invites, la génération de texte et la mémoire du processus.
- **Parcours B** exécute deux fois le même modèle ONNX Danube-500M-q8 fourni avec le paquet et le même jeu de questions
  dans NXP eIQ GenAI Flow. Vous comparerez les paramètres des fournisseurs d’exécution CPU et
  Neutron.

Cet atelier proposé par la communauté applique [les choix de quantification et de format de modèle](../../01.Introduce.md)
ainsi que le [flux de compilation et d’exécution de llama.cpp](../../02.Llamacpp.md) à Linux embarqué.
La leçon [sur Olive](../../03.MicrosoftOlive.md) traite de l’optimisation ONNX et de la sélection des fournisseurs
d’exécution. Cet atelier commence avec un modèle déjà empaqueté par NXP. Utilisez la leçon sur la
[synthèse des flux de travail](../../06.workflow-synthesis.md) pour relier les mesures
à vos propres exigences en matière de latence, de débit et de mémoire.

![Deux charges de travail d’inférence sur une même FRDM-i.MX95. llama.cpp exécute un Q4_K_M GGUF sur le CPU ARM64. eIQ GenAI Flow exécute un modèle ONNX q8 empaqueté avec le fournisseur d’exécution CPU ou Neutron sélectionné.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Prérequis de la carte et configuration consignée

Commencez avec une FRDM-i.MX95 exécutant NXP Linux et accessible via un shell.
Utilisez le guide NXP FRDM-IMX95 pour installer ou démarrer un package d’assistance de carte (BSP) sur
une carte vierge. Le parcours A nécessite un compilateur/C++ AArch64 et CMake sur la carte.
L’archive source et le modèle peuvent être téléchargés sur un poste de travail Linux, puis
transférés sur la carte. [Guide de démarrage NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Propriété | Configuration issue des notes de carte et des résultats de benchmark du contributeur |
| --- | --- |
| Carte | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribution Linux | NXP i.MX Distro 6.18-wrynose |
| Noyau | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM et swap visibles par Linux | 7,5 Gio de RAM, aucun swap |
| Allocateur de mémoire contiguë (CMA) | `CmaTotal: 5177344 kB` comme indiqué par Linux |
| Périphérique et micrologiciel Neutron | `/dev/neutron0` présents, micrologiciel `3.2.1-0X0bcd547b` |
| ONNX Runtime du fournisseur | 1.24.3, commit de build `2412fcb81` |

Utilisez ces vérifications en lecture seule pour comparer votre carte à la configuration consignée :

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Prérequis Neutron

NXP documente la prise en charge des LLM Neutron sur i.MX95 B0 avec un BSP compatible,
un arbre de périphériques compatible Neutron, l’ONNX Runtime du BSP et une CMA étendue.
Le DTB exact et les paramètres U-Boot utilisés pour les exécutions consignées sont inconnus.
`imx95-15x15-frdm-neutron.dtb` est une cible dans le code source du noyau NXP correspondant.
Le nom de la cible ne permet pas à lui seul d’identifier ce qui a démarré sur la carte. Suivez les
instructions du BSP de votre carte si l’image actuelle doit activer Neutron.
Les charges de travail CPU peuvent s’exécuter indépendamment de Neutron.
[Dépannage NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Cible DTB du noyau NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Parcours A : exécuter Qwen2.5-0.5B-Instruct avec llama.cpp

### Télécharger la source et le modèle

Le benchmark sur carte utilisait une archive Git de llama.cpp au commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Le binaire mesuré indique
`build_commit: "unknown"` car l’archive ne contient pas l’historique Git. L’archive source consignée
a pour SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Une archive
recréée avec une version différente de Git ou de l’outil de compression peut avoir un hachage
différent. [Source llama.cpp figée](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

La version plus récente [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
documente les `llama-cli` indicateurs (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) et les `llama-bench` indicateurs (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) de l’atelier dans ses références
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
et de [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, mais elle n’a pas été testée sur la carte et ses résultats peuvent différer.

Un petit modèle ajusté pour suivre des instructions permet de limiter les besoins en stockage et en RAM pour
l’exercice sur CPU. Q4_K_M utilise une quantification sur 4 bits pour de nombreux poids et une précision supérieure
pour certains tenseurs. Le GGUF fait 491 400 032 octets. Le benchmark
indique 630 167 424 paramètres et une taille de `model_size` de 485 452 288
octets, correspondant aux données des tenseurs. La taille du fichier et la mémoire du processus prennent en compte
des éléments différents, notamment les métadonnées du modèle sur disque et les allocations d’exécution en
mémoire.

Le GGUF testé localement est identifié par son SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Le téléchargement Qwen indiqué publie le même SHA-256 et le même nombre d’octets. Le
distributeur d’origine et le mode de téléchargement de la copie utilisée sur la carte ne sont pas vérifiés.
[Métadonnées du fichier Qwen indiqué](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Ces commandes d’acquisition recréent l’archive source et téléchargent le
modèle dont la somme de contrôle correspond. Exécutez-les sur un poste Linux, puis copiez
`llama-source.tar.gz` et le GGUF dans `$HOME/imx95-lab` sur la carte.

```bash
mkdir -p "$HOME/imx95-lab"
cd "$HOME/imx95-lab"

llama_commit=4ed88da2ea2a51edc158efe0ee2a1e452d75644d
git clone --filter=blob:none --no-checkout https://github.com/ggml-org/llama.cpp.git llama-git
git -C llama-git archive --format=tar.gz "$llama_commit" > llama-source.tar.gz

model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_revision=872f8a96064a1242ac3a3359cad77c3042548405
gguf_repo=https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
curl --fail --location --output "$model" "$gguf_repo/resolve/$gguf_revision/$model"
```

### Vérifier le modèle et compiler llama.cpp

Sur la carte, vérifiez le GGUF téléchargé ou transféré. Continuez lorsque
`sha256sum` indique `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Les commandes ci-dessous configurent une compilation Release pour le CPU et compilent les cibles
`llama-cli` et `llama-bench` . Ce sont des étapes de reproduction basées sur
la source indiquée. La commande de compilation d’origine n’était pas disponible.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Exécuter une invite d’exemple

Utilisez le même shell et le même répertoire de travail pour les commandes restantes du parcours A.
Il s’agit d’un test rapide illustratif pour la CLI indiquée. Les résultats mesurés
proviennent de `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Mesurer le débit

La transcription du benchmark du contributeur consigne
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, où
`<local GGUF>` désigne le chemin du modèle sur la carte. L’exemple exécutable ci-dessous
utilise les mêmes options avec les chemins de l’atelier. Les tests d’invite de 128 jetons et de
génération de 64 jetons sont des phases distinctes, exécutées cinq fois chacune sur quatre threads. [Documentation de llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Phase | Moyenne de jetons/s | Écart type, jetons/s |
| --- | ---: | ---: |
| Traitement de l’invite, 128 jetons | 18.389055 | 0.004735 |
| Génération, 64 jetons | 11.970925 | 0.003726 |

L’exécution a indiqué le backend CPU. Chaque valeur est une moyenne calculée sur cinq répétitions
de son propre test. L’écart type indique la variation des débits mesurés lors des cinq répétitions.
Ces phases de benchmark ne comprennent pas de mesure interactive du délai avant le premier jeton
. [JSON du débit](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Mesurer la mémoire du processus

Une exécution distincte sur la carte a consigné une répétition par phase et des `VmHWM` échantillons.
La boucle d’échantillonnage et l’intervalle de 0,2 seconde ci-dessous sont une reconstitution. La
boucle et l’intervalle d’origine ne sont pas vérifiés. `VmHWM` est la taille maximale de l’ensemble résident du processus atteinte jusqu’ici.
Linux la désigne par `kB` et l’indique en unités de
1 024 octets (Kio).

```bash
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 1 -o json \
  > my-results/qwen2.5-0.5b-llama-memory-run.json &
bench_pid=$!

while kill -0 "$bench_pid" 2>/dev/null; do
  awk '/^VmHWM:/ { print $2 }' "/proc/$bench_pid/status" 2>/dev/null || break
  sleep 0.2
done > my-results/qwen2.5-0.5b-llama-memory-kib.txt

wait "$bench_pid" && awk '
  { if ($1 > peak) peak = $1 }
  END {
    if (NR == 0) exit 1
    printf "Maximum observed VmHWM: %d KiB (%.2f MiB)\n", peak, peak / 1024
  }' my-results/qwen2.5-0.5b-llama-memory-kib.txt
```

L’échantillon enregistré le plus élevé était de **758 624 Kio (740,84 Mio)**. L’échantillonnage s’arrête
à la fin du processus : indiquez donc le maximum observé. Sur cette image, la fonction
`/usr/bin/time -v` a renvoyé zéro pour RSS, et ce résultat utilise
les `/proc` échantillons.
[JSON de mesure de la mémoire](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Échantillons VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Parcours B : évaluer le modèle Danube-500M-q8 empaqueté par NXP

### Vérifier l’environnement du fournisseur

Installez NXP eIQ GenAI Flow et son modèle Danube-500M-q8 empaqueté en suivant les
instructions du fournisseur correspondant à votre BSP. NXP fournit le même modèle ONNX INT8
empaqueté pour les deux paramètres. La version publique liée est une référence de configuration.
La révision du paquet et la somme de contrôle du modèle chiffré pour les
exécutions consignées sont inconnues. Une nouvelle installation n’a pas été vérifiée pour cet atelier.
[Guide d’installation NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Exécutez les vérifications préalables depuis le répertoire de démonstration installé. Si vous avez
effectué l’installation avec `./install.sh --venv`, exécutez d’abord `source ./venv/bin/activate`.
Pour l’installation système par défaut, exécutez directement les vérifications. Si vous avez
sélectionné une version de Python avec `--python`, utilisez cet interpréteur pour vérifier
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Le contributeur a indiqué que les deux éléments suivants étaient présents : `CPUExecutionProvider` et
`NeutronExecutionProvider` dans l’environnement du fournisseur. Pour l’exécution Neutron,
utilisez l’ONNX Runtime fourni par le BSP et vérifiez qu’il expose le fournisseur.
[Dépannage NXP Runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Poser les mêmes questions avec les deux fournisseurs

Vérifiez le fichier de questions sélectionné par `benchmark_questions_file` dans eIQ GenAI
Flow, dans le fichier `config.py`. Si le fichier installé est différent, indiquez à ce paramètre une copie locale
du fichier indiqué pour les deux exécutions. Les deux journaux capturés correspondaient au fichier indiqué
pour le texte et l’ordre des questions. [Jeu de 20 questions indiqué](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Exécutez les commandes séparément dans le même environnement. `-i keyb` sélectionne le mode de saisie
au clavier, `--output-mode text` sélectionne la sortie texte, `-m` sélectionne le modèle, et
`-b` lance automatiquement le fichier de questions. `--use-neutron` demande le fournisseur
Neutron pour la deuxième exécution. La génération augmentée par récupération (RAG),
et la reconnaissance vocale ainsi que la synthèse vocale sont désactivées pour les deux exécutions.

Le contributeur dispose d’une transcription des options CLI pour les deux exécutions, notamment de
`--use-neutron` pour l’exécution Neutron. Les rapports archivés confirment les paramètres
et les fournisseurs sélectionnés. Les commandes shell ci-dessous sont des exemples de reproduction
assemblés à partir de ces paramètres et de la syntaxe CLI documentée par NXP. [Mode benchmark NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Option NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Chaque exécution produit un résumé JSON et un journal détaillé. Vérifiez dans le journal le champ
`Actual ORT Execution Providers` pour `CPUExecutionProvider` la première
exécution et `NeutronExecutionProvider` pour la deuxième. Les exécutions consignées correspondaient également
pour le nombre de jetons en entrée et générés pour chaque question. Le nombre de réponses mesure
l’achèvement. La qualité des sorties n’a pas été évaluée.

### Résultats Danube consignés

Délai avant le premier jeton (TTFT) correspond au délai entre le lancement d’une requête LLM et la réception
du premier jeton généré. Le débit de génération du fournisseur divise le nombre de jetons produits
par le temps de traitement après le TTFT. Le temps de traitement du LLM couvre toute la
réponse, y compris le TTFT. Le temps d’initialisation est le temps nécessaire pour préparer le LLM avant
l’exécution des questions. La mémoire système moyenne couvre toute la carte, y compris le
système d’exploitation et les autres processus en cours d’exécution.

| Métrique | Paramètre CPU | Paramètre Neutron |
| --- | ---: | ---: |
| Réponses terminées | 20/20 | 20/20 |
| TTFT moyen | 0,37 s | 0,19 s |
| Débit de génération moyen | 10,54 jetons/s | 14,08 jetons/s |
| Temps moyen de traitement LLM par question | 9,37 s | 6,95 s |
| Temps d’initialisation du LLM | 37,51 s | 221,14 s |
| Mémoire système moyenne utilisée (Mo, selon les valeurs indiquées par NXP) | 2,269.86 | 4,118.57 |

Le dossier des résultats contient cinq fichiers copiés à partir des captures d’origine et
un fichier JSON dérivé par question. Le [résumé CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
et le [résumé Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) conservent la sortie JSON du fournisseur. Les
données JSON [dérivées par question](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
retranscrivent le nombre de jetons en entrée et en sortie, le temps de traitement, le débit de génération
et le TTFT à partir des deux journaux, dans l’ordre du fichier de questions indiqué.

### Portée des éléments recueillis

Les journaux confirment les fournisseurs sélectionnés par l’application pour les deux exécutions enregistrées.
L’archive du benchmark ne permet pas de vérifier le placement de chaque opérateur, l’activité
indépendante du NPU ni les détails de l’allocation au démarrage. Les questions figées
et la version enregistrée d’ONNX Runtime identifient la charge de travail et l’environnement d’exécution. Pour reproduire
l’installation à l’identique, il faut également connaître la révision du paquet du fournisseur et
la somme de contrôle du modèle chiffré.

## Interpréter les résultats

- Dans les exécutions Danube comparables, la configuration Neutron présentait un TTFT moyen inférieur et un débit
  moyen de génération supérieur, mais une initialisation plus longue et une utilisation moyenne de la mémoire système
  plus élevée. Ces observations proviennent d’une seule exécution par configuration. Tenez compte du coût de démarrage
  séparément de la latence par question lors de la conception d’une application interactive.
- Limitez les comparaisons de débit à ces deux configurations Danube. Les phases de llama.cpp
  utilisent un modèle, un format de quantification, un environnement d’exécution et une charge de travail différents.
  La mémoire moyenne à l’échelle du système pour Danube et le pic de mémoire du processus échantillonné pour llama.cpp
  mesurent également des choses différentes.

## Exercice facultatif sur l’hôte : convertir Qwen en Q4_K_M

Cet exemple de conversion, fondé sur les sources amont, est destiné à une station de travail Linux. La
conversion n’a pas été exécutée de bout en bout pour ce laboratoire. Le benchmark enregistré utilise
le fichier GGUF testé localement et identifié ci-dessus par sa somme SHA-256. Préparez les poids figés de Qwen,
installez les dépendances de conversion et compilez `llama-quantize` à partir du
code source figé de llama.cpp en suivant son guide. Exécutez les commandes depuis le
répertoire du dépôt extrait.
[Poids figés de Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Guide de conversion figé de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Utilisez la somme de contrôle et les mesures propres au nouveau fichier si vous l’essayez sur votre carte.

[Retour au Module 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->