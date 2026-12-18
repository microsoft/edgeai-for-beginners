# Workshop-Skripte

Dieses Verzeichnis enthält Automatisierungs- und Supportskripte, die zur Sicherstellung von Qualität und Konsistenz der Workshop-Materialien verwendet werden.

## Inhalt

| Datei | Zweck |
|------|---------|
| `lint_markdown_cli.py` | Prüft Markdown-Codeblöcke auf veraltete Foundry Local CLI-Befehlsmuster. |
| `export_benchmark_markdown.py` | Führt einen Latenz-Benchmark mit mehreren Modellen aus und erstellt Markdown- und JSON-Berichte. |

## 1. Markdown-CLI-Muster-Linter

`lint_markdown_cli.py` prüft alle nicht übersetzten `.md` Dateien auf unzulässige Foundry Local CLI-Muster **innerhalb von Codeblöcken** (``` ... ```). In erläuterndem Fließtext können veraltete Befehle weiterhin aus historischem Kontext erwähnt werden.

### Veraltete Muster (In Codeblöcken gesperrt)

Der Linter sperrt veraltete CLI-Muster. Verwenden Sie stattdessen moderne Alternativen.

### Erforderliche Ersetzungen
| Veraltet | Stattdessen verwenden |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Benchmark-Skript und Systemtools (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Exitcodes
| Code | Bedeutung |
|------|---------|
| 0 | Keine Verstöße erkannt |
| 1 | Mindestens ein veraltetes Muster gefunden |

### Lokal ausführen
Im Stammverzeichnis des Repositorys (empfohlen):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-Commit-Hook (Optional)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Dadurch werden Commits mit veralteten Mustern verhindert.

### CI-Integration
Ein GitHub-Actions-Workflow (`.github/workflows/markdown-cli-lint.yml`) führt den Linter bei jedem Push und Pull Request für `main` und `Reactor` Branches aus. Fehlgeschlagene Jobs müssen vor dem Zusammenführen behoben werden.

### Neue veraltete Muster hinzufügen
1. Öffnen Sie `lint_markdown_cli.py`.
2. Fügen Sie ein Tupel `(regex, suggestion)` zur `DEPRECATED` Liste hinzu. Verwenden Sie einen Raw-String und fügen Sie `\b` gegebenenfalls Wortgrenzen hinzu.
3. Führen Sie den Linter lokal aus, um die Erkennung zu überprüfen.
4. Committen und pushen Sie; CI setzt die neue Regel durch.

Beispiel für einen Eintrag:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Erläuternde Erwähnungen zulassen
Da nur Codeblöcke geprüft werden, können Sie veraltete Befehle bedenkenlos im Fließtext beschreiben. Wenn Sie sie *unbedingt* zur Gegenüberstellung in einem Codeblock zeigen müssen, fügen Sie einen Codeblock ein **ohne** dreifache Backticks (z. B. durch Einrücken oder Zitieren) oder formulieren Sie das Beispiel in Pseudocode um.

### Bestimmte Dateien überspringen (Erweitert)
Falls erforderlich, legen Sie ältere Beispiele während der Bearbeitung in einer separaten Datei außerhalb des Repositorys ab oder verwenden Sie eine andere Dateiendung. Gezielte Ausnahmen für übersetzte Kopien werden automatisch berücksichtigt (Pfade mit `translations`).

### Fehlerbehebung
| Problem | Ursache | Lösung |
|-------|-------|-----------|
| Der Linter markiert eine von Ihnen aktualisierte Zeile | Regex zu allgemein | Muster durch eine zusätzliche Wortgrenze (`\b`) oder Anker eingrenzen |
| CI schlägt fehl, lokal jedoch nicht | Andere Python-Version oder nicht committete Änderungen | Führen Sie den Linter erneut lokal aus, prüfen Sie, ob das Arbeitsverzeichnis sauber ist, und kontrollieren Sie die Python-Version im Workflow (3.11) |
| Vorübergehendes Umgehen erforderlich | Dringender Hotfix | Korrektur sofort anwenden; erwägen Sie, einen temporären Branch zu verwenden und anschließend einen PR einzureichen (Vermeiden Sie das Hinzufügen von Umgehungsoptionen) |

### Begründung
Eine an *der aktuellen* stabilen CLI-Oberfläche ausgerichtete Dokumentation verhindert Probleme im Workshop, vermeidet Verwirrung bei den Teilnehmenden und bündelt Leistungsmessungen in gepflegten Python-Skripten, anstatt abweichende CLI-Unterbefehle entstehen zu lassen.

---
Wird als Teil der Qualitätssicherungs-Toolchain des Workshops gepflegt. Für Erweiterungen (z. B. Vorschläge zur automatischen Korrektur oder HTML-Berichterstellung)öffnen Sie ein Issue oder reichen Sie einen PR ein.

## 2. Skript zur Beispielvalidierung

`validate_samples.py` überprüft alle Python-Beispieldateien auf Syntax, Imports und die Einhaltung bewährter Vorgehensweisen.

### Verwendung
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### Was geprüft wird
- ✅ Gültige Python-Syntax
- ✅ Erforderliche Imports vorhanden
- ✅ Fehlerbehandlung implementiert (ausführlicher Modus)
- ✅ Typannotationen verwendet (ausführlicher Modus)
- ✅ Docstrings für Funktionen (ausführlicher Modus)
- ✅ SDK-Referenzlinks (ausführlicher Modus)

### Umgebungsvariablen
- `SKIP_IMPORT_CHECK=1` - Importprüfung überspringen
- `SKIP_SYNTAX_CHECK=1` - Syntaxprüfung überspringen

### Exitcodes
- `0` - Alle Beispiele haben die Validierung bestanden
- `1` - Mindestens ein Beispiel ist fehlgeschlagen

## 3. Test-Runner für Beispiele

`test_samples.py` führt Smoke-Tests für alle Beispiele aus, um sicherzustellen, dass sie fehlerfrei ausgeführt werden.

### Verwendung
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### Voraussetzungen
- Der Foundry Local-Dienst läuft: `foundry server start`
- Modelle geladen: `foundry run phi-4-mini`
- Abhängigkeiten installiert: `pip install -r requirements.txt`

### Was getestet wird
- ✅ Das Beispiel kann ohne Laufzeitfehler ausgeführt werden
- ✅ Die erforderliche Ausgabe wird erstellt
- ✅ Ordnungsgemäße Fehlerbehandlung bei Fehlschlägen
- ✅ Leistung (Ausführungszeit)

### Umgebungsvariablen
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Zu testendes Modell
- `TEST_TIMEOUT=30` - Zeitlimit pro Beispiel in Sekunden

### Erwartete Fehler
Einige Tests schlagen möglicherweise fehl, wenn optionale Abhängigkeiten nicht installiert sind (z. B. `ragas`, `sentence-transformers`). Installieren mit:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Exitcodes
- `0` - Alle Tests bestanden
- `1` - Mindestens ein Test fehlgeschlagen

## 4. Markdown-Benchmark-Exporter

Skript: `export_benchmark_markdown.py`

Erstellt eine reproduzierbare Leistungstabelle für eine Gruppe von Modellen.

### Verwendung
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Ausgaben
| Datei | Beschreibung |
|------|-------------|
| `benchmark_report.md` | Markdown-Tabelle (Durchschnitt, p95, Tokens/Sek., optional Zeit bis zum ersten Token) |
| `benchmark_report.json` | Rohdaten-Array für Vergleiche und Verlauf |

### Optionen
| Option | Beschreibung | Standard |
|------|-------------|---------|
| `--models` | Durch Kommas getrennte Modell-Aliase | (erforderlich) |
| `--prompt` | Bei jeder Runde verwendeter Prompt | (erforderlich) |
| `--rounds` | Runden pro Modell | 3 |
| `--output` | Markdown-Ausgabedatei | `benchmark_report.md` |
| `--json` | JSON-Ausgabedatei | `benchmark_report.json` |
| `--fail-on-empty` | Exitcode ungleich null, wenn alle Benchmarks fehlschlagen | deaktiviert |

Umgebungsvariable `BENCH_STREAM=1` fügt eine Messung der Zeit bis zum ersten Token hinzu.

### Hinweise
- Verwendet erneut `workshop_utils` für einheitliches Laden und Caching der Modelle.
- Wird das Skript aus einem anderen Arbeitsverzeichnis ausgeführt, versucht es, über alternative Pfade `workshop_utils`.
- Für GPU-Vergleiche: einmal ausführen, die Beschleunigung über die CLI-Konfiguration aktivieren, erneut ausführen und die JSON-Dateien vergleichen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->