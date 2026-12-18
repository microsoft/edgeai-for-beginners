# Open WebUI- ja Foundry Local -integrointiopas

Tässä oppaassa näytetään, miten Open WebUI yhdistetään Microsoft Foundry Local -palveluun, jotta paikallisilla tekoälymalleillasi toimiva käyttöliittymä tarjoaa ammattimaisen, ChatGPT:tä muistuttavan käyttökokemuksen.

## Yleiskatsaus

Open WebUI tarjoaa modernin ja helppokäyttöisen keskustelukäyttöliittymän, joka voidaan yhdistää mihin tahansa OpenAI-yhteensopivaan APIin. Kun yhdistät sen Foundry Local -palveluun, saat käyttöösi seuraavat ominaisuudet:

- **Ammattimainen käyttöliittymä**: ChatGPT:tä muistuttava, modernisti suunniteltu käyttöliittymä
- **Paikallinen tietosuoja**: Kaikki käsittely tapahtuu laitteellasi
- **Mallien vaihtaminen**: Voit helposti vaihtaa eri paikallisten mallien välillä
- **Keskusteluhistoria**: Pysyvä keskusteluhistoria ja konteksti
- **Tiedostojen lataaminen**: Asiakirjojen analysointi ja tiedostojen käsittely
- **Mukautetut persoonat**: Järjestelmäkehotteiden ja roolien mukauttaminen

## Edellytykset

### Tarvittavat ohjelmistot

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Lataa malli

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Pika-asennus (Suositus)

### Vaihe 1: Käynnistä Open WebUI Dockerilla

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Vaihe 2: Alkuasetukset

1. **Avaa selain**: Siirry osoitteeseen `http://localhost:3000`
2. **Luo tili**: Määritä järjestelmänvalvojan käyttäjä (ensimmäisestä käyttäjästä tulee järjestelmänvalvoja)
3. **Tarkista yhteys**: Mallien pitäisi ilmestyä avattavaan luetteloon automaattisesti

### Vaihe 3: Testaa yhteys

1. Valitse mallisi avattavasta luettelosta (esim. ”qwen3-0.6b”)
2. Kirjoita testiviesti: ”Hei! Voitko esitellä itsesi?”
3. Paikallisen mallisi pitäisi vastata suoratoistona

## Lisäasetukset

### Ympäristömuuttujat

| Muuttuja | Käyttötarkoitus | Oletusarvo | Esimerkki |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local -päätepiste | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-avain (pakollinen, mutta sitä ei käytetä paikallisesti) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Istunnon salausavain | luodaan automaattisesti | `your-secret-key` |
| `ENABLE_SIGNUP` | Salli uusien käyttäjien rekisteröityminen | `True` | `False` |

### Manuaalinen määritys (Vaihtoehtoinen tapa)

Jos ympäristömuuttujat eivät toimi, määritä asetukset manuaalisesti:

1. **Avaa asetukset**: Valitse Asetukset (rataskuvake)
2. **Siirry kohtaan Yhteydet**: Asetukset → Yhteydet → OpenAI
3. **Määritä API-tiedot**:
   - API:n perus-URL: `http://host.docker.internal:<port>/v1`
   - API-avain: `foundry-local-key` (mikä tahansa arvo käy)
4. **Tallenna ja testaa**: Valitse ”Tallenna” ja testaa sitten mallilla

### Pysyvä tallennustila

Voit säilyttää keskustelut ja asetukset seuraavasti:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Vianmääritys

### Yhteysongelmat

**Ongelma**: "Yhteys evätty” tai malleja ei ladata

**Ratkaisut**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Malli ei näy

**Ongelma**: Open WebUI ei näytä avattavassa luettelossa malleja

**Vianmääritysvaiheet**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Korjaus**: Varmista, että malli on ladattu oikein:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker-verkon ongelmat

**Ongelma**: `host.docker.internal` ei ratkea

**Windows-ratkaisu**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Vaihtoehtoinen tapa**: Selvitä tietokoneesi IP-osoite:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Suorituskykyongelmat

**Hitaat vastaukset**:
1. Tarkista, että malli käyttää GPU-kiihdytystä: `foundry model ls`
2. Varmista, että järjestelmän resurssit riittävät (RAM-muisti/GPU-muisti)
3. Kokeile testauksessa pienempää mallia

**Muistiongelmat**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Käyttöopas

### Peruskeskustelu

1. **Valitse malli**: Valitse avattavasta luettelosta (näyttää Foundry Local -mallit)
2. **Kirjoita viesti**: Käytä alareunan tekstikenttää
3. **Lähetä**: Paina Enter-näppäintä tai valitse Lähetä-painike
4. **Näytä vastaus**: Näet vastauksen suoratoistona reaaliajassa

### Lisäominaisuudet

**Tiedoston lataaminen**:
1. Valitse paperiliitinkuvake
2. Lataa asiakirja (PDF, TXT jne.)
3. Esitä sisältöä koskevia kysymyksiä
4. Malli analysoi asiakirjan ja vastaa sen perusteella

**Mukautetut järjestelmäkehotteet**:
1. Asetukset → Mukauttaminen
2. Määritä mukautettu järjestelmäkehote
3. Luo tekoälylle johdonmukaisen persoonallisuuden/ja toimintatavan

**Keskustelujen hallinta**:
- **Uusi keskustelu**: Aloita uusi keskustelu valitsemalla ”+”
- **Keskusteluhistoria**: Avaa aiemmat keskustelut sivupalkista
- **Vie**: Lataa keskusteluhistoria tekstitiedostona/JSON-muodossa

**Mallien vertailu**:
1. Avaa useita selainvälilehtiä samaan Open WebUI -palveluun
2. Valitse kussakin välilehdessä eri malli
3. Vertaa vastauksia samoihin kehotteisiin

### Integrointimallit

**Kehitystyönkulku**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Tuotantokäyttöönotto

### Suojattu määritys

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Usean käyttäjän määritys

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Valvonta ja lokitiedot

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Siivous

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Seuraavat vaiheet

### Parannusideoita

1. **Mukautetut mallit**: Lisää omia hienosäädettyjä malleja Foundry Local -palveluun
2. **API-integrointi**: Yhdistä ulkoisiin API-rajapintoihin Open WebUI -toimintojen avulla
3. **Asiakirjojen käsittely**: Määritä edistyneitä RAG-putkia
4. **Monimodaalisuus**: Määritä näkömalleja kuvien analysointiin

### Skaalaamiseen liittyviä huomioita

- **Kuormantasaus**: Useita Foundry Local -instansseja käänteisvälityspalvelimen takana
- **Mallien reititys**: Eri mallit eri käyttötarkoituksiin
- **Resurssien hallinta**: GPU-muistin optimointi samanaikaisille käyttäjille
- **Varmuuskopiointistrategia**: Keskustelutietojen ja määritysten säännöllinen varmuuskopiointi

## Viitteet

- [Open WebUI -dokumentaatio](https://docs.openwebui.com/)
- [Open WebUI GitHub -tietovarasto](https://github.com/open-webui/open-webui)
- [Foundry Local -dokumentaatio](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dockerin asennusopas](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->