# Valgfritt labarbeid: Kjør kvantiserte språkmodeller på NXP FRDM-i.MX95

Dette valgfrie labarbeidet bruker NXP FRDM-i.MX95 til å måle lokal inferens på innebygd
Linux. Hver fremgangsmåte fungerer uavhengig, så du kan gjennomføre hvilken som helst av dem.
Resultatene kommer fra målinger på et fysisk kort. Oppsettet og kjøreeksemplene i
denne veiledningen er instruksjoner for å gjenskape målingene. De fullstendige instruksjonene er ikke
kjørt på nytt på kortet.

- **Løype A** bygger llama.cpp og kjører en Qwen2.5-0.5B-Instruct GGUF på ARM64-
  CPU-en. Du måler behandling av ledetekster, tekstgenerering og prosessminne.
- **Løype B** kjører den samme pakkede Danube-500M-q8 ONNX-modellen og spørsmålssettet
  to ganger i NXP eIQ GenAI Flow. Du sammenligner innstillingene for CPU- og Neutron-
  kjøringsleverandør.

Dette labarbeidet, bidratt av fellesskapet, bruker [valg av kvantisering og modellformat](../../01.Introduce.md)
og [arbeidsflyten for å bygge og kjøre llama.cpp](../../02.Llamacpp.md) på innebygd Linux.
Leksjonen om [Olive](../../03.MicrosoftOlive.md) tar for seg ONNX-optimalisering og valg av leverandør
for kjøring. Dette labarbeidet starter med en modell som allerede er pakket av NXP. Bruk leksjonen om
[syntese av arbeidsflyter](../../06.workflow-synthesis.md) for å knytte målingene
til dine egne krav til latens, gjennomstrømning og minne.

![To inferensarbeidsbelastninger på ett FRDM-i.MX95. llama.cpp kjører en Q4_K_M GGUF på ARM64-CPU-en. eIQ GenAI Flow kjører en pakket q8 ONNX-modell med enten CPU- eller Neutron-kjøringsleverandøren valgt.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Krav til kortet og registrert oppsett

Ta utgangspunkt i et FRDM-i.MX95 som kjører NXP Linux og er tilgjengelig via et skall.
Bruk NXP-veiledningen for FRDM-IMX95 til å installere eller starte opp en BSP ((BSP)) på
et nytt kort. Løype A krever en AArch64 C/C++-kompilator og CMake på kortet.
Kildearkivet og modellen kan lastes ned på en Linux-arbeidsstasjon og
overføres til kortet. [NXP FRDM-IMX95-veiledning for å komme i gang](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Egenskap | Konfigurasjon fra bidragsyterens kortnotater og referansemålinger |
| --- | --- |
| Kort | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux-distribusjon | NXP i.MX Distro 6.18-wrynose |
| Kjerne | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM og swap som Linux ser | 7,5 GiB RAM, ingen swap |
| Sammenhengende minneallokator ((CMA)) | `CmaTotal: 5177344 kB` slik det vises av Linux |
| Neutron-enhet og fastvare | `/dev/neutron0` til stede, fastvare `3.2.1-0X0bcd547b` |
| Leverandørens ONNX Runtime | 1.24.3, bygg-innsending `2412fcb81` |

Bruk disse skrivebeskyttede kontrollene for å sammenligne kortet ditt med det registrerte oppsettet:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron-forutsetninger

NXP dokumenterer støtte for Neutron LLM på i.MX95 B0 med en kompatibel BSP,
et enhetstre som støtter Neutron, BSP-ens ONNX Runtime og utvidet CMA.
Den nøyaktige DTB-en og U-Boot-innstillingene som ble brukt ved de registrerte kjøringene, er ukjente.
`imx95-15x15-frdm-neutron.dtb` er et mål i den tilsvarende NXP-kjernekilden.
Målnavnet alene kan ikke fastslå hva kortet startet opp. Følg
BSP-instruksjonene for kortet ditt hvis det gjeldende imaget må ha Neutron aktivert.
CPU-arbeidsbelastningene kan kjøres uavhengig av Neutron.
[Feilsøking av NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP-kjernens DTB-mål](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Løype A: Kjør Qwen2.5-0.5B-Instruct med llama.cpp

### Last ned kildekoden og modellen

Referansemålingen på kortet brukte et Git-arkiv av llama.cpp-innsendingen
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Den registrerte binærfilen rapporterer
`build_commit: "unknown"` fordi arkivet mangler Git-historikken. Det registrerte
kildearkivet har SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Et arkiv
som gjenskapes med en annen Git- eller komprimeringsversjon, kan ha en annen fil-
hash. [Fastlåst kildekode for llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Den nyere [llama.cpp v1.1.1-utgivelsen](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumenterer labarbeidets `llama-cli` flagg (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) og `llama-bench` flagg (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) i sine
[CLI-](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
og [referanser for](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
benchmark, men den ble ikke testet på kortet, og resultatene kan avvike.

En liten instruksjonstilpasset modell holder disk- og RAM-kravene beskjedne for
CPU-øvelsen. Q4_K_M bruker 4-bits kvantisering for mange vekter og høyere
presisjon for utvalgte tensorer. GGUF-filen er på 491,400,032 byte. Referansemålingen
rapporterer 630,167,424 parametere og en `model_size` på 485,452,288
byte, som teller tensorverdiene. Filstørrelse og prosessminne omfatter
ulike ting, blant annet modellmetadata på disk og kjøretidsallokeringer i
minnet.

Den lokalt testede GGUF-filen identifiseres med SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Den fastlåste Qwen-nedlastingen oppgir samme SHA-256 og byteantall. Den
opprinnelige distributøren og nedlastingsruten for kopien på kortet er fortsatt ubekreftet.
[Fastlåste metadata for Qwen-filen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Disse kommandoene for å hente filene gjenskaper kildearkivet og laster ned den
kontrollsumverifiserte modellen. Kjør dem på en Linux-arbeidsstasjon, og kopier deretter
`llama-source.tar.gz` og GGUF-filen til `$HOME/imx95-lab` på kortet.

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

### Kontroller modellen og bygg llama.cpp

Kontroller den nedlastede eller overførte GGUF-filen på kortet. Fortsett når
`sha256sum` rapporterer `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Kommandoene nedenfor konfigurerer en Release-bygging for CPU-en og bygger
`llama-cli` og `llama-bench` målene. Dette er instruksjoner for å gjenskape byggingen, basert på
den fastlåste kildekoden. Den opprinnelige byggkommandoen var ikke tilgjengelig.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Kjør en eksempelprompt

Bruk det samme skallet og den samme arbeidskatalogen for de gjenværende kommandoene i løype A.
Dette er en illustrerende røykprøve for den fastlåste CLI-en. De registrerte resultatene
kommer fra `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Mål gjennomstrømningen

Bidragsyterens referanselogger registrerer
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, der
`<local GGUF>` står for modellstien på kortet. Det kjørbare eksemplet nedenfor
bruker de samme alternativene med labarbeidets stier. Testene med 128 prompttokener og 64 genererte tokener
er separate faser, og hver kjøres fem ganger med fire tråder. [Dokumentasjon for llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fase | Gjennomsnittlig antall tokener/s | Standardavvik, tokener/s |
| --- | ---: | ---: |
| Promptbehandling, 128 tokener | 18.389055 | 0.004735 |
| Generering, 64 tokener | 11.970925 | 0.003726 |

Kjøringen rapporterte CPU-bakenden. Hver verdi er gjennomsnittet av fem gjentakelser
av den aktuelle testen. Standardavviket beskriver hvor mye de fem målingene varierte.
Disse referansefasene inkluderer ikke en interaktiv måling av tid til første token
. [JSON for gjennomstrømning](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Mål prosessminnet

En separat kjøring på kortet registrerte én gjentakelse per fase og `VmHWM` målinger.
Avspørringssløyfen og intervallet på 0,2 sekunder nedenfor er en rekonstruksjon. Den
opprinnelige sløyfen og intervallet er ikke verifisert. `VmHWM` er prosessens høyeste
resident set size til nå. Linux betegner den som `kB` og rapporterer den i enheter på
1 024 byte (KiB).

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

Den høyeste registrerte målingen var **758 624 KiB (740,84 MiB)**. Målingen avsluttes
når prosessen avsluttes, så rapporter maksimumsverdien du observerte. Kortets
`/usr/bin/time -v` returnerte null for RSS på dette imaget, og resultatet bruker
de `/proc` registrerte målingene.
[JSON for minnekjøring](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM-målinger](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Løype B: Kjør referansemåling av NXPs pakkede Danube-500M-q8-modell

### Kontroller leverandørmiljøet

Installer NXP eIQ GenAI Flow og den pakkede Danube-500M-q8-modellen ved hjelp av
leverandørens instruksjoner for BSP-en din. NXP leverer den samme pakkede INT8 ONNX-
modellen for begge innstillingene. Den offentlige utgivelsen det lenkes til, er en referanse for oppsettet.
Pakkeversjonen og kontrollsummen for den krypterte modellen fra de
registrerte kjøringene er ukjente. En ny installasjon ble ikke verifisert for dette labarbeidet.
[NXP-installasjonsveiledning](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Kjør forhåndskontrollene fra den installerte demonstrasjonskatalogen. Hvis du
installerte med `./install.sh --venv`, kjør først `source ./venv/bin/activate`.
For standard systemomfattende installasjon kjører du kontrollene direkte. Hvis du
valgte en Python-versjon med `--python`, bruk den tolken for
ONNX Runtime-kontrollen.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Bidragsyteren rapporterte både `CPUExecutionProvider` og
`NeutronExecutionProvider` i leverandørmiljøet. For Neutron-kjøringen
bruker du ONNX Runtime som følger med BSP-en, og kontrollerer at den tilbyr leverandøren.
[Feilsøking av NXP Runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Kjør de samme spørsmålene med begge leverandørene

Kontroller spørsmålsfilen som er valgt av `benchmark_questions_file` i eIQ GenAI
Flows `config.py`. Hvis den installerte filen er annerledes, peker du denne innstillingen til en lokal
kopi av den fastlåste filen for begge kjøringene. De to registrerte loggene samsvarte med den fastlåste
filen når det gjaldt spørsmålstekst og rekkefølge. [Fastlåst sett med 20 spørsmål](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Kjør kommandoene separat i det samme miljøet. `-i keyb` velger tastatur-
inndatamodus, `--output-mode text` velger tekstutdata, `-m` velger modellen, og
`-b` kjører spørsmålsfilen automatisk. `--use-neutron` ber om Neutron-
leverandøren for den andre kjøringen. Retrieval-augmented generation ((RAG),),
tale-til-tekst og tekst-til-tale er deaktivert for begge kjøringene.

Bidragsyteren har en utskrift av CLI-alternativene for begge kjøringene, inkludert
`--use-neutron` for Neutron-kjøringen. De arkiverte rapportene bekrefter innstillingene
og de valgte leverandørene. Skallkommandoene nedenfor er eksempler på hvordan kjøringene kan gjenskapes,
satt sammen fra disse innstillingene og NXPs dokumenterte CLI-syntaks. [NXPs referansemodus](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXPs Neutron-alternativ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Hver kjøring oppretter en JSON-oppsummering og en detaljert logg. Kontroller loggens
`Actual ORT Execution Providers` felt for `CPUExecutionProvider` i den første
kjøringen og `NeutronExecutionProvider` i den andre. De registrerte kjøringene samsvarte også når det gjaldt
antall inndata- og genererte tokener for hvert spørsmål. Svartellingene måler
fullføring. Utdataenes kvalitet er ikke evaluert.

### Registrerte Danube-resultater

Tid til første token ((TTFT)) er forsinkelsen fra starten av en LLM-forespørsel til mottak av
det første genererte tokenet. Leverandørens genereringshastighet beregner antall utdata-
tokener delt på behandlingstiden etter TTFT. LLM-behandlingstiden dekker hele
svaret, inkludert TTFT. Initialisering er tiden det tar å klargjøre LLM-en før
spørsmålene kjøres. Gjennomsnittlig systemminne dekker hele kortet, inkludert
operativsystemet og andre kjørende prosesser.

| Måltall | CPU-innstilling | Neutron-innstilling |
| --- | ---: | ---: |
| Fullførte svar | 20/20 | 20/20 |
| Gjennomsnittlig TTFT | 0,37 s | 0,19 s |
| Gjennomsnittlig genereringshastighet | 10,54 tokener/s | 14,08 tokener/s |
| Gjennomsnittlig LLM-behandlingstid per spørsmål | 9,37 s | 6,95 s |
| Initialiseringstid for LLM | 37,51 s | 221,14 s |
| Gjennomsnittlig brukt systemminne (MB, slik NXP rapporterer) | 2,269.86 | 4,118.57 |

Resultatmappen inneholder fem filer kopiert fra de opprinnelige målingene og
én JSON-fil per spørsmål som er utledet fra dem. [CPU-oppsummeringen](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
og [Neutron-oppsummeringen](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) bevarer leverandørens
JSON-utdata. De [utledede dataene per spørsmål](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
gjengir antall inndata- og utdata-tokener, behandlingstid, genereringshastighet
og TTFT fra de to loggene i rekkefølgen i den fastlåste spørsmålsfilen.

### Omfanget av de innsamlede bevisene

Loggene bekrefter hvilke leverandører programmet valgte for de to registrerte kjøringene.
Referansearkivet bekrefter ikke plasseringen av individuelle operatører, uavhengig
NPU-aktivitet eller detaljer om allokering ved oppstart. De fastsatte spørsmålene
og den registrerte ONNX Runtime-byggingen identifiserer arbeidsbelastningen og kjøretiden. For å gjenta
den nøyaktige installasjonen kreves også revisjonen av leverandørpakken og
kontrollsummen til den krypterte modellen.

## Tolk resultatene

- I de sammenlignbare Danube-kjøringene hadde Neutron-innstillingen lavere gjennomsnittlig TTFT og høyere
  gjennomsnittlig genereringsgjennomstrømning, men lengre initialisering og høyere gjennomsnittlig systemminnebruk.
  Disse observasjonene stammer fra én kjøring per innstilling. Vurder oppstartskostnaden
  separat fra ventetiden for hvert spørsmål når du planlegger en interaktiv app.
- Sammenlign gjennomstrømning bare mellom disse to Danube-innstillingene. llama.cpp-fasene
  bruker en annen modell, kvantiseringsformat, kjøretid og arbeidsbelastning.
  Danubes gjennomsnittlige minnebruk for hele systemet og llama.cpps målte maksimale prosessminnebruk
  måler også forskjellige ting.

## Valgfri vertsøvelse: Konverter Qwen til Q4_K_M

Dette konverteringseksemplet, basert på oppstrømskoden, er ment for en Linux-arbeidsstasjon. Konverteringen
ble ikke kjørt fra start til slutt i denne labøvelsen. Den registrerte referansekjøringen bruker
den lokalt testede GGUF-filen som er identifisert med SHA-256 ovenfor. Klargjør de versjonslåste Qwen-vektene,
installer konverteringsavhengighetene, og bygg `llama-quantize` fra den
versjonslåste llama.cpp-kildekoden ved hjelp av veiledningen. Kjør kommandoene fra utsjekkingen
av kildekoden.
[Versjonslåste Qwen-vekter](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Konverteringsveiledning for versjonslåst llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Bruk kontrollsummen og målingene for den nye filen hvis du prøver den på kortet ditt.

[Tilbake til modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->