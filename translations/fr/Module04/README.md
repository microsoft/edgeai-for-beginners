# Chapitre 04 : Conversion et quantification des formats de modèles — Vue d’ensemble du chapitre

L’émergence de l’EdgeAI a fait de la conversion des formats de modèles et de la quantification des technologies essentielles pour déployer des capacités avancées d’apprentissage automatique sur des appareils aux ressources limitées. Ce chapitre complet offre un guide intégral pour comprendre, mettre en œuvre et optimiser les modèles destinés aux scénarios de déploiement en périphérie.

## 📚 Structure du chapitre et parcours d’apprentissage

Ce chapitre est organisé en sept sections progressives, chacune s’appuyant sur la précédente afin de permettre une compréhension complète de l’optimisation des modèles pour l’informatique en périphérie :

---

## [Section 1 : Fondements de la conversion des formats de modèles et de la quantification](./01.Introduce.md)

### 🎯 Vue d’ensemble
Cette section fondamentale établit le cadre théorique de l’optimisation des modèles dans les environnements d’informatique en périphérie. Elle couvre les niveaux de précision de quantification, de 1 bit à 8 bits, ainsi que les principales stratégies de conversion de format.

**Thèmes principaux:**
- Cadre de classification de la précision (précision ultra-faible, faible et moyenne)
- Avantages et cas d’utilisation des formats GGUF et ONNX
- Avantages de la quantification pour l’efficacité opérationnelle et la flexibilité du déploiement
- Comparaisons des performances et de l’empreinte mémoire

**Objectifs d’apprentissage:**
- Comprendre les limites et les classifications de la quantification
- Identifier les techniques de conversion de format appropriées
- Découvrir des stratégies d’optimisation avancées pour le déploiement en périphérie

---

## [Section 2 : Guide de mise en œuvre de Llama.cpp](./02.Llamacpp.md)

### 🎯 Vue d’ensemble
Un tutoriel complet pour mettre en œuvre Llama.cpp, un puissant framework C++ permettant d’effectuer efficacement l’inférence de grands modèles de langage avec une configuration minimale sur diverses configurations matérielles.

**Thèmes principaux:**
- Installation sur les plateformes Windows, macOS et Linux
- Conversion au format GGUF et différents niveaux de quantification (Q2_K à Q8_0)
- Accélération matérielle avec CUDA, Metal, OpenCL et Vulkan
- Intégration Python et stratégies de déploiement en production

**Objectifs d’apprentissage:**
- Maîtriser l’installation multiplateforme et la compilation à partir des sources
- Mettre en œuvre des techniques de quantification et d’optimisation des modèles
- Déployer des modèles en mode serveur avec l’intégration d’une API REST

---

## [Section 3 : Suite d’optimisation Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Vue d’ensemble
Découverte de Microsoft Olive, une boîte à outils d’optimisation de modèles tenant compte du matériel et dotée de plus de 40 composants d’optimisation intégrés, conçue pour le déploiement de modèles de niveau entreprise sur diverses plateformes matérielles.

**Thèmes principaux:**
- Fonctionnalités d’optimisation automatique avec quantification dynamique et statique
- Optimisation tenant compte du matériel pour le déploiement sur CPU, GPU et NPU
- Prise en charge de modèles populaires (Llama, Phi, Qwen, Gemma) prêts à l’emploi
- Intégration en entreprise avec Azure ML et les flux de travail de production

**Objectifs d’apprentissage:**
- Tirer parti de l’optimisation automatisée pour diverses architectures de modèles
- Mettre en œuvre des stratégies de déploiement multiplateforme
- Mettre en place des pipelines d’optimisation adaptés aux entreprises

---

## [Section 4 : Suite d’optimisation OpenVINO Toolkit](./04.openvino.md)

### 🎯 Vue d’ensemble
Présentation complète du toolkit OpenVINO d’Intel, une plateforme open source permettant de déployer des solutions d’IA performantes dans le cloud, sur site et en périphérie, avec les fonctionnalités avancées du Neural Network Compression Framework (NNCF) .

**Thèmes principaux:**
- Déploiement multiplateforme avec accélération matérielle (CPU, GPU, VPU, accélérateurs d’IA)
- Neural Network Compression Framework (NNCF) pour la quantification et l’élagage avancés
- OpenVINO GenAI pour l’optimisation et le déploiement de grands modèles de langage
- Fonctionnalités de serveur de modèles de niveau entreprise et stratégies de déploiement évolutives

**Objectifs d’apprentissage:**
- Maîtriser les flux de travail de conversion et d’optimisation des modèles OpenVINO
- Mettre en œuvre des techniques de quantification avancées avec NNCF
- Déployer des modèles optimisés sur diverses plateformes matérielles avec Model Server

---

## [Section 5 : Exploration approfondie du framework Apple MLX](./05.AppleMLX.md)

### 🎯 Vue d’ensemble
Présentation complète d’Apple MLX, un framework révolutionnaire spécialement conçu pour l’apprentissage automatique efficace sur Apple Silicon, mettant l’accent sur les capacités des grands modèles de langage et le déploiement local.

**Thèmes principaux:**
- Avantages de l’architecture à mémoire unifiée et Metal Performance Shaders
- Prise en charge des modèles LLaMA, Mistral, Phi-3, Qwen et Code Llama
- Réglage fin LoRA pour une personnalisation efficace des modèles
- Intégration Hugging Face et prise en charge de la quantification (sur 4 et 8 bits)

**Objectifs d’apprentissage:**
- Maîtriser l’optimisation pour Apple Silicon en vue du déploiement de LLM
- Mettre en œuvre des techniques de réglage fin et de personnalisation des modèles
- Créer des applications d’IA d’entreprise avec des fonctions de confidentialité renforcées

---

## [Section 6 : Synthèse du flux de travail de développement de l’IA en périphérie](./06.workflow-synthesis.md)

### 🎯 Vue d’ensemble
Synthèse complète de tous les frameworks d’optimisation sous forme de flux de travail unifiés, de matrices de décision et de bonnes pratiques pour un déploiement de l’IA en périphérie prêt pour la production sur diverses plateformes et dans différents cas d’utilisation, notamment les environnements mobiles, de bureau et cloud.

**Thèmes principaux:**
- Architecture de flux de travail unifiée intégrant plusieurs frameworks d’optimisation
- Arbres de décision pour le choix des frameworks et analyse des compromis de performance
- Validation de l’état de préparation à la production et stratégies de déploiement complètes
- Stratégies pérennes pour les architectures matérielles et de modèles émergentes

**Objectifs d’apprentissage:**
- Maîtriser le choix systématique d’un framework en fonction des exigences et des contraintes
- Mettre en œuvre des pipelines d’IA en périphérie de qualité production avec une surveillance complète
- Concevoir des flux de travail adaptables qui évoluent avec les technologies et les exigences émergentes

---

## [Section 7 : Suite d’optimisation Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Vue d’ensemble
Présentation complète de Qualcomm QNN (Qualcomm Neural Network), un framework unifié d’inférence d’IA conçu pour tirer parti de l’architecture informatique hétérogène de Qualcomm, notamment le NPU Hexagon, le GPU Adreno et le CPU Kryo, afin d’offrir des performances et une efficacité énergétique maximales sur les appareils mobiles et en périphérie.

**Thèmes principaux:**
- Informatique hétérogène avec accès unifié au NPU, au GPU et au CPU
- Optimisation tenant compte du matériel pour les plateformes Snapdragon, avec répartition intelligente de la charge de travail
- Techniques de quantification avancées (INT8, INT16, précision mixte) pour le déploiement mobile
- Inférence écoénergétique optimisée pour les appareils alimentés par batterie et les applications en temps réel

**Objectifs d’apprentissage:**
- Maîtriser l’accélération matérielle Qualcomm pour le déploiement de l’IA mobile
- Mettre en œuvre des stratégies d’optimisation écoénergétiques pour l’informatique en périphérie
- Déployer des modèles prêts pour la production dans l’écosystème Qualcomm avec des performances optimales

---

## 🎯 Objectifs d’apprentissage du chapitre

À l’issue de ce chapitre complet, les lecteurs auront acquis :

### **Maîtrise technique**
- Une compréhension approfondie des limites de quantification et de leurs applications pratiques
- Une expérience pratique de plusieurs frameworks d’optimisation
- Des compétences en déploiement en production dans les environnements d’informatique en périphérie

### **Compréhension stratégique**
- La capacité à choisir des optimisations tenant compte du matériel
- La capacité à prendre des décisions éclairées sur les compromis de performance
- Des stratégies de déploiement et de surveillance adaptées aux entreprises

### **Repères de performance**

| Framework | Quantification | Utilisation mémoire | Gain de vitesse | Cas d’utilisation |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 Go | 2 à 3x | Déploiement multiplateforme |
| Olive | INT4 | réduction de 60 à 75 % | 2 à 6x | Flux de travail d’entreprise |
| OpenVINO | INT8/INT4 | réduction de 50 à 75 % | 2 à 5x | Optimisation matérielle Intel |
| QNN | INT8/INT4 | réduction de 50 à 80 % | 5 à 15x | Mobile Qualcomm/en périphérie |
| MLX | 4 bits | ~4 Go | 2 à 4x | Optimisation pour Apple Silicon |

## 🚀 Étapes suivantes et applications avancées

- [Atelier facultatif : exécuter des modèles de langage quantifiés sur le NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Exécutez un modèle GGUF quantifié sur le CPU ARM64 avec llama.cpp et essayez un
  benchmark ONNX distinct avec les paramètres du fournisseur CPU et Neutron.

Ce chapitre fournit des bases complètes pour :
- Développer des modèles personnalisés pour des domaines spécifiques
- Mener des recherches sur l’optimisation de l’IA en périphérie
- Développer des applications commerciales d’IA
- Déployer l’IA en périphérie à grande échelle dans les entreprises

Les connaissances acquises dans ces sept sections constituent une boîte à outils complète pour s’orienter dans le paysage en évolution rapide de l’optimisation et du déploiement des modèles d’IA en périphérie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->