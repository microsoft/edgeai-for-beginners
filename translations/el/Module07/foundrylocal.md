# Το Foundry Local σε Windows και Mac

Αυτός ο οδηγός σάς βοηθά να εγκαταστήσετε, να εκτελέσετε και να ενσωματώσετε το Microsoft Foundry Local σε Windows και Mac. Όλα τα βήματα και οι εντολές έχουν επικυρωθεί με βάση την τεκμηρίωση του Microsoft Learn.

- Ξεκινήστε: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Αρχιτεκτονική: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Αναφορά CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Ενσωμάτωση SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Μεταγλώττιση μοντέλων HF (Φέρτε το δικό σας μοντέλο): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: τοπικά ή στο cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Εγκατάσταση / Αναβάθμιση σε Windows

- Εγκατάσταση:
```cmd
winget install Microsoft.FoundryLocal
```
- Αναβάθμιση:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Έλεγχος έκδοσης:
```cmd
foundry --version
```
     
**Εγκατάσταση / Mac**

**macOS**: 
Ανοίξτε ένα τερματικό και εκτελέστε την ακόλουθη εντολή:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Βασικά στοιχεία του CLI (Τρεις κατηγορίες)

- Μοντέλο:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Υπηρεσία:
```cmd
foundry server --help
foundry server status
foundry status
```
- Προσωρινή μνήμη:
```cmd
foundry cache --help
foundry cache list
```

Σημειώσεις:
- Η υπηρεσία εκθέτει ένα REST API συμβατό με το OpenAI. Η θύρα του τελικού σημείου εκχωρείται δυναμικά· χρησιμοποιήστε `foundry server status` για να την εντοπίσετε.
- Χρησιμοποιήστε τα SDK για ευκολία· όπου υποστηρίζεται, εντοπίζουν αυτόματα το τελικό σημείο.
- Για το Windows Foundry Local v2.5.0, το ψευδώνυμο small-chat `qwen3-0.6b` αντιστοιχίζεται σε `qwen3-0.6b-generic-cpu:4`. Χρησιμοποιήστε το ψευδώνυμο με το CLI και το αναγνωριστικό της παραλλαγής που προκύπτει σε αιτήματα συμβατά με το OpenAI. Οι καταχωρίσεις του καταλόγου και οι διαθέσιμες παραλλαγές εξαρτώνται από τη συσκευή, το υλικό και τη διαθεσιμότητα του καταλόγου· ελέγξτε `foundry model list` στον υπολογιστή-στόχο.
- Δείτε τις [σημειώσεις έκδοσης του Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [οδηγούς γρήγορης εκκίνησης SDK για την έκδοση v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), καθώς και την [τρέχουσα αναφορά SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Εντοπισμός του τοπικού τελικού σημείου (Δυναμική θύρα)

Το Foundry Local εκχωρεί μια δυναμική θύρα κάθε φορά που εκκινείται η υπηρεσία:
```cmd
foundry server status
```
Χρησιμοποιήστε την αναφερόμενη `http://localhost:<PORT>` ως το `base_url` σας με διαδρομές συμβατές με το OpenAI (για παράδειγμα, `/v1/chat/completions`).

## 4) Γρήγορη δοκιμή μέσω του OpenAI Python SDK

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Αναφορές:
- Ενσωμάτωση SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Φέρτε το δικό σας μοντέλο (Μεταγλώττιση με το Olive)

Αν χρειάζεστε ένα μοντέλο που δεν υπάρχει στον κατάλογο, μεταγλωττίστε το σε ONNX για το Foundry Local χρησιμοποιώντας το Olive.

Ροή εργασιών υψηλού επιπέδου (ανατρέξτε στην τεκμηρίωση για τα βήματα):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Τεκμηρίωση:
- Μεταγλώττιση BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Αντιμετώπιση προβλημάτων

- Ελέγξτε την κατάσταση και τα αρχεία καταγραφής της υπηρεσίας:
```cmd
foundry server status
foundry status
```
- Εκκαθαρίστε ή μετακινήστε την προσωρινή μνήμη:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Ενημερώστε στην πιο πρόσφατη έκδοση preview:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Σχετικά με την εμπειρία προγραμματιστών των Windows

- Επιλογές τεχνητής νοημοσύνης στα Windows, τοπικά ή στο cloud, συμπεριλαμβανομένων των Foundry Local και Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- AI Toolkit του VS Code με το Foundry Local (χρησιμοποιήστε `foundry server status` για να λάβετε τη διεύθυνση URL του τελικού σημείου συνομιλίας):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Επόμενο: Προγραμματιστές Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->