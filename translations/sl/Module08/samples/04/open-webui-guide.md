# Vodnik za integracijo Open WebUI in Foundry Local

Ta vodnik prikazuje, kako Open WebUI povezati z Microsoft Foundry Local in tako pridobiti profesionalen vmesnik, podoben ChatGPT, ki ga poganjajo vaši lokalni modeli umetne inteligence.

## Pregled

Open WebUI ponuja sodoben in uporabniku prijazen vmesnik za klepet, ki se lahko poveže s katerim koli API-jem, združljivim z OpenAI. S povezavo s Foundry Local pridobite:

- **Profesionalni vmesnik**: Sodoben vmesnik za klepet, podoben ChatGPT
- **Lokalna zasebnost**: Vsa obdelava poteka v vaši napravi
- **Preklapljanje med modeli**: Preprosto preklapljanje med različnimi lokalnimi modeli
- **Zgodovina pogovorov**: Trajno shranjena zgodovina klepetov in kontekst
- **Nalaganje datotek**: Možnosti analize dokumentov in obdelave datotek
- **Prilagojene persone**: Sistemski pozivi in prilagajanje vlog

## Predpogoji

### Potrebna programska oprema

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Naložite model

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Hitra nastavitev (Priporočeno)

### 1. korak: Zaženite Open WebUI z Dockerjem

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

### 2. korak: Začetna nastavitev

1. **Odprite brskalnik**: Pojdite na `http://localhost:3000`
2. **Ustvarite račun**: Nastavite skrbniškega uporabnika (prvi uporabnik postane skrbnik)
3. **Preverite povezavo**: Modeli bi se morali samodejno prikazati na spustnem seznamu

### 3. korak: Preizkusite povezavo

1. Na spustnem seznamu izberite svoj model (npr. »qwen3-0.6b«)
2. Vnesite preskusno sporočilo: »Živjo! Se lahko predstaviš?«
3. Prikazati bi se moral sprotni odziv vašega lokalnega modela

## Napredna konfiguracija

### Spremenljivke okolja

| Spremenljivka | Namen | Privzeto | Primer |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Končna točka Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Ključ API (obvezen, vendar se lokalno ne uporablja) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Ključ za šifriranje seje | samodejno ustvarjen | `your-secret-key` |
| `ENABLE_SIGNUP` | Dovoli registracijo novih uporabnikov | `True` | `False` |

### Ročna konfiguracija (Druga možnost)

Če spremenljivke okolja ne delujejo, nastavite možnosti ročno:

1. **Odprite nastavitve**: Kliknite »Settings« (ikona zobnika)
2. **Pomaknite se do Connections**: Settings → Connections → OpenAI
3. **Nastavite podrobnosti API-ja**:
   - Osnovni URL API-ja: `http://host.docker.internal:<port>/v1`
   - Ključ API: `foundry-local-key` (deluje katera koli vrednost)
4. **Shranite in preizkusite**: Kliknite »Save« in nato preizkusite z modelom

### Trajno shranjevanje podatkov

Za trajno shranjevanje pogovorov in nastavitev:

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

## Odpravljanje težav

### Težave s povezavo

**Težava**: "Povezava zavrnjena« ali modeli se ne naložijo

**Rešitve**:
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

### Model ni prikazan

**Težava**: V Open WebUI na spustnem seznamu ni modelov

**Koraki za odpravljanje napak**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Odprava težave**: Prepričajte se, da je model pravilno naložen:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Težave z omrežjem Docker

**Težava**: `host.docker.internal` se ne razreši

**Rešitev za Windows**:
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

**Druga možnost**: Poiščite naslov IP svojega računalnika:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Težave z zmogljivostjo

**Počasni odzivi**:
1. Preverite, ali model uporablja pospeševanje z grafičnim procesorjem: `foundry model ls`
2. Preverite, ali je na voljo dovolj sistemskih virov (RAM/pomnilnik grafičnega procesorja)
3. Za preizkus uporabite manjši model

**Težave s pomnilnikom**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Navodila za uporabo

### Osnovni klepet

1. **Izberite model**: Izberite ga na spustnem seznamu (prikazuje modele Foundry Local)
2. **Vnesite sporočilo**: Uporabite polje za vnos besedila na dnu
3. **Pošljite**: Pritisnite Enter ali kliknite gumb Send
4. **Oglejte si odziv**: Spremljajte odziv v realnem času

### Napredne funkcije

**Nalaganje datotek**:
1. Kliknite ikono sponke
2. Naložite dokument (PDF, TXT itd.)
3. Postavljajte vprašanja o vsebini
4. Model bo analiziral dokument in na njegovi podlagi odgovoril

**Prilagojeni sistemski pozivi**:
1. Settings → Personalization
2. Nastavite prilagojeni sistemski poziv
3. Ustvari dosledno osebnost umetne inteligence/vedenje

**Upravljanje pogovorov**:
- **Nov klepet**: Kliknite »+« za začetek novega pogovora
- **Zgodovina klepetov**: Prejšnje pogovore odprite v stranski vrstici
- **Izvoz**: Prenesite zgodovino klepeta kot besedilo/JSON

**Primerjava modelov**:
1. Odprite več zavihkov brskalnika z istim Open WebUI
2. V vsakem zavihku izberite drug model
3. Primerjajte odzive na iste pozive

### Vzorci integracije

**Razvojni potek dela**:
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

## Uvajanje v produkcijsko okolje

### Varna nastavitev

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

### Nastavitev za več uporabnikov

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

### Spremljanje in beleženje

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Čiščenje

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

## Naslednji koraki

### Ideje za izboljšave

1. **Prilagojeni modeli**: Dodajte svoje lastne, dodatno naučene modele v Foundry Local
2. **Integracija API-jev**: Povežite se z zunanjimi API-ji prek funkcij Open WebUI
3. **Obdelava dokumentov**: Nastavite napredne cevovode RAG
4. **Večmodalnost**: Konfigurirajte modele za vid za analizo slik

### Upoštevanje pri razširjanju

- **Izravnavanje obremenitve**: Več instanc Foundry Local za povratnim posredniškim strežnikom
- **Usmerjanje modelov**: Različni modeli za različne primere uporabe
- **Upravljanje virov**: Optimizacija pomnilnika grafičnega procesorja za sočasne uporabnike
- **Strategija varnostnega kopiranja**: Redno varnostno kopiranje podatkov o pogovorih in konfiguracij

## Reference

- [Dokumentacija Open WebUI](https://docs.openwebui.com/)
- [Repozitorij Open WebUI na GitHubu](https://github.com/open-webui/open-webui)
- [Dokumentacija Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Navodila za namestitev Dockerja](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->