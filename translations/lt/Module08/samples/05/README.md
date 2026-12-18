# 5 sesijos pavyzdys: kelių agentų orkestravimas

Šiame pavyzdyje demonstruojamas koordinatoriaus ir specialistų šablonas, naudojant su OpenAI suderinamą Foundry Local galinį punktą.

## Paleidimas (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK atsisiunčia ir įkelia numatytąjį `qwen3-0.6b` modelį, tada paleidžia pasirenkamą HTTP tarnybą.

## Trikčių šalinimas
- Jei VS Code pažymi `import specialists` kaip neišspręstą faile `coordinator.py`, įsitikinkite, kad paleidžiate kaip modulį, o interpretuotojas nurodo į `Module08/.venv`:
	- Paleiskite: `python -m samples.05.agents.coordinator`
	- Pasirinkite interpretuotoją: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Nuorodos
- Foundry Local (Sužinokite): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents apžvalga: https://learn.microsoft.com/azure/ai-services/agents/overview
- Funkcijų iškvietimo pavyzdys (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->