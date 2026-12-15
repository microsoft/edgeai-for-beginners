# Průvodce integrací Open WebUI + Foundry Local

Tento průvodce ukazuje, jak připojit Open WebUI k Microsoft Foundry Local a získat profesionální rozhraní podobné ChatGPT, které využívá vaše místní modely AI.

## Přehled

Open WebUI nabízí moderní, uživatelsky přívětivé chatovací rozhraní, které se může připojit k libovolnému API kompatibilnímu s OpenAI. Připojením k Foundry Local získáte:

- **Profesionální rozhraní**: Moderní design a rozhraní podobné ChatGPT
- **Místní ochrana soukromí**: Veškeré zpracování probíhá ve vašem zařízení
- **Přepínání modelů**: Snadné přepínání mezi různými místními modely
- **Historie konverzací**: Trvalá historie chatu a kontext
- **Nahrávání souborů**: Možnost analyzovat dokumenty a zpracovávat soubory
- **Vlastní persony**: Systémové prompty a přizpůsobení rolí

## Předpoklady

### Požadovaný software

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Načtení modelu

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Rychlé nastavení (Doporučeno)

### Krok 1: Spusťte Open WebUI v Dockeru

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

### Krok 2: Počáteční nastavení

1. **Otevřete prohlížeč**: Přejděte na `http://localhost:3000`
2. **Vytvořte účet**: Nastavte uživatele správce (první uživatel se stává správcem)
3. **Ověřte připojení**: Modely by se měly automaticky zobrazit v rozevíracím seznamu

### Krok 3: Otestujte připojení

1. Vyberte model z rozevíracího seznamu (např. „qwen3-0.6b“)
2. Zadejte testovací zprávu: „Ahoj! Můžete se představit?“
3. Měla by se zobrazit streamovaná odpověď vašeho místního modelu

## Pokročilá konfigurace

### Proměnné prostředí

| Proměnná | Účel | Výchozí hodnota | Příklad |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Koncový bod Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Klíč API (povinný, ale místně se nepoužívá) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Klíč šifrování relace | vygeneruje se automaticky | `your-secret-key` |
| `ENABLE_SIGNUP` | Povolit registraci nových uživatelů | `True` | `False` |

### Ruční konfigurace (Alternativa)

Pokud proměnné prostředí nefungují, nakonfigurujte vše ručně:

1. **Otevřete Nastavení**: Klikněte na Nastavení (ikona ozubeného kola)
2. **Přejděte do části Připojení**: Nastavení → Připojení → OpenAI
3. **Nastavte podrobnosti API**:
   - Základní adresa URL API: `http://host.docker.internal:<port>/v1`
   - Klíč API: `foundry-local-key` (funguje libovolná hodnota)
4. **Uložte a otestujte**: Klikněte na „Uložit“ a pak otestujte pomocí modelu

### Trvalé ukládání dat

Postup pro zachování konverzací a nastavení:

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

## Řešení potíží

### Problémy s připojením

**Problém**: "Připojení odmítnuto“ nebo se nenačítají modely

**Řešení**:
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

### Model se nezobrazuje

**Problém**: V Open WebUI se v rozevíracím seznamu nezobrazují žádné modely

**Postup ladění**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Náprava**: Ověřte, že je model správně načten:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problémy se sítí Dockeru

**Problém**: `host.docker.internal` nelze přeložit

**Řešení pro Windows**:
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

**Alternativa**: Zjistěte IP adresu svého počítače:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problémy s výkonem

**Pomalé odpovědi**:
1. Zkontrolujte, zda model využívá akceleraci GPU: `foundry model ls`
2. Ověřte, zda jsou k dispozici dostatečné systémové prostředky (RAM/paměť GPU)
3. Při testování zvažte použití menšího modelu

**Problémy s pamětí**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Návod k použití

### Základní chat

1. **Vyberte model**: Vyberte ho z rozevíracího seznamu (zobrazují se modely Foundry Local)
2. **Napište zprávu**: Použijte textové pole dole
3. **Odeslat**: Stiskněte Enter nebo klikněte na tlačítko Odeslat
4. **Zobrazit odpověď**: Sledujte odpověď v reálném čase během jejího generování

### Pokročilé funkce

**Nahrávání souborů**:
1. Klikněte na ikonu kancelářské sponky
2. Nahrajte dokument (PDF, TXT atd.)
3. Ptejte se na obsah
4. Model dokument analyzuje a odpoví na základě jeho obsahu

**Vlastní systémové prompty**:
1. Nastavení → Přizpůsobení
2. Nastavte vlastní systémový prompt
3. Vytváří konzistentní osobnost AI/chování

**Správa konverzací**:
- **Nový chat**: Kliknutím na „+“ zahájíte novou konverzaci
- **Historie chatu**: K předchozím konverzacím se dostanete z postranního panelu
- **Export**: Stáhněte historii chatu jako textový soubor/JSON

**Porovnání modelů**:
1. Otevřete několik karet prohlížeče se stejným Open WebUI
2. V každé kartě vyberte jiný model
3. Porovnejte odpovědi na stejné prompty

### Vzory integrace

**Vývojový pracovní postup**:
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

## Nasazení do produkce

### Zabezpečené nastavení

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

### Nastavení pro více uživatelů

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

### Monitorování a protokolování

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Vyčištění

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

## Další kroky

### Nápady na vylepšení

1. **Vlastní modely**: Přidejte do Foundry Local vlastní doladěné modely
2. **Integrace API**: Připojte se k externím API pomocí funkcí Open WebUI
3. **Zpracování dokumentů**: Nastavte pokročilé kanály RAG
4. **Multimodální funkce**: Nakonfigurujte modely počítačového vidění pro analýzu obrázků

### Možnosti škálování

- **Vyvažování zátěže**: Více instancí Foundry Local za reverzní proxy
- **Směrování modelů**: Různé modely pro různé případy použití
- **Správa prostředků**: Optimalizace paměti GPU pro souběžné uživatele
- **Strategie zálohování**: Pravidelné zálohování dat konverzací a konfigurací

## Odkazy

- [Dokumentace Open WebUI](https://docs.openwebui.com/)
- [Úložiště Open WebUI na GitHubu](https://github.com/open-webui/open-webui)
- [Dokumentace Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Průvodce instalací Dockeru](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->