# Valgfrit labforsøg: Kør kvantiserede sprogmodeller på NXP FRDM-i.MX95

Dette valgfrie labforsøg bruger NXP FRDM-i.MX95 til at måle lokal inferens på indlejret
Linux. Hver fremgangsmåde fungerer uafhængigt, så du kan gennemføre en af dem.
Resultaterne stammer fra målinger på et fysisk kort. Opsætningen og eksemplerne på kørsler i
denne vejledning er instruktioner til at genskabe resultaterne. De fulde instruktioner er ikke
blevet gentaget på kortet.

- **Fremgangsmåde A** bygger llama.cpp og kører en Qwen2.5-0.5B-Instruct GGUF på ARM64-
  CPU'en. Du måler promptbehandling, tekstgenerering og proceshukommelse.
- **Fremgangsmåde B** kører den samme pakkede Danube-500M-q8 ONNX-model og det samme sæt spørgsmål
  to gange i NXP eIQ GenAI Flow. Du sammenligner indstillingerne for CPU- og Neutron-
  udførelsesudbyderen.

Dette labforsøg, som er bidraget af fællesskabet, anvender [valg af kvantisering og modelformat](../../01.Introduce.md)
samt [arbejdsgangen for at bygge og køre llama.cpp](../../02.Llamacpp.md) på indlejret Linux.
Lektion [Olive](../../03.MicrosoftOlive.md) handler om ONNX-optimering og valg af udbyder. Dette labforsøg starter med en model, der allerede er pakket af NXP. Brug lektionen om
syntese af arbejdsgange
[til at sætte målingerne i relation](../../06.workflow-synthesis.md) til dine egne krav til latenstid, gennemløb og hukommelse.
til dine egne krav til latenstid, gennemløb og hukommelse.

![To inferensarbejdsbelastninger på ét FRDM-i.MX95. llama.cpp kører en Q4_K_M GGUF på ARM64-CPU'en. eIQ GenAI Flow kører en pakket q8-ONNX-model med enten CPU- eller Neutron-udførelsesudbyderen valgt.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Forudsætninger for kortet og registreret opsætning

Start med et FRDM-i.MX95, der kører NXP Linux og er tilgængeligt via en shell.
Brug NXP's vejledning til FRDM-IMX95 til at installere eller starte en BSP (BSP) på
et nyt kort. Fremgangsmåde A kræver en AArch64 C/C++-compiler og CMake på kortet.
Kildearkivet og modellen kan downloades på en Linux-arbejdsstation og
overføres til kortet. [NXP FRDM-IMX95-kom godt i gang-vejledning](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Egenskab | Konfiguration fra bidragyderens kortnoter og benchmarkregistreringer |
| --- | --- |
| Kort | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux-distribution | NXP i.MX Distro 6.18-wrynose |
| Kerne | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM og swap, som Linux ser dem | 7,5 GiB RAM, ingen swap |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` som vist af Linux |
| Neutron-enhed og firmware | `/dev/neutron0` til stede, firmware `3.2.1-0X0bcd547b` |
| Leverandørens ONNX Runtime | 1.24.3, build-commit `2412fcb81` |

Brug disse skrivebeskyttede kontroller til at sammenligne dit kort med den registrerede opsætning:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Forudsætninger for Neutron

NXP dokumenterer Neutron-understøttelse af LLM'er på i.MX95 B0 med en kompatibel BSP,
et Neutron-aktiveret enhedstræ, BSP'ens ONNX Runtime og udvidet CMA.
Den præcise DTB og de U-Boot-indstillinger, der blev brugt til de registrerede kørsler, er ukendte.
`imx95-15x15-frdm-neutron.dtb` er et mål i den tilsvarende NXP-kernekilde.
Målnavnet alene kan ikke fastslå, hvad kortet blev startet med. Følg
BSP-instruktionerne til dit kort, hvis det aktuelle image kræver, at Neutron aktiveres.
CPU-arbejdsbelastningerne kan køres uafhængigt af Neutron.
[Fejlfinding af NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP-kerne-DTB-mål](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Fremgangsmåde A: Kør Qwen2.5-0.5B-Instruct med llama.cpp

### Hent kilden og modellen

Benchmarken på kortet brugte et Git-arkiv af llama.cpp-commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Den registrerede binære fil viser
`build_commit: "unknown"` fordi arkivet ikke indeholder Git-historik. Det registrerede
kildearkiv har SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Et arkiv
genskabt med en anden Git- eller komprimeringsversion kan have en anden fil-
hash. [Fastlåst llama.cpp-kilde](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Den nyere [llama.cpp v1.1.1-udgivelse](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumenterer labforsøgets `llama-cli` flag (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) og `llama-bench` flag (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) i sine
[CLI-](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
og [benchmark-](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
referencer, men den blev ikke testet på kortet, og resultaterne kan afvige.

En lille instruktionsjusteret model holder kravene til diskplads og RAM nede til
CPU-øvelsen. Q4_K_M bruger 4-bit-kvantisering til mange vægte og højere
præcision til udvalgte tensorer. GGUF-filen er 491.400.032 byte. Benchmarken
rapporterer 630.167.424 parametre og en `model_size` på 485.452.288
byte, som tæller tensorernes data. Filstørrelse og proceshukommelse dækker
forskellige ting, herunder modelmetadata på disken og kørselsallokeringer i
hukommelsen.

Den lokalt testede GGUF identificeres med SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Den fastlåste Qwen-download offentliggør den samme SHA-256 og det samme byteantal. Den
oprindelige distributør og downloadvej for kopien på kortet er ikke verificeret.
[Fastlåste metadata for Qwen-filen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Disse hentningskommandoer genskaber kildearkivet og downloader den
kontrolsumsmatchede model. Kør dem på en Linux-arbejdsstation, og kopiér derefter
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

### Kontrollér modellen, og byg llama.cpp

På kortet skal du kontrollere den downloadede eller overførte GGUF-fil. Fortsæt, når
`sha256sum` rapporterer `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Kommandoerne nedenfor konfigurerer et Release-build til CPU'en og bygger
`llama-cli` og `llama-bench` målene. De er trin til at genskabe resultatet baseret på
den fastlåste kilde. Den oprindelige build-kommando var ikke tilgængelig.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Kør en eksempelprompt

Brug den samme shell og arbejdsmappe til de resterende kommandoer i fremgangsmåde A.
Dette er en illustrativ røgtest af den fastlåste CLI. De registrerede resultater
stammer fra `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Mål gennemløb

Bidragyderens benchmarkudskrift registrerer
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, hvor
`<local GGUF>` står for modellens sti på kortet. Det kørbare eksempel nedenfor
bruger de samme indstillinger med labforsøgets stier. Testene med prompt på 128 token og generering på 64 token
er separate faser, der hver køres fem gange på fire tråde. [llama-bench-dokumentation](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fase | Gennemsnitligt antal token/s | Standardafvigelse, token/s |
| --- | ---: | ---: |
| Promptbehandling, 128 token | 18.389055 | 0.004735 |
| Generering, 64 token | 11.970925 | 0.003726 |

Kørslen rapporterede CPU-backenden. Hver værdi er et gennemsnit af fem gentagelser
af den pågældende test. Standardafvigelsen beskriver, hvor meget de fem hastigheder varierede.
Disse benchmarkfaser omfatter ikke en interaktiv måling af tiden til første token
. [JSON for gennemløb](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Mål proceshukommelse

En separat kørsel på kortet registrerede én gentagelse pr. fase og `VmHWM` målinger.
Målesløjfen og intervallet på 0,2 sekund nedenfor er rekonstrueret. Den
oprindelige sløjfe og intervallet er ikke verificeret. `VmHWM` er processens hidtidige maksimale
resident set size. Linux kalder den `kB` og angiver den i enheder på
1.024 byte (KiB).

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

Den højeste registrerede måling var **758.624 KiB (740,84 MiB)**. Målingen afsluttes
når processen afsluttes, så rapportér den højeste værdi, du observerede. Kortets
`/usr/bin/time -v` returnerede nul for RSS på dette image, og dette resultat bruger
de `/proc` målinger.
[JSON for hukommelseskørsel](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM-målinger](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Fremgangsmåde B: Benchmark NXP's pakkede Danube-500M-q8-model

### Kontrollér leverandørens miljø

Installér NXP eIQ GenAI Flow og den pakkede Danube-500M-q8-model ved hjælp af
leverandørens instruktioner til din BSP. NXP leverer den samme pakkede INT8-ONNX-
model til begge indstillinger. Den offentligt tilgængelige udgivelse, der linkes til, er en reference til opsætningen.
Pakkeversionen og kontrolsummen for den krypterede model fra de
registrerede kørsler er ukendte. En ny installation blev ikke verificeret til dette labforsøg.
[NXP-installationsvejledning](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Kør de indledende kontroller fra den installerede demonstratormappe. Hvis du
installerede med `./install.sh --venv`, så kør først `source ./venv/bin/activate`.
Ved standardinstallationen for hele systemet skal du køre kontrollerne direkte. Hvis du
valgte en Python-version med `--python`, skal du bruge den fortolker til
ONNX Runtime-kontrollen.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Bidragyderen rapporterede både `CPUExecutionProvider` og
`NeutronExecutionProvider` i leverandørens miljø. Til Neutron-kørslen skal du
bruge BSP'ens ONNX Runtime og kontrollere, at den eksponerer udbyderen.
[Fejlfinding af NXP Runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Kør de samme spørgsmål med begge udbydere

Kontrollér den spørgsmålsfil, der er valgt af `benchmark_questions_file` i eIQ GenAI
Flows `config.py`. Hvis den installerede fil er anderledes, skal du ændre denne indstilling, så den peger på en lokal
kopi af den fastlåste fil til begge kørsler. De to registrerede logfiler stemte overens med den fastlåste
fil med hensyn til spørgsmålstekst og rækkefølge. [Fastlåst sæt med 20 spørgsmål](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Kør kommandoerne separat i det samme miljø. `-i keyb` vælger tastatur-
inputtilstand, `--output-mode text` vælger tekstoutput, `-m` vælger modellen, og
`-b` kører automatisk spørgsmålsfilen. `--use-neutron` anmoder om Neutron-
udbyderen til den anden kørsel. Retrieval-augmented generation (RAG),
tale-til-tekst og tekst-til-tale er slået fra i begge kørsler.

Bidragyderen har en udskrift af CLI-indstillingerne for begge kørsler, herunder
`--use-neutron` for Neutron-kørslen. De arkiverede rapporter bekræfter indstillingerne
og de valgte udbydere. Shell-kommandoerne nedenfor er eksempler på genskabelse
samlet ud fra disse indstillinger og NXP's dokumenterede CLI-syntaks. [NXP-benchmarktilstand](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron-indstilling](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Hver kørsel opretter en JSON-oversigt og en detaljeret log. Kontrollér loggens
`Actual ORT Execution Providers` felt for `CPUExecutionProvider` i den første
kørsel og `NeutronExecutionProvider` i den anden. De registrerede kørsler stemte også overens med
input- og genererede tokenantal for hvert spørgsmål. Svartællingerne måler
fuldførelse. Outputkvaliteten er ikke blevet evalueret.

### Registrerede Danube-resultater

Tid til første token (TTFT) er forsinkelsen fra starten af en LLM-anmodning, til
det første genererede token modtages. Leverandørens genereringshastighed dividerer outputtokenantallet
med behandlingstiden efter TTFT. LLM-behandlingstiden dækker hele
svaret, inklusive TTFT. Initialisering er den tid, det tager at klargøre LLM'en, før
spørgsmålene køres. Den gennemsnitlige systemhukommelse dækker hele kortet, inklusive
operativsystemet og andre kørende processer.

| Måling | CPU-indstilling | Neutron-indstilling |
| --- | ---: | ---: |
| Gennemførte svar | 20/20 | 20/20 |
| Gennemsnitlig TTFT | 0,37 s | 0,19 s |
| Gennemsnitlig genereringshastighed | 10,54 token/s | 14,08 token/s |
| Gennemsnitlig LLM-behandlingstid pr. spørgsmål | 9,37 s | 6,95 s |
| Initialiseringstid for LLM | 37,51 s | 221,14 s |
| Gennemsnitlig anvendt systemhukommelse (MB som rapporteret af NXP) | 2,269.86 | 4,118.57 |

Resultatmappen indeholder fem filer, der er kopieret fra de oprindelige optagelser, og
én afledt JSON-fil pr. spørgsmål. Filerne [CPU-oversigten](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
og [Neutron-oversigten](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) bevarer leverandørens
JSON-output. De [afledte data pr. spørgsmål](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
afskriver input- og outputtokenantal, behandlingstid, genereringshastighed
og TTFT fra de to logfiler i rækkefølgen fra den fastlåste spørgsmålsfil.

### Omfanget af den indsamlede dokumentation

Loggene bekræfter de udbydere, som applikationen valgte til de to registrerede kørsler.
Benchmarkarkivet bekræfter ikke placeringen af individuelle operatorer, uafhængig
NPU-aktivitet eller detaljer om allokering ved opstart. De fastlåste spørgsmål
og den registrerede ONNX Runtime-build identificerer arbejdsbelastningen og kørselsmiljøet. Gentagelse af
den præcise installation kræver også leverandørens pakkeversion og
kontrolsummen for den krypterede model.

## Fortolk resultaterne

- I de sammenlignelige Danube-kørsler havde Neutron-indstillingen lavere gennemsnitlig TTFT og højere
  gennemsnitligt genereringsgennemløb, men længere initialisering og højere gennemsnitligt system-
  hukommelsesforbrug. Disse observationer stammer fra én kørsel pr. indstilling. Overvej opstartsomkostninger
  uafhængigt af latenstiden for hvert spørgsmål, når du planlægger en interaktiv app.
- Begræns sammenligninger af gennemløb til disse to Danube-indstillinger. llama.cpp-faserne
  bruger en anden model, kvantiseringsform, kørselsmiljø og arbejdsbelastning.
  Danubes gennemsnitlige hukommelsesforbrug for hele systemet og llama.cpp's målte maksimale procesforbrug
  måler også forskellige ting.

## Valgfri øvelse på værtsmaskinen: Konvertér Qwen til Q4_K_M

Dette konverteringseksempel, der er baseret på upstream, er til en Linux-arbejdsstation. Konverteringen
blev ikke kørt fra start til slut i forbindelse med dette laboratoriearbejde. Det registrerede benchmark bruger
den lokalt testede GGUF-fil, der er identificeret med SHA-256 ovenfor. Klargør de fastlåste Qwen-vægte,
installér konverteringsafhængighederne, og byg `llama-quantize` fra den
fastlåste llama.cpp-kildekode ved hjælp af dens vejledning. Kør kommandoerne fra kildekodens
checkout.
[Fastlåste Qwen-vægte](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Vejledning til konvertering med fastlåst llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Brug den nye fils egen kontrolsum og målinger, hvis du prøver den på dit board.

[Tilbage til modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->