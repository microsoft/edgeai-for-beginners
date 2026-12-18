# Foundry Local Windowsissa ja Macissa

Tämä opas auttaa asentamaan, suorittamaan ja integroimaan Microsoft Foundry Localin Windowsissa ja Macissa. Kaikki vaiheet ja komennot on tarkistettu Microsoft Learn -dokumentaation perusteella.

- Aloita: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkkitehtuuri: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-viite: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK:iden integrointi: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Käännä HF-mallit (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: paikallinen vs. pilvi: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Asennus / Päivittäminen Windowsissa

- Asenna:
```cmd
winget install Microsoft.FoundryLocal
```
- Päivitä:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Versiotarkistus:
```cmd
foundry --version
```
     
**Asennus / Mac**

**macOS**: 
Avaa pääte ja suorita seuraava komento:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI:n perusteet (Kolme luokkaa)

- Malli:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Palvelu:
```cmd
foundry server --help
foundry server status
foundry status
```
- Välimuisti:
```cmd
foundry cache --help
foundry cache list
```

Huomautuksia:
- Palvelu tarjoaa OpenAI-yhteensopivan REST-rajapinnan. Päätepisteen portti määritetään dynaamisesti; käytä `foundry server status` sen selvittämiseen.
- Käytä SDK:ita käytön helpottamiseksi; ne selvittävät päätepisteen automaattisesti, jos tämä on tuettu.
- Windowsin Foundry Local v2.5.0:ssa small-chat-alias `qwen3-0.6b` ratkeaa muotoon `qwen3-0.6b-generic-cpu:4`. Käytä aliasta CLI:n kanssa ja ratkaistua varianttitunnusta OpenAI-yhteensopivissa pyynnöissä. Luettelomerkinnät ja käytettävissä olevat variantit riippuvat laitteesta, laitteistosta ja luettelon saatavuudesta; tarkista `foundry model list` kohdekoneessa.
- Katso [Foundry Local v2.5.0:n julkaisutiedot](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK:n pikaoppaat](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)ja [ajantasainen SDK-viite](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Paikallisen päätepisteen selvittäminen (Dynaaminen portti)

Foundry Local määrittää dynaamisen portin aina palvelun käynnistyessä:
```cmd
foundry server status
```
Käytä ilmoitettua `http://localhost:<PORT>` arvona muuttujalle `base_url` OpenAI-yhteensopivien polkujen kanssa ((esimerkiksi, `/v1/chat/completions`).

## 4) Nopea testi OpenAI Python SDK:lla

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
Viitteet:
- SDK-integrointi: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Oma malli (Käännä Olive-työkalulla)

Jos tarvitset mallin, jota ei ole luettelossa, käännä se ONNX-muotoon Foundry Localia varten Olive-työkalulla.

Korkean tason työnkulku (katso vaiheet dokumentaatiosta):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentaatio:
- BYOM-käännös: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Vianmääritys

- Tarkista palvelun tila ja lokit:
```cmd
foundry server status
foundry status
```
- Tyhjennä välimuisti tai siirrä se:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Päivitä uusimpaan esiversioon:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Aiheeseen liittyvä Windows Developer Experience

- Windowsin paikalliset ja pilvipohjaiset tekoälyvaihtoehdot, mukaan lukien Foundry Local ja Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit ja Foundry Local (käytä `foundry server status` saadaksesi chat-päätepisteen URL-osoitteen):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Seuraava Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->