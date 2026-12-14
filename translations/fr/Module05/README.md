# Chapitre 05 : SLMOps - Guide complet des opérations liées aux petits modèles de langage

## Vue d’ensemble

SLMOps (Opérations liées aux petits modèles de langage) représente une approche révolutionnaire du déploiement de l’IA qui privilégie l’efficacité, la rentabilité et les capacités d’informatique en périphérie. Ce guide complet couvre l’ensemble du cycle de vie des opérations SLM, de la compréhension des concepts fondamentaux à la mise en œuvre de déploiements prêts pour la production.

---

## [Section 1 : Introduction à SLMOps](./01.IntroduceSLMOps.md)

**Révolutionner les opérations d’IA en périphérie**

Ce chapitre fondamental présente le changement de paradigme : on passe des opérations d’IA traditionnelles à grande échelle aux opérations liées aux petits modèles de langage (SLMOps). Vous découvrirez comment SLMOps répond aux principaux défis du déploiement de l’IA à grande échelle, tout en garantissant la rentabilité et le respect des exigences en matière de confidentialité.

**Ce que vous apprendrez:**
- L’émergence et l’importance de SLMOps dans les stratégies d’IA modernes
- Comment les SLM comblent le fossé entre performances et efficacité des ressources
- Les principes opérationnels fondamentaux, notamment la gestion intelligente des ressources et une architecture donnant la priorité à la confidentialité
- Les défis concrets de mise en œuvre et leurs solutions
- L’impact stratégique sur l’activité et les avantages concurrentiels

**À retenir:** SLMOps démocratise le déploiement de l’IA en rendant les capacités avancées de traitement du langage accessibles aux organisations disposant d’une infrastructure technique limitée, ce qui permet d’accélérer les cycles de développement et de rendre les coûts opérationnels plus prévisibles.

---

## [Section 2 : Distillation de modèles — de la théorie à la pratique](./02.SLMOps-Distillation.md)

**Créer des modèles efficaces grâce au transfert de connaissances**

La distillation de modèles est la technique fondamentale pour créer des modèles plus petits et plus efficaces qui conservent les performances de leurs équivalents plus volumineux. Ce chapitre propose un guide complet pour mettre en œuvre des flux de travail de distillation qui transfèrent les connaissances de grands modèles enseignants vers des modèles étudiants compacts.

**Ce que vous apprendrez:**
- Les concepts fondamentaux et les avantages de la distillation de modèles
- Le processus de distillation en deux étapes : génération de données synthétiques et entraînement du modèle étudiant
- Des stratégies de mise en œuvre pratiques avec des modèles de pointe tels que DeepSeek V3 et Phi-4-mini
- Les flux de travail de distillation dans Azure ML, avec des exemples pratiques
- Les bonnes pratiques pour le réglage des hyperparamètres et les stratégies d’évaluation
- Des études de cas concrètes illustrant des améliorations significatives des coûts et des performances

**À retenir:** La distillation de modèles permet aux organisations de réduire de 85 % le temps d’inférence et de 95 % les besoins en mémoire, tout en conservant 92 % de la précision du modèle d’origine, ce qui rend les capacités avancées de l’IA concrètement déployables.

---

## [Section 3 : Réglage fin — personnaliser les modèles pour des tâches spécifiques](./03.SLMOps-Finetuing.md)

**Adapter les modèles préentraînés à vos besoins spécifiques**

Le réglage fin transforme des modèles polyvalents en solutions spécialisées adaptées à vos cas d’utilisation et domaines spécifiques. Ce chapitre couvre tout, du réglage élémentaire des paramètres aux techniques avancées comme LoRA et QLoRA, pour personnaliser efficacement les modèles.

**Ce que vous apprendrez:**
- Un aperçu complet des méthodes de réglage fin et de leurs applications
- Les différents types de réglage fin : réglage fin complet, réglage fin efficace en paramètres (PEFT), et approches spécifiques aux tâches
- Une mise en œuvre pratique avec Microsoft Olive et des exemples concrets
- Des techniques avancées, notamment l’entraînement avec plusieurs adaptateurs et l’optimisation des hyperparamètres
- Les bonnes pratiques pour la préparation des données, la configuration de l’entraînement et la gestion des ressources
- Les défis courants et les solutions éprouvées pour mener à bien des projets de réglage fin

**À retenir:** Le réglage fin à l’aide d’outils comme Microsoft Olive permet aux organisations d’adapter efficacement des modèles préentraînés à leurs besoins spécifiques, tout en optimisant les performances et l’utilisation des ressources. L’IA de pointe devient ainsi accessible dans des applications variées.

---

## [Section 4 : Déploiement — mise en œuvre de modèles prêts pour la production](./04.SLMOps.Deployment.md)

**Mettre en production des modèles réglés finement avec Foundry Local**

Le dernier chapitre porte sur la phase essentielle du déploiement et couvre la conversion des modèles, la quantification et la configuration pour la production. Vous apprendrez à déployer des modèles quantifiés et réglés finement avec Foundry Local afin d’optimiser les performances et l’utilisation des ressources.

**Ce que vous apprendrez:**
- Les procédures complètes de configuration de l’environnement et d’installation des outils
- Les techniques de conversion et de quantification des modèles adaptées à différents scénarios de déploiement
- La configuration du déploiement avec Foundry Local et les optimisations propres à chaque modèle
- Les méthodes d’évaluation des performances et de validation de la qualité
- Le dépannage des problèmes de déploiement courants et les stratégies d’optimisation
- Les bonnes pratiques de surveillance et de maintenance en production

**À retenir:** Une configuration de déploiement adéquate associée à des techniques de quantification peut réduire la taille jusqu’à 75 % tout en préservant une qualité de modèle acceptable, permettant ainsi des déploiements efficaces en production sur différentes configurations matérielles.

---

## Pour commencer

Ce guide vous accompagne tout au long du parcours SLMOps, de la compréhension des concepts fondamentaux à la mise en œuvre de déploiements prêts pour la production. Chaque chapitre s’appuie sur le précédent et apporte à la fois des connaissances théoriques et des compétences pratiques de mise en œuvre.

Que vous soyez spécialiste des données souhaitant optimiser le déploiement de modèles, ingénieur DevOps chargé de mettre en œuvre des opérations d’IA ou responsable technique évaluant SLMOps pour votre organisation, ce guide complet vous apporte les connaissances et les outils nécessaires pour mettre en œuvre avec succès les opérations liées aux petits modèles de langage.

**Prêt à commencer?** Commencez par le chapitre 1 pour comprendre les principes fondamentaux de SLMOps et acquérir les bases nécessaires aux techniques avancées de mise en œuvre présentées dans les chapitres suivants.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->