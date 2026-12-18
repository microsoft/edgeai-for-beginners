# Mwongozo wa Kuunganisha Open WebUI na Foundry Local

Mwongozo huu unaonyesha jinsi ya kuunganisha Open WebUI na Microsoft Foundry Local ili kupata kiolesura cha kitaalamu cha mazungumzo kinachofanana na ChatGPT, kinachoendeshwa na modeli zako za AI za ndani.

## Muhtasari

Open WebUI hutoa kiolesura cha kisasa na rahisi kutumia cha mazungumzo kinachoweza kuunganishwa na API yoyote inayooana na OpenAI. Ukiunganisha na Foundry Local, unapata:

- **Kiolesura cha Kitaalamu**: Kiolesura kinachofanana na ChatGPT chenye muundo wa kisasa
- **Faragha ya Ndani**: Uchakataji wote hufanyika kwenye kifaa chako
- **Kubadilisha Modeli**: Kubadilisha kwa urahisi kati ya modeli tofauti za ndani
- **Historia ya Mazungumzo**: Historia ya mazungumzo na muktadha vinavyohifadhiwa
- **Kupakia Faili**: Uwezo wa kuchanganua hati na kuchakata faili
- **Wasifu Maalum**: Vidokezo vya mfumo na ubinafsishaji wa majukumu

## Mahitaji ya Awali

### Programu Zinazohitajika

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Pakia Modeli

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Usanidi wa Haraka (Unaopendekezwa)

### Hatua ya 1: Endesha Open WebUI kwa Docker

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

### Hatua ya 2: Usanidi wa Awali

1. **Fungua Kivinjari**: Nenda kwenye `http://localhost:3000`
2. **Fungua Akaunti**: Sanidi mtumiaji msimamizi (mtumiaji wa kwanza anakuwa msimamizi)
3. **Thibitisha Muunganisho**: Modeli zinapaswa kuonekana kiotomatiki kwenye orodha kunjuzi

### Hatua ya 3: Jaribu Muunganisho

1. Chagua modeli yako kutoka kwenye orodha kunjuzi (kwa mfano, "qwen3-0.6b")
2. Andika ujumbe wa majaribio: "Hujambo! Je, unaweza kujitambulisha?"
3. Unapaswa kuona jibu linalotiririka kutoka kwa modeli yako ya ndani

## Usanidi wa Kina

### Vigezo vya Mazingira

| Kigezo | Madhumuni | Chaguomsingi | Mfano |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Mwisho wa Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Ufunguo wa API (unahitajika lakini hautumiki ndani ya kifaa) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Ufunguo wa usimbaji wa kipindi | hutengenezwa kiotomatiki | `your-secret-key` |
| `ENABLE_SIGNUP` | Ruhusu usajili wa watumiaji wapya | `True` | `False` |

### Usanidi wa Mwongozo (Njia Mbadala)

Ikiwa vigezo vya mazingira havifanyi kazi, sanidi mwenyewe:

1. **Fungua Mipangilio**: Bofya Mipangilio (ikoni ya gia)
2. **Nenda kwenye Miunganisho**: Mipangilio → Miunganisho → OpenAI
3. **Weka Maelezo ya API**:
   - URL ya Msingi ya API: `http://host.docker.internal:<port>/v1`
   - Ufunguo wa API: `foundry-local-key` (thamani yoyote inafanya kazi)
4. **Hifadhi na Ujaribu**: Bofya "Hifadhi" kisha ujaribu kwa kutumia modeli

### Hifadhi ya Data Endelevu

Ili kuhifadhi mazungumzo na mipangilio:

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

## Utatuzi wa Matatizo

### Matatizo ya Muunganisho

**Tatizo**: "Muunganisho umekataliwa" au modeli hazipakii

**Suluhisho**:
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

### Modeli Haionekani

**Tatizo**: Open WebUI haionyeshi modeli kwenye orodha kunjuzi

**Hatua za Utatuzi**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Suluhisho**: Hakikisha modeli imepakuliwa ipasavyo:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Matatizo ya Mtandao wa Docker

**Tatizo**: `host.docker.internal` haitatui

**Suluhisho la Windows**:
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

**Njia Mbadala**: Tafuta anwani ya IP ya mashine yako:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Matatizo ya Utendaji

**Majibu ya Polepole**:
1. Angalia kama modeli inatumia uharakishaji wa GPU: `foundry model ls`
2. Thibitisha kuwa rasilimali za mfumo zinatosha (RAM/Kumbukumbu ya GPU)
3. Fikiria kutumia modeli ndogo zaidi kwa majaribio

**Matatizo ya Kumbukumbu**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Mwongozo wa Matumizi

### Mazungumzo ya Msingi

1. **Chagua Modeli**: Chagua kutoka kwenye orodha kunjuzi (huonyesha modeli za Foundry Local)
2. **Andika Ujumbe**: Tumia sehemu ya kuingiza maandishi iliyo chini
3. **Tuma**: Bonyeza Enter au bofya kitufe cha Tuma
4. **Tazama Jibu**: Tazama jibu likitiririka kwa wakati halisi

### Vipengele vya Kina

**Pakia Faili**:
1. Bofya ikoni ya klipu ya karatasi
2. Pakia hati (PDF, TXT, n.k.)
3. Uliza maswali kuhusu maudhui
4. Modeli itachanganua na kujibu kulingana na hati

**Vidokezo Maalum vya Mfumo**:
1. Mipangilio → Ubinafsishaji
2. Weka kidokezo maalum cha mfumo
3. Huunda haiba ya AI inayoendelea kuwa thabiti/tabia

**Usimamizi wa Mazungumzo**:
- **Mazungumzo Mapya**: Bofya "+" ili kuanza mazungumzo mapya
- **Historia ya Mazungumzo**: Fikia mazungumzo yaliyotangulia kutoka kwenye upau wa pembeni
- **Hamisha**: Pakua historia ya mazungumzo kama maandishi/JSON

**Ulinganisho wa Modeli**:
1. Fungua vichupo vingi vya kivinjari vya Open WebUI hiyo hiyo
2. Chagua modeli tofauti katika kila kichupo
3. Linganisha majibu kwa vidokezo vilevile

### Miundo ya Uunganishaji

**Mtiririko wa Kazi ya Utengenezaji**:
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

## Utekelezaji wa Uzalishaji

### Usanidi Salama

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

### Usanidi wa Watumiaji Wengi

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

### Ufuatiliaji na Kumbukumbu

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Usafishaji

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

## Hatua Zinazofuata

### Mawazo ya Maboresho

1. **Modeli Maalum**: Ongeza modeli zako zilizoboreshwa kwa urekebishaji kwenye Foundry Local
2. **Uunganishaji wa API**: Unganisha na API za nje kupitia vitendaji vya Open WebUI
3. **Uchakataji wa Hati**: Sanidi mifumo ya kina ya RAG
4. **Aina Nyingi za Data**: Sanidi modeli za kuona picha kwa uchanganuzi wa picha

### Mambo ya Kuzingatia Katika Upanuzi

- **Usawazishaji wa Mzigo**: Matukio mengi ya Foundry Local nyuma ya proksi ya kinyume
- **Uelekezaji wa Modeli**: Modeli tofauti kwa matumizi tofauti
- **Usimamizi wa Rasilimali**: Uboreshaji wa kumbukumbu ya GPU kwa watumiaji wengi kwa wakati mmoja
- **Mkakati wa Hifadhi Nakala**: Hifadhi nakala za mara kwa mara za data ya mazungumzo na usanidi

## Marejeleo

- [Nyaraka za Open WebUI](https://docs.openwebui.com/)
- [Hifadhi ya Open WebUI kwenye GitHub](https://github.com/open-webui/open-webui)
- [Nyaraka za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Mwongozo wa Usakinishaji wa Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->