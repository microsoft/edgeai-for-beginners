# Työpajan muistikirjat

> **Vuorovaikutteiset Jupyter-muistikirjat käytännön Edge AI -oppimiseen**
>
> Omaehtoisia ja vaiheittain eteneviä tutoriaaleja, jotka vievät peruschat-täydennyksistä edistyneisiin moniagenttijärjestelmiin Microsoft Foundry Localin ja pienten kielimallien avulla.

---

## 📖 Johdanto

Tervetuloa **EdgeAI for Beginners -työpajan muistikirjojen** kokoelmaan. Nämä vuorovaikutteiset Jupyter-muistikirjat tarjoavat käytännönläheisen oppimiskokemuksen, jossa kirjoitat, suoritat ja kokeilet Edge AI -koodia reaaliajassa.

### Miksi Jupyter-muistikirjat?

Toisin kuin perinteiset tutoriaalit, nämä muistikirjat tarjoavat:

- **Vuorovaikutteinen oppiminen**: Suorita koodisoluja ja näe tulokset heti
- **Kokeileminen**: Muokkaa parametreja ja tarkkaile muutoksia reaaliajassa
- **Dokumentaatio**: Käsitteitä selittävät kuvaukset ja Markdown-solut opastavat sinua
- **Toistettavuus**: Täydelliset toimivat esimerkit, joihin voit palata ja joita voit käyttää uudelleen
- **Visualisointi**: Tarkastele suorituskykymittareita, upotuksia ja tuloksia suoraan muistikirjassa

### Mikä tekee näistä muistikirjoista erityisiä?

Jokainen muistikirja on suunniteltu noudattamaan **tuotantokäyttöön valmiita parhaita käytäntöjä**:

✅ **Kattava virheenkäsittely** – hallittu toiminnan heikkeneminen ja informatiiviset virheilmoitukset  
✅ **Tyyppivihjeet ja dokumentaatio** – selkeät funktioiden määritykset ja dokumenttimerkkijonot  
✅ **Suorituskyvyn seuranta** – tokenien käytön seuranta ja viiveiden mittaus  
✅ **Modulaarinen rakenne** – uudelleenkäytettäviä malleja, joita voit soveltaa projekteissasi  
✅ **Vaiheittain kasvava monimutkaisuus** – rakentuu järjestelmällisesti aiempien tapaamisten pohjalle

---

## 🎯 Oppimistavoitteet

### Kehitettävät ydintaidot

Näiden muistikirjojen avulla opit hallitsemaan seuraavat asiat:

1. **Paikallisten tekoälypalvelujen hallinta**
   - Microsoft Foundry Local -palvelujen määrittäminen ja hallinta
   - Laitteistollesi sopivien mallien valinta ja lataaminen
   - Resurssien käytön seuranta ja suorituskyvyn optimointi
   - Palvelujen etsimisen ja kunnon tarkistuksen käsittely

2. **Tekoälysovellusten kehittäminen**
   - OpenAI-yhteensopivien chat-täydennysten toteuttaminen paikallisesti
   - Suoratoistokäyttöliittymien rakentaminen käyttökokemuksen parantamiseksi
   - Tehokkaiden kehotteiden suunnittelu pienille kielimalleille
   - Paikallisten mallien integrointi sovelluksiin

3. **Hakuun perustuva generointi (RAG)**
   - Semanttisen haun luominen vektoriupotusten avulla
   - LLM-vastausten perustaminen toimialakohtaisiin asiakirjoihin
   - RAG-laadun arviointi RAGAS-mittareilla
   - Prototyypistä tuotantoon skaalaaminen

4. **Suorituskyvyn optimointi**
   - Useiden mallien järjestelmällinen vertailuanalyysi
   - Viiveen, läpimenon ja ensimmäisen tokenin ajan mittaaminen
   - Pienten ja suurten kielimallien vertailu
   - Optimaalisten mallien valinta suorituskyvyn perusteella/ja laadun välinen kompromissi

5. **Moniagenttien orkestrointi**
   - Eri tehtäviin erikoistuneiden agenttien suunnittelu
   - Agenttien muistin ja kontekstinhallinnan toteuttaminen
   - Useiden agenttien koordinointi monimutkaisissa työnkuluissa
   - Koordinaattorimallien rakentaminen agenttien yhteistyöhön

6. **Älykäs mallien reititys**
   - Aikomusten tunnistuksen ja hahmontunnistuksen toteuttaminen
   - Kyselyjen automaattinen reitittäminen sopiville malleille
   - Monivaiheisten putkien rakentaminen (suunnittele → suorita → viimeistele)
   - Skaalautuvien mallityökaluarkkitehtuurien suunnittelu

---

## 🎓 Oppimistulokset

### Mitä rakennat

| Muistikirja | Tuotos | Osoitetut taidot | Vaikeustaso |
|----------|-------------|---------------------|------------|
| **Istunto 01** | Suoratoistava chat-sovellus | Palvelun määritys, perusvastaukset, suoratoiston käyttökokemus | ⭐ Aloittelija |
| **Istunto 02 (RAG)** | RAG-putki ja arviointi | Upotukset, semanttinen haku, laatumittarit | ⭐⭐ Keskitaso |
| **Istunto 02 (Arviointi)** | RAG-laadun arvioija | RAGAS-mittarit, järjestelmällinen arviointi | ⭐⭐ Keskitaso |
| **Istunto 03** | Monimallivertailu | Suorituskyvyn mittaus, mallien vertailu | ⭐⭐ Keskitaso |
| **Istunto 04** | Pienten ja suurten kielimallien vertailija | Kompromissien analyysi, optimointistrategiat | ⭐⭐⭐ Edistynyt |
| **Istunto 05** | Moniagenttien orkestroija | Agenttien suunnittelu, muisti, koordinointi | ⭐⭐⭐ Edistynyt |
| **Istunto 06 (Reititin)** | Älykäs reititysjärjestelmä | Aikomusten tunnistus, mallin valinta | ⭐⭐⭐ Edistynyt |
| **Istunto 06 (Putki)** | Monivaiheinen putki | Suunnittele/suorita/viimeistele työnkulut | ⭐⭐⭐ Edistynyt |

### Osaamisen kehittyminen

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Työpajan aikataulu

### 🚀 Puolen päivän työpaja (3,5 tuntia)

**Sopii erinomaisesti: tiimien koulutustilaisuuksiin, hackathoneihin ja konferenssityöpajoihin**

| Aika | Kesto | Istunto | Aiheet | Tehtävät |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Asennus ja johdanto | Ympäristön määritys, Foundry Localin asennus | Asenna riippuvuudet ja varmista määritykset |
| **0:30** | 30 min | Istunto 01 | Peruschat-täydennykset, suoratoisto | Suorita muistikirja ja muokkaa kehotteita |
| **1:00** | 45 min | Istunto 02 | RAG-putki, upotukset, arviointi | Rakenna RAG-järjestelmä ja testaa kyselyitä |
| **1:45** | 15 min | Tauko | ☕ Kahvia ja kysymyksiä | — |
| **2:00** | 30 min | Istunto 03 | Monimallien vertailuanalyysi | Vertaa vähintään kolmea mallia |
| **2:30** | 30 min | Istunto 04 | Pienten ja suurten kielimallien väliset kompromissit | Analysoi suorituskykyä/ja laatua |
| **3:00** | 30 min | Istunnot 05–06 | Moniagenttijärjestelmät ja reititys | Tutustu edistyneisiin malleihin |

**Tulos**: Osallistujat lähtevät mukanaan kuusi toimivaa Edge AI -sovellusta ja tuotantokäyttöön valmiita koodimalleja.

---

### 🎓 Koko päivän työpaja (6 tuntia)

**Sopii erinomaisesti: syventävään koulutukseen, intensiivikursseille ja yliopistokursseille**

| Aika | Kesto | Istunto | Aiheet | Tehtävät |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Aloitus ja teoria | Ympäristön määritys, Edge AI:n perusteet | Asenna ja varmista määritykset sekä keskustele käyttötapauksista |
| **0:45** | 45 min | Istunto 01 | Syväsukellus chat-täydennyksiin | Toteuta peruschat ja suoratoistava chat |
| **1:30** | 30 min | Tauko | ☕ Kahvia ja verkostoitumista | — |
| **2:00** | 60 min | Istunto 02 (Molemmat) | RAG-putki ja RAGAS-arviointi | Rakenna täydellinen RAG-järjestelmä |
| **3:00** | 30 min | Käytännön harjoitus 1 | Mukautettu RAG omalle toimialallesi | Sovella omiin asiakirjoihin |
| **3:30** | 30 min | Lounas | 🍽️ | — |
| **4:00** | 45 min | Istunto 03 | Vertailuanalyysin menetelmät | Järjestelmällinen mallien vertailu |
| **4:45** | 45 min | Istunto 04 | Optimointistrategiat | Pienten ja suurten kielimallien analyysi |
| **5:30** | 60 min | Istunnot 05–06 | Edistynyt orkestrointi | Moniagenttijärjestelmät, reititys |
| **6:30** | 30 min | Käytännön harjoitus 2 | Rakenna mukautettu agenttijärjestelmä | Suunnittele oma orkestroijasi |

**Tulos**: Syvällinen ymmärrys Edge AI -malleista sekä kaksi omaa projektia.

---

### 📚 Omaehtoinen opiskelu (2 viikkoa)

**Sopii erinomaisesti: yksittäisille oppijoille, verkkokursseille ja itsenäiseen opiskeluun**

#### Viikko 1: Perusteet (6 tuntia)

| Päivä | Painopiste | Kesto | Muistikirjat | Kotitehtävä |
|-----|-------|----------|-----------|----------|
| **Ma** | Asennus ja perusteet | 1,5 h | Istunto 01 | Muokkaa kehotteita ja testaa suoratoistoa |
| **Ke** | RAG:n perusteet | 2 h | Istunto 02 (molemmat) | Lisää omia asiakirjojasi |
| **Pe** | Vertailuanalyysi | 1,5 h | Istunto 03 | Vertaa muita malleja |
| **La** | Kertaus ja harjoittelu | 1 h | Koko viikko 1 | Tee harjoitukset ja selvitä virheitä |

#### Viikko 2: Edistyneet aiheet (5 tuntia)

| Päivä | Painopiste | Kesto | Muistikirjat | Kotitehtävä |
|-----|-------|----------|-----------|----------|
| **Ma** | Optimointi | 1,5 h | Istunto 04 | Dokumentoi kompromissit |
| **Ke** | Moniagenttijärjestelmät | 2 h | Istunto 05 | Suunnittele mukautettuja agentteja |
| **Pe** | Älykäs reititys | 1,5 h | Istunto 06 (molemmat) | Rakenna reitityslogiikka |
| **La** | Lopputyö | 2 h | Integrointi | Yhdistä useita malleja |

**Tulos**: Edge AI -mallien hallinta sekä portfoliossa esiteltävä projekti.

---

## 📔 Muistikirjojen kuvaukset

### 📘 Istunto 01: Chatin alustus
**Tiedosto**: `session01_chat_bootstrap.ipynb`  
**Kesto**: 20–30 minuuttia  
**Edellytykset**: Ei mitään  
**Vaikeustaso**: ⭐ Aloittelija

**Mitä opit**:
- Foundry Local Python SDK:n asentaminen ja määrittäminen
- Käytä `FoundryLocalManager` palvelun automaattiseen etsimiseen
- Peruschat-täydennysten toteuttaminen OpenAI-yhteensopivalla API:lla
- Suoratoistovastausten rakentaminen käyttökokemuksen parantamiseksi
- Virheiden ja palvelun tavoittamattomuuden hallittu käsittely

**Keskeiset käsitteet**: Palvelunhallinta, chat-täydennykset, suoratoisto, virheenkäsittely

**Mitä rakennat**: Vuorovaikutteinen chat-sovellus, jossa on suoratoistotuki

---

### 📗 Istunto 02: RAG-putki
**Tiedosto**: `session02_rag_pipeline.ipynb`  
**Kesto**: 30–45 minuuttia  
**Edellytykset**: Istunto 01  
**Vaikeustaso**: ⭐⭐ Keskitaso

**Mitä opit**:
- Hakuun perustuvan generoinnin toteuttaminen (RAG) malli
- Vektoriupotusten luominen sentence-transformers-kirjastolla
- Semanttisen haun rakentaminen kosinien samankaltaisuuden avulla
- LLM-vastausten perustaminen toimialan asiakirjoihin
- Valinnaisten riippuvuuksien käsittely tuontitarkistusten avulla

**Keskeiset käsitteet**: RAG-arkkitehtuuri, upotukset, semanttinen haku, vektorien samankaltaisuus

**Mitä rakennat**: Asiakirjoihin perustuva kysymys-vastausjärjestelmä

---

### 📗 Istunto 02: RAG-arviointi RAGASilla
**Tiedosto**: `session02_rag_eval_ragas.ipynb`  
**Kesto**: 30–45 minuuttia  
**Edellytykset**: Istunto 02: RAG-putki  
**Vaikeustaso**: ⭐⭐ Keskitaso

**Mitä opit**:
- RAG-laadun arviointi alan standardimittareilla
- Kontekstin relevanssin, vastauksen relevanssin ja uskollisuuden mittaaminen
- RAGAS-kehyksen käyttö järjestelmälliseen arviointiin
- RAG-laatuongelmien tunnistaminen ja korjaaminen
- Arviointiaineistojen rakentaminen omalle toimialallesi

**Keskeiset käsitteet**: RAG-arviointi, RAGAS-mittarit, laadun mittaaminen, järjestelmällinen testaus

**Mitä rakennat**: RAG-laadun arviointikehys

---

### 📙 Istunto 03: Avoimen lähdekoodin mallien vertailuanalyysi
**Tiedosto**: `session03_benchmark_oss_models.ipynb`  
**Kesto**: 30–45 minuuttia  
**Edellytykset**: Istunto 01  
**Vaikeustaso**: ⭐⭐ Keskitaso

**Mitä opit**:
- Useiden mallien järjestelmällinen vertailuanalyysi
- Viiveen, läpimenon ja ensimmäisen tokenin ajan mittaaminen
- Mallien toimintahäiriöiden hallitun käsittelyn toteuttaminen
- Malliperheiden suorituskyvyn vertaaminen
- Vertailuanalyysin tulosten visualisointi ja analysointi

**Keskeiset käsitteet**: Suorituskyvyn vertailuanalyysi, viiveen mittaaminen, mallien vertailu, tilastollinen analyysi

**Mitä rakennat**: Monimallien vertailuanalyysipaketti

---

### 📙 Istunto 04: Mallien vertailu (Pienet ja suuret kielimallit)
**Tiedosto**: `session04_model_compare.ipynb`  
**Kesto**: 30–45 minuuttia  
**Edellytykset**: Istunnot 01 ja 03  
**Vaikeustaso**: ⭐⭐⭐ Edistynyt

**Mitä opit**:
- Pienten ja suurten kielimallien vertailu
- Suorituskyvyn ja laadun välisten kompromissien analysointi
- Reunalaitteille soveltuvuuden mittareiden mittaaminen
- Optimaalisten mallien valinta käyttöönoton rajoitteiden mukaan
- Mallin valintaperusteiden dokumentointi

**Keskeiset käsitteet**: Mallin valinta, kompromissien analyysi, optimointistrategiat, käyttöönoton suunnittelu

**Mitä rakennat**: Pienten ja suurten kielimallien vertailukehys

---

### 📕 Istunto 05: Moniagenttien orkestroija
**Tiedosto**: `session05_agents_orchestrator.ipynb`  
**Kesto**: 45–60 minuuttia  
**Edellytykset**: Istunnot 01–02  
**Vaikeustaso**: ⭐⭐⭐ Edistynyt

**Mitä opit**:
- Eri tehtäviin erikoistuneiden agenttien suunnittelu
- Agenttien muistin ja kontekstinhallinnan toteuttaminen
- Koordinaattorimallien rakentaminen agenttien yhteistyöhön
- Agenttien välisen viestinnän ja tehtävänsiirtojen hallinta
- Moniagenttijärjestelmän suorituskyvyn seuranta

**Keskeiset käsitteet**: Agenttiarkkitehtuuri, koordinaattorimallit, muistinhallinta, agenttien orkestrointi

**Mitä rakennat**: Moniagenttijärjestelmä, jossa on koordinaattori ja erikoistuneita agentteja

---

### 📕 Istunto 06: Mallireititin
**Tiedosto**: `session06_models_router.ipynb`  
**Kesto**: 30–45 minuuttia  
**Edellytykset**: Istunnot 01 ja 03  
**Vaikeustaso**: ⭐⭐⭐ Edistynyt

**Mitä opit**:
- Aikomusten tunnistuksen ja hahmontunnistuksen toteuttaminen
- Avainsanoihin perustuvan mallireitityksen rakentaminen
- Kyselyjen automaattinen reitittäminen sopiville malleille
- Monimallirekisterien määrittäminen
- Reitityspäätösten ja suorituskyvyn seuranta

**Keskeiset käsitteet**: Aikomusten tunnistus, mallireititys, hahmontunnistus, älykäs valinta

**Mitä rakennat**: Älykäs mallien reititysjärjestelmä

---

### 📕 Istunto 06: Monivaiheinen putki
**Tiedosto**: `session06_models_pipeline.ipynb`  
**Kesto**: 30–45 minuuttia  
**Edellytykset**: Istunnot 01 ja 06: Reititin  
**Vaikeustaso**: ⭐⭐⭐ Edistynyt

**Mitä opit**:
- Monivaiheisten tekoälyputkien rakentaminen (suunnittele → suorita → viimeistele)
- Reitittimen integrointi älykästä mallinvalintaa varten
- Putken virheenkäsittelyn ja palautumisen toteuttaminen
- Putken suorituskyvyn ja vaiheiden seuranta
- Skaalautuvien mallityökaluarkkitehtuurien suunnittelu

**Keskeiset käsitteet**: Putkiarkkitehtuuri, monivaiheinen käsittely, virheistä palautuminen, skaalautuvuusmallit

**Mitä rakennat**: Älykäs, reititystä hyödyntävä monivaiheinen putki

---

## 🚀 Aloitus

### Edellytykset

**Järjestelmävaatimukset**:
- **Käyttöjärjestelmä**: Windows 10/11, macOS 11+ tai Linux (Ubuntu 20.04+)
- **RAM-muisti**: vähintään 8 Gt, suositus 16 Gt tai enemmän
- **Tallennustila**: malleille vähintään 10 Gt vapaata tilaa
- **Laitteisto**: AVX2-yhteensopiva suoritin; näytönohjain (CUDA, Qualcomm NPU) valinnainen

**Ohjelmistovaatimukset**:
- **Python 3.11+** ja pip
- **Jupyter Notebook** tai **VS Code** ja Jupyter-laajennus
- **Microsoft Foundry Local** asennettuna ja määritettynä
- **Git** (tietovaraston kloonaamista varten)

### Asennusvaiheet

#### 1. Asenna Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Asennuksen tarkistaminen**:
```bash
foundry --version
```

#### 2. Määritä Python-ympäristö

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Käynnistä Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Käynnistä Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Pikatarkistus

Suorita tämä Python-solussa varmistaaksesi, että määritykset toimivat:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Odotettu tuloste**: Paikallisen mallin tervehdysvastaus.

---

## 📝 Työpajan parhaat käytännöt

### Ohjaajille

**Ennen työpajaa**:
- ✅ Lähetä asennusohjeet viikkoa etukäteen
- ✅ Testaa kaikki muistikirjat kohdelaitteistolla
- ✅ Valmistele yleisten ongelmien vianmääritysopas
- ✅ Valmistele varamalleja (phi-3.5-mini, jos phi-4-mini ei toimi)
- ✅ Perusta yhteinen chat-kanava kysymyksiä varten

**Työpajan aikana**:
- ✅ Aloita tarkistamalla ympäristö nopeasti (5 minuuttia)
- ✅ Jaa vianmääritysresurssit heti
- ✅ Kannusta kokeilemaan ja tekemään muutoksia
- ✅ Ajoita tauot tarkoituksenmukaisesti (kahden oppitunnin välein)
- ✅ Varmista, että opetusavustajia on saatavilla henkilökohtaiseen opastukseen

**Työpajan jälkeen**:
- ✅ Jaa toimivat muistikirjat ja ratkaisut kokonaisuudessaan
- ✅ Tarjoa linkkejä lisäresursseihin
- ✅ Laadi palautekysely työpajan parantamiseksi
- ✅ Järjestä vastaanottoaikoja jatkokysymyksiä varten

### Oppijoille

**Opi mahdollisimman paljon**:
- ✅ Suorita käyttöönotto ennen työpajan alkua
- ✅ Suorita jokainen koodisolu itse (älä vain lue)
- ✅ Kokeile parametreja ja kehotteita
- ✅ Kirjaa muistiin havainnot ja sudenkuopat
- ✅ Kysy, jos jokin asia tuottaa vaikeuksia (muillakin on todennäköisesti sama kysymys)

**Yleisiä sudenkuoppia, joita kannattaa välttää**:
- ❌ Koodisolujen suoritusjärjestyksen sivuuttaminen (suorita solut järjestyksessä)
- ❌ Virheilmoitusten huolimaton lukeminen
- ❌ Kiirehtiminen ilman asioiden ymmärtämistä
- ❌ Markdown-selitysten sivuuttaminen
- ❌ Muokattujen muistikirjojen tallentamatta jättäminen

**Vianmääritysvinkkejä**:
1. **Palvelu ei ole käynnissä**: Tarkista `foundry server status`
2. **Tuonnin virheet**: Varmista, että virtuaaliympäristö on aktivoitu
3. **Mallia ei löydy**: Suorita `foundry model list` luetellaksesi ladatut mallit
4. **Hidas suorituskyky**: Tarkista RAM-muistin käyttö ja sulje muut sovellukset
5. **Odottamattomat tulokset**: Käynnistä ydin uudelleen ja suorita kaikki solut alusta alkaen

---

## 🔗 Lisäresurssit

### Työpajan materiaalit

- **[Työpajan pääopas](../Readme.md)** - Yleiskatsaus, oppimistavoitteet ja uramahdollisuudet
- **[Python-esimerkit](../../../../Workshop/samples)** - Kutakin osiota vastaavat Python-skriptit
- **[Osio-oppaat](../../../../Workshop)** - Yksityiskohtaiset Markdown-oppaat (Session01-06)
- **[Skriptit](../../../../Workshop/scripts)** - Tarkistus- ja testausapuohjelmat
- **[Vianmääritys](./TROUBLESHOOTING.md)** - Yleiset ongelmat ja niiden ratkaisut
- **[Pika-aloitus](./quickstart.md)** - Pikaopas alkuun pääsemiseen

### Dokumentaatio

- **[Foundry Local -dokumentaatio](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsoftin virallinen dokumentaatio
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDK:n viiteopas
- **[Sentence Transformers](https://www.sbert.net/)** - Upotusmallien dokumentaatio
- **[RAGAS Framework](https://docs.ragas.io/)** - RAG-arvioinnin mittarit

### Yhteisö

- **[GitHub-keskustelut](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Esitä kysymyksiä ja jaa projekteja
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Yhteisön reaaliaikainen tuki
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Teknisiä kysymyksiä ja vastauksia

---

## 🎯 Suositellut oppimispolut

### Aloittelijan polku (Aloita tästä)

1. **Osio 01** - Chatin käyttöönotto
2. **Osio 02** - RAG-putki
3. **Osio 03** - Mallien vertailuarviointi

**Kesto**: ~2 tuntia | **Painopiste**: Perusmallit

---

### Keskitason polku

1. Suorita aloittelijan polku
2. **Osio 02** - RAG-arviointi
3. **Osio 04** - Mallien vertailu

**Kesto**: ~4 tuntia | **Painopiste**: Laatu ja optimointi

---

### Edistyneen polku (Koko työpaja)

1. Suorita keskitason polku
2. **Osio 05** - Moniagenttinen orkestroija
3. **Osio 06** - Mallireititin
4. **Osio 06** - Monivaiheinen putki

**Kesto**: ~6 tuntia | **Painopiste**: Tuotantokäytännöt

---

### Oman projektin polku

1. Suorita aloittelijan polku (Osiot 01–03)
2. Valitse tavoitteesi perusteella YKSI edistynyt osio:
   - **RAG-sovelluksen rakentaminen?** → Osio 02: arviointi
   - **Suorituskyvyn optimointi?** → Osio 04: vertailu
   - **Monimutkaiset työnkulut?** → Osio 05: orkestroija
   - **Skaalautuva arkkitehtuuri?** → Osio 06: reititin + putki

**Kesto**: ~3 tuntia | **Painopiste**: Projektikohtaiset taidot

---

## 📊 Menestyksen mittarit

Seuraa edistymistäsi näiden välitavoitteiden avulla:

- [ ] **Käyttöönotto valmis** - Foundry Local on käynnissä ja kaikki riippuvuudet on asennettu
- [ ] **Ensimmäinen chat** - Osio 01 suoritettu, suoratoistava chat toimii
- [ ] **RAG rakennettu** - Osio 02 suoritettu, dokumenttien kysymys-vastausjärjestelmä toimii
- [ ] **Mallit vertailtu** - Osio 03 suoritettu, suorituskykytiedot kerätty
- [ ] **Kompromissit analysoitu** - Osio 04 suoritettu, mallin valintakriteerit dokumentoitu
- [ ] **Agentit orkestroitu** - Osio 05 suoritettu, moniagenttijärjestelmä toimii
- [ ] **Reititys toteutettu** - Osio 06 suoritettu, älykäs mallinvalinta toimii
- [ ] **Oma projekti** - Sovella työpajan toimintamalleja omaan käyttötapaukseesi

---

## 🤝 Osallistuminen

Löysitkö ongelman tai onko sinulla ehdotus? Otamme mielellämme vastaan osallistumista!

- **Ilmoita ongelmista**: [GitHub-ongelmat](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Ehdota parannuksia**: [GitHub-keskustelut](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Lähetä PR-pyyntöjä**: Tutustu [Osallistumisohjeet](../../AGENTS.md)

---

## 📄 Lisenssi

Tämä työpaja on osa [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) -tietovarastoa, ja siihen sovelletaan [MIT-lisenssiä](../../../../LICENSE).

---

**Valmiina rakentamaan tuotantokelpoisia Edge AI -sovelluksia?**  
**Aloita osiosta [Osio 01: Chatin käyttöönotto](./session01_chat_bootstrap.ipynb) →**

---

*Päivitetty viimeksi: 8. lokakuuta 2025 | Työpajan versio: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->