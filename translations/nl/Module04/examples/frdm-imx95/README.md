# Optioneel practicum: gekwantiseerde taalmodellen uitvoeren op de NXP FRDM-i.MX95

In dit optionele practicum gebruik je de NXP FRDM-i.MX95 om lokale inferentie op embedded
Linux te meten. Elk traject werkt onafhankelijk, dus je kunt een van beide uitvoeren.
De resultaten zijn afkomstig van metingen op een fysiek bord. De installatie- en uitvoervoorbeelden in
deze handleiding zijn instructies om de resultaten te reproduceren. De volledige instructies zijn niet
op het bord opnieuw doorlopen.

- **Traject A** bouwt llama.cpp en voert een Qwen2.5-0.5B-Instruct GGUF uit op de ARM64-
  CPU. Je meet promptverwerking, tekstgeneratie en procesgeheugen.
- **Traject B** voert hetzelfde verpakte Danube-500M-q8 ONNX-model en dezelfde vragenset
  tweemaal uit in NXP eIQ GenAI Flow. Je vergelijkt de CPU- en Neutron-
  instellingen van de uitvoeringsprovider.

Dit door de community bijgedragen practicum past [kwantisatie- en modelindelingskeuzes](../../01.Introduce.md)
en de [build- en uitvoerworkflow van llama.cpp](../../02.Llamacpp.md) toe op embedded Linux.
De [Olive-les](../../03.MicrosoftOlive.md) behandelt ONNX-optimalisatie en de selectie van providers
selectie. Dit practicum begint met een model dat al door NXP is verpakt. Gebruik de
[les over workflowsynthese](../../06.workflow-synthesis.md) om de metingen te koppelen
aan je eigen vereisten voor latentie, doorvoer en geheugen.

![Twee inferentieworkloads op één FRDM-i.MX95. llama.cpp voert een Q4_K_M GGUF uit op de ARM64-CPU. eIQ GenAI Flow voert een verpakt q8 ONNX-model uit met de CPU- of Neutron-uitvoeringsprovider geselecteerd.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Vereisten voor het bord en vastgelegde installatie

Begin met een FRDM-i.MX95 met NXP Linux, die toegankelijk is via een shell.
Gebruik de FRDM-IMX95-handleiding van NXP om een board support package te installeren of op te starten (BSP) op
een schoon bord. Traject A vereist een AArch64 C-/C++-compiler en CMake op het bord.
Het bronarchief en model kunnen op een Linux-werkstation worden gedownload en
naar het bord worden overgebracht. [NXP FRDM-IMX95-aan de-slag-handleiding](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Eigenschap | Configuratie volgens de bordnotities en benchmarkgegevens van de bijdrager |
| --- | --- |
| Bord | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux-distributie | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| Door Linux zichtbare RAM en swap | 7,5 GiB RAM, geen swap |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` zoals weergegeven door Linux |
| Neutron-apparaat en firmware | `/dev/neutron0` aanwezig, firmware `3.2.1-0X0bcd547b` |
| Vendor ONNX Runtime | 1.24.3, buildcommit `2412fcb81` |

Gebruik deze alleen-lezen controles om je bord met de vastgelegde installatie te vergelijken:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron-vereisten

NXP documenteert ondersteuning voor Neutron LLM op i.MX95 B0 met een compatibele BSP,
een Neutron-geschikte apparaatstructuur, de ONNX Runtime van de BSP en uitgebreide CMA.
De exacte DTB- en U-Boot-instellingen die voor de vastgelegde uitvoeringen zijn gebruikt, zijn onbekend.
`imx95-15x15-frdm-neutron.dtb` is een doel in de bijbehorende NXP-kernelbroncode.
De doelnaam alleen geeft niet aan waarmee het bord is opgestart. Volg de
BSP-instructies voor je bord als Neutron in de huidige image moet worden ingeschakeld.
De CPU-workloads kunnen onafhankelijk van Neutron worden uitgevoerd.
[Probleemoplossing voor NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP-kernel-DTB-doel](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Traject A: Qwen2.5-0.5B-Instruct uitvoeren met llama.cpp

### De broncode en het model downloaden

De benchmark op het bord gebruikte een Git-archief van llama.cpp-commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Het vastgelegde binaire bestand rapporteert
`build_commit: "unknown"` omdat het archief geen Git-geschiedenis bevat. Het vastgelegde
bronarchief heeft SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Een archief
dat opnieuw is gemaakt met een andere Git- of compressieversie kan een andere
bestandshash hebben. [Vastgepinde llama.cpp-broncode](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

De nieuwere [llama.cpp v1.1.1-release](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
documenteert de `llama-cli` vlaggen van het practicum (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) en de `llama-bench` vlaggen (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) in de
[CLI-](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
en [benchmark-](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
referenties, maar is niet op het bord getest en de resultaten kunnen afwijken.

Een klein, op instructies afgestemd model houdt de benodigde schijf- en RAM-ruimte beperkt voor
de CPU-oefening. Q4_K_M gebruikt 4-bits kwantisatie voor veel gewichten en hogere
precisie voor bepaalde tensors. Het GGUF-bestand is 491.400.032 bytes groot. De benchmark
rapporteert 630.167.424 parameters en een `model_size` van 485.452.288
bytes, wat de tensorgegevens telt. De bestandsgrootte en het procesgeheugen omvatten
verschillende zaken, waaronder modelmetadata op schijf en runtime-toewijzingen in
het geheugen.

Het lokaal geteste GGUF-bestand wordt geïdentificeerd door SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
De vastgepinde Qwen-download vermeldt dezelfde SHA-256 en hetzelfde aantal bytes. De
oorspronkelijke distributeur en downloadroute van de kopie op het bord zijn niet geverifieerd.
[Metadata van het vastgepinde Qwen-bestand](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Met deze opdrachten haal je het bronarchief opnieuw op en download je het
model waarvan de checksum overeenkomt. Voer ze uit op een Linux-werkstation en kopieer daarna
`llama-source.tar.gz` en het GGUF-bestand naar `$HOME/imx95-lab` op het bord.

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

### Het model verifiëren en llama.cpp bouwen

Controleer op het bord het gedownloade of overgebrachte GGUF-bestand. Ga verder zodra
`sha256sum` rapporteert `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Met de onderstaande opdrachten configureer je een Release-build voor de CPU en bouw je de
`llama-cli` en `llama-bench` doelen. Dit zijn reproductiestappen gebaseerd op
de vastgepinde broncode. De oorspronkelijke build-aanroep was niet beschikbaar.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Een voorbeeldprompt uitvoeren

Gebruik voor de resterende opdrachten van traject A dezelfde shell en werkmap.
Dit is een illustratieve rooktest voor de vastgepinde CLI. De vastgelegde resultaten
zijn afkomstig van `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Doorvoer meten

In het benchmarktranscript van de bijdrager staat
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, waarbij
`<local GGUF>` staat voor het modelpad op het bord. Het uitvoerbare voorbeeld hieronder
gebruikt dezelfde opties met de paden van het practicum. De prompt van 128 tokens en de generatie van 64 tokens
zijn afzonderlijke fasen, elk vijf keer uitgevoerd met vier threads. [llama-bench-documentatie](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fase | Gemiddeld aantal tokens/s | Standaarddeviatie, tokens/s |
| --- | ---: | ---: |
| Promptverwerking, 128 tokens | 18.389055 | 0.004735 |
| Generatie, 64 tokens | 11.970925 | 0.003726 |

De uitvoering rapporteerde de CPU-backend. Elke waarde is een gemiddelde over vijf herhalingen
van de eigen test. De standaarddeviatie geeft aan hoeveel de vijf snelheden varieerden.
Deze benchmarkfasen omvatten geen interactieve meting van de tijd tot het eerste token
meting. [Doorvoer-JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Procesgeheugen meten

Bij een afzonderlijke uitvoering op het bord werd één herhaling per fase vastgelegd en werden `VmHWM` monsters genomen.
De pollinglus en het interval van 0,2 seconden hieronder zijn een reconstructie. De
oorspronkelijke lus en het interval zijn niet geverifieerd. `VmHWM` is de tot dan toe bereikte piekwaarde van de
resident set size van het proces. Linux noemt dit `kB` en rapporteert de waarde in eenheden van
1.024 bytes (KiB).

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

Het hoogste vastgelegde monster was **758.624 KiB (740,84 MiB)**. De bemonstering eindigt
wanneer het proces wordt afgesloten. Rapporteer dus het maximum dat je hebt waargenomen. Op het bord
`/usr/bin/time -v` gaf op deze image nul terug voor RSS; dit resultaat gebruikt
de `/proc` monsters.
[Geheugenuitvoer-JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM-monsters](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Traject B: het verpakte Danube-500M-q8-model van NXP benchmarken

### De omgeving van de leverancier controleren

Installeer NXP eIQ GenAI Flow en het meegeleverde Danube-500M-q8-model volgens de
instructies van de leverancier voor jouw BSP. NXP levert hetzelfde verpakte INT8 ONNX-
model voor beide instellingen. De gekoppelde openbare release dient als referentie voor de installatie.
De pakketversie en de checksum van het versleutelde model uit de
vastgelegde uitvoeringen zijn onbekend. Een nieuwe installatie is voor dit practicum niet geverifieerd.
[NXP-installatiehandleiding](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Voer de controles vooraf uit vanuit de geïnstalleerde demonstratiemap. Als je
hebt geïnstalleerd met `./install.sh --venv`, voer dan eerst uit `source ./venv/bin/activate`.
Voer de controles rechtstreeks uit bij de standaardinstallatie voor het hele systeem. Als je
een Python-versie met `--python`hebt geselecteerd, gebruik dan die interpreter voor de
ONNX Runtime-controle.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

De bijdrager rapporteerde zowel `CPUExecutionProvider` als
`NeutronExecutionProvider` in de omgeving van de leverancier. Gebruik voor de Neutron-uitvoering
de door de BSP geleverde ONNX Runtime en controleer of deze de provider beschikbaar maakt.
[Probleemoplossing voor NXP Runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Dezelfde vragen met beide providers uitvoeren

Controleer het vragenbestand dat is geselecteerd door `benchmark_questions_file` in eIQ GenAI
Flow `config.py`. Als het geïnstalleerde bestand afwijkt, stel die optie dan in op een lokale
kopie van het vastgepinde bestand voor beide uitvoeringen. De twee vastgelegde logboeken kwamen overeen met het vastgepinde
bestand wat betreft vraagtekst en volgorde. [Vastgepinde set van 20 vragen](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Voer de opdrachten afzonderlijk uit in dezelfde omgeving. `-i keyb` selecteert de toetsenbord-
invoermodus, `--output-mode text` selecteert tekstuitvoer, `-m` selecteert het model en
`-b` voert het vragenbestand automatisch uit. `--use-neutron` vraagt de Neutron-
provider aan voor de tweede uitvoering. Retrieval-augmented generation (RAG),
spraak-naar-tekst en tekst-naar-spraak zijn voor beide uitvoeringen uitgeschakeld.

De bijdrager heeft een transcript van de CLI-opties voor beide uitvoeringen, waaronder
`--use-neutron` voor de Neutron-uitvoering. De gearchiveerde rapporten bevestigen de instellingen
en de geselecteerde providers. De shellregels hieronder zijn reproductievoorbeelden
samengesteld op basis van die instellingen en de gedocumenteerde CLI-syntaxis van NXP. [NXP-benchmarkmodus](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron-optie](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Elke uitvoering levert een samenvattende JSON en een gedetailleerd logbestand op. Controleer in het logbestand het veld
`Actual ORT Execution Providers` voor `CPUExecutionProvider` in de eerste
en `NeutronExecutionProvider` in de tweede uitvoering. De vastgelegde uitvoeringen kwamen ook overeen wat betreft
het aantal invoer- en gegenereerde tokens voor elke vraag. Het aantal antwoorden geeft aan of een antwoord is voltooid.
De uitvoerkwaliteit is niet geëvalueerd.

### Vastgelegde Danube-resultaten

Tijd tot het eerste token (TTFT) is de vertraging vanaf het starten van een LLM-verzoek tot het ontvangen van
het eerste gegenereerde token. De generatiesnelheid van de leverancier deelt het aantal uitvoertokens
door de verwerkingstijd na TTFT. De LLM-verwerkingstijd omvat de volledige
reactie, inclusief TTFT. De initialisatietijd is de tijd die nodig is om de LLM voor te bereiden voordat
de vragen worden uitgevoerd. Het gemiddelde systeemgeheugen omvat het hele bord, inclusief het
besturingssysteem en andere actieve processen.

| Maatstaf | CPU-instelling | Neutron-instelling |
| --- | ---: | ---: |
| Voltooide antwoorden | 20/20 | 20/20 |
| Gemiddelde TTFT | 0,37 s | 0,19 s |
| Gemiddelde generatiesnelheid | 10,54 tokens/s | 14,08 tokens/s |
| Gemiddelde LLM-verwerkingstijd per vraag | 9,37 s | 6,95 s |
| LLM-initialisatietijd | 37,51 s | 221,14 s |
| Gemiddeld gebruikt systeemgeheugen (MB zoals gerapporteerd door NXP) | 2,269.86 | 4,118.57 |

De resultatenmap bevat vijf bestanden die zijn gekopieerd uit de oorspronkelijke vastleggingen en
één afgeleid JSON-bestand per vraag. De [CPU-samenvatting](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
en [Neutron-samenvatting](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) behouden de
JSON-uitvoer van de leverancier. De [afgeleide gegevens per vraag](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
schrijven het aantal invoer- en uitvoertokens, de verwerkingstijd, generatiesnelheid
en TTFT over uit de twee logbestanden, in de volgorde van het vastgepinde vragenbestand.

### Reikwijdte van het vastgelegde bewijsmateriaal

De logboeken bevestigen de door de toepassing geselecteerde providers voor de twee vastgelegde runs.
Het benchmarkarchief laat de plaatsing van afzonderlijke operators, onafhankelijke
NPU-activiteit en details over toewijzing bij het opstarten onbevestigd. De vastgelegde vragen
en de vastgelegde ONNX Runtime-build identificeren de workload en runtime. Om
de exacte installatie te herhalen, is ook de revisie van het leverancierspakket en de
checksum van het versleutelde model vereist.

## Interpreteer de resultaten

- In de overeenkomende Danube-runs had de Neutron-instelling een lagere gemiddelde TTFT en een hogere
  gemiddelde generatiedoorvoer, met een langere initialisatie en een hoger gemiddeld systeemgeheugen
  gebruik. Deze waarnemingen zijn gebaseerd op één run per instelling. Houd bij het plannen van een interactieve app
  rekening met opstartkosten, los van de latentie per vraag.
- Beperk doorvoervergelijkingen tot deze twee Danube-instellingen. De fasen van llama.cpp
  gebruiken een ander model, kwantisatieformaat, runtime en workload.
  Het systeembrede gemiddelde geheugengebruik van Danube en de gemeten piek van het llama.cpp-proces
  meten ook verschillende zaken.

## Optionele hostoefening: converteer Qwen naar Q4_K_M

Dit conversievoorbeeld, gebaseerd op upstream, is bedoeld voor een Linux-werkstation. De
conversie is voor deze lab niet van begin tot eind uitgevoerd. De vastgelegde benchmark gebruikt
de lokaal geteste GGUF die hierboven met SHA-256 is geïdentificeerd. Bereid de vastgepinde Qwen-gewichten voor,
installeer de conversieafhankelijkheden en bouw `llama-quantize` op basis van de
vastgepinde llama.cpp-broncode met behulp van de handleiding. Voer de opdrachten uit vanuit de broncode-
checkout.
[Vastgepinde Qwen-gewichten](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Conversiehandleiding voor vastgepinde llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Gebruik de eigen checksum en metingen van het nieuwe bestand als je het op je board probeert.

[Terug naar Module 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->