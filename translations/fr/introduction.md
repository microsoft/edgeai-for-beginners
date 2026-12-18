# Introduction à l’IA en périphérie pour les débutants

![Introduction à l’IA en périphérie](../../translated_images/fr/cover.eb18d1b9605d754b.webp)

Bienvenue dans votre parcours vers l’ **intelligence artificielle en périphérie** – une approche révolutionnaire qui apporte la puissance de l’IA directement là où les données sont créées et où les décisions doivent être prises. Cette introduction posera les bases pour comprendre pourquoi l’IA en périphérie représente l’avenir de l’informatique intelligente et comment vous pouvez maîtriser sa mise en œuvre.

## Qu’est-ce que l’IA en périphérie ?

L’IA en périphérie marque un changement fondamental par rapport au traitement traditionnel de l’IA dans le cloud, en faveur d’une **intelligence locale, directement sur l’appareil**. Au lieu d’envoyer les données à des serveurs distants, l’IA en périphérie traite les informations directement sur les appareils périphériques : smartphones, capteurs IoT, équipements industriels, véhicules autonomes et systèmes embarqués.

### Le paradigme de l’IA en périphérie

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Lorsqu’une application effectue une inférence localement au lieu d’appeler un service cloud, elle peut éviter cet aller-retour réseau :
- **Une latence plus faible** lorsque le modèle et les données requises sont disponibles localement ; le temps de réponse réel dépend de l’appareil et de la charge de travail
- **Une meilleure maîtrise des données** car une application peut les traiter localement au lieu de les envoyer à un service cloud
- **Un fonctionnement hors ligne** lorsque l’application, le modèle et ses dépendances ne nécessitent pas de connexion réseau
- **Moins de transferts de données** et potentiellement moins de calcul dans le cloud, en contrepartie des coûts liés au matériel local, à l’énergie et à la maintenance

## Pourquoi l’IA en périphérie est importante aujourd’hui

### La convergence parfaite de l’innovation

Trois tendances technologiques ont convergé pour rendre l’IA en périphérie non seulement possible, mais essentielle :

1. **Révolution matérielle**: Les chipsets modernes (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) intègrent désormais l’accélération de l’IA dans des formats compacts et économes en énergie
2. **Optimisation des modèles**: Les petits modèles de langage (SLM) peuvent réduire les exigences de déploiement, mais la qualité et l’utilisation des ressources dépendent du modèle, de la tâche, du matériel et de la méthode d’optimisation
3. **Demande du monde réel**: Les secteurs ont besoin d’une IA instantanée, privée et fiable, que les solutions cloud ne peuvent pas fournir

### Facteurs clés pour les entreprises

**Confidentialité et conformité**
- Santé : protéger les informations des patients et respecter les exigences applicables à l’organisation et au déploiement
- Finance : appliquer les exigences de gouvernance des données et de résidence des données au traitement des transactions
- Industrie manufacturière : protéger les données opérationnelles et propriétaires contre les accès non autorisés

**Exigences de performance**
- Véhicules autonomes : des décisions vitales en quelques millisecondes
- Automatisation industrielle : contrôle qualité et surveillance de la sécurité en temps réel
- Jeux vidéo et RA/RV : les expériences immersives exigent une latence imperceptible

**Efficacité économique**
- Télécommunications : traitement local de millions de relevés de capteurs IoT
- Commerce de détail : analyses en magasin sans coûts exorbitants de bande passante
- Villes intelligentes : intelligence distribuée sur des milliers d’appareils

## Les secteurs transformés par l’IA en périphérie

### 🏭 **Industrie manufacturière et Industrie 4.0**
- **Maintenance prédictive**: Les modèles d’IA exécutés sur les équipements industriels prédisent les pannes avant qu’elles ne surviennent
- **Contrôle qualité**: Détection des défauts en temps réel sur les lignes de production
- **Surveillance de la sécurité**: Détection immédiate des dangers et intervention
- **Chaîne d’approvisionnement**: Gestion intelligente des stocks à chaque maillon

**Exemple de cas d’usage**: Un modèle local peut analyser les données des capteurs d’un équipement et aider à signaler les situations qu’une équipe de maintenance devra examiner.

### 🏥 **Santé et dispositifs médicaux**
- **Imagerie diagnostique**: Analyse des radiographies et des IRM par l’IA au point de soin
- **Surveillance des patients**: Évaluation continue de la santé par des appareils portables
- **Assistance chirurgicale**: Conseils en temps réel pendant les interventions
- **Découverte de médicaments**: Traitement local des simulations moléculaires

**Exemple de cas d’usage**: Un flux de travail d’imagerie peut exécuter un modèle à proximité de l’appareil afin d’aider à prioriser les images à soumettre à l’examen clinique. Toute utilisation clinique nécessite une validation et une supervision appropriées.

### 🚗 **Systèmes autonomes et transports**
- **Véhicules autonomes**: Prise de décisions en une fraction de seconde pour la navigation et la sécurité
- **Gestion de la circulation**: Contrôle intelligent des carrefours et fluidification du trafic
- **Opérations de flotte**: Optimisation des itinéraires et surveillance de l’état des véhicules en temps réel
- **Logistique**: Robots autonomes d’entrepôt et systèmes de livraison

**Exemple de cas d’usage**: Un véhicule peut traiter localement les données de ses capteurs afin de prendre en charge la navigation et les fonctions d’aide à la conduite. Les systèmes critiques pour la sécurité nécessitent une validation rigoureuse.

### 🏙️ **Villes intelligentes et infrastructures**
- **Sécurité publique**: Détection des menaces et intervention d’urgence en temps réel
- **Gestion de l’énergie**: Optimisation des réseaux intelligents et intégration des énergies renouvelables
- **Surveillance environnementale**: Suivi de la qualité de l’air, de la pollution sonore et du climat
- **Urbanisme**: Analyse des flux de circulation et optimisation des infrastructures

**Exemple de cas d’usage**: Un système de gestion du trafic peut traiter localement les données des caméras ou des capteurs et ne partager que les informations nécessaires à la gestion de la circulation.

### 📱 **Technologies grand public et mobiles**
- **IA sur smartphone**: Photographie améliorée, assistants vocaux et personnalisation
- **Maisons intelligentes**: Systèmes intelligents d’automatisation et de sécurité
- **Appareils portables**: Surveillance de la santé et optimisation de la forme physique
- **Jeux vidéo**: Amélioration des graphismes et optimisation du jeu en temps réel

**Exemple de cas d’usage**: Les téléphones et les PC peuvent exécuter localement des modèles d’image et de langage pour des fonctions comme l’amélioration d’image ou la traduction.

## Petits modèles de langage : le moteur de l’IA en périphérie

### Que sont les petits modèles de langage (SLM)?

Les petits modèles de langage (SLM) sont des modèles de langage conçus ou adaptés pour utiliser moins de ressources que de nombreux grands modèles de langage. Leur taille et leurs capacités varient selon le modèle :

- **Phi-4**: Un modèle de 14 milliards de paramètres conçu pour le raisonnement et les tâches linguistiques
- **Gemma 3**: La famille de modèles de Google, dont les variantes offrent des tailles et des capacités différentes
- **Mistral**: Une famille de modèles de langage ; vérifiez la licence du modèle sélectionné et ses exigences de déploiement
- **Qwen**: Une famille de modèles multilingues dont les capacités et les licences varient selon la version

### Les avantages des SLM

| Caractéristique | Grands modèles de langage | Petits modèles de langage |
|------------|----------------------|----------------------|
| **Taille** | Souvent élevée, mais variable selon le modèle | Souvent plus petite, mais variable selon le modèle |
| **Mémoire** | Dépend du modèle, du contexte et de la configuration de service | Dépend du modèle, de la quantification, du contexte et de l’environnement d’exécution |
| **Vitesse d’inférence** | À mesurer pour le modèle et la charge de travail | À mesurer sur l’appareil cible et pour la charge de travail |
| **Déploiement** | Hébergés généralement sur des serveurs | Peuvent fonctionner sur des PC, des téléphones ou des appareils embarqués répondant à leurs exigences |
| **Coût** | Peut inclure des coûts récurrents d’hébergement et d’utilisation | Évite certains coûts d’inférence dans le cloud, mais nécessite toujours du matériel local et de l’énergie |
| **Confidentialité** | Le traitement des données dépend du service et de sa configuration | Le traitement local peut conserver les données sur l’appareil si l’application est configurée à cet effet |

### Vérification des performances en conditions réelles

Les SLM peuvent effectuer des tâches utiles sur du matériel aux ressources limitées, mais aucune mesure de performance unique ne s’applique à tous les modèles et à toutes les tâches. Comparez les candidats à l’aide d’invites représentatives et mesurez la latence, la qualité et l’utilisation des ressources sur le matériel que vous comptez déployer.

Selon le modèle et l’environnement d’exécution, les applications SLM peuvent prendre en charge la conversation, l’assistance au codage, la traduction et la synthèse de documents.

## Objectifs d’apprentissage

À la fin de cette formation EdgeAI pour débutants, vous pourrez :

### 🎯 **Connaissances fondamentales**
- Comprendre les facteurs techniques et commerciaux qui motivent l’adoption de l’IA en périphérie
- Comparer les architectures d’IA en périphérie et dans le cloud, ainsi que leurs cas d’usage respectifs
- Identifier les caractéristiques et les capacités des différentes familles de SLM
- Analyser les exigences matérielles du déploiement de l’IA en périphérie

### 🛠️ **Compétences techniques**
- Déployer des SLM sur diverses plateformes (Windows, mobile, embarqué, hybride cloud-périphérie)
- Optimiser les modèles pour les contraintes de l’IA en périphérie à l’aide de la quantification, de l’élagage et de la compression
- Mettre en œuvre des applications d’IA en périphérie prêtes pour la production, avec surveillance et mise à l’échelle
- Créer des systèmes multi-agents et des infrastructures d’appel de fonctions pour les flux de travail complexes

### 🏗️ **Mise en œuvre pratique**
- Créer des applications de conversation avec changement de modèle local et gestion des conversations
- Développer des systèmes RAG (génération augmentée par récupération) avec traitement local des documents
- Créer des routeurs de modèles qui sélectionnent intelligemment les modèles d’IA spécialisés
- Concevoir des infrastructures d’API avec diffusion en continu, surveillance de l’état et gestion des erreurs

### 🚀 **Déploiement en production**
- Mettre en place des pipelines SLMOps pour le contrôle des versions, les tests et le déploiement des modèles
- Mettre en œuvre les bonnes pratiques de sécurité pour les applications d’IA en périphérie
- Concevoir des architectures évolutives qui équilibrent le traitement en périphérie et dans le cloud
- Créer des stratégies de surveillance et de maintenance pour les systèmes d’IA en périphérie en production

## Résultats d’apprentissage

À la fin de la formation, vous serez en mesure de :

### **Maîtrise technique**
✅ **Déployer des solutions d’IA en périphérie prêtes pour la production** sur Windows, les appareils mobiles et les plateformes embarquées  
✅ **Évaluer l’optimisation des modèles en fonction des contraintes de l’IA en périphérie**, notamment ses effets sur la taille, la latence et la qualité des tâches
✅ **Créer des systèmes d’agents intelligents** avec appel de fonctions et orchestration de plusieurs modèles  
✅ **Créer des architectures hybrides évolutives entre la périphérie et le cloud** pour les applications d’entreprise

### **Applications sectorielles**
✅ **Concevoir des solutions pour l’industrie manufacturière** pour la maintenance prédictive et le contrôle qualité  
✅ **Développer des applications de santé** avec un traitement des données des patients conforme aux exigences de confidentialité  
✅ **Créer des systèmes automobiles** pour la prise de décision en temps réel et la sécurité  
✅ **Créer des infrastructures pour les villes intelligentes** pour la circulation, la sécurité et la surveillance environnementale

### **Évolution de carrière**
✅ **Architecte de solutions d’IA en périphérie**: Concevoir des stratégies complètes d’IA en périphérie  
✅ **Ingénieur en apprentissage automatique (Spécialisation en périphérie)**: Optimiser et déployer des modèles dans des environnements périphériques  
✅ **Développeur en IA pour l’IoT**: Créer des systèmes IoT intelligents avec traitement local  
✅ **Développeur en IA mobile**: Créer des applications mobiles utilisant l’IA avec inférence locale

## Structure de la formation

Cette formation suit une **progression vers la maîtrise**:

### **Phase 1 : Fondements** (Modules 01-02)
Acquérir une compréhension conceptuelle et découvrir les familles de modèles

### **Phase 2 : Mise en œuvre** (Modules 03-04) 
Maîtriser les techniques de déploiement et d’optimisation

### **Phase 3 : Production** (Modules 05-06)
Découvrir SLMOps et les infrastructures avancées pour agents

### **Phase 4 : Spécialisation** (Modules 07-08)
Mise en œuvre propre à chaque plateforme et exemples complets

## Indicateurs de réussite

Suivez vos progrès à l’aide de ces résultats concrets :

- **Projets de portfolio**: Réaliser et documenter une ou plusieurs applications d’exemple
- **Mesures de performance**: Mesurer la latence du modèle et l’utilisation des ressources sur l’appareil périphérique de votre choix
- **Cibles de déploiement**: Applications fonctionnant sur Windows, les appareils mobiles et les plateformes embarquées
- **Préparation pour l’entreprise**: Solutions intégrant des infrastructures de surveillance, de mise à l’échelle et de sécurité

## Pour commencer

Prêt à transformer votre compréhension du déploiement de l’IA ? Votre parcours commence par le **[Module 01 : Principes fondamentaux de l’IA en périphérie](./Module01/README.md)**, où vous découvrirez les fondements techniques qui rendent l’IA en périphérie possible et étudierez des exemples concrets issus des leaders du secteur.

**Étape suivante**: [📚 Module 01 - Principes fondamentaux de l’IA en périphérie →](./Module01/README.md)

---

**L’avenir de l’IA est local, immédiat et privé. Maîtrisez l’IA en périphérie pour créer la prochaine génération d’applications intelligentes.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->