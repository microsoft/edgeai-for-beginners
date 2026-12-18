# Exemplu pentru sesiunea 5: orchestrarea mai multor agenți

Acest exemplu demonstrează un model coordonator + specialiști, folosind punctul final compatibil cu OpenAI din Foundry Local.

## Rulați (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK-ul descarcă și încarcă implicit `qwen3-0.6b` modelul, apoi pornește serviciul HTTP opțional.

## Depanare
- Dacă VS Code semnalează `import specialists` ca nerezolvat în `coordinator.py`, asigurați-vă că rulați ca modul și că interpretorul indică spre `Module08/.venv`:
	- Rulați: `python -m samples.05.agents.coordinator`
	- Selectați interpretorul: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Referințe
- Foundry Local (Aflați): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Prezentare generală a Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Exemplu de apelare a funcțiilor (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->