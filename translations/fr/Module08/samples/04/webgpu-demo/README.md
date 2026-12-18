# Démo WebGPU + ONNX Runtime

Cette démo montre comment exécuter des modèles d’IA directement dans le navigateur à l’aide de WebGPU pour l’accélération matérielle et d’ONNX Runtime Web.

## Ce que cette démo présente

- **IA dans le navigateur**: Exécuter les modèles entièrement dans le navigateur
- **Accélération WebGPU**: Inférence accélérée par le matériel, lorsqu’elle est disponible
- **Priorité à la confidentialité**: Aucune donnée ne quitte votre appareil
- **Aucune installation**: Fonctionne dans tout navigateur compatible
- **Solution de repli transparente**: Utilise le processeur si WebGPU n’est pas disponible

## Prérequis

**Compatibilité des navigateurs:**
- Chrome/Edge 113+ avec WebGPU activé
- Vérifier l’état de WebGPU : `chrome://gpu`
- Activer WebGPU : `chrome://flags/#enable-unsafe-webgpu`

## Exécuter la démo

### Option 1 : serveur local (Recommandé)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Option 2 : Live Server de VS Code

1. Installez l’extension « Live Server » dans VS Code
2. Faites un clic droit `index.html` → « Ouvrir avec Live Server »
3. La démo s’ouvre automatiquement dans le navigateur

## Ce que vous verrez

1. **Détection de WebGPU**: Vérifie la compatibilité du navigateur
2. **Chargement du modèle**: Télécharge et initialise le classificateur MNIST
3. **Exécution de l’inférence**: Effectue une prédiction sur des données d’exemple
4. **Mesures de performance**: Affiche le temps de chargement et la vitesse d’inférence
5. **Affichage des résultats**: Confiance de la prédiction et résultats bruts

## Performances attendues

| Fournisseur d’exécution | Chargement du modèle | Inférence | Remarques |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5s | ~10-50ms | Accélération matérielle |
| **Processeur (WASM)** | ~2-5s | ~50-200ms | Solution de repli logicielle |

## Dépannage

**WebGPU n’est pas disponible:**
- Mettez Chrome à jour/Edge 113+
- Activez WebGPU dans `chrome://flags`
- Vérifiez que les pilotes GPU sont à jour
- La démo utilisera automatiquement le processeur en solution de repli

**Erreurs de chargement:**
- Vérifiez que vous utilisez un serveur HTTP (et non file://)
- Vérifiez la connexion réseau pour le téléchargement du modèle
- Vérifiez que CORS ne bloque pas le modèle ONNX

**Problèmes de performances:**
- WebGPU offre une accélération considérable par rapport au processeur
- La première exécution peut être plus lente en raison du téléchargement du modèle
- Les exécutions suivantes utilisent le cache du navigateur

## Intégration avec Foundry Local

Cette démo WebGPU complète Foundry Local en présentant :

- **Inférence côté client** pour une confidentialité optimale
- **Fonctionnement hors ligne** lorsqu’Internet n’est pas disponible  
- **Déploiement en périphérie** pour les environnements aux ressources limitées
- **Architectures hybrides** combinant l’inférence locale et serveur

Pour les applications en production, envisagez de :
- Utiliser Foundry Local pour l’inférence côté serveur
- Utiliser WebGPU pour le prétraitement côté client/post-traitement
- Mettre en œuvre un routage intelligent entre l’inférence locale/et distante

## Détails techniques

**Modèle utilisé:**
- Classificateur de chiffres MNIST (Format ONNX)
- Entrée : images en niveaux de gris de 28x28
- Sortie : distribution de probabilités à 10 classes
- Taille : ~500KB (téléchargement rapide)

**ONNX Runtime Web:**
- Fournisseur d’exécution WebGPU pour l’accélération GPU
- Fournisseur d’exécution WASM pour la solution de repli sur le processeur
- Optimisation automatique et optimisation du graphe

**API du navigateur:**
- WebGPU pour l’accès au matériel
- Web Workers pour le traitement en arrière-plan (amélioration future)
- WebAssembly pour un calcul efficace

## Étapes suivantes

- Essayez avec des modèles ONNX personnalisés
- Mettez en œuvre le téléversement et la classification de vraies images
- Ajoutez l’inférence en continu pour les modèles plus volumineux
- Intégrez la caméra/et l’entrée microphone

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->