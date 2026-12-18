# Sprievodca integráciou Open WebUI + Foundry Local

Tento sprievodca ukazuje, ako pripojiť Open WebUI k Microsoft Foundry Local a získať profesionálne rozhranie podobné ChatGPT, ktoré využíva vaše lokálne modely AI.

## Prehľad

Open WebUI poskytuje moderné a používateľsky prívetivé chatovacie rozhranie, ktoré sa dokáže pripojiť k ľubovoľnému rozhraniu API kompatibilnému s OpenAI. Po pripojení k Foundry Local získate:

- **Profesionálne používateľské rozhranie**: Rozhranie podobné ChatGPT s moderným dizajnom
- **Lokálne súkromie**: Všetko spracovanie prebieha vo vašom zariadení
- **Prepínanie modelov**: Jednoduché prepínanie medzi rôznymi lokálnymi modelmi
- **História konverzácií**: Trvalá história chatu a kontext
- **Nahrávanie súborov**: Možnosti analýzy dokumentov a spracovania súborov
- **Vlastné persony**: Systémové pokyny a prispôsobenie rolí

## Predpoklady

### Požadovaný softvér

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Načítanie modelu

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Rýchle nastavenie (Odporúčané)

### Krok 1: Spustenie Open WebUI pomocou Dockeru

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

### Krok 2: Úvodné nastavenie

1. **Otvorte prehliadač**: Prejdite na `http://localhost:3000`
2. **Vytvorenie účtu**: Nastavte používateľa správcu (prvý používateľ sa stane správcom)
3. **Overenie pripojenia**: Modely by sa mali automaticky zobraziť v rozbaľovacom zozname

### Krok 3: Otestovanie pripojenia

1. Vyberte svoj model z rozbaľovacieho zoznamu (napr. „qwen3-0.6b“)
2. Napíšte skúšobnú správu: „Ahoj! Môžeš sa predstaviť?“
3. Mali by ste vidieť priebežne zobrazovanú odpoveď vášho lokálneho modelu

## Rozšírená konfigurácia

### Premenné prostredia

| Premenná | Účel | Predvolené | Príklad |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Koncový bod Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Kľúč API (povinný, ale lokálne sa nepoužíva) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Kľúč šifrovania relácie | vygenerovaný automaticky | `your-secret-key` |
| `ENABLE_SIGNUP` | Povoliť registráciu nových používateľov | `True` | `False` |

### Manuálna konfigurácia (Alternatívne)

Ak premenné prostredia nefungujú, nakonfigurujte nastavenia manuálne:

1. **Otvorte nastavenia**: Kliknite na položku Settings (ikona ozubeného kolieska)
2. **Prejdite na Connections**: Settings → Connections → OpenAI
3. **Nastavte podrobnosti API**:
   - Základná URL adresa API: `http://host.docker.internal:<port>/v1`
   - Kľúč API: `foundry-local-key` (funguje ľubovoľná hodnota)
4. **Uloženie a otestovanie**: Kliknite na „Save“ a potom otestujte pomocou modelu

### Trvalé ukladanie údajov

Ak chcete zachovať konverzácie a nastavenia:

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

## Riešenie problémov

### Problémy s pripojením

**Problém**: "Pripojenie odmietnuté“ alebo sa nenačítavajú modely

**Riešenia**:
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

### Model sa nezobrazuje

**Problém**: Open WebUI nezobrazuje žiadne modely v rozbaľovacom zozname

**Postup pri ladení**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Oprava**: Uistite sa, že je model správne načítaný:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problémy so sieťou Docker

**Problém**: `host.docker.internal` sa nedá preložiť

**Riešenie pre Windows**:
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

**Alternatíva**: Zistite IP adresu svojho počítača:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problémy s výkonom

**Pomalé odpovede**:
1. Skontrolujte, či model využíva akceleráciu GPU: `foundry model ls`
2. Overte, či máte dostatok systémových prostriedkov (RAM/pamäť GPU)
3. Na testovanie zvážte použitie menšieho modelu

**Problémy s pamäťou**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Návod na používanie

### Základný chat

1. **Výber modelu**: Vyberte z rozbaľovacieho zoznamu (zobrazujú sa modely Foundry Local)
2. **Napíšte správu**: Použite textové pole v dolnej časti
3. **Odoslanie**: Stlačte Enter alebo kliknite na tlačidlo Send
4. **Zobrazenie odpovede**: Sledujte odpoveď priebežne v reálnom čase

### Rozšírené funkcie

**Nahrávanie súborov**:
1. Kliknite na ikonu kancelárskej sponky
2. Nahrajte dokument (PDF, TXT atď.)
3. Pýtajte sa na obsah
4. Model dokument analyzuje a odpovie na základe jeho obsahu

**Vlastné systémové pokyny**:
1. Settings → Personalization
2. Nastavte vlastný systémový pokyn
3. Vytvorí konzistentnú osobnosť AI/správanie

**Správa konverzácií**:
- **Nový chat**: Kliknutím na „+“ začnite novú konverzáciu
- **História chatu**: Z bočného panela otvorte predchádzajúce konverzácie
- **Export**: Stiahnite si históriu chatu ako text/JSON

**Porovnanie modelov**:
1. Otvorte viacero kariet prehliadača s tým istým Open WebUI
2. V každej karte vyberte iné modely
3. Porovnajte odpovede na rovnaké pokyny

### Vzory integrácie

**Vývojový postup**:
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

## Nasadenie do produkcie

### Zabezpečené nastavenie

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

### Nastavenie pre viacerých používateľov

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

### Monitorovanie a zapisovanie do protokolov

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Vyčistenie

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

## Ďalšie kroky

### Nápady na vylepšenia

1. **Vlastné modely**: Pridajte do Foundry Local vlastné doladené modely
2. **Integrácia API**: Pripojte sa k externým rozhraniam API pomocou funkcií Open WebUI
3. **Spracovanie dokumentov**: Nastavte pokročilé kanály RAG
4. **Multimodalita**: Nakonfigurujte modely počítačového videnia na analýzu obrázkov

### Aspekty škálovania

- **Rozkladanie záťaže**: Viacero inštancií Foundry Local za reverzným proxy serverom
- **Smerovanie modelov**: Rôzne modely na rôzne prípady použitia
- **Správa prostriedkov**: Optimalizácia pamäte GPU pre súbežných používateľov
- **Stratégia zálohovania**: Pravidelné zálohovanie údajov konverzácií a konfigurácií

## Referencie

- [Dokumentácia Open WebUI](https://docs.openwebui.com/)
- [Repozitár Open WebUI na GitHube](https://github.com/open-webui/open-webui)
- [Dokumentácia Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Návod na inštaláciu Dockeru](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->