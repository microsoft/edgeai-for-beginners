# Chapitre 07 : Exemples EdgeAI

L’IA en périphérie représente la convergence de l’intelligence artificielle et de l’informatique en périphérie, permettant un traitement intelligent directement sur les appareils sans dépendre d’une connexion au cloud. Ce chapitre explore cinq implémentations distinctes d’EdgeAI sur différentes plateformes et avec divers frameworks, illustrant la polyvalence et la puissance de l’exécution de modèles d’IA en périphérie.

## 1. EdgeAI sur NVIDIA Jetson Orin Nano

La NVIDIA Jetson Orin Nano marque une avancée majeure dans l’accessibilité de l’informatique d’IA en périphérie : elle offre jusqu’à 67 TOPS de performances d’IA dans un format compact de la taille d’une carte de crédit. Cette puissante plateforme d’IA en périphérie démocratise le développement de l’IA générative pour les amateurs, les étudiants et les développeurs professionnels.

### Caractéristiques principales
- Offre jusqu’à 67 TOPS de performances d’IA, soit une amélioration de 1,7 fois par rapport à son prédécesseur
- 1024 cœurs CUDA et jusqu’à 32 cœurs Tensor pour le traitement de l’IA
- Processeur Arm Cortex-A78AE v8.2 64 bits à 6 cœurs, avec une fréquence maximale de 1,5 GHz
- À seulement $249, elle offre aux développeurs, aux étudiants et aux créateurs la plateforme la plus abordable et la plus accessible

### Applications
La Jetson Orin Nano excelle dans l’exécution de modèles modernes d’IA générative, notamment les transformers de vision, les grands modèles de langage et les modèles vision-langage. Elle est spécialement conçue pour les cas d’utilisation de l’IA générative, et permet désormais d’exécuter plusieurs LLM sur un appareil tenant dans la paume de la main. Parmi les cas d’utilisation populaires figurent la robotique propulsée par l’IA, les drones intelligents, les caméras intelligentes et les appareils autonomes en périphérie.

**En savoir plus**: [Le superordinateur Jetson Orin Nano de NVIDIA : la prochaine grande nouveauté en EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI dans les applications mobiles avec .NET MAUI et ONNX Runtime GenAI

Cette solution montre comment intégrer l’IA générative et les grands modèles de langage (LLM) dans des applications mobiles multiplateformes avec .NET MAUI (Interface utilisateur d’application multiplateforme) et ONNX Runtime GenAI. Cette approche permet aux développeurs .NET de créer des applications mobiles sophistiquées propulsées par l’IA, qui s’exécutent nativement sur les appareils Android et iOS.

### Caractéristiques principales
- Basé sur le framework .NET MAUI, il fournit une base de code unique pour les applications Android et iOS
- L’intégration d’ONNX Runtime GenAI permet d’exécuter des modèles d’IA générative directement sur les appareils mobiles
- Prend en charge divers accélérateurs matériels adaptés aux appareils mobiles, notamment les processeurs, les GPU et les processeurs mobiles spécialisés en IA
- Optimisations propres à chaque plateforme, comme CoreML pour iOS et NNAPI pour Android, via ONNX Runtime
- Met en œuvre le cycle complet de l’IA générative, y compris le prétraitement et le post-traitement, l’inférence, le traitement des logits, la recherche et l’échantillonnage, ainsi que la gestion du cache KV

### Avantages du développement
L’approche .NET MAUI permet aux développeurs de tirer parti de leurs compétences existantes en C# # et en .NET tout en créant des applications d’IA multiplateformes. Le framework ONNX Runtime GenAI prend en charge plusieurs architectures de modèles, notamment Llama, Mistral, Phi, Gemma et bien d’autres. Les noyaux ARM64 optimisés accélèrent la multiplication matricielle quantifiée INT4, garantissant des performances efficaces sur le matériel mobile tout en conservant l’expérience de développement .NET familière.

### Cas d’utilisation
Cette solution est idéale pour les développeurs qui souhaitent créer des applications mobiles propulsées par l’IA à l’aide des technologies .NET, notamment des chatbots intelligents, des applications de reconnaissance d’images, des outils de traduction et des systèmes de recommandation personnalisés qui s’exécutent entièrement sur l’appareil, pour une meilleure confidentialité et un fonctionnement hors ligne.

**En savoir plus**: [Exemple .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI dans Azure avec Small Language Models Engine

La solution EdgeAI de Microsoft basée sur Azure se concentre sur le déploiement efficace de petits modèles de langage (SLM) dans des environnements hybrides cloud-périphérie. Cette approche comble le fossé entre les services d’IA à l’échelle du cloud et les exigences du déploiement en périphérie.

### Avantages de l’architecture
- Intégration transparente aux services Azure AI
- Exécutez des SLM/des LLM et des modèles multimodaux sur l’appareil et dans le cloud avec ONNX Runtime
- Optimisé pour les déploiements à l’échelle de l’entreprise
- Prise en charge des mises à jour et de la gestion continues des modèles

### Cas d’utilisation
L’implémentation Azure EdgeAI excelle dans les scénarios nécessitant un déploiement de l’IA de niveau entreprise avec des fonctionnalités de gestion dans le cloud. Cela comprend le traitement intelligent de documents, l’analyse en temps réel et les flux de travail d’IA hybrides qui exploitent à la fois les ressources informatiques du cloud et de la périphérie.

**En savoir plus**: [Moteur Azure EdgeAI SLM](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI avec Windows ML](./windowdeveloper.md)

Windows ML est un runtime de pointe de Microsoft, optimisé pour une inférence performante des modèles sur l’appareil et un déploiement simplifié. Il constitue le fondement de Windows AI Foundry. Cette plateforme permet aux développeurs de créer des applications Windows propulsées par l’IA, qui exploitent tout l’éventail du matériel PC.

### Fonctionnalités de la plateforme
- Fonctionne sur tous les PC Windows 11 exécutant la version 24H2 (build 26100) ou ultérieure
- Fonctionne sur tous les PC x64 et ARM64, même ceux qui ne disposent ni de NPU ni de GPU
- Permet aux développeurs d’apporter leurs propres modèles et de les déployer efficacement sur l’ensemble de l’écosystème des fabricants de puces, notamment AMD, Intel, NVIDIA et Qualcomm, couvrant les CPU, GPU et NPU
- Grâce aux API d’infrastructure, les développeurs n’ont plus besoin de créer plusieurs versions de leur application pour cibler différentes puces

### Avantages pour les développeurs
Windows ML fait abstraction du matériel et des fournisseurs d’exécution, afin que vous puissiez vous concentrer sur l’écriture de votre code. De plus, Windows ML est mis à jour automatiquement pour prendre en charge les derniers NPU, GPU et CPU dès leur sortie. La plateforme fournit un framework unifié pour le développement de l’IA au sein du vaste écosystème matériel Windows.

**En savoir plus**: 
- [Présentation de Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Guide de développement EdgeAI pour Windows](./windowdeveloper.md) - Guide complet du développement de l’IA en périphérie pour Windows

## [5. EdgeAI avec les applications Foundry Local](./foundrylocal.md)

Foundry Local permet aux développeurs Windows et Mac de créer des applications de génération augmentée par récupération (RAG) à l’aide de ressources locales en .NET, en combinant des modèles de langage locaux et des fonctionnalités de recherche sémantique. Cette approche fournit des solutions d’IA axées sur la confidentialité, qui fonctionnent entièrement sur une infrastructure locale.

### Architecture technique
- Associe le modèle de langage Phi, les embeddings locaux et Semantic Kernel pour créer un scénario RAG
- Utilise les embeddings comme vecteurs (tableaux) de valeurs à virgule flottante qui représentent le contenu et sa signification sémantique
- Semantic Kernel sert d’orchestrateur principal et intègre Phi et Smart Components pour créer un pipeline RAG fluide
- Prise en charge de bases de données vectorielles locales, notamment SQLite et Qdrant

### Avantages de l’implémentation
RAG, ou génération augmentée par récupération, est simplement une façon sophistiquée de dire « rechercher quelques éléments et les insérer dans l’invite ». Cette implémentation locale protège la confidentialité des données tout en fournissant des réponses intelligentes fondées sur des bases de connaissances personnalisées. Cette approche est particulièrement utile dans les contextes d’entreprise qui exigent la souveraineté des données et la possibilité de fonctionner hors ligne.

**En savoir plus**: 
- [Foundry Local](./foundrylocal.md)
- [Exemples RAG Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local fournit un serveur REST compatible avec OpenAI, basé sur ONNX Runtime, pour exécuter des modèles localement sous Windows. Vous trouverez ci-dessous un bref résumé validé ; consultez la documentation officielle pour obtenir tous les détails.

- Bien démarrer : https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architecture : https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Référence de l’interface CLI : https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Guide complet pour Windows dans ce dépôt : [foundrylocal.md](./foundrylocal.md)

Installer ou mettre à niveau sous Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Explorer les catégories de l’interface CLI :
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Exécuter un modèle et découvrir le point de terminaison dynamique :
```cmd
foundry run qwen3-0.6b
foundry server status
```

Pour l’exemple Windows Foundry Local v2.5.0, `qwen3-0.6b` est l’alias de l’interface CLI. La disponibilité des modèles et des variantes peut dépendre de l’appareil cible ; consultez le [guide Foundry Local](./foundrylocal.md) pour les détails du catalogue.

Vérification rapide des modèles via REST (remplacer PORT par la valeur de status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Conseils :
- Intégration au SDK : https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Utiliser votre propre modèle (compiler): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Ressources de développement EdgeAI pour Windows

Pour les développeurs qui ciblent spécifiquement la plateforme Windows, nous avons créé un guide complet couvrant l’ensemble de l’écosystème EdgeAI de Windows. Cette ressource fournit des informations détaillées sur Windows AI Foundry, notamment sur les API, les outils et les bonnes pratiques de développement EdgeAI sous Windows.

### Plateforme Windows AI Foundry
La plateforme Windows AI Foundry fournit une suite complète d’outils et d’API spécialement conçus pour le développement de l’IA en périphérie sur les appareils Windows. Elle comprend une prise en charge spécialisée du matériel accéléré par NPU, l’intégration de Windows ML et des techniques d’optimisation propres à la plateforme.

**Guide complet**: [Guide de développement EdgeAI pour Windows](./windowdeveloper.md)

Ce guide couvre :
- Présentation de la plateforme Windows AI Foundry et de ses composants
- API Phi Silica pour une inférence efficace sur le matériel NPU
- API de vision par ordinateur pour le traitement d’images et l’OCR
- Intégration et optimisation du runtime Windows ML
- Interface CLI Foundry Local pour le développement et les tests locaux
- Stratégies d’optimisation matérielle pour les appareils Windows
- Exemples pratiques d’implémentation et bonnes pratiques

### [AI Toolkit pour le développement de l’IA en périphérie](./aitoolkit.md)
Pour les développeurs qui utilisent Visual Studio Code, l’extension AI Toolkit fournit un environnement de développement complet, spécialement conçu pour créer, tester et déployer des applications d’IA en périphérie. Cette boîte à outils simplifie l’ensemble du flux de travail de développement de l’IA en périphérie dans VS Code.

**Guide de développement**: [AI Toolkit pour le développement de l’IA en périphérie](./aitoolkit.md)

Le guide AI Toolkit couvre :
- Découverte et sélection de modèles pour le déploiement en périphérie
- Flux de travail de test et d’optimisation locaux
- Intégration d’ONNX et d’Ollama pour les modèles en périphérie
- Techniques de conversion et de quantification des modèles
- Développement d’agents pour les scénarios en périphérie
- Évaluation et surveillance des performances
- Préparation au déploiement et bonnes pratiques

## Conclusion

Ces cinq implémentations d’EdgeAI illustrent la maturité et la diversité des solutions d’IA en périphérie disponibles aujourd’hui. Des appareils accélérés matériellement comme la Jetson Orin Nano aux frameworks logiciels comme ONNX Runtime GenAI et Windows ML, les développeurs disposent d’un choix sans précédent pour déployer des applications intelligentes en périphérie. 

Le point commun de toutes ces plateformes est la démocratisation des capacités d’IA, qui rend l’apprentissage automatique sophistiqué accessible aux développeurs de tous niveaux et pour des cas d’utilisation variés. Qu’il s’agisse de créer des applications mobiles, des logiciels de bureau ou des systèmes embarqués, ces solutions EdgeAI constituent le socle de la prochaine génération d’applications intelligentes, capables de fonctionner efficacement et en toute confidentialité en périphérie.

Chaque plateforme offre des avantages qui lui sont propres : la Jetson Orin Nano pour l’informatique en périphérie accélérée matériellement, ONNX Runtime GenAI pour le développement mobile multiplateforme, Azure EdgeAI pour l’intégration cloud-périphérie en entreprise, Windows ML pour les applications natives Windows et Foundry Local pour les implémentations RAG axées sur la confidentialité. Ensemble, elles constituent un écosystème complet pour le développement EdgeAI.

[AI Toolkit suivant](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->