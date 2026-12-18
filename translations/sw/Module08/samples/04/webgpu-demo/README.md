# Onyesho la WebGPU + ONNX Runtime

Onyesho hili linaonyesha jinsi ya kuendesha modeli za AI moja kwa moja kwenye kivinjari kwa kutumia WebGPU ili kuongeza kasi ya maunzi na ONNX Runtime Web.

## Onyesho Hili Linaonyesha Nini

- **AI inayotumia kivinjari**: Endesha modeli kikamilifu ndani ya kivinjari
- **Uongezaji Kasi wa WebGPU**: Uchanganuzi wa hitimisho unaoharakishwa na maunzi pale inapowezekana
- **Faragha kwanza**: Hakuna data inayotoka kwenye kifaa chako
- **Hakuna Usakinishaji**: Hufanya kazi katika kivinjari chochote kinachooana
- **Ubadilishaji Mbadala Bila Usumbufu**: Hutumika badala yake na CPU ikiwa WebGPU haipatikani

## Mahitaji

**Uoanifu wa Kivinjari:**
- Chrome/Edge 113+ huku WebGPU ikiwa imewashwa
- Angalia hali ya WebGPU: `chrome://gpu`
- Washa WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Kuendesha Onyesho

### Chaguo la 1: Seva ya Ndani (Inapendekezwa)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Chaguo la 2: VS Code Live Server

1. Sakinisha kiendelezi cha "Live Server" katika VS Code
2. Bofya kulia `index.html` → "Fungua kwa Live Server"
3. Onyesho hufunguka kiotomatiki kwenye kivinjari

## Utakachoona

1. **Ugunduzi wa WebGPU**: Hukagua uoanifu wa kivinjari
2. **Kupakia Modeli**: Hupakua na kuanzisha kiainishaji cha MNIST
3. **Utekelezaji wa Uchanganuzi wa Hitimisho**: Hufanya utabiri kwa kutumia data ya mfano
4. **Vipimo vya Utendaji**: Huonyesha muda wa kupakia na kasi ya uchanganuzi wa hitimisho
5. **Onyesho la Matokeo**: Kiwango cha uhakika cha utabiri na matokeo ghafi

## Utendaji Unaotarajiwa

| Mtoa Utekelezaji | Upakiaji wa Modeli | Uchanganuzi wa Hitimisho | Maelezo |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~sekunde 2-5 | ~ms 10-50 | Imeharakishwa na maunzi |
| **CPU (WASM)** | ~sekunde 2-5 | ~ms 50-200 | Njia mbadala ya programu |

## Utatuzi wa Matatizo

**WebGPU Haipatikani:**
- Sasisha hadi Chrome/Edge 113+
- Washa WebGPU katika `chrome://flags`
- Hakikisha viendeshi vya GPU vimesasishwa
- Onyesho litatumia CPU badala yake kiotomatiki

**Hitilafu za Kupakia:**
- Hakikisha unaiendesha kupitia HTTP (si file://)
- Angalia muunganisho wa mtandao ili kupakua modeli
- Thibitisha kuwa CORS haizuii modeli ya ONNX

**Matatizo ya Utendaji:**
- WebGPU huongeza kasi kwa kiasi kikubwa ikilinganishwa na CPU
- Uendeshaji wa kwanza unaweza kuwa wa polepole zaidi kutokana na upakuaji wa modeli
- Uendeshaji unaofuata hutumia akiba ya kivinjari

## Ujumuishaji na Foundry Local

Onyesho hili la WebGPU linakamilisha Foundry Local kwa kuonyesha:

- **Uchanganuzi wa hitimisho upande wa mteja** kwa faragha ya hali ya juu
- **Uwezo wa kufanya kazi bila mtandao** wakati intaneti haipatikani  
- **Utekelezaji kwenye vifaa vya ukingoni** kwa mazingira yenye rasilimali chache
- **Miundo mseto** inayounganisha uchanganuzi wa hitimisho wa ndani na wa seva

Kwa programu za uzalishaji, zingatia:
- Tumia Foundry Local kwa uchanganuzi wa hitimisho upande wa seva
- Tumia WebGPU kwa uchakataji wa awali upande wa mteja/uchakataji wa baadae
- Tekeleza uelekezaji mahiri kati ya uchanganuzi wa hitimisho wa ndani/na wa mbali

## Maelezo ya Kiufundi

**Modeli Inayotumika:**
- Kiainishaji cha tarakimu za MNIST (Muundo wa ONNX)
- Ingizo: picha za kijivu za pikseli 28x28
- Matokeo: mgawanyo wa uwezekano wa madarasa 10
- Ukubwa: ~500KB (upakuaji wa haraka)

**ONNX Runtime Web:**
- Mtoa utekelezaji wa WebGPU kwa ajili ya kuongeza kasi ya GPU
- Mtoa utekelezaji wa WASM kwa ajili ya kutumia CPU badala yake
- Uboreshaji wa kiotomatiki na uboreshaji wa grafu

**API za Kivinjari:**
- WebGPU kwa ufikiaji wa maunzi
- Web Workers kwa uchakataji wa chinichini (uboreshaji wa baadaye)
- WebAssembly kwa ajili ya ukokotoaji bora

## Hatua Zinazofuata

- Jaribu kutumia modeli maalum za ONNX
- Tekeleza upakiaji na uainishaji halisi wa picha
- Ongeza uchanganuzi wa hitimisho wa mtiririko kwa modeli kubwa zaidi
- Unganisha na kamera/uingizaji wa maikrofoni

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->