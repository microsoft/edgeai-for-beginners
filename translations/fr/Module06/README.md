# Chapitre 06 : Systèmes agentiques SLM : aperçu complet

Ce chapitre présente les agents d’IA et les petits modèles de langage (SLM) à travers trois leçons : les concepts d’agent et une intégration locale documentée, l’appel de fonctions et le Model Context Protocol (MCP). Les exemples distinguent le code Python exécutable des comparaisons conceptuelles afin que vous puissiez vérifier chaque API dans sa documentation actuelle.

## [Section 1 : Fondements des agents d’IA et des petits modèles de langage](./01.IntroduceAgent.md)

La première section présente les concepts d’agent, les petits modèles et les compromis liés au déploiement en périphérie. Elle comprend un exemple Python documenté qui utilise Microsoft Agent Framework avec Foundry Local. Les comparaisons avec d’autres environnements d’exécution sont conceptuelles ; il ne s’agit ni d’instructions d’installation ni d’exemples d’API vérifiés.

### Concepts clés abordés :
- **Concepts d’agent**: Comment les modèles, les outils et les applications fonctionnent ensemble
- **Fondamentaux des SLM**: Comment la taille et les capacités des modèles locaux influent sur les exigences de l’appareil
- **Compromis liés au déploiement en périphérie**: Éléments à prendre en compte concernant les formats de modèle, le matériel et l’inférence locale
- **Intégration documentée**: Un exemple Python pour connecter un agent à Foundry Local

La leçon décrit d’autres approches d’exécution à un niveau conceptuel. Elle ne prétend pas que le traitement local suffit à garantir la confidentialité, la sécurité ou le fonctionnement hors ligne.

## [Section 2 : Appel de fonctions dans les petits modèles de langage](./02.FunctionCalling.md)

La deuxième section approfondit les **capacités d’appel de fonctions**, le mécanisme qui transforme des modèles de langage statiques en agents d’IA dynamiques capables d’interagir avec le monde réel. Cette analyse technique détaillée couvre l’ensemble du flux de travail, de la détection de l’intention à l’intégration de la réponse.

### Principaux domaines d’implémentation :
- **Flux de travail systématique**: Analyse détaillée de l’intégration des outils, de la définition des fonctions, de la détection de l’intention, de la génération de sorties JSON et de l’exécution externe
- **Intégration de Foundry Local**: Un exemple Python utilisant le SDK actuel et le format de requête d’appel d’outils compatible avec OpenAI
- **Modèles conceptuels**: Exemples d’outils personnalisés, de flux de travail en plusieurs étapes et de validation côté application
- **Considérations pour la mise en production**: Limitation du débit, journalisation d’audit, mesures de sécurité et stratégies d’optimisation des performances

La leçon distingue l’exemple exécutable de Foundry Local des intégrations conceptuelles ou hébergées à l’extérieur, qui nécessitent leur propre configuration actuelle de packages et de services.

## [Section 3 : Model Context Protocol (MCP) Intégration](./03.IntroduceMCP.md)

La dernière section présente le **Model Context Protocol (MCP)**, une norme ouverte permettant de connecter des applications d’IA à des outils et à des données. Ses exemples utilisent le SDK Python officiel `mcp` 2.3.0 et couvrent stdio ainsi que le transport Streamable HTTP actuel.

### Points clés de l’intégration :
- **Architecture du protocole**: Hôtes, clients, serveurs et outils, ressources et invites qu’ils exposent
- **Flux actuel du protocole**: Métadonnées de découverte, requêtes HTTP POST sans état et réponses limitées à la portée de la requête
- **Transports**: stdio pour les sous-processus locaux et Streamable HTTP pour l’accès réseau ; l’ancien flux GET est obsolète
- **Sécurité**: Validation de l’origine, liaison locale, authentification, sorties d’outils non fiables et mise en bac à sable

MCP est indépendant de la taille du modèle et du fournisseur. La connexion à un serveur ne rend pas automatiquement ses outils sûrs ; l’application hôte doit valider les sorties et contrôler les autorisations.

## Implications stratégiques

Ensemble, ces trois sections progressent des fondamentaux des agents à l’interopérabilité MCP, en passant par l’appel de fonctions :

- **Choix du modèle** concilie la qualité des tâches et les contraintes de l’appareil
- **Outils contrôlés par l’application** peuvent étendre les capacités d’un modèle
- **MCP** fournit un protocole commun pour connecter les clients et les serveurs
- **Les contrôles de sécurité** relèvent toujours de la responsabilité de l’application et du serveur

Les leçons s’appuient sur une intégration locale documentée lorsqu’elle est disponible et signalent clairement les modèles de code non vérifiés comme étant conceptuels. Vérifiez les versions des packages, les capacités du modèle et le comportement en matière de sécurité avant d’adapter les exemples à une application.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->