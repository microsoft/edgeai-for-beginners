# Chapitre 03 : Déploiement de petits modèles de langage (SLM)

Ce chapitre complet explore le cycle de vie intégral des petits modèles de langage (SLM) et leur déploiement, en abordant les fondements théoriques, les stratégies pratiques de mise en œuvre et les solutions conteneurisées prêtes pour la production. Le chapitre est organisé en trois sections progressives qui font passer les lecteurs des concepts fondamentaux aux scénarios de déploiement avancés.

## Structure du chapitre et parcours d’apprentissage

### **[Section 1 : Apprentissage avancé des SLM — Fondements et optimisation](./01.SLMAdvancedLearning.md)**
La première section pose les bases théoriques nécessaires à la compréhension des petits modèles de langage et de leur importance stratégique pour les déploiements d’IA en périphérie. Elle aborde les sujets suivants :

- **Cadre de classification des paramètres**: Présentation détaillée des catégories de SLM, des micro-SLM (100M à 1,4B de paramètres) aux SLM de taille moyenne (14B à 30B de paramètres), en mettant particulièrement l’accent sur des modèles tels que Phi-4-mini-3.8B, la série Qwen3 et Google Gemma3, ainsi que sur l’analyse des exigences matérielles et de l’empreinte mémoire de chaque catégorie de modèle
- **Techniques d’optimisation avancées**: Présentation complète des méthodes de quantification utilisant les frameworks Llama.cpp, Microsoft Olive et Apple MLX, notamment la quantification BitNET 1-bit de pointe, avec des exemples de code pratiques illustrant les pipelines de quantification et les résultats des tests de performance
- **Stratégies d’acquisition de modèles**: Analyse approfondie de l’écosystème Hugging Face et du catalogue de modèles Azure AI Foundry pour le déploiement de SLM de niveau entreprise, avec des exemples de code pour le téléchargement programmatique des modèles, leur validation et la conversion de format
- **API pour développeurs**: Exemples de code en Python, C++ et C# montrant comment charger des modèles, effectuer des inférences et les intégrer à des frameworks populaires comme PyTorch, TensorFlow et ONNX Runtime

Cette section fondamentale met l’accent sur l’équilibre entre efficacité opérationnelle, flexibilité de déploiement et rentabilité qui rend les SLM idéaux pour les scénarios d’informatique en périphérie, avec des exemples de code pratiques que les développeurs peuvent directement mettre en œuvre dans leurs projets.

### **[Section 2 : Déploiement dans un environnement local — Des solutions axées sur la confidentialité](./02.DeployingSLMinLocalEnv.md)**
La deuxième section passe de la théorie à la mise en œuvre pratique, en privilégiant les stratégies de déploiement local qui mettent l’accent sur la souveraineté des données et l’indépendance opérationnelle. Les principaux sujets abordés sont :

- **Plateforme universelle Ollama**: Présentation complète du déploiement multiplateforme, mettant l’accent sur des flux de travail adaptés aux développeurs, la gestion du cycle de vie des modèles et la personnalisation au moyen de Modelfiles, avec des exemples complets d’intégration de l’API REST et des scripts d’automatisation CLI
- **Microsoft Foundry Local**: Solutions de déploiement de niveau entreprise avec optimisation basée sur ONNX, intégration de Windows ML et fonctionnalités de sécurité complètes, avec des exemples de code en C# et en Python pour l’intégration d’applications natives
- **Analyse comparative**: Comparaison détaillée des frameworks couvrant l’architecture technique, les caractéristiques de performance et les recommandations d’optimisation selon les cas d’utilisation, avec du code de test permettant d’évaluer la vitesse d’inférence et l’utilisation mémoire sur différents matériels
- **Intégration des API**: Exemples d’applications montrant comment créer des services Web, des applications de clavardage et des pipelines de traitement des données à l’aide de déploiements locaux de SLM, avec des exemples de code en Node.js et Python Flask/FastAPI et ASP.NET Core
- **Frameworks de test**: Méthodes de test automatisé pour l’assurance qualité des modèles, avec des exemples de tests unitaires et d’intégration pour les implémentations de SLM

Cette section fournit des conseils pratiques aux organisations qui souhaitent mettre en œuvre des solutions d’IA respectueuses de la confidentialité tout en conservant le plein contrôle de leur environnement de déploiement, avec des exemples de code prêts à l’emploi que les développeurs peuvent adapter à leurs besoins spécifiques.

### **[Section 3 : Déploiement infonuagique conteneurisé — Solutions à l’échelle de la production](./03.DeployingSLMinCloud.md)**
La dernière section aboutit à des stratégies avancées de déploiement conteneurisé, en prenant Phi-4-mini-instruct de Microsoft comme principal cas d’étude. Elle aborde les sujets suivants :

- **Déploiement de vLLM**: Optimisation des inférences haute performance avec des API compatibles avec OpenAI, une accélération GPU avancée et une configuration de niveau production, notamment des fichiers Dockerfile complets, des manifestes Kubernetes et des paramètres de réglage des performances
- **Orchestration de conteneurs Ollama**: Flux de déploiement simplifiés avec Docker Compose, variantes d’optimisation des modèles et intégration d’une interface Web, avec des exemples de pipelines CI/CD pour le déploiement et les tests automatisés
- **Mise en œuvre d’ONNX Runtime**: Déploiement optimisé pour la périphérie, avec conversion complète des modèles, stratégies de quantification et compatibilité multiplateforme, notamment des exemples de code détaillés pour l’optimisation et le déploiement des modèles
- **Surveillance et observabilité**: Mise en œuvre de Prometheus/et de tableaux de bord Grafana avec des métriques personnalisées pour surveiller les performances des SLM, notamment des configurations d’alerte et l’agrégation des journaux
- **Équilibrage de charge et mise à l’échelle**: Exemples pratiques de stratégies de mise à l’échelle horizontale et verticale, avec des configurations de mise à l’échelle automatique fondées sur l’utilisation du CPU/du GPU et les modèles de requêtes
- **Renforcement de la sécurité**: Bonnes pratiques de sécurité des conteneurs, notamment la réduction des privilèges, les politiques réseau et la gestion des secrets pour les clés d’API et les identifiants d’accès aux modèles

Chaque approche de déploiement est présentée avec des exemples de configuration complets, des procédures de test, des listes de vérification de l’état de préparation à la production et des modèles d’infrastructure en tant que code que les développeurs peuvent appliquer directement à leurs flux de déploiement.

## Principaux acquis d’apprentissage

À l’issue de ce chapitre, les lecteurs maîtriseront :

1. **Sélection stratégique des modèles**: Comprendre les seuils de paramètres et sélectionner les SLM adaptés en fonction des contraintes de ressources et des exigences de performance
2. **Maîtrise de l’optimisation**: Mettre en œuvre des techniques avancées de quantification dans différents frameworks afin d’obtenir un équilibre optimal entre performance et efficacité
3. **Flexibilité du déploiement**: Choisir entre des solutions locales axées sur la confidentialité et des déploiements conteneurisés évolutifs, selon les besoins de l’organisation
4. **Préparation à la production**: Configurer les systèmes de surveillance, de sécurité et de mise à l’échelle pour des déploiements de SLM de niveau entreprise

## Orientation pratique et applications concrètes

Le chapitre conserve une forte orientation pratique tout au long du parcours, avec notamment :

- **Exemples pratiques**: Fichiers de configuration complets, procédures de test des API et scripts de déploiement
- **Évaluation comparative des performances**: Comparaisons détaillées de la vitesse d’inférence, de l’utilisation mémoire et des besoins en ressources
- **Considérations de sécurité**: Pratiques de sécurité de niveau entreprise, cadres de conformité et stratégies de protection des données
- **Bonnes pratiques**: Recommandations éprouvées en production pour la surveillance, la mise à l’échelle et la maintenance

## Une perspective tournée vers l’avenir

Le chapitre se conclut par un aperçu des tendances émergentes, notamment :

- Des architectures de modèles avancées offrant de meilleurs ratios d’efficacité
- Une intégration plus poussée du matériel avec des accélérateurs d’IA spécialisés
- L’évolution de l’écosystème vers la normalisation et l’interopérabilité
- Les tendances d’adoption en entreprise motivées par les exigences de confidentialité et de conformité

Cette approche complète permet aux lecteurs de relever efficacement les défis actuels du déploiement des SLM et de faire face aux évolutions technologiques futures, en prenant des décisions éclairées qui correspondent aux besoins et aux contraintes propres à leur organisation.

Ce chapitre constitue à la fois un guide pratique pour une mise en œuvre immédiate et une ressource stratégique pour planifier à long terme les déploiements d’IA. Il souligne l’équilibre essentiel entre capacités, efficacité et excellence opérationnelle qui caractérise les déploiements de SLM réussis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->