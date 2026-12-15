# Open WebUI + Foundry Local integrációs útmutató

Ez az útmutató bemutatja, hogyan csatlakoztatható az Open WebUI a Microsoft Foundry Localhoz, hogy professzionális, ChatGPT-szerű felületet használhasson a helyi AI-modellekkel.

## Áttekintés

Az Open WebUI modern, felhasználóbarát csevegőfelületet kínál, amely bármely OpenAI-kompatibilis API-hoz csatlakoztatható. Ha a Foundry Localhoz csatlakoztatja, a következőket kapja:

- **Professzionális felület**: Modern kialakítású, ChatGPT-szerű felület
- **Helyi adatvédelem**: Minden feldolgozás az eszközén történik
- **Modellek közötti váltás**: Könnyű váltás a különböző helyi modellek között
- **Beszélgetési előzmények**: Megőrzött csevegési előzmények és kontextus
- **Fájlfeltöltés**: Dokumentumelemzési és fájlfeldolgozási lehetőségek
- **Egyéni személyiségek**: Rendszerpromptok és szerepkörök testreszabása

## Előfeltételek

### Szükséges szoftverek

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Modell betöltése

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Gyors beállítás (Ajánlott)

### 1. lépés: Az Open WebUI futtatása Dockerrel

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

### 2. lépés: Kezdeti beállítás

1. **Böngésző megnyitása**: Nyissa meg a következő címet: `http://localhost:3000`
2. **Fiók létrehozása**: Állítsa be a rendszergazdai felhasználót (az első felhasználó lesz a rendszergazda)
3. **Kapcsolat ellenőrzése**: A modelleknek automatikusan meg kell jelenniük a legördülő listában

### 3. lépés: A kapcsolat tesztelése

1. Válassza ki a modellt a legördülő listából (például: „qwen3-0.6b”)
2. Írjon be egy tesztüzenetet: „Helló! Bemutatkoznál?”
3. A helyi modelltől folyamatosan érkező választ kell kapnia

## Speciális konfiguráció

### Környezeti változók

| Változó | Rendeltetés | Alapértelmezett | Példa |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local-végpont | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-kulcs (kötelező, de helyben nincs használatban) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Munkamenet-titkosítási kulcs | automatikusan létrehozva | `your-secret-key` |
| `ENABLE_SIGNUP` | Új felhasználók regisztrációjának engedélyezése | `True` | `False` |

### Manuális konfiguráció (Alternatíva)

Ha a környezeti változók nem működnek, végezze el a manuális konfigurációt:

1. **Beállítások megnyitása**: Kattintson a Beállítások elemre (fogaskerék ikon)
2. **Lépjen a Kapcsolatok menüpontra**: Beállítások → Kapcsolatok → OpenAI
3. **API-adatok beállítása**:
   - API alap-URL: `http://host.docker.internal:<port>/v1`
   - API-kulcs: `foundry-local-key` (bármilyen érték megfelel)
4. **Mentés és tesztelés**: Kattintson a „Mentés” gombra, majd tesztelje egy modellel

### Tartós adattárolás

A beszélgetések és beállítások megőrzéséhez:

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

## Hibaelhárítás

### Kapcsolati problémák

**Probléma**: "A kapcsolat elutasítva” vagy a modellek nem töltődnek be

**Megoldások**:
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

### A modell nem jelenik meg

**Probléma**: Az Open WebUI legördülő listájában nem jelennek meg modellek

**Hibakeresési lépések**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Javítás**: Ellenőrizze, hogy a modell megfelelően be van-e töltve:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker-hálózati problémák

**Probléma**: `host.docker.internal` nem oldódik fel

**Megoldás Windows rendszeren**:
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

**Alternatíva**: Keresse meg a gépe IP-címét:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Teljesítményproblémák

**Lassú válaszok**:
1. Ellenőrizze, hogy a modell GPU-gyorsítást használ-e: `foundry model ls`
2. Ellenőrizze, hogy elegendő rendszererőforrás áll-e rendelkezésre (RAM/GPU-memória)
3. Teszteléshez fontolja meg egy kisebb modell használatát

**Memóriaproblémák**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Használati útmutató

### Alapvető csevegés

1. **Modell kiválasztása**: Válasszon a legördülő listából (a Foundry Local modelljei jelennek meg)
2. **Üzenet beírása**: Használja az alsó szövegmezőt
3. **Küldés**: Nyomja meg az Enter billentyűt, vagy kattintson a Küldés gombra
4. **Válasz megtekintése**: Valós időben láthatja a folyamatosan érkező választ

### Speciális funkciók

**Fájlfeltöltés**:
1. Kattintson a gemkapocs ikonra
2. Dokumentum feltöltése (PDF, TXT stb.)
3. Tegyen fel kérdéseket a tartalommal kapcsolatban
4. A modell elemzi a dokumentumot, és annak alapján válaszol

**Egyéni rendszerpromptok**:
1. Beállítások → Személyre szabás
2. Állítson be egyéni rendszerpromptot
3. Következetes AI-személyiséget hoz létre/viselkedést

**Beszélgetések kezelése**:
- **Új csevegés**: Kattintson a „+” gombra új beszélgetés indításához
- **Csevegési előzmények**: A korábbi beszélgetéseket az oldalsávon érheti el
- **Exportálás**: A csevegési előzmények letöltése szövegként/JSON

**Modellek összehasonlítása**:
1. Nyisson meg több böngészőlapot ugyanazzal az Open WebUI-val
2. Válasszon különböző modelleket az egyes lapokon
3. Hasonlítsa össze az azonos promptokra adott válaszokat

### Integrációs minták

**Fejlesztési munkafolyamat**:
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

## Éles környezetbe történő telepítés

### Biztonságos beállítás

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

### Többfelhasználós beállítás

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

### Felügyelet és naplózás

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Tisztítás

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

## Következő lépések

### Továbbfejlesztési ötletek

1. **Egyéni modellek**: Adja hozzá saját finomhangolt modelljeit a Foundry Localhoz
2. **API-integráció**: Csatlakozzon külső API-khoz az Open WebUI-funkciókon keresztül
3. **Dokumentumfeldolgozás**: Állítson be fejlett RAG-folyamatokat
4. **Multimodális funkciók**: Állítson be látásmodelleket képelemzéshez

### Méretezési szempontok

- **Terheléselosztás**: Több Foundry Local-példány fordított proxy mögött
- **Modellútválasztás**: Különböző modellek különböző felhasználási esetekhez
- **Erőforrás-kezelés**: GPU-memória optimalizálása párhuzamos felhasználók esetén
- **Biztonsági mentési stratégia**: A beszélgetési adatok és konfigurációk rendszeres biztonsági mentése

## Hivatkozások

- [Open WebUI dokumentáció](https://docs.openwebui.com/)
- [Open WebUI GitHub-adattár](https://github.com/open-webui/open-webui)
- [Foundry Local dokumentáció](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker telepítési útmutató](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->