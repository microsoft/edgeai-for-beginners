# Exemple de chat Windows 11 - Foundry Local

Cet exemple Electron fournit une petite interface de chat de bureau pour un modèle exécuté
sur votre ordinateur. Electron combine une interface web et une application de bureau.
Commencez ici pour découvrir le chargement des modèles, les requêtes de chat et un pont
à accès restreint entre l’interface et le processus principal de l’application.

L’exemple utilise le SDK JavaScript Foundry Local **2.5.0**. Il démarre le
service HTTP local facultatif du SDK et envoie des requêtes compatibles avec OpenAI en utilisant l’ **modèle résolu
ID**, et non l’alias du catalogue. Il n’utilise aucun modèle cloud et ne nécessite aucune clé cloud.

## Prérequis

Utilisez Windows 11 sur du matériel x64 ou ARM64, avec au moins 8 Go de RAM et 10 Go d’espace
de stockage libre. Les modèles plus volumineux nécessitent davantage de mémoire. Un accès Internet est nécessaire pour installer
les dépendances et télécharger un modèle ; les réponses sont générées localement.

Installez [Node.js 26 LTS](https://nodejs.org/en/download) avec npm **11.21.3 ou une version ultérieure**,
et Git. Node.js 26.15.0 et npm 11.21.3 ont été utilisés pour les vérifications ci-dessous. Le paquet
prend en charge Node.js 22.12 ou une version ultérieure, mais utilisez une version LTS prise en charge plutôt qu’une version
en fin de vie. Electron est une dépendance du projet, vous n’avez donc pas besoin d’une installation globale d’
Electron.

Pour les vérifications facultatives du catalogue en ligne de commande, installez Foundry Local **2.5.0**
en suivant les instructions de [Foundry Local](https://foundrylocal.ai).
L’application utilise son propre gestionnaire SDK ; démarrer un serveur CLI distinct
ne configure pas le point de terminaison de l’application.

## Configuration et exécution

Ouvrez PowerShell dans le dépôt cloné, puis accédez au répertoire de l’exemple.
Exécutez les commandes suivantes dans ce répertoire afin qu’elles utilisent le manifeste de l’exemple.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installe les versions exactes des dépendances indiquées dans `package-lock.json`. Le
manifeste enregistre également l’approbation du script d’installation native de Foundry Local
pour les versions récentes de npm. Cet exemple crée des programmes d’installation NSIS et des exécutables
portables ; il n’a donc pas besoin des paquets d’installation Squirrel d’electron-builder.
La configuration de l’exemple `.npmrc` définit `legacy-peer-deps=true`, ce qui empêche npm d’installer automatiquement
ces paquets pairs inutilisés. Exécutez les commandes npm depuis ce répertoire
afin que npm utilise ce paramètre.

Au premier lancement, le modèle est téléchargé et chargé `qwen3-0.6b` avant l’ouverture de la fenêtre.
Cela peut prendre plusieurs minutes. La disponibilité dans le catalogue dépend de votre matériel
et peut changer ; la présence d’un modèle local dans la liste ne garantit aucune politique cloud de cycle de vie
ou de dépréciation.

Sélectionnez **Modèle local** et **Charger le modèle** pour changer de modèle. Saisissez une question et
sélectionnez **Envoyer le message**. Les réponses apparaissent une fois la génération terminée (cette interface
ne diffuse pas les jetons en continu). **Nouvelle conversation** efface le contexte de chat actuel.
Changer de modèle démarre également une nouvelle conversation.

### Versions des dépendances

Le fichier de verrouillage enregistre les versions testées ci-dessous (vérifiées le 13 décembre 2026).
Electron et OpenAI utilisent des plages avec caret dans le manifeste, ce qui permet les mises à jour au sein
de la même version majeure lorsque vous mettez volontairement à jour le fichier de verrouillage. `npm ci`
continue d’utiliser les versions testées.

| Paquet | Version testée | Dernière version GA vérifiée |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [SDK JavaScript OpenAI](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [SDK Foundry Local](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Les dernières versions GA d’Electron 45.7.0 et d’OpenAI 7.74.0 n’ont pas encore été
validées avec cet exemple. Aucun paquet préliminaire n’est requis. L’application utilise
le module intégré de Node.js `crypto.randomUUID()` au lieu d’une dépendance UUID distincte.

## Fonctionnement de l’exemple

Le moteur de rendu est la page web affichée dans Electron. Il ne peut accéder directement ni à Node.js ni
au modèle. Le script preload expose un petit ensemble de méthodes de
communication interprocessus (IPC) afin que la page puisse demander le chargement du modèle et effectuer des requêtes de chat.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

Le SDK résout l’alias du catalogue, télécharge et charge le modèle sélectionné, puis
démarre son service web intégré. Le processus principal transmet `model.id` au client OpenAI.
Les références aux modèles restent dans le processus principal ; seules les informations de modèle sérialisables
traversent le pont IPC.

Le SDK OpenAI prend toujours en charge `chat.completions.create()`, qui correspond au point de terminaison de Foundry
Local. `/v1/chat/completions` La mise à jour du client ne nécessite pas de
faire passer cet exemple à une API cloud. `electron-store` expose désormais une exportation ES module
accessible sous la forme de `.default` depuis le processus principal CommonJS.

## Développement et empaquetage

Utilisez le mode développement pour ouvrir les outils de développement d’Electron. Les tests unitaires utilisent le
exécuteur de tests intégré à Node.js et ne nécessitent aucun framework de test distinct.

```powershell
npm run dev
npm test
npm run test:smoke
```

Le test de fumée ouvre l’application réelle avec un profil de paramètres temporaire,
charge le SDK natif, vérifie le catalogue et le pont preload, puis se termine. Il
ne télécharge aucun modèle et ne génère aucune réponse ; vos conversations enregistrées restent
inchangées. Les tests unitaires envoient également une véritable requête du SDK OpenAI à un serveur de test local ; cette vérification ne teste pas
l’inférence d’un modèle. Aucune commande de lint JavaScript n’est
configurée.

Effectuez la compilation sous Windows pour les cibles Windows, en utilisant la même architecture que celle de la
machine sur laquelle vous avez installé les dépendances (x64 sur x64, ARM64 sur ARM64). L’étape d’
installation du SDK prépare les bibliothèques natives pour cette machine ; ne réutilisez pas son
`node_modules` répertoire pour une autre architecture. L’icône par défaut d’Electron est utilisée ;
aucune icône personnalisée ni ressource d’installation n’est nécessaire. L’archive d’application
(ASAR) est désactivée pour cet exemple afin que les chemins vers les bibliothèques natives du SDK pointent vers de
vrais fichiers sur le disque.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Le programme d’installation produit n’est pas signé et cet exemple pédagogique ne comporte aucun service de publication
de mises à jour ni aucune dépendance à un mécanisme de mise à jour automatique. Il ne s’agit pas d’une
application prête pour la production.

Sous Windows 11 x64, l’installation propre, les 10 tests d’API unitaires, le test de fumée Electron,/le test de l’API, le point de terminaison HTTP natif
et l’empaquetage non assemblé `/v1/models` ainsi que les empaquetages NSIS et portable ont réussi. Après la mise à jour des dépendances des outils de compilation décrite
ci-dessous, l’installation propre, les tests d’API unitaires,
le test de fumée, la compilation non assemblée/et les empaquetages NSIS et portable ont de nouveau réussi. La compilation non assemblée
contenait les mêmes fichiers qu’avant la mise à jour. Le téléchargement du modèle et l’inférence de chat,
l’installation de l’exécutable généré et le fonctionnement en ARM64 n’ont pas
été validés.
n’ont pas été validés.

### Remplacements des dépendances des outils de compilation

electron-builder 26.18.1, la dernière version stable, dépend de versions de
`tar`, `glob` et `minimatch` présentant des avis de sécurité connus. Ces paquets sont uniquement
utilisés par les outils de compilation, et non par l’application en cours d’exécution. Le champ `overrides` champ
dans `package.json` remplace la version d’electron-builder par les versions plus récentes déjà utilisées par
la prochaine version majeure d’electron-builder :

| Remplacement | Effet |
| --- | --- |
| `@electron/asar` `^4.3.4` | Remplace `glob` 7 par `glob` 14.0.6 ou une version ultérieure |
| `@electron/universal` `^3.0.6` | Utilise ASAR 4 ; nécessaire uniquement pour les compilations universelles macOS |
| `minimatch` `^11.0.8` pour `app-builder-lib` | Remplace le `minimatch` 10 |
| `tar` `^8.0.2` d’electron-builder par `app-builder-lib` | L’outil de compilation extrait les outils de compilation téléchargés avec `tar` |

Le `node-gyp` paramètre maintient `node-gyp` en version `tar` 7. node-gyp 12.4.0, utilisé par
`@electron/rebuild` 4.2.1, ne peut pas télécharger les en-têtes Node.js avec `tar` 8.
node-gyp 13.2.0 ajoute la prise en charge de `tar` 8. Dès que cette version sera disponible, ajoutez un remplacement
`node-gyp` `^13.2.0` de dépendance, supprimez l’entrée `tar` 7 et augmentez la
`engines.node` plage pour correspondre à node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Cet exemple utilise des bibliothèques natives précompilées ; l’empaquetage n’exécute donc pas node-gyp.

Exécutez `npm audit` pour vérifier les avis de sécurité sur les dépendances. Le 13 décembre 2026, l’audit complet
a signalé **une vulnérabilité élevée** : `tar` 7.5.24, utilisé uniquement par `node-gyp`
via `@electron/rebuild`. `npm audit --omit=dev` a signalé **zéro vulnérabilité**. N’exécutez pas
à l’aveugle : cette commande peut modifier la chaîne d’outils testée. `npm audit fix --force` à l’aveugle : cette commande peut modifier la chaîne d’outils testée.

## Dépannage et stockage des données

En cas d’échec au démarrage, l’application affiche une boîte de dialogue d’erreur. Vérifiez le message,
l’espace disque disponible, l’accès réseau nécessaire au premier téléchargement et le catalogue de
modèles. Vous pouvez consulter les alias disponibles avec `foundry model list` si l’
interface CLI facultative est installée. Si l’alias par défaut n’est pas disponible, modifiez l’alias par défaut
`model` dans `electron.js` avant le premier lancement.

Les paramètres et l’historique des conversations sont stockés par `electron-store` dans le répertoire
des données d’application par utilisateur d’Electron. Ces données ne sont **pas chiffrées**. La fermeture
de l’application décharge le modèle actuel et libère le gestionnaire SDK.
Ne saisissez pas d’informations sensibles dans cet exemple pédagogique.

Si vous avez déjà lancé une version antérieure, modifier la valeur par défaut dans le code source ne
remplace pas une sélection de modèle enregistrée. Une fois l’application fermée, sauvegardez puis supprimez
son `config.json` dans le dossier `Foundry Local Chat` ou le dossier
`foundry-local-chat-windows11` situé sous `%APPDATA%` pour réinitialiser les paramètres
et l’historique. Le nom exact du dossier dépend de la manière dont Electron a été lancé.

Le changement vers le cloud, l’exportation des conversations, les effets Mica, les mises à jour automatiques et
les tests de bout en bout ne sont ni implémentés ni configurés dans cet exemple. Sa
politique de sécurité du contenu bloque les connexions réseau du moteur de rendu ; les requêtes de modèle
sont effectuées uniquement par le processus principal.

## Pour aller plus loin

Découvrez l’ [exemple 09](../09/README.md) pour l’orchestration multi-agent, ou l’
[exemple 10](../10/README.md) pour l’intégration d’outils. Pour les API du SDK, consultez la
[documentation du SDK JavaScript Foundry Local v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->