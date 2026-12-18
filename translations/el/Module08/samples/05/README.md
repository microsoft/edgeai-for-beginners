# Δείγμα συνεδρίας 5: Ενορχήστρωση πολλαπλών πρακτόρων

Αυτό το δείγμα παρουσιάζει ένα μοτίβο συντονιστή και ειδικών, χρησιμοποιώντας το συμβατό με OpenAI endpoint του Foundry Local.

## Εκτέλεση (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

Το SDK κατεβάζει και φορτώνει το προεπιλεγμένο `qwen3-0.6b` μοντέλο και, στη συνέχεια, εκκινεί την προαιρετική υπηρεσία HTTP.

## Αντιμετώπιση προβλημάτων
- Εάν το VS Code επισημαίνει το `import specialists` ως μη επιλυμένο στο `coordinator.py`, βεβαιωθείτε ότι εκτελείτε το πρόγραμμα ως module και ότι ο διερμηνέας δείχνει στο `Module08/.venv`:
	- Εκτέλεση: `python -m samples.05.agents.coordinator`
	- Επιλογή διερμηνέα: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Αναφορές
- Foundry Local (Μάθετε): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Επισκόπηση του Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Δείγμα κλήσης συναρτήσεων (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->