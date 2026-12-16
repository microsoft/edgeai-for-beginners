# Esimerkki 5: Moniagenttinen orkestrointi

Tässä esimerkissä havainnollistetaan koordinaattori–asiantuntijat-mallia Foundry Localin OpenAI-yhteensopivan päätepisteen avulla.

## Suorita (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK lataa ja ottaa käyttöön oletusarvoisen `qwen3-0.6b` mallin ja käynnistää sitten valinnaisen HTTP-palvelunsa.

## Vianmääritys
- Jos VS Code merkitsee `import specialists` ratkaisemattomaksi tiedostossa `coordinator.py`, varmista, että käynnistät sen moduulina ja että tulkki osoittaa kohteeseen `Module08/.venv`:
	- Suorita: `python -m samples.05.agents.coordinator`
	- Valitse tulkki: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Valitse tulkki)

## Viitteet
- Foundry Local (Tutustu): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents -yleiskatsaus: https://learn.microsoft.com/azure/ai-services/agents/overview
- Funktiokutsuesimerkki (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->