# Script per i workshop

Questa directory contiene script di automazione e supporto usati per mantenere la qualità e la coerenza dei materiali del workshop.

## Contenuti

| File | Scopo |
|------|---------|
| `lint_markdown_cli.py` | Controlla i blocchi di codice Markdown per impedire l'uso di modelli di comando deprecati della CLI Foundry Local. |
| `export_benchmark_markdown.py` | Esegue un benchmark della latenza con più modelli e genera report Markdown e JSON. |

## 1. Linter dei modelli di comando CLI in Markdown

`lint_markdown_cli.py` analizza tutti i file non tradotti `.md` alla ricerca di modelli di comando CLI Foundry Local non consentiti **all'interno dei blocchi di codice delimitati** (``` ... ```). Il testo informativo può comunque menzionare comandi deprecati per fornire un contesto storico.

### Modelli deprecati (Bloccati nei blocchi di codice)

Il linter blocca i modelli di comando CLI deprecati. Usa invece le alternative moderne.

### Sostituzioni obbligatorie
| Deprecato | Usa invece |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Script di benchmark e strumenti di sistema (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Codici di uscita
| Codice | Significato |
|------|---------|
| 0 | Nessuna violazione rilevata |
| 1 | Rilevato uno o più modelli deprecati |

### Esecuzione locale
Dalla radice del repository (consigliato):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook pre-commit (Facoltativo)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Impedisce i commit che introducono modelli deprecati.

### Integrazione CI
Un workflow GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) esegue il linter a ogni push e pull request verso i branch `main` e `Reactor` . I job non riusciti devono essere corretti prima del merge.

### Aggiunta di nuovi modelli deprecati
1. Apri `lint_markdown_cli.py`.
2. Aggiungi una tupla `(regex, suggestion)` all'elenco `DEPRECATED` . Usa una stringa raw e includi `\b` i limiti di parola, quando appropriato.
3. Esegui il linter localmente per verificare il rilevamento.
4. Esegui il commit e il push; CI applicherà la nuova regola.

Esempio di aggiunta:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Consentire menzioni esplicative
Poiché vengono controllati solo i blocchi di codice delimitati, puoi descrivere tranquillamente i comandi deprecati nel testo narrativo. Se *devi* mostrarli all'interno di un blocco per metterli a confronto, aggiungi un blocco delimitato **senza** backtick tripli (ad esempio, indentando o citando il testo) oppure riscrivendoli in forma pseudocodice.

### Esclusione di file specifici (Avanzato)
Se necessario, durante la stesura inserisci gli esempi legacy in un file separato fuori dal repository oppure rinominali con un'estensione diversa. Le esclusioni intenzionali per le copie tradotte sono automatiche (nei percorsi che contengono `translations`).

### Risoluzione dei problemi
| Problema | Causa | Soluzione |
|-------|-------|-----------|
| Il linter segnala una riga che hai aggiornato | Espressione regolare troppo ampia | Restringi il modello aggiungendo un limite di parola (`\b`) o ancore |
| CI non riesce, ma l'esecuzione locale sì | Versione di Python diversa o modifiche non confermate | Esegui di nuovo localmente, verifica che l'albero di lavoro sia pulito e controlla la versione di Python del workflow (3.11) |
| È necessario ignorare temporaneamente il controllo | Hotfix urgente | Applica subito la correzione; valuta l'uso di un branch temporaneo e di una PR successiva (evita di aggiungere opzioni per ignorare il controllo) |

### Motivazione
Mantenere la documentazione allineata con l'interfaccia CLI *stabile* attuale evita attriti durante i workshop e confusione tra i partecipanti e centralizza la misurazione delle prestazioni tramite script Python mantenuti, invece di lasciare che i sottocomandi CLI divergano.

---
Mantenuto come parte della toolchain per la qualità dei workshop. Per proporre miglioramenti (ad esempio, suggerimenti di correzione automatica o generazione di report HTML), apri una segnalazione o invia una PR.

## 2. Script di convalida degli esempi

`validate_samples.py` convalida tutti i file Python di esempio verificandone la sintassi, gli import e la conformità alle buone pratiche.

### Utilizzo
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

### Controlli eseguiti
- ✅ Validità della sintassi Python
- ✅ Presenza degli import richiesti
- ✅ Implementazione della gestione degli errori (modalità dettagliata)
- ✅ Uso delle annotazioni di tipo (modalità dettagliata)
- ✅ Docstring delle funzioni (modalità dettagliata)
- ✅ Link ai riferimenti dell'SDK (modalità dettagliata)

### Variabili d'ambiente
- `SKIP_IMPORT_CHECK=1` - Salta la convalida degli import
- `SKIP_SYNTAX_CHECK=1` - Salta la convalida della sintassi

### Codici di uscita
- `0` - Tutti gli esempi hanno superato la convalida
- `1` - Uno o più esempi non hanno superato la convalida

## 3. Runner di test degli esempi

`test_samples.py` esegue test di base su tutti gli esempi per verificare che funzionino senza errori.

### Utilizzo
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

### Prerequisiti
- Servizio Foundry Local in esecuzione: `foundry server start`
- Modelli caricati: `foundry run phi-4-mini`
- Dipendenze installate: `pip install -r requirements.txt`

### Controlli eseguiti
- ✅ L'esempio può essere eseguito senza errori di runtime
- ✅ Viene generato l'output richiesto
- ✅ Gestione corretta degli errori in caso di fallimento
- ✅ Prestazioni (tempo di esecuzione)

### Variabili d'ambiente
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modello da usare per i test
- `TEST_TIMEOUT=30` - Timeout in secondi per ciascun esempio

### Fallimenti previsti
Alcuni test potrebbero non riuscire se le dipendenze facoltative non sono installate (ad esempio, `ragas`, `sentence-transformers`). Installa con:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Codici di uscita
- `0` - Tutti i test sono stati superati
- `1` - Uno o più test non sono stati superati

## 4. Esportatore Markdown dei benchmark

Script: `export_benchmark_markdown.py`

Genera una tabella delle prestazioni riproducibile per un insieme di modelli.

### Utilizzo
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Output
| File | Descrizione |
|------|-------------|
| `benchmark_report.md` | Tabella Markdown (media, p95, token/sec, primo token facoltativo) |
| `benchmark_report.json` | Array delle metriche grezze per confronti e cronologia |

### Opzioni
| Flag | Descrizione | Predefinito |
|------|-------------|---------|
| `--models` | Alias dei modelli separati da virgole | (obbligatorio) |
| `--prompt` | Prompt usato a ogni iterazione | (obbligatorio) |
| `--rounds` | Iterazioni per modello | 3 |
| `--output` | File di output Markdown | `benchmark_report.md` |
| `--json` | File di output JSON | `benchmark_report.json` |
| `--fail-on-empty` | Uscita diversa da zero se tutti i benchmark non riescono | disattivato |

Variabile d'ambiente `BENCH_STREAM=1` aggiunge la misurazione della latenza del primo token.

### Note
- Riutilizza `workshop_utils` per garantire un'inizializzazione e una memorizzazione nella cache coerenti dei modelli.
- Se eseguito da una directory di lavoro diversa, lo script prova percorsi alternativi per individuare `workshop_utils`.
- Per il confronto GPU: eseguilo una volta, abilita l'accelerazione tramite la configurazione CLI, eseguilo di nuovo e confronta i file JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->