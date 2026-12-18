# Windows 11 Chat-Beispiel – Foundry Local

Dieses Electron-Beispiel bietet eine kleine Desktop-Chat-Oberfläche für ein Modell, das
auf Ihrem Computer ausgeführt wird. Electron verbindet eine Weboberfläche mit einer Desktop-Anwendung.
Hier können Sie das Laden von Modellen, Chat-Anfragen und eine eingeschränkte Bridge
zwischen der Oberfläche und dem Hauptanwendungsprozess erkunden.

Das Beispiel verwendet das Foundry Local JavaScript SDK **2.5.0**. Es startet den optionalen
lokalen HTTP-Dienst des SDK und sendet OpenAI-kompatible Anfragen mit der **aufgelösten Modell
ID**, und nicht mit dem Katalog-Alias. Es verwendet kein Cloud-Modell und erfordert keinen Cloud-Schlüssel.

## Voraussetzungen

Verwenden Sie Windows 11 auf x64- oder ARM64-Hardware mit mindestens 8 GB RAM und 10 GB freiem
Speicherplatz. Größere Modelle benötigen mehr Arbeitsspeicher. Für die Installation der
Abhängigkeiten und den Download eines Modells ist Internetzugang erforderlich; Antworten werden lokal generiert.

Installieren Sie [Node.js 26 LTS](https://nodejs.org/en/download) mit npm **11.21.3 oder neuer**,
und Git. Für die nachfolgenden Prüfungen wurden Node.js 26.15.0 und npm 11.21.3 verwendet. Das Paket
unterstützt Node.js 22.12 oder neuer; verwenden Sie jedoch eine unterstützte LTS-Version statt einer
nicht mehr unterstützten Version. Electron ist eine Projektabhängigkeit, daher benötigen Sie keine globale
Electron-Installation.

Für optionale Katalogprüfungen über die Befehlszeile installieren Sie Foundry Local **2.5.0**
gemäß den Anweisungen unter [Foundry Local](https://foundrylocal.ai).
Die Anwendung verwendet ihren eigenen SDK-Manager; der Start eines separaten CLI-Servers
konfiguriert den Endpunkt der Anwendung nicht.

## Einrichten und ausführen

Öffnen Sie PowerShell in Ihrem geklonten Repository und wechseln Sie dann in das Beispielverzeichnis.
Führen Sie die folgenden Befehle weiterhin in diesem Verzeichnis aus, damit sie das Manifest des Beispiels verwenden.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installiert die exakten Abhängigkeitsversionen in `package-lock.json`. Das
Manifest vermerkt außerdem die genehmigte native Installationsskript-Ausführung von Foundry Local
für neuere npm-Versionen. Dieses Beispiel erstellt NSIS-Installationsprogramme und portable
ausführbare Dateien und benötigt daher keine Squirrel-Installationspakete von electron-builder.
Die `.npmrc` des Beispiels legt `legacy-peer-deps=true`fest. Dadurch installiert npm
diese nicht verwendeten Peer-Pakete nicht automatisch. Führen Sie npm-Befehle in diesem Verzeichnis aus,
damit npm diese Einstellung verwendet.

Beim ersten Start wird `qwen3-0.6b` heruntergeladen und geladen, bevor das Fenster geöffnet wird.
Das kann mehrere Minuten dauern. Die Verfügbarkeit im Katalog hängt von Ihrer Hardware ab
und kann sich ändern; ein aufgeführtes lokales Modell ist keine Garantie für Richtlinien zum Lebenszyklus
oder zur Einstellung eines Cloud-Modells.

Wählen Sie **Lokales Modell** und **Modell laden** aus, um Modelle zu wechseln. Geben Sie eine Frage ein und
wählen Sie **Nachricht senden**. aus. Antworten werden angezeigt, sobald die Generierung abgeschlossen ist (Diese Oberfläche
streamt keine Tokens). **Neue Unterhaltung** löscht den aktuellen Chat-Kontext.
Beim Wechseln des Modells wird ebenfalls eine neue Unterhaltung begonnen.

### Abhängigkeitsversionen

Die Sperrdatei enthält die folgenden getesteten Versionen (geprüft am 13. Dezember 2026).
Electron und OpenAI verwenden im Manifest Caret-Bereiche, die Aktualisierungen innerhalb
derselben Hauptversion ermöglichen, wenn Sie die Sperrdatei bewusst aktualisieren. `npm ci`
verwendet weiterhin die getesteten Versionen.

| Paket | Getestete Version | Zuletzt geprüfte stabile Version |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Die neuesten stabilen Versionen Electron 45.7.0 und OpenAI 7.74.0 wurden noch nicht
mit diesem Beispiel validiert. Es sind keine Vorschaupakete erforderlich. Die App verwendet
die integrierte Funktion von Node.js `crypto.randomUUID()` anstelle einer separaten UUID-Abhängigkeit.

## Wie das Beispiel aufgebaut ist

Der Renderer ist die in Electron angezeigte Webseite. Sie kann nicht direkt auf Node.js oder
das Modell zugreifen. Das Preload-Skript stellt eine kleine Auswahl an Methoden für die Interprozess-
kommunikation (IPC) bereit, damit die Seite das Laden von Modellen und Chat-Anfragen anfordern kann.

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

Das SDK löst den Katalog-Alias auf, lädt das ausgewählte Modell herunter und lädt es, und
startet seinen eingebetteten Webdienst. Der Hauptprozess übergibt `model.id` an den OpenAI
Client. Modell-Handles verbleiben im Hauptprozess; nur serialisierbare Modell-
informationen werden über die IPC-Bridge übertragen.

Das OpenAI SDK unterstützt weiterhin `chat.completions.create()`, was zum Foundry
Local- `/v1/chat/completions` Endpunkt passt. Eine Aktualisierung des Clients erfordert nicht,
dass dieses Beispiel auf eine Cloud-API umgestellt wird. `electron-store` stellt nun einen ES-Modul-
Standardexport bereit, der im CommonJS-Hauptprozess als `.default` abgerufen wird.

## Entwicklung und Paketierung

Verwenden Sie den Entwicklungsmodus, um die Entwicklertools von Electron zu öffnen. Unit-Tests verwenden den
integrierten Test-Runner von Node.js und benötigen kein separates Test-Framework.

```powershell
npm run dev
npm test
npm run test:smoke
```

Der Smoke-Test öffnet die echte Anwendung mit einem temporären Einstellungsprofil,
lädt das native SDK, prüft den Katalog und die Preload-Bridge und beendet sich. Er
lädt kein Modell herunter und generiert keine Antwort; Ihre gespeicherten Chats
bleiben unverändert. Die Unit-Tests senden außerdem eine echte Anfrage des OpenAI SDK an einen lokalen Test-
server; bei dieser Prüfung wird kein Modell inferiert. Es ist kein
JavaScript-Lint-Befehl konfiguriert.

Erstellen Sie die Windows-Ziele unter Windows und verwenden Sie dabei dieselbe Architektur wie auf dem
Computer, auf dem Sie die Abhängigkeiten installiert haben (x64 auf x64, ARM64 auf ARM64). Der
Installationsschritt des SDK bereitet native Bibliotheken für diesen Computer vor; verwenden Sie dessen
`node_modules` Verzeichnis nicht für eine andere Architektur wieder. Es wird das standardmäßige Electron-Symbol verwendet;
benutzerdefinierte Symbole oder Installationsprogramm-Ressourcen sind nicht erforderlich. Das Anwendungsarchiv von Electron
(ASAR) ist in diesem Beispiel deaktiviert, damit die Pfade zu den nativen Bibliotheken des SDK auf
echte Dateien auf der Festplatte verweisen.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Die Installationsausgabe ist nicht signiert und dieses Lehrbeispiel verfügt über keinen Dienst zum Veröffentlichen
von Updates und ist nicht von einer automatischen Aktualisierung abhängig. Es handelt sich nicht um eine
produktionsreife Anwendung.

Unter Windows 11 x64 wurden eine saubere Installation, alle 10 Unit-/API-Tests, der Electron-Smoke-
Test, der native HTTP- `/v1/models` Endpunkt, der entpackte Build sowie die NSIS-
und portable Paketierung erfolgreich geprüft. Nach der unten beschriebenen Aktualisierung der Build-Tool-Abhängigkeit
wurden die saubere Installation, die Unit-/API-Tests, der Smoke-Test, der entpackte
Build und sowohl die NSIS- als auch die portable Paketierung erneut erfolgreich geprüft. Der entpackte Build
enthielt dieselben Dateien wie vor der Aktualisierung. Das Herunterladen von Modellen und die Chat-
Inferenz, die Installation der erstellten ausführbaren Datei und der ARM64-Betrieb wurden nicht
validiert.

### Überschreibungen für Build-Tool-Abhängigkeiten

electron-builder 26.18.1, die neueste stabile Version, hängt von Versionen von
`tar`, `glob` und `minimatch` ab, für die bekannte Sicherheitshinweise vorliegen. Diese Pakete werden nur
von den Build-Tools und nicht von der laufenden Anwendung verwendet. Das `overrides` Feld
in `package.json` aktualisiert den Builder auf die neueren Versionen, die electron-builder bereits in seiner
nächsten Hauptversion verwendet:

| Überschreibung | Auswirkung |
| --- | --- |
| `@electron/asar` `^4.3.4` | Ersetzt `glob` 7 durch `glob` 14.0.6 oder neuer |
| `@electron/universal` `^3.0.6` | Verwendet ASAR 4; nur für macOS-Universal-Builds erforderlich |
| `minimatch` `^11.0.8` für `app-builder-lib` | Ersetzt die Version des Builders von `minimatch` 10 |
| `tar` `^8.0.2` für `app-builder-lib` | Der Builder extrahiert heruntergeladene Build-Tools mit `tar` |

Der `node-gyp` Eintrag belässt `node-gyp` bei `tar` 7. node-gyp 12.4.0, das
`@electron/rebuild` 4.2.1 verwendet, kann Node.js-Header nicht mit `tar` 8.
herunterladen. node-gyp 13.2.0 bietet `tar` Unterstützung für 8. Sobald diese Version verfügbar ist, fügen Sie eine
`node-gyp` `^13.2.0` Überschreibung hinzu, entfernen Sie den `tar` 7-Eintrag und erhöhen Sie den
`engines.node` Bereich auf die Version passend zu node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Dieses Beispiel verwendet vorkompilierte native Bibliotheken, daher führt die Paketierung node-gyp nicht aus.

Führen Sie `npm audit` aus, um Abhängigkeitshinweise zu prüfen. Am 13. Dezember 2026 meldete die vollständige
Überprüfung **1 schwerwiegenden** Befund: `tar` 7.5.24, ausschließlich verwendet von `node-gyp`
über `@electron/rebuild`. `npm audit --omit=dev` meldete **keine**. Führen Sie
nicht `npm audit fix --force` blind aus: Dadurch kann sich die getestete Toolchain ändern.

## Fehlerbehebung und Datenspeicherung

Wenn der Start fehlschlägt, zeigt die Anwendung einen Fehlerdialog an. Prüfen Sie die Meldung,
den verfügbaren Speicherplatz, den Netzwerkzugriff für den ersten Download und den Modell-
katalog. Mit `foundry model list` können Sie verfügbare Aliase anzeigen, wenn die
optionale CLI installiert ist. Ist der Standard-Alias nicht verfügbar, ändern Sie den
`model` Standardwert in `electron.js` vor dem ersten Start.

Einstellungen und Unterhaltungsverlauf werden von `electron-store` im
benutzerspezifischen Anwendungsdatenverzeichnis von Electron gespeichert. Diese Daten sind **nicht verschlüsselt**. Beim Schließen
der Anwendung wird das aktuelle Modell entladen und der SDK-Manager freigegeben.
Geben Sie in diesem Lehrbeispiel keine vertraulichen Informationen ein.

Wenn Sie bereits eine ältere Version gestartet haben, ersetzt eine Änderung des Quellcodes den gespeicherten
Modellauswahlwert nicht. Beenden Sie die Anwendung, erstellen Sie eine Sicherungskopie und entfernen Sie
den `config.json` Ordner aus dem Verzeichnis `Foundry Local Chat` oder
`foundry-local-chat-windows11` dem Ordner unter `%APPDATA%` zurückzusetzen
und den Verlauf zu löschen. Der genaue Ordnername hängt davon ab, wie Electron gestartet wurde.

Cloud-Wechsel, Unterhaltungsverlauf-Export, Mica-Effekte, automatische Updates und
End-to-End-Tests sind in diesem Beispiel nicht implementiert oder konfiguriert. Die
Content Security Policy blockiert Netzwerkverbindungen des Renderers; Modellanfragen
werden ausschließlich vom Hauptprozess gestellt.

## Weiterlernen

Entdecken Sie [Beispiel 09](../09/README.md) für die Orchestrierung mehrerer Agenten oder
[Beispiel 10](../10/README.md) für die Integration von Tools. Informationen zu den SDK-APIs finden Sie in der
[Dokumentation zum Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->