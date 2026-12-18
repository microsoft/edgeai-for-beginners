# Ghid de integrare Open WebUI + Foundry Local

Acest ghid arată cum să conectezi Open WebUI la Microsoft Foundry Local pentru a obține o interfață profesională, asemănătoare cu ChatGPT, bazată pe modelele AI locale.

## Prezentare generală

Open WebUI oferă o interfață de chat modernă și ușor de utilizat, care se poate conecta la orice API compatibil cu OpenAI. Conectându-l la Foundry Local, beneficiezi de:

- **Interfață profesională**: Interfață asemănătoare cu ChatGPT, cu un design modern
- **Confidențialitate locală**: Toată procesarea are loc pe dispozitivul tău
- **Comutarea între modele**: Comutare simplă între diferite modele locale
- **Istoricul conversațiilor**: Istoric persistent al conversațiilor și context
- **Încărcarea fișierelor**: Capacități de analiză a documentelor și procesare a fișierelor
- **Personalități personalizate**: Solicitări de sistem și personalizarea rolurilor

## Cerințe preliminare

### Software necesar

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Încarcă un model

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Configurare rapidă (Recomandată)

### Pasul 1: Rulează Open WebUI cu Docker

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

### Pasul 2: Configurarea inițială

1. **Deschide browserul**: Navighează la `http://localhost:3000`
2. **Creează un cont**: Configurează utilizatorul administrator (primul utilizator devine administrator)
3. **Verifică conexiunea**: Modelele ar trebui să apară automat în lista derulantă

### Pasul 3: Testează conexiunea

1. Selectează modelul din lista derulantă (de exemplu, „qwen3-0.6b”)
2. Tastează un mesaj de test: „Salut! Te poți prezenta?”
3. Ar trebui să vezi un răspuns în flux de la modelul tău local

## Configurare avansată

### Variabile de mediu

| Variabilă | Scop | Valoare implicită | Exemplu |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Punct final Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Cheie API (necesară, dar neutilizată local) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Cheie de criptare a sesiunii | generată automat | `your-secret-key` |
| `ENABLE_SIGNUP` | Permite înregistrarea utilizatorilor noi | `True` | `False` |

### Configurare manuală (Alternativă)

Dacă variabilele de mediu nu funcționează, configurează manual:

1. **Deschide Setări**: Apasă pe Setări (pictograma rotiță)
2. **Navighează la Conexiuni**: Setări → Conexiuni → OpenAI
3. **Setează detaliile API**:
   - Adresa URL de bază API: `http://host.docker.internal:<port>/v1`
   - Cheie API: `foundry-local-key` (orice valoare funcționează)
4. **Salvează și testează**: Apasă pe „Salvează”, apoi testează cu un model

### Stocare persistentă a datelor

Pentru a păstra conversațiile și setările:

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

## Depanare

### Probleme de conexiune

**Problemă**: "Conexiunea a fost refuzată” sau modelele nu se încarcă

**Soluții**:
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

### Modelul nu apare

**Problemă**: Open WebUI nu afișează niciun model în lista derulantă

**Pași de depanare**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Remediere**: Asigură-te că modelul este încărcat corect:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Probleme cu rețeaua Docker

**Problemă**: `host.docker.internal` nu se rezolvă

**Soluție pentru Windows**:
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

**Alternativă**: Află adresa IP a mașinii tale:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Probleme de performanță

**Răspunsuri lente**:
1. Verifică dacă modelul folosește accelerarea GPU: `foundry model ls`
2. Verifică dacă resursele sistemului sunt suficiente (RAM/memoria GPU)
3. Ia în considerare utilizarea unui model mai mic pentru testare

**Probleme de memorie**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Ghid de utilizare

### Chat de bază

1. **Selectează modelul**: Alege din lista derulantă (afișează modelele Foundry Local)
2. **Tastează mesajul**: Folosește câmpul de introducere a textului din partea de jos
3. **Trimite**: Apasă Enter sau fă clic pe butonul Trimite
4. **Vezi răspunsul**: Vezi răspunsul în flux, în timp real

### Funcții avansate

**Încărcarea fișierelor**:
1. Fă clic pe pictograma agrafă
2. Încarcă un document (PDF, TXT etc.)
3. Pune întrebări despre conținut
4. Modelul va analiza documentul și va răspunde pe baza lui

**Solicitări de sistem personalizate**:
1. Setări → Personalizare
2. Setează o solicitare de sistem personalizată
3. Creează o personalitate AI și un comportament/comportament

**Gestionarea conversațiilor**:
- **Chat nou**: Fă clic pe „+” pentru a începe o conversație nouă
- **Istoricul chatului**: Accesează conversațiile anterioare din bara laterală
- **Exportă**: Descarcă istoricul chatului ca text/JSON

**Compararea modelelor**:
1. Deschide mai multe file de browser cu același Open WebUI
2. Selectează modele diferite în fiecare filă
3. Compară răspunsurile la aceleași solicitări

### Modele de integrare

**Flux de lucru pentru dezvoltare**:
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

## Implementare în producție

### Configurare securizată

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

### Configurare pentru mai mulți utilizatori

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

### Monitorizare și înregistrare în jurnal

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Curățare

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

## Pașii următori

### Idei de îmbunătățire

1. **Modele personalizate**: Adaugă propriile modele ajustate fin în Foundry Local
2. **Integrare API**: Conectează-te la API-uri externe prin funcțiile Open WebUI
3. **Procesarea documentelor**: Configurează fluxuri RAG avansate
4. **Multimodal**: Configurează modele de viziune pentru analiza imaginilor

### Considerații privind scalarea

- **Echilibrarea încărcării**: Mai multe instanțe Foundry Local în spatele unui proxy invers
- **Rutarea modelelor**: Modele diferite pentru cazuri de utilizare diferite
- **Gestionarea resurselor**: Optimizarea memoriei GPU pentru utilizatori simultani
- **Strategie de backup**: Backup regulat al datelor conversațiilor și al configurațiilor

## Referințe

- [Documentația Open WebUI](https://docs.openwebui.com/)
- [Depozitul GitHub Open WebUI](https://github.com/open-webui/open-webui)
- [Documentația Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Ghid de instalare Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->