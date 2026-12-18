# Vodič za integraciju Open WebUIja i Foundry Local

Ovaj vodič pokazuje kako povezati Open WebUI s Microsoft Foundry Localom i dobiti profesionalno sučelje nalik ChatGPT-u koje pokreću vaši lokalni modeli umjetne inteligencije.

## Pregled

Open WebUI pruža moderno, jednostavno sučelje za čavrljanje koje se može povezati s bilo kojim API-jem kompatibilnim s OpenAI-jem. Povezivanjem s Foundry Localom dobivate:

- **Profesionalno sučelje**: Sučelje nalik ChatGPT-u s modernim dizajnom
- **Lokalna privatnost**: Sva se obrada odvija na vašem uređaju
- **Promjena modela**: Jednostavno prebacivanje između različitih lokalnih modela
- **Povijest razgovora**: Trajna povijest razgovora i kontekst
- **Prijenos datoteka**: Mogućnosti analize dokumenata i obrade datoteka
- **Prilagođene persone**: Sistemske upute i prilagodba uloga

## Preduvjeti

### Potreban softver

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Učitajte model

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Brzo postavljanje (Preporučeno)

### 1. korak: Pokrenite Open WebUI s Dockerom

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

### 2. korak: Početno postavljanje

1. **Otvorite preglednik**: Idite na `http://localhost:3000`
2. **Izradite račun**: Postavite administratorskog korisnika (prvi korisnik postaje administrator)
3. **Provjerite vezu**: Modeli bi se trebali automatski pojaviti na padajućem izborniku

### 3. korak: Testirajte vezu

1. Odaberite model na padajućem izborniku (npr. „qwen3-0.6b“)
2. Upišite probnu poruku: "Pozdrav! Možete li se predstaviti?"
3. Trebali biste vidjeti odgovor lokalnog modela koji se prikazuje postupno

## Napredna konfiguracija

### Varijable okruženja

| Varijabla | Namjena | Zadano | Primjer |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Krajnja točka Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API ključ (obvezan, ali se ne upotrebljava lokalno) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Ključ za šifriranje sesije | automatski generiran | `your-secret-key` |
| `ENABLE_SIGNUP` | Dopusti registraciju novih korisnika | `True` | `False` |

### Ručna konfiguracija (Alternativa)

Ako varijable okruženja ne funkcioniraju, konfigurirajte ručno:

1. **Otvorite postavke**: Kliknite Postavke (ikona zupčanika)
2. **Idite na Veze**: Postavke → Veze → OpenAI
3. **Postavite pojedinosti API-ja**:
   - Osnovni URL API-ja: `http://host.docker.internal:<port>/v1`
   - API ključ: `foundry-local-key` (može biti bilo koja vrijednost)
4. **Spremite i testirajte**: Kliknite „Spremi“, a zatim testirajte s modelom

### Trajna pohrana podataka

Za trajno spremanje razgovora i postavki:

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

## Otklanjanje poteškoća

### Problemi s vezom

**Problem**: "Veza je odbijena" ili se modeli ne učitavaju

**Rješenja**:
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

### Model se ne prikazuje

**Problem**: Open WebUI ne prikazuje modele na padajućem izborniku

**Koraci za otklanjanje poteškoća**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Rješenje**: Provjerite je li model pravilno učitan:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemi s Docker mrežom

**Problem**: `host.docker.internal` ne razrješava se

**Rješenje za Windows**:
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

**Alternativa**: Pronađite IP adresu svojeg računala:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problemi s performansama

**Spori odgovori**:
1. Provjerite koristi li model ubrzanje GPU-om: `foundry model ls`
2. Provjerite ima li dovoljno resursa sustava (RAM/memorija GPU-a)
3. Razmislite o upotrebi manjeg modela za testiranje

**Problemi s memorijom**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Vodič za upotrebu

### Osnovno čavrljanje

1. **Odaberite model**: Odaberite s padajućeg izbornika (prikazuje modele Foundry Local)
2. **Upišite poruku**: Upotrijebite polje za unos teksta pri dnu
3. **Pošaljite**: Pritisnite Enter ili kliknite gumb Pošalji
4. **Pogledajte odgovor**: Odgovor se prikazuje postupno u stvarnom vremenu

### Napredne značajke

**Prijenos datoteka**:
1. Kliknite ikonu spajalice
2. Prenesite dokument (PDF, TXT itd.)
3. Postavite pitanja o sadržaju
4. Model će analizirati dokument i odgovoriti na temelju njega

**Prilagođene sistemske upute**:
1. Postavke → Personalizacija
2. Postavite prilagođenu sistemsku uputu
3. Stvara dosljednu osobnost umjetne inteligencije/ponašanje

**Upravljanje razgovorima**:
- **Novi razgovor**: Kliknite „+“ da biste započeli novi razgovor
- **Povijest razgovora**: Pristupite prethodnim razgovorima putem bočne trake
- **Izvoz**: Preuzmite povijest razgovora kao tekst/JSON

**Usporedba modela**:
1. Otvorite više kartica preglednika s istim Open WebUIjem
2. Odaberite različite modele u svakoj kartici
3. Usporedite odgovore na iste upite

### Obrasci integracije

**Tijek rada za razvoj**:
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

## Implementacija u produkciji

### Sigurno postavljanje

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

### Postavljanje za više korisnika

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

### Nadzor i zapisivanje

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Čišćenje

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

## Sljedeći koraci

### Ideje za poboljšanje

1. **Prilagođeni modeli**: Dodajte vlastite fino podešene modele u Foundry Local
2. **Integracija API-ja**: Povežite se s vanjskim API-jima putem funkcija Open WebUIja
3. **Obrada dokumenata**: Postavite napredne RAG cjevovode
4. **Multimodalnost**: Konfigurirajte modele za obradu slika za analizu slika

### Razmatranja pri skaliranju

- **Uravnoteženje opterećenja**: Više instanci Foundry Local iza obrnutog proxy poslužitelja
- **Usmjeravanje modela**: Različiti modeli za različite slučajeve upotrebe
- **Upravljanje resursima**: Optimizacija memorije GPU-a za istodobne korisnike
- **Strategija sigurnosnog kopiranja**: Redovito sigurnosno kopiranje podataka razgovora i konfiguracija

## Reference

- [Dokumentacija Open WebUIja](https://docs.openwebui.com/)
- [Repozitorij Open WebUI na GitHubu](https://github.com/open-webui/open-webui)
- [Dokumentacija Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Vodič za instalaciju Dockera](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->