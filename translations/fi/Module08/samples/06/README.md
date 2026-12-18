# Istunto 6: Esimerkki – mallit työkaluina

Tässä esimerkissä toteutetaan minimaalinen reititin ja työkalurekisteri, joka valitsee mallin käyttäjän kehotteen perusteella ja kutsuu Foundry Localin OpenAI-yhteensopivaa päätepistettä.

## Tiedostot
- `router.py`: yksinkertainen rekisteri ja heuristinen reititys; päätepisteen etsintä ja terveystarkistus.

## Suorita (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Huomautuksia
- Reititin lataa jokaisen määritetyn luettelomallin, selvittää sen varianttitunnuksen, käynnistää valinnaisen SDK-verkkopalvelun ja reitittää pyynnöt näiden tunnusten avulla.
- Määritä ympäristömuuttujien avulla:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Viitteet
- Foundry Local (Opi): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integroi päättely-SDK:ihin: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->