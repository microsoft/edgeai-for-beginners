# Scripturi pentru atelier

Acest director conține scripturi de automatizare și de asistență folosite pentru a menține calitatea și consecvența materialelor atelierului.

## Cuprins

| Fișier | Scop |
|------|---------|
| `lint_markdown_cli.py` | Verifică blocurile de cod Markdown pentru a bloca tiparele depreciate de comenzi Foundry Local CLI. |
| `export_benchmark_markdown.py` | Rulează un test de latență cu mai multe modele și generează rapoarte Markdown și JSON. |

## 1. Verificator de tipare CLI în Markdown

`lint_markdown_cli.py` scanează toate fișierele care nu sunt traduceri `.md` în căutarea tiparelor Foundry Local CLI nepermise **în interiorul blocurilor de cod delimitate** (``` ... ```). Textul explicativ poate menționa în continuare comenzi depreciate, pentru context istoric.

### Tipare depreciate (Blocate în blocurile de cod delimitate)

Verificatorul blochează tiparele CLI depreciate. Folosiți în schimb alternative moderne.

### Înlocuiri obligatorii
| Depreciat | Folosiți în schimb |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Scriptul de benchmark și instrumentele de sistem (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Coduri de ieșire
| Cod | Semnificație |
|------|---------|
| 0 | Nu au fost detectate încălcări |
| 1 | A fost găsit unul sau mai multe tipare depreciate |

### Rulare locală
Din rădăcina depozitului (recomandat):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook de pre-commit (Opțional)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Astfel, sunt blocate commiturile care introduc tipare depreciate.

### Integrare CI
Un flux de lucru GitHub Action (`.github/workflows/markdown-cli-lint.yml`) rulează verificatorul la fiecare push și solicitare de extragere către ramurile `main` și `Reactor` . Sarcinile eșuate trebuie remediate înainte de îmbinare.

### Adăugarea unor tipare depreciate noi
1. Deschideți `lint_markdown_cli.py`.
2. Adăugați un tuplu `(regex, suggestion)` la `DEPRECATED` listă. Folosiți un șir brut și includeți `\b` limite de cuvânt acolo unde este cazul.
3. Rulați verificatorul local pentru a confirma detectarea.
4. Faceți commit și push; CI va aplica noua regulă.

Exemplu de adăugare:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Permiterea mențiunilor explicative
Deoarece sunt verificate doar blocurile de cod delimitate, puteți descrie în siguranță comenzile depreciate în textul narativ. Dacă *trebuie* să le afișați într-un bloc delimitat pentru contrast, adăugați un bloc de cod delimitat **fără** accente grave triple (de exemplu, prin indentare sau citare) sau reformulați folosind pseudocod.

### Omiterea unor fișiere specifice (Avansat)
Dacă este necesar, includeți exemplele vechi într-un fișier separat, în afara depozitului, sau schimbați-i extensia în timpul redactării. Omiterea intenționată a copiilor traduse se face automat pentru (căile care conțin `translations`).

### Depanare
| Problemă | Cauză | Rezolvare |
|-------|-------|-----------|
| Verificatorul semnalează o linie pe care ați actualizat-o | Expresie regulată prea generală | Restrângeți tiparul adăugând o limită de cuvânt (`\b`) sau ancore |
| CI eșuează, dar verificarea locală trece | Versiune Python diferită sau modificări neincluse în commit | Rulați din nou local, asigurați-vă că arborele de lucru este curat și verificați versiunea Python din fluxul de lucru (3.11) |
| Trebuie ocolită temporar | Remediere urgentă | Aplicați remedierea imediat după aceea; luați în considerare folosirea unei ramuri temporare și trimiterea unei solicitări de extragere ulterioare (evitați adăugarea opțiunilor de ocolire) |

### Motivație
Menținerea documentației în concordanță cu *interfața CLI actuală și* stabilă previne dificultățile în atelier, evită confuzia cursanților și centralizează măsurarea performanței prin scripturi Python întreținute, în locul unor subcomenzi CLI care se modifică în timp.

---
Întreținut ca parte a setului de instrumente pentru calitatea atelierului. Pentru îmbunătățiri (de exemplu, sugestii de remediere automată sau generarea de rapoarte HTML), deschideți o problemă sau trimiteți o solicitare de extragere.

## 2. Script de validare a exemplelor

`validate_samples.py` validează toate fișierele Python cu exemple, verificând sintaxa, importurile și respectarea celor mai bune practici.

### Utilizare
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

### Ce verifică
- ✅ Validitatea sintaxei Python
- ✅ Prezența importurilor necesare
- ✅ Implementarea gestionării erorilor (modul detaliat)
- ✅ Utilizarea indicațiilor de tip (modul detaliat)
- ✅ Docstringurile funcțiilor (modul detaliat)
- ✅ Linkurile către referința SDK (modul detaliat)

### Variabile de mediu
- `SKIP_IMPORT_CHECK=1` - Omite validarea importurilor
- `SKIP_SYNTAX_CHECK=1` - Omite validarea sintaxei

### Coduri de ieșire
- `0` - Toate exemplele au trecut validarea
- `1` - Unul sau mai multe exemple nu au trecut validarea

## 3. Runner de teste pentru exemple

`test_samples.py` rulează teste rapide pentru toate exemplele, pentru a verifica dacă se execută fără erori.

### Utilizare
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

### Cerințe preliminare
- Serviciul Foundry Local este pornit: `foundry server start`
- Modelele sunt încărcate: `foundry run phi-4-mini`
- Dependențele sunt instalate: `pip install -r requirements.txt`

### Ce testează
- ✅ Exemplul se poate executa fără erori la rulare
- ✅ Este generată ieșirea necesară
- ✅ Gestionarea corectă a erorilor în caz de eșec
- ✅ Performanța (timpul de execuție)

### Variabile de mediu
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modelul folosit pentru testare
- `TEST_TIMEOUT=30` - Timpul-limită în secunde pentru fiecare exemplu

### Eșecuri așteptate
Unele teste pot eșua dacă nu sunt instalate dependențe opționale (de exemplu, `ragas`, `sentence-transformers`). Instalați cu:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Coduri de ieșire
- `0` - Toate testele au trecut
- `1` - Unul sau mai multe teste au eșuat

## 4. Exportator Markdown pentru benchmark

Script: `export_benchmark_markdown.py`

Generează un tabel de performanță reproductibil pentru un set de modele.

### Utilizare
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Ieșiri
| Fișier | Descriere |
|------|-------------|
| `benchmark_report.md` | Tabel Markdown (medie, p95, tokenuri/secunde, opțional, primul token) |
| `benchmark_report.json` | Tablou cu valorile brute pentru comparare și istoric |

### Opțiuni
| Indicator | Descriere | Implicit |
|------|-------------|---------|
| `--models` | Aliasuri de modele separate prin virgulă | (obligatoriu) |
| `--prompt` | Solicitarea folosită la fiecare rundă | (obligatoriu) |
| `--rounds` | Runde per model | 3 |
| `--output` | Fișierul de ieșire Markdown | `benchmark_report.md` |
| `--json` | Fișierul de ieșire JSON | `benchmark_report.json` |
| `--fail-on-empty` | Ieșire cu cod non-zero dacă toate benchmarkurile eșuează | dezactivat |

Variabila de mediu `BENCH_STREAM=1` adaugă măsurarea latenței până la primul token.

### Note
- Reutilizează `workshop_utils` pentru inițializarea consecventă a modelului și memorarea în cache.
- Dacă este rulat dintr-un alt director de lucru, scriptul încearcă căi alternative pentru a localiza `workshop_utils`.
- Pentru compararea GPU-urilor: rulați o dată, activați accelerarea prin configurația CLI, apoi rulați din nou și comparați fișierele JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->