# Module 08 : Exemples — Guide de développement Foundry Local

## Présentation

Cette collection complète présente à la fois les approches **Foundry Local SDK** et les **commandes shell** pour créer des applications d’IA prêtes pour la production. Chaque exemple met en évidence différents aspects du développement de l’IA en périphérie, de l’intégration REST de base aux systèmes multi-agents avancés.

Les exemples Python utilisent Foundry Local Python SDK 2.5.0. Ils initialisent
`FoundryLocalManager`, téléchargent explicitement/pour charger un modèle du catalogue, démarrer le
service HTTP facultatif, et utilisent `manager.urls[0]` pour les requêtes compatibles avec OpenAI.
Les clients externes peuvent utiliser le point de terminaison indiqué par `foundry server status`.

## Approche de développement : SDK ou commandes shell

### Utilisez Foundry Local SDK lorsque :

- **Contrôle programmatique**: Vous avez besoin d’un contrôle complet du cycle de vie des agents, de l’évaluation ou des flux de travail de déploiement
- **Outils personnalisés**: Vous créez des automatisations autour de Foundry Local (CI/CD, intégration et orchestration multi-agents)
- **Accès granulaire**: Vous avez besoin de métadonnées détaillées sur les agents, de gestion des versions ou d’un contrôle du moteur d’évaluation
- **Intégration Python**: Vous travaillez dans des environnements fortement axés sur Python ou intégrez la logique Foundry à des applications plus vastes
- **Flux de travail d’entreprise**: Vous mettez en œuvre des flux de travail modulaires et des pipelines d’évaluation reproductibles conformes aux architectures de référence Microsoft

### Utilisez les commandes shell lorsque :

- **Tests rapides**: Vous effectuez des tests locaux rapides, lancez des agents manuellement ou vérifiez la configuration
- **Simplicité de l’interface CLI**: Vous avez besoin d’opérations CLI simples pour démarrer/et arrêter des agents, consulter les journaux ou effectuer des évaluations de base
- **Automatisation légère**: Vous écrivez des scripts d’automatisation simples sans nécessiter une intégration complète du SDK
- **Itération rapide**: Vous effectuez des cycles de débogage et de développement, en particulier dans des environnements contraints ou lors de déploiements au niveau des groupes de ressources
- **Configuration et validation**: Configuration initiale de l’environnement et tâches de vérification rapide

## Bonnes pratiques et flux de travail recommandé

Sur la base des principes de gestion du cycle de vie des agents, de suivi des dépendances et de reproductibilité selon le principe du moindre privilège :

### Phase 1 : bases et configuration
1. **Commencez par les commandes shell** pour la configuration initiale et une validation rapide
2. **Vérifiez l’environnement** à l’aide des outils CLI et d’un déploiement de modèle de base
3. **Testez la connectivité** avec de simples appels REST et des vérifications d’état

### Phase 2 : développement et intégration
1. **Passez au SDK** pour des flux de travail évolutifs et traçables
2. **Mettez en œuvre un contrôle programmatique** pour les interactions complexes entre agents
3. **Créez des outils personnalisés** pour des modèles prêts à être partagés avec la communauté et l’intégration Azure OpenAI

### Phase 3 : production et mise à l’échelle
1. **Approche hybride** combinant la CLI pour les opérations et le SDK pour la logique applicative
2. **Intégration d’entreprise** avec surveillance, journalisation et pipelines de déploiement
3. **Contribution à la communauté** grâce à des modèles réutilisables et aux bonnes pratiques

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->