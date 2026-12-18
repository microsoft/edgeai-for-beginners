# Valinnainen harjoitus: kvantisoitujen kielimallien suorittaminen NXP FRDM-i.MX95 -laitteella

Tässä valinnaisessa harjoituksessa NXP FRDM-i.MX95 -laitteella mitataan paikallista päättelyä sulautetussa
Linuxissa. Kumpikin polku toimii itsenäisesti, joten voit suorittaa niistä kumman tahansa.
Tulokset perustuvat fyysisellä laitteella tehtyihin mittauksiin. Tämän oppaan asennus- ja suorituskomennot
ovat toistamisohjeita. Kaikkia ohjeita ei ole suoritettu uudelleen
laitteella.

- **Polku A** kääntää llama.cpp:n ja suorittaa Qwen2.5-0.5B-Instruct GGUF -mallin ARM64-
  suorittimella. Mittaat kehotteen käsittelyä, tekstin generointia ja prosessin muistinkäyttöä.
- **Polku B** suorittaa saman paketoidun Danube-500M-q8 ONNX -mallin ja kysymysjoukon
  kahdesti NXP eIQ GenAI Flow'ssa. Vertaat suorittimen ja Neutronin
  suoritustoimittaja-asetuksia.

Yhteisön laatima harjoitus soveltaa [kvantisointia ja mallimuotovaihtoehtoja](../../01.Introduce.md)
sekä [llama.cpp:n käännös- ja suoritusprosessia](../../02.Llamacpp.md) sulautettuun Linuxiin.
Oppitunti [Olive](../../03.MicrosoftOlive.md) käsittelee ONNX-optimointia ja suoritustoimittajan
valintaa. Tässä harjoituksessa käytetään NXP:n valmiiksi paketoimaa mallia. Hyödynnä
[työnkulun synteesin oppituntia](../../06.workflow-synthesis.md) mittausten suhteuttamiseen
omiin viive-, läpäisykyky- ja muistivaatimuksiisi.

![Kaksi päättelykuormaa yhdellä FRDM-i.MX95-laitteella. llama.cpp suorittaa Q4_K_M GGUF-mallin ARM64-suorittimella. eIQ GenAI Flow suorittaa paketoidun q8 ONNX -mallin, jolle on valittu joko suoritin- tai Neutron-suoritustoimittaja.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Laitteen edellytykset ja tallennettu asennus

Aloita FRDM-i.MX95-laitteella, jossa on NXP Linux ja johon pääset komentotulkistä.
Asenna tai käynnistä laitteelle BSP-paketti NXP:n FRDM-IMX95-oppaan avulla ((BSP)) puhtaassa
laitteessa. Polku A edellyttää AArch64 C/C++-kääntäjää ja CMakea laitteessa.
Lähdearkiston ja mallin voi ladata Linux-työasemalle ja
siirtää laitteeseen. [NXP FRDM-IMX95 -aloitusopas](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Ominaisuus | Avustajan laitemuistiinpanojen ja vertailutietojen mukainen kokoonpano |
| --- | --- |
| Laite | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux-jakelu | NXP i.MX Distro 6.18-wrynose |
| Ydin | `6.18.37-2.1.0-g6e694eda40aa` |
| Linuxin näkemä RAM-muisti ja sivutustila | 7,5 GiB RAM-muistia, ei sivutustilaa |
| Jatkuvan muistin varaaja (CMA) | `CmaTotal: 5177344 kB` Linuxin näyttämänä |
| Neutron-laite ja laiteohjelmisto | `/dev/neutron0` käytettävissä, laiteohjelmisto `3.2.1-0X0bcd547b` |
| Valmistajan ONNX Runtime | 1.24.3, koontiversion commit `2412fcb81` |

Vertaa laitettasi tallennettuun kokoonpanoon näillä vain luku -tarkistuksilla:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutronin edellytykset

NXP dokumentoi Neutronin LLM-tuen i.MX95 B0:lle yhteensopivalla BSP:llä,
Neutron-yhteensopivalla laitepuulla, BSP:n ONNX Runtimella ja laajennetulla CMA:lla.
Tallennetuissa suorituskerroissa käytettyjä DTB- ja U-Boot-asetuksia ei tunneta.
`imx95-15x15-frdm-neutron.dtb` on kohde vastaavassa NXP:n ytimen lähdekoodissa.
Pelkkä kohdenimi ei paljasta, mitä laite käynnisti. Noudata
laitteesi BSP-ohjeita, jos nykyisessä levykuvassa Neutron on otettava käyttöön.
Suorittimen kuormat toimivat Neutronista riippumatta.
[NXP Neutronin vianmääritys](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP-ytimen DTB-kohde](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Polku A: Qwen2.5-0.5B-Instruct-mallin suorittaminen llama.cpp:llä

### Lataa lähdekoodi ja malli

Laitteen vertailuajossa käytettiin llama.cpp:n Git-arkistoa commitista
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Tallennettu suoritettava tiedosto ilmoittaa
`build_commit: "unknown"` koska arkistosta puuttuu Git-historia. Tallennetun
lähdearkiston SHA-256-tarkiste on
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Eri Git- tai pakkausversiolla
uudelleen luodussa arkistossa voi olla eri tiedostotiiviste.
tiiviste. [Kiinnitetty llama.cpp-lähdekoodi](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Uudempi [llama.cpp v1.1.1 -julkaisu](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumentoi harjoituksen `llama-cli` liput (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) ja `llama-bench` liput (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) viitteissään
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
sekä [vertailuajo](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
mutta sitä ei testattu laitteella, ja tulokset voivat poiketa.

Pieni ohjeviritetty malli pitää suorittimen harjoituksen levy- ja RAM-vaatimukset
kohtuullisina. Q4_K_M käyttää monille painoille 4-bittistä kvantisointia ja valituille tensoreille suurempaa
tarkkuutta. GGUF-tiedoston koko on 491 400 032 tavua. Vertailuajossa ilmoitetaan
630 167 424 parametria ja `model_size` 485 452 288 tavun
koko, joka vastaa tensoridataa. Tiedostokoko ja prosessin muistinkäyttö sisältävät
eri asioita, kuten levyllä olevan mallin metatietoja ja muistin ajonaikaisia varauksia.
muistissa.

Paikallisesti testattu GGUF tunnistetaan SHA-256-tarkisteesta
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Kiinnitetyssä Qwen-latauksessa ilmoitetaan sama SHA-256-tarkiste ja tavumäärä. Laitteessa käytetyn kopion
alkuperäistä jakelijaa ja latausreittiä ei ole varmistettu.
[Kiinnitetyn Qwen-tiedoston metatiedot](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Näillä hankintakomennoilla luodaan lähdearkisto uudelleen ja ladataan
tarkisteen mukaan täsmäävä malli. Suorita komennot Linux-työasemalla ja kopioi sitten
`llama-source.tar.gz` sekä GGUF-tiedosto `$HOME/imx95-lab` laitteeseen.

```bash
mkdir -p "$HOME/imx95-lab"
cd "$HOME/imx95-lab"

llama_commit=4ed88da2ea2a51edc158efe0ee2a1e452d75644d
git clone --filter=blob:none --no-checkout https://github.com/ggml-org/llama.cpp.git llama-git
git -C llama-git archive --format=tar.gz "$llama_commit" > llama-source.tar.gz

model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_revision=872f8a96064a1242ac3a3359cad77c3042548405
gguf_repo=https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
curl --fail --location --output "$model" "$gguf_repo/resolve/$gguf_revision/$model"
```

### Varmista malli ja käännä llama.cpp

Varmista laitteessa ladattu tai siirretty GGUF-tiedosto. Jatka, kun
`sha256sum` ilmoittaa `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Alla olevilla komennoilla määritetään suorittimelle Release-koonti ja käännetään
`llama-cli` sekä `llama-bench` kohteet. Nämä ovat toistamisohjeita, jotka perustuvat
kiinnitettyyn lähdekoodiin. Alkuperäinen koontikutsu ei ollut käytettävissä.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Suorita esimerkkikehote

Käytä seuraavissa Polku A -komennoissa samaa komentotulkkia ja työhakemistoa.
Tämä on kiinnitetyn CLI:n havainnollistava savutesti. Tallennetut tulokset
ovat peräisin `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Mittaa läpäisykyky

Avustajan vertailuajon tulosteessa on tallennettu
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, jossa
`<local GGUF>` tarkoittaa laitteen mallipolkua. Alla oleva suoritettava esimerkki
käyttää samoja valintoja harjoituksen poluilla. 128 tokenin kehotteen ja 64 tokenin
generointitestit ovat erillisiä vaiheita, joista kukin suoritetaan viisi kertaa neljällä säikeellä. [llama-bench-dokumentaatio](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Vaihe | Tokenien keskiarvo/s | Tokenien keskihajonta/s |
| --- | ---: | ---: |
| Kehotteen käsittely, 128 tokenia | 18.389055 | 0.004735 |
| Generointi, 64 tokenia | 11.970925 | 0.003726 |

Suoritus ilmoitti käyttävänsä suoritinta. Kukin arvo on oman testinsä viiden toiston
keskiarvo. Keskihajonta kuvaa viiden nopeuden vaihtelua.
Nämä vertailuajon vaiheet eivät sisällä vuorovaikutteista ensimmäisen tokenin saapumisajan
mittausta. [Läpäisykyvyn JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Mittaa prosessin muistinkäyttö

Erillisessä laiteajossa tallennettiin yksi toisto vaihetta kohti ja `VmHWM` näytteitä.
Alla oleva kyselysilmukka ja 0,2 sekunnin väli ovat rekonstruktio. Alkuperäistä
silmukkaa ja aikaväliä ei ole varmistettu. `VmHWM` on prosessin siihenastinen huippu-
residenttimuistin koko. Linux merkitsee sen `kB` ja ilmoittaa sen yksikössä
1 024 tavua (KiB).

```bash
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 1 -o json \
  > my-results/qwen2.5-0.5b-llama-memory-run.json &
bench_pid=$!

while kill -0 "$bench_pid" 2>/dev/null; do
  awk '/^VmHWM:/ { print $2 }' "/proc/$bench_pid/status" 2>/dev/null || break
  sleep 0.2
done > my-results/qwen2.5-0.5b-llama-memory-kib.txt

wait "$bench_pid" && awk '
  { if ($1 > peak) peak = $1 }
  END {
    if (NR == 0) exit 1
    printf "Maximum observed VmHWM: %d KiB (%.2f MiB)\n", peak, peak / 1024
  }' my-results/qwen2.5-0.5b-llama-memory-kib.txt
```

Korkein tallennettu näyte oli **758 624 KiB (740,84 MiB)**. Näytteiden keruu päättyy
prosessin sulkeutuessa, joten ilmoita havaitsemasi enimmäisarvo. Laitteen
`/usr/bin/time -v` palautti tässä levykuvassa RSS-arvoksi nollan, ja tässä tuloksessa käytetään
arvoa `/proc` näytteet.
[Muistiajon JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM-näytteet](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Polku B: NXP:n paketoidun Danube-500M-q8-mallin vertailuajo

### Tarkista valmistajan ympäristö

Asenna NXP eIQ GenAI Flow ja sen paketoitu Danube-500M-q8-malli
valmistajan BSP-ohjeiden mukaan. NXP toimittaa molempiin asetuksiin saman paketoidun INT8 ONNX
-mallin. Linkitetty julkinen julkaisu on asennuksen viite.
Tallennetuissa ajoissa käytetyn paketin versiota ja salatun mallin tarkistetta
ei tunneta. Tuoretta asennusta ei varmennettu tätä harjoitusta varten.
[NXP:n asennusopas](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Suorita esitarkistukset asennetusta esimerkkisovelluksen hakemistosta. Jos
asensit komennolla `./install.sh --venv`, suorita ensin `source ./venv/bin/activate`.
Suorita oletusarvoisessa koko järjestelmän asennuksessa tarkistukset suoraan. Jos
valitsit Python-version komennolla `--python`, käytä sitä tulkkia
ONNX Runtime -tarkistuksessa.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Avustaja ilmoitti ympäristössä sekä `CPUExecutionProvider` että
`NeutronExecutionProvider` . Neutron-ajossa
käytä BSP:n toimittamaa ONNX Runtimea ja tarkista, että se tarjoaa kyseisen suoritustoimittajan.
[NXP:n ajonaikaisen ympäristön vianmääritys](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Suorita samat kysymykset kummallakin suoritustoimittajalla

Tarkista kysymystiedosto, jonka `benchmark_questions_file` eIQ GenAI
Flow'n `config.py`asetuksissa valitaan. Jos asennettu tiedosto poikkeaa, osoita asetus molemmissa ajoissa paikalliseen
kopioon kiinnitetystä tiedostosta. Tallennettujen lokien kysymystekstit ja järjestys vastasivat
kiinnitettyä tiedostoa. [Kiinnitetty 20 kysymyksen joukko](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Suorita komennot erikseen samassa ympäristössä. `-i keyb` valitsee näppäimistö
syöttötilan, `--output-mode text` valitsee tekstimuotoisen tulosteen, `-m` valitsee mallin ja
`-b` suorittaa kysymystiedoston automaattisesti. `--use-neutron` pyytää Neutron-
suoritustoimittajan toista ajoa varten. RAG eli tiedonhakuun perustuva generointi ((RAG),),
puhe tekstiksi- ja teksti puheeksi -toiminnot eivät ole käytössä kummassakaan ajossa.

Avustajalla on molempien ajojen CLI-valintojen tuloste, mukaan lukien
`--use-neutron` Neutron-ajon valinta. Arkistoidut raportit vahvistavat asetukset
ja valitut suoritustoimittajat. Alla olevat komentorivit ovat toistoesimerkkejä, jotka on
koottu näiden asetusten ja NXP:n dokumentoiman CLI-syntaksin pohjalta. [NXP:n vertailuajotila](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP:n Neutron-valinta](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Kummastakin ajosta syntyy yhteenveto-JSON ja yksityiskohtainen loki. Tarkista lokin
`Actual ORT Execution Providers` kentästä `CPUExecutionProvider` ensimmäisen
ajon ja `NeutronExecutionProvider` toisen ajon osalta. Tallennetut ajot vastasivat myös
kunkin kysymyksen syöte- ja generoitujen tokenien määrissä. Vastausmäärät mittaavat
valmistumista. Tulosteen laatua ei ole arvioitu.

### Tallennetut Danube-tulokset

Aika ensimmäiseen tokeniin ((TTFT)) on viive LLM-pyynnön käynnistämisestä
ensimmäisen generoidun tokenin saamiseen. Valmistajan generointinopeus saadaan jakamalla tulosteen tokenien
määrä TTFT:n jälkeisellä käsittelyajalla. LLM:n käsittelyaika kattaa koko
vastauksen, TTFT mukaan lukien. Alustus on LLM:n valmisteluun ennen kysymysten
suorittamista kuluva aika. Järjestelmän keskimääräinen muistinkäyttö kattaa koko laitteen, myös
käyttöjärjestelmän ja muut käynnissä olevat prosessit.

| Mittari | Suoritinasetus | Neutron-asetus |
| --- | ---: | ---: |
| Valmiit vastaukset | 20/20 | 20/20 |
| TTFT:n keskiarvo | 0,37 s | 0,19 s |
| Generointinopeuden keskiarvo | 10,54 tokenia/s | 14,08 tokenia/s |
| LLM:n käsittelyajan keskiarvo kysymystä kohti | 9,37 s | 6,95 s |
| LLM:n alustus | 37,51 s | 221,14 s |
| Järjestelmän keskimääräinen muistinkäyttö (NXP:n ilmoittama MB) | 2,269.86 | 4,118.57 |

Tuloshakemisto sisältää viisi alkuperäisistä tallenteista kopioitua tiedostoa sekä
yhden johdetun kysymyskohtaisen JSON-tiedoston. Tiedostot [suorittimen yhteenveto](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
ja [Neutron-yhteenveto](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) säilyttävät valmistajan
JSON-tulosteen. Tiedosto [johdetut kysymyskohtaiset tiedot](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
kirjaa kahden lokin syöte- ja tulostetokenien määrät, käsittelyajan, generointinopeuden
ja TTFT:n kiinnitetyn kysymystiedoston mukaisessa järjestyksessä.

### Tallennetun näytön kattavuus

Lokit vahvistavat sovelluksen valitsemat suorituspalveluntarjoajat kahdelle tallennetulle ajolle.
Vertailutestiarkisto ei vahvista yksittäisten operaattorien sijoittelua eikä erillistä
NPU:n toimintaa tai käynnistyksen muistivarausten yksityiskohtia. Ennalta määritetyt kysymykset
ja tallennettu ONNX Runtime -koontiversio yksilöivät työkuorman ja suoritusympäristön. Täsmällinen
asennus edellyttää myös toimittajan pakettiversiota ja
salatun mallin tarkistussummaa.

## Tulosten tulkinta

- Verratuissa Danube-ajoissa Neutron-asetuksella oli pienempi keskimääräinen TTFT ja suurempi
  keskimääräinen generointinopeus, mutta alustusaika oli pidempi ja järjestelmän keskimääräinen
  muistinkäyttö suurempi. Nämä havainnot perustuvat yhteen ajoon asetusta kohden. Ota käynnistyskustannus
  huomioon kysymyskohtaisesta viiveestä erillään, kun suunnittelet vuorovaikutteista sovellusta.
- Vertaa läpäisyä vain näiden kahden Danube-asetuksen välillä. llama.cpp:n
  vaiheissa käytetään eri mallia, kvantisointimuotoa, suoritusympäristöä ja työkuormaa.
  Danuben koko järjestelmän keskimääräinen muistinkäyttö ja llama.cpp:n näytteistetty prosessin huippuarvo
  mittaavat myös eri asioita.

## Valinnainen isäntäkoneharjoitus: Muunna Qwen muotoon Q4_K_M

Tämä upstream-lähdekoodiin perustuva muunnosesimerkki on tarkoitettu Linux-työasemalle. Muunnosta
ei suoritettu tässä laboratoriossa alusta loppuun. Tallennetussa vertailutestissä käytetään
paikallisesti testattua GGUF-tiedostoa, jonka SHA-256-tarkistussumma on annettu yllä. Valmistele kiinnitetyt Qwen-painot,
asenna muunnoksen riippuvuudet ja käännä `llama-quantize` kiinnitetystä
llama.cpp-lähdekoodista sen oppaan avulla. Suorita komennot lähdekoodin
työhakemistossa.
[Kiinnitetyt Qwen-painot](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Kiinnitetty llama.cpp-muunnosopas](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Jos kokeilet sitä laitteellasi, käytä uuden tiedoston omaa tarkistussummaa ja mittaustuloksia.

[Takaisin moduuliin 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->