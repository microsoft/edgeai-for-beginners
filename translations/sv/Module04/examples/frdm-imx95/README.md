# Valfri labb: Kör kvantiserade språkmodeller på NXP FRDM-i.MX95

I den här valfria labben används NXP FRDM-i.MX95 för att mäta lokal inferens på inbyggt
Linux. Varje spår fungerar oberoende, så du kan genomföra endera av dem.
Resultaten kommer från mätningar på ett fysiskt kort. Inställningarna och körexemplen i
den här guiden är instruktioner för att återskapa körningarna. De fullständiga instruktionerna har inte
körts på nytt på kortet.

- **Spår A** bygger llama.cpp och kör en Qwen2.5-0.5B-Instruct GGUF på ARM64-processorn
  CPU. Du mäter promptbearbetning, textgenerering och processminne.
- **Spår B** kör samma paketerade Danube-500M-q8 ONNX-modell och frågeuppsättning
  två gånger i NXP eIQ GenAI Flow. Du jämför inställningarna för CPU och Neutron
  exekveringsprovidern.

Den här labben, som bidragits av communityn, tillämpar [val av kvantisering och modellformat](../../01.Introduce.md)
samt [arbetsflödet för att bygga och köra llama.cpp](../../02.Llamacpp.md) på inbyggt Linux.
Lektionen om [Olive](../../03.MicrosoftOlive.md) behandlar ONNX-optimering och val av providrar
Den här labben börjar med en modell som redan har paketerats av NXP. Använd lektionen om
[syntes av arbetsflöden](../../06.workflow-synthesis.md) för att relatera mätningarna
till dina egna krav på latens, genomströmning och minne.

![Två inferensarbetsbelastningar på ett FRDM-i.MX95. llama.cpp kör en Q4_K_M GGUF på ARM64-processorn. eIQ GenAI Flow kör en paketerad q8 ONNX-modell med antingen CPU- eller Neutron-exekveringsprovidern vald.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Förutsättningar för kortet och dokumenterade inställningar

Börja med ett FRDM-i.MX95 som kör NXP Linux och som du kan komma åt via ett skal.
Använd NXP:s FRDM-IMX95-guide för att installera eller starta ett BSP ((BSP)) på
ett nytt kort. Spår A kräver en AArch64 C/C++-kompilator och CMake på kortet.
Källarkivet och modellen kan laddas ned på en Linux-arbetsstation och
överföras till kortet. [Kom igång med NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Egenskap | Konfiguration enligt bidragsgivarens kortanteckningar och benchmarkposter |
| --- | --- |
| Kort | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux-distribution | NXP i.MX Distro 6.18-wrynose |
| Kärna | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM och växlingsutrymme som Linux ser | 7,5 GiB RAM, inget växlingsutrymme |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` så som Linux visar det |
| Neutron-enhet och fast programvara | `/dev/neutron0` närvarande, fast programvara `3.2.1-0X0bcd547b` |
| Leverantörens ONNX Runtime | 1.24.3, byggincheckning `2412fcb81` |

Använd dessa skrivskyddade kontroller för att jämföra ditt kort med den dokumenterade konfigurationen:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Förutsättningar för Neutron

NXP dokumenterar stöd för Neutron LLM på i.MX95 B0 med ett kompatibelt BSP,
ett enhetsträd med Neutron-stöd, BSP:ns ONNX Runtime och utökat CMA.
Exakt DTB och U-Boot-inställningar som användes för de dokumenterade körningarna är okända.
`imx95-15x15-frdm-neutron.dtb` är ett mål i den matchande NXP-kärnkällkoden.
Enbart målnamnet kan inte fastställa vad kortet startade med. Följ
BSP-instruktionerna för ditt kort om den aktuella avbildningen behöver Neutron aktiverat.
CPU-arbetsbelastningarna kan köras oberoende av Neutron.
[Felsökning av NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP-kärnans DTB-mål](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Spår A: Kör Qwen2.5-0.5B-Instruct med llama.cpp

### Ladda ned källkoden och modellen

Kortets benchmark använde ett Git-arkiv av llama.cpp-incheckning
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Den avbildade binärfilen rapporterar
`build_commit: "unknown"` eftersom arkivet saknar Git-historik. Det dokumenterade
källarkivet har SHA-256-värdet
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Ett arkiv
som återskapats med en annan Git- eller komprimeringsversion kan ha en annan fil-
hash. [Låst version av llama.cpp-källkoden](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Den nyare [versionen llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumenterar labbens `llama-cli` flaggor (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) och `llama-bench` flaggor (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) i sina
[CLI-](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
och [benchmark-](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
referenser, men den testades inte på kortet och resultaten kan skilja sig.

En liten instruktionsfinjusterad modell håller kraven på lagringsutrymme och RAM måttliga för
CPU-övningen. Q4_K_M använder 4-bitars kvantisering för många vikter och högre
precision för utvalda tensorer. GGUF-filen är 491,400,032 byte. Benchmarken
rapporterar 630,167,424 parametrar och en `model_size` på 485,452,288
byte, vilket räknar tensorernas data. Filstorlek och processminne omfattar
olika saker, bland annat modellmetadata på disk och minnesallokeringar vid körning
i minnet.

Den lokalt testade GGUF-filen identifieras med SHA-256-värdet
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Den låsta Qwen-nedladdningen publicerar samma SHA-256-värde och antal byte. Den
ursprungliga distributören och nedladdningsvägen för kopian på kortet är fortfarande obekräftade.
[Metadata för den låsta Qwen-filen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Dessa kommandon återskapar källarkivet och laddar ned den
kontrollsummematchade modellen. Kör dem på en Linux-arbetsstation och kopiera sedan
`llama-source.tar.gz` och GGUF-filen till `$HOME/imx95-lab` på kortet.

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

### Verifiera modellen och bygg llama.cpp

Verifiera den nedladdade eller överförda GGUF-filen på kortet. Fortsätt när
`sha256sum` rapporterar `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Kommandona nedan konfigurerar en Release-version för CPU:n och bygger målen
`llama-cli` och `llama-bench` . De här stegen för att återskapa körningen baseras på
den låsta källkoden. Det ursprungliga byggkommandot var inte tillgängligt.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Kör en exempelpreset

Använd samma skal och arbetskatalog för de återstående kommandona i spår A.
Det här är ett illustrativt röktest för den låsta CLI-versionen. De avbildade resultaten
kommer från `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Mät genomströmning

Bidragsgivarens benchmarkutskrift dokumenterar
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, där
`<local GGUF>` står för sökvägen till modellen på kortet. Det körbara exemplet nedan
använder samma alternativ med labbens sökvägar. Tester med promptar på 128 token och
generering av 64 token är separata faser, som vardera körs fem gånger med fyra trådar. [Dokumentation för llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fas | Genomsnittligt antal token/s | Standardavvikelse, token/s |
| --- | ---: | ---: |
| Promptbearbetning, 128 token | 18.389055 | 0.004735 |
| Generering, 64 token | 11.970925 | 0.003726 |

Körningen rapporterade CPU-bakänden. Varje värde är ett genomsnitt av fem upprepningar
av det egna testet. Standardavvikelsen beskriver hur mycket de fem hastigheterna varierade.
Dessa benchmarkfaser omfattar inte en interaktiv mätning av tiden till första token
. [JSON för genomströmning](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Mät processminne

En separat körning på kortet registrerade en upprepning per fas och `VmHWM` stickprov.
Avläsningsloopen och intervallet på 0,2 sekunder nedan är en rekonstruktion. Den
ursprungliga loopen och intervallet är obekräftade. `VmHWM` är processens maximala
residenta mängd minne hittills. Linux betecknar det som `kB` och rapporterar det i enheter om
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

Det högsta registrerade stickprovet var **758 624 KiB (740,84 MiB)**. Avläsningen avslutas
när processen avslutas, så rapportera det högsta värde du observerade. Kortets
`/usr/bin/time -v` returnerade noll för RSS i den här avbildningen, och resultatet använder
de `/proc` stickproven.
[JSON för minneskörning](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM-stickprov](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Spår B: Jämför NXP:s paketerade Danube-500M-q8-modell

### Kontrollera leverantörsmiljön

Installera NXP eIQ GenAI Flow och dess paketerade Danube-500M-q8-modell med hjälp av
leverantörens instruktioner för ditt BSP. NXP tillhandahåller samma paketerade INT8 ONNX-
modell för båda inställningarna. Den länkade offentliga versionen är en referens för konfigurationen.
Paketversionen och den krypterade modellens kontrollsumma från de
dokumenterade körningarna är okända. En ny installation verifierades inte för den här labben.
[Installationsguide från NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Kör förkontrollerna från den installerade demonstratörens katalog. Om du
installerade med `./install.sh --venv`, kör först `source ./venv/bin/activate`.
För en systemomfattande standardinstallation kör du kontrollerna direkt. Om du
valde en Python-version med `--python`, använd den tolken för
ONNX Runtime-kontrollen.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Bidragsgivaren rapporterade både `CPUExecutionProvider` och
`NeutronExecutionProvider` i leverantörsmiljön. För Neutron-körningen
använder du BSP-tillhandahållen ONNX Runtime och kontrollerar att den exponerar providern.
[Felsökning av NXP Runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Kör samma frågor med båda providrarna

Kontrollera frågefilen som valts av `benchmark_questions_file` i eIQ GenAI
Flows `config.py`. Om den installerade filen skiljer sig åt ändrar du inställningen så att den pekar på en lokal
kopia av den låsta filen för båda körningarna. De två avbildade loggarna stämde överens med den låsta
filen vad gäller frågetext och ordning. [Låst uppsättning med 20 frågor](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Kör kommandona separat i samma miljö. `-i keyb` väljer tangentbords-
inmatningsläge, `--output-mode text` väljer textutdata, `-m` väljer modellen och
`-b` kör frågefilen automatiskt. `--use-neutron` begär Neutron-
providern för den andra körningen. Retrieval-augmented generation ((RAG),),
tal-till-text och text-till-tal är avstängda för båda körningarna.

Bidragsgivaren har en utskrift av CLI-alternativen för båda körningarna, inklusive
`--use-neutron` för Neutron-körningen. De arkiverade rapporterna bekräftar inställningarna
och valda providrar. Skalkommandoraderna nedan är exempel på hur körningarna kan återskapas,
sammansatta utifrån dessa inställningar och NXP:s dokumenterade CLI-syntax. [NXP:s benchmarkläge](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP:s Neutron-alternativ](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Varje körning skapar en sammanfattande JSON-fil och en detaljerad logg. Kontrollera loggens
`Actual ORT Execution Providers` fält för `CPUExecutionProvider` i den första
körningen och `NeutronExecutionProvider` i den andra. De dokumenterade körningarna hade också samma
antal indata- och genererade token för varje fråga. Antalet svar mäter
slutförande. Utdatakvaliteten har inte utvärderats.

### Dokumenterade Danube-resultat

Tid till första token ((TTFT)) är fördröjningen från det att en LLM-begäran startas tills
den första genererade token tas emot. Leverantörens genereringshastighet dividerar antalet utdata-token
med bearbetningstiden efter TTFT. LLM-bearbetningstiden omfattar hela
svaret, inklusive TTFT. Initiering är tiden det tar att förbereda LLM:en innan
frågorna körs. Genomsnittligt systemminne omfattar hela kortet, inklusive
operativsystemet och andra processer som körs.

| Mätvärde | CPU-inställning | Neutron-inställning |
| --- | ---: | ---: |
| Slutförda svar | 20/20 | 20/20 |
| Genomsnittlig TTFT | 0,37 s | 0,19 s |
| Genomsnittlig genereringshastighet | 10,54 token/s | 14,08 token/s |
| Genomsnittlig LLM-bearbetningstid per fråga | 9,37 s | 6,95 s |
| LLM-initieringstid | 37,51 s | 221,14 s |
| Genomsnittligt använt systemminne (MB enligt NXP:s rapportering) | 2,269.86 | 4,118.57 |

Resultatmappen innehåller fem filer som kopierats från originalmätningarna och
en härledd JSON-fil per fråga. Filerna [CPU-sammanfattning](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
och [Neutron-sammanfattning](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) bevarar leverantörens
JSON-utdata. De [härledda uppgifterna per fråga](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
återger antal indata- och utdata-token, bearbetningstid, genereringshastighet
och TTFT från de två loggarna i den låsta frågefilens ordning.

### Omfattning av den insamlade evidensen

Loggarna bekräftar vilka providrar programmet valde vid de två registrerade körningarna.
Benchmarkarkivet verifierar inte placeringen av enskilda operatorer, oberoende
NPU-aktivitet eller detaljer om minnesallokering vid start. De fixerade frågorna
och den registrerade ONNX Runtime-versionen identifierar arbetslasten och körmiljön. För att
upprepa exakt samma installation krävs även paketrevisionen från leverantören och
kontrollsumman för den krypterade modellen.

## Tolka resultaten

- I de matchade Danube-körningarna hade Neutron-inställningen lägre genomsnittlig TTFT och högre
  genomsnittlig genereringstakt, men längre initiering och högre genomsnittlig system-
  minnesanvändning. Observationerna kommer från en körning per inställning. Ta hänsyn till start-
  kostnaden separat från latensen för varje fråga när du planerar en interaktiv app.
- Begränsa jämförelser av genomströmning till de två Danube-inställningarna. Faserna i llama.cpp
  använder en annan modell, ett annat kvantiseringsformat, en annan körmiljö och en annan arbetslast.
  Danubes genomsnittliga systemomfattande minnesanvändning och llama.cpp:s uppmätta maximala processminne
  mäter också olika saker.

## Valfri övning på värddatorn: Konvertera Qwen till Q4_K_M

Det här konverteringsexemplet, som bygger på upstream-källkod, är avsett för en Linux-arbetsstation. Konverteringen
kördes inte från början till slut för den här laborationen. Det insamlade benchmarkresultatet använder
den lokalt testade GGUF-filen som identifieras med SHA-256 ovan. Förbered de fixerade Qwen-vikterna,
installera konverteringsberoendena och bygg `llama-quantize` från den
fixerade llama.cpp-källkoden enligt dess guide. Kör kommandona från källkodens
utcheckning.
[Fixerade Qwen-vikter](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Guide för konvertering med fixerad llama.cpp-version](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Använd den nya filens egen kontrollsumma och mätvärden om du provar den på ditt kort.

[Tillbaka till modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->