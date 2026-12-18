# Optionales Labor: Quantisierte Sprachmodelle auf dem NXP FRDM-i.MX95 ausführen

In diesem optionalen Labor wird mit dem NXP FRDM-i.MX95 die lokale Inferenz auf einem Embedded-
Linux-System gemessen. Jeder Pfad funktioniert unabhängig, sodass Sie einen der beiden absolvieren können.
Die Ergebnisse stammen von Aufzeichnungen mit einem physischen Board. Die Einrichtungs- und Ausführungsbeispiele in
dieser Anleitung dienen der Reproduktion. Die vollständigen Anweisungen wurden nicht erneut
auf dem Board ausgeführt.

- **Pfad A** erstellt llama.cpp und führt ein Qwen2.5-0.5B-Instruct-GGUF auf der ARM64-
  CPU aus. Sie messen Prompt-Verarbeitung, Textgenerierung und Prozessspeicher.
- **Pfad B** führt dasselbe paketierte Danube-500M-q8-ONNX-Modell und denselben Fragensatz
  zweimal in NXP eIQ GenAI Flow aus. Sie vergleichen die Einstellungen für CPU und Neutron
  als Ausführungsanbieter.

Dieses von der Community beigesteuerte Labor wendet [Quantisierung und Modellformatentscheidungen](../../01.Introduce.md)
sowie den [Build- und Ausführungsablauf von llama.cpp](../../02.Llamacpp.md) auf Embedded Linux an.
Die [Olive-Lektion](../../03.MicrosoftOlive.md) behandelt die ONNX-Optimierung und die Auswahl des Anbieters. Dieses Labor beginnt mit einem bereits von NXP paketierten Modell. Verwenden Sie die
Workflow-Synthese-Lektion
[um die Messungen](../../06.workflow-synthesis.md) mit Ihren eigenen Anforderungen an Latenz, Durchsatz und Speicherbedarf in Beziehung zu setzen.
Zwei Inferenz-Workloads auf einem FRDM-i.MX95. llama.cpp führt ein

![GGUF auf der ARM64-CPU aus. eIQ GenAI Flow führt ein paketiertes q8-ONNX-Modell aus, wobei entweder der CPU- oder der Neutron-Ausführungsanbieter ausgewählt ist. Q4_K_M Board-Voraussetzungen und dokumentierte Einrichtung](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Beginnen Sie mit einem FRDM-i.MX95, auf dem NXP Linux läuft und das über eine Shell erreichbar ist.

Verwenden Sie die FRDM-IMX95-Anleitung von NXP, um ein Board Support Package
(BSP) (auf einem frischen Board zu installieren oder zu starten. Für Pfad A werden ein AArch64-) C/C++-Compiler und CMake auf dem Board benötigt.
Das Quellarchiv und das Modell können auf eine Linux-Workstation heruntergeladen und/auf das Board übertragen werden.
NXP FRDM-IMX95-Einstiegsanleitung
Eigenschaft [Konfiguration laut Board-Notizen und Benchmark-Aufzeichnungen des Mitwirkenden](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Board | NXP FRDM-IMX95 rev2.0 |
| --- | --- |
| Linux-Distribution | NXP i.MX Distro 6.18-wrynose (Kernel) |
| Für Linux sichtbarer RAM und Swap | 7.5 GiB RAM, kein Swap |
| Contiguous Memory Allocator | `6.18.37-2.1.0-g6e694eda40aa` |
| 7,5 GiB RAM, kein Swap | Contiguous Memory Allocator |
| (CMA) (wie von Linux angezeigt) | `CmaTotal: 5177344 kB` Neutron-Gerät und Firmware |
| vorhanden, Firmware | `/dev/neutron0` NXP ONNX Runtime des Herstellers `3.2.1-0X0bcd547b` |
| 1.24.3, Build-Commit | Verwenden Sie diese schreibgeschützten Prüfungen, um Ihr Board mit der dokumentierten Einrichtung zu vergleichen: `2412fcb81` |

Voraussetzungen für Neutron

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### NXP dokumentiert die Neutron-LLM-Unterstützung für i.MX95 B0 mit einem kompatiblen BSP,

einem Neutron-fähigen Device Tree, der ONNX Runtime des BSP und erweitertem CMA.
Die genauen DTB- und U-Boot-Einstellungen für die aufgezeichneten Ausführungen sind unbekannt.
ist ein Ziel im passenden NXP-Kernel-Quellcode.
`imx95-15x15-frdm-neutron.dtb` Der Zielname allein lässt nicht erkennen, womit das Board gestartet wurde. Befolgen Sie die
BSP-Anweisungen für Ihr Board, falls das aktuelle Image Neutron-fähig gemacht werden muss.
Die CPU-Workloads können unabhängig von Neutron ausgeführt werden.
NXP-Neutron-Fehlerbehebung
[NXP-Kernel-DTB-Ziel](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Pfad A: Qwen2.5-0.5B-Instruct mit llama.cpp ausführen](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Quellcode und Modell herunterladen

### Für den Board-Benchmark wurde ein Git-Archiv des llama.cpp-Commits verwendet

. Die erfasste Binärdatei meldet
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`, da das Archiv keine Git-Historie enthält. Das dokumentierte
`build_commit: "unknown"` Quellarchiv hat den SHA-256-Hash
. Ein Archiv,
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`das mit einer anderen Git- oder Komprimierungsversion neu erstellt wurde, kann einen anderen Datei-Hash haben.
Fixierter llama.cpp-Quellcode
Die neuere [llama.cpp-Version 1.1.1](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

dokumentiert die [Flags](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
des Labors `llama-cli` und (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) Flags `llama-bench` in ihrer (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) CLI-
[und](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
Benchmark- [Referenz, wurde aber nicht auf dem Board getestet; die Ergebnisse können abweichen.](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
Ein kleines, auf Anweisungen abgestimmtes Modell hält die Anforderungen an Datenträger und RAM für die

CPU-Übung gering.
verwendet für viele Gewichte eine 4-Bit-Quantisierung und für ausgewählte Tensoren eine höhere Q4_K_M Präzision. Das GGUF ist 491,400,032 Byte groß. Der Benchmark
meldet 630,167,424 Parameter und ein
von 485,452,288 `model_size` Byte, was die Tensor-Daten umfasst. Dateigröße und Prozessspeicher berücksichtigen
unterschiedliche Dinge, darunter Modellmetadaten auf dem Datenträger und Laufzeitzuweisungen im
Speicher.
Das lokal getestete GGUF ist durch seinen SHA-256-Hash gekennzeichnet

Der fixierte Qwen-Download weist denselben SHA-256-Hash und dieselbe Byteanzahl aus. Der
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
ursprüngliche Anbieter und der Downloadweg der Board-Kopie sind weiterhin nicht verifiziert.
Dateimetadaten der fixierten Qwen-Datei
[Mit diesen Befehlen werden das Quellarchiv reproduziert und das](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

mit der Prüfsumme abgeglichene Modell heruntergeladen. Führen Sie sie auf einer Linux-Workstation aus und kopieren Sie anschließend
sowie das GGUF nach
`llama-source.tar.gz` auf das Board. `$HOME/imx95-lab` Modell überprüfen und llama.cpp erstellen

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

### Überprüfen Sie auf dem Board das heruntergeladene oder übertragene GGUF. Fahren Sie fort, sobald

meldet
`sha256sum` Mit den folgenden Befehlen wird ein Release-Build für die CPU konfiguriert und `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

und
`llama-cli` Ziele werden erstellt. Es handelt sich um Reproduktionsschritte auf Grundlage des `llama-bench` fixierten Quellcodes. Der ursprüngliche Build-Aufruf war nicht verfügbar.
Beispiel-Prompt ausführen

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Verwenden Sie für die übrigen Befehle in Pfad A dieselbe Shell und dasselbe Arbeitsverzeichnis.

Dies ist ein beispielhafter Smoke-Test für die fixierte CLI. Die erfassten Ergebnisse
stammen aus
Durchsatz messen `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Das Benchmark-Transkript des Mitwirkenden dokumentiert

, wobei
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`für den Modellpfad des Boards steht. Das ausführbare Beispiel unten
`<local GGUF>` verwendet dieselben Optionen mit den Pfaden des Labors. Die Tests mit einem Prompt aus 128 Token und einer
Generierung aus 64 Token sind separate Phasen; jede wird fünfmal mit vier Threads ausgeführt.
Dokumentation zu llama-bench [Phase](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Mittlere Token | pro Sekunde/Standardabweichung, Token | pro Sekunde/Prompt-Verarbeitung, 128 Token |
| --- | ---: | ---: |
| Generierung, 64 Token | 18.389055 | 0.004735 |
| Bei der Ausführung wurde das CPU-Backend gemeldet. Jeder Wert ist ein Mittelwert aus fünf Wiederholungen | 11.970925 | 0.003726 |

des jeweiligen Tests. Die Standardabweichung beschreibt, wie stark die fünf Raten variierten.
Diese Benchmark-Phasen umfassen keine Messung der interaktiven Zeit bis zum ersten Token.
Durchsatz-JSON
Prozessspeicher messen [Bei einem separaten Board-Lauf wurde eine Wiederholung pro Phase aufgezeichnet und](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Stichproben erfasst.

Die Abfrageschleife und das Intervall von 0,2 Sekunden unten sind eine Rekonstruktion. Die `VmHWM` ursprüngliche Schleife und das Intervall sind nicht verifiziert.
ist die bisherige maximale residente Speichergröße des Prozesses. Linux bezeichnet sie als
und gibt sie in Einheiten von `VmHWM` 1.024 Byte
KiB `kB` Der höchste aufgezeichnete Messwert betrug
758.624 KiB (740,84 MiB).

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

Die Messung endet, **wenn der Prozess beendet wird; melden Sie daher den von Ihnen beobachteten Höchstwert. Auf diesem Image gab (den RSS-Wert null zurück, und dieses Ergebnis verwendet)**. die
Messwerte.
`/usr/bin/time -v` Speicherlauf-JSON
VmHWM-Messwerte `/proc` Pfad B: Paketiertes Danube-500M-q8-Modell von NXP benchmarken
[Herstellerumgebung prüfen](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Installieren Sie NXP eIQ GenAI Flow und das paketierte Danube-500M-q8-Modell gemäß den](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Herstelleranweisungen für Ihr BSP. NXP stellt dasselbe paketierte INT8-ONNX-

### Modell für beide Einstellungen bereit. Die verlinkte öffentliche Version dient als Einrichtungsreferenz.

Die Paketrevision und die Prüfsumme des verschlüsselten Modells aus den
aufgezeichneten Läufen sind unbekannt. Eine Neuinstallation wurde für dieses Labor nicht verifiziert.
NXP-Installationsanleitung
Führen Sie die Vorabprüfungen im Verzeichnis des installierten Demonstrators aus. Wenn Sie
mit
[installiert haben, führen Sie zuerst](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

aus.
Führen Sie bei der standardmäßigen systemweiten Installation die Prüfungen direkt aus. Wenn Sie `./install.sh --venv`mit `source ./venv/bin/activate`.
eine Python-Version ausgewählt haben, verwenden Sie diesen Interpreter für die
ONNX-Runtime-Prüfung. `--python`Der Mitwirkende meldete sowohl
als auch

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

in der Herstellerumgebung. Verwenden Sie für den Neutron-Lauf `CPUExecutionProvider` die vom BSP bereitgestellte ONNX Runtime und prüfen Sie, ob sie den Anbieter bereitstellt.
`NeutronExecutionProvider` Fehlerbehebung für die NXP-Runtime
Dieselben Fragen mit beiden Anbietern ausführen
[Prüfen Sie die von](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### in eIQ GenAI Flow ausgewählte Fragendatei. Falls die installierte Datei abweicht, setzen Sie diese Einstellung auf eine lokale

Kopie der fixierten Datei für beide Läufe. Die beiden erfassten Protokolle stimmten hinsichtlich Fragetext und Reihenfolge mit der fixierten `benchmark_questions_file` Datei überein.
Fixierter Satz mit 20 Fragen `config.py`Führen Sie die Befehle getrennt in derselben Umgebung aus.
wählt den Tastatur-
Eingabemodus aus, [wählt die Textausgabe aus,](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

wählt das Modell aus und `-i keyb` führt die Fragendatei automatisch aus.
fordert für den zweiten Lauf den Neutron- `--output-mode text` Anbieter an. Retrieval-Augmented Generation `-m` (RAG),
`-b` Spracherkennung und Sprachsynthese sind bei beiden Läufen deaktiviert. `--use-neutron` Vom Mitwirkenden liegt ein Transkript der CLI-Optionen für beide Läufe vor, darunter
für den Neutron-Lauf. Die archivierten Berichte bestätigen die Einstellungen (und die ausgewählten Anbieter. Die folgenden Shell-Befehle sind Reproduktionsbeispiele,),
die aus diesen Einstellungen und der dokumentierten CLI-Syntax von NXP zusammengestellt wurden.

NXP-Benchmarkmodus
`--use-neutron` NXP-Neutron-Option
Jeder Lauf erzeugt eine JSON-Zusammenfassung und ein ausführliches Protokoll. Prüfen Sie im Protokoll das Feld
auf [im ersten](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Lauf und](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

im zweiten. Bei den aufgezeichneten Läufen stimmten außerdem
`Actual ORT Execution Providers` die Eingabe- und generierten Token-Anzahlen für jede Frage überein. Die Antwortanzahlen messen die `CPUExecutionProvider` Vollständigkeit. Die Ausgabequalität wurde nicht bewertet.
Aufgezeichnete Danube-Ergebnisse `NeutronExecutionProvider` Die Zeit bis zum ersten Token
(TTFT)
ist die Verzögerung vom Start einer LLM-Anfrage bis zum Empfang

### des ersten generierten Tokens. Die Generierungsrate des Herstellers berechnet sich aus der Anzahl der Ausgabe-Token geteilt durch die Verarbeitungszeit nach der TTFT. Die LLM-Verarbeitungszeit umfasst die gesamte

Antwort einschließlich TTFT. Die Initialisierungszeit ist die Zeit, die zur Vorbereitung des LLM vor dem Start (der Fragen benötigt wird. Der mittlere Systemspeicher umfasst das gesamte Board, einschließlich des) Betriebssystems und anderer laufender Prozesse.
Metrik
CPU-Einstellung
Neutron-Einstellung
Abgeschlossene Antworten
Mittlere TTFT

| 0,37 s | 0,19 s | Mittlere Generierungsrate |
| --- | ---: | ---: |
| 10,54 Token | 20/20 | 20/20 |
| pro Sekunde | 14,08 Token | pro Sekunde |
| Mittlere LLM-Verarbeitungszeit pro Frage | 9,37 s/6,95 s | LLM-Initialisierungszeit/37,51 s |
| 221,14 s | Mittlerer verwendeter Systemspeicher | MB laut NXP |
| Der Ergebnisordner enthält fünf Dateien, die aus den ursprünglichen Aufzeichnungen kopiert wurden, sowie | eine abgeleitete JSON-Datei pro Frage. Die | CPU-Zusammenfassung |
| und die (Neutron-Zusammenfassung) | 2,269.86 | 4,118.57 |

bewahren die vom Hersteller ausgegebene
JSON-Ausgabe auf. Die [abgeleiteten Daten pro Frage](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
übertragen die Anzahlen der Eingabe- und Ausgabe-Token, die Verarbeitungszeit, die Generierungsrate [und die TTFT aus den beiden Protokollen in der Reihenfolge der fixierten Fragendatei.](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) und
sowie [TTFT](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
Die Ergebnisse umfassen fünf Dateien aus den ursprünglichen Aufzeichnungen und eine abgeleitete JSON-Datei pro Frage.
Die abgeleiteten Daten pro Frage enthalten Eingabe- und Ausgabe-Token-Anzahlen, Verarbeitungszeit, Generierungsrate und TTFT aus den beiden Protokollen in der Reihenfolge der fixierten Fragendatei.

### Umfang der erfassten Nachweise

Die Protokolle bestätigen die von der Anwendung ausgewählten Provider für die beiden aufgezeichneten Durchläufe.
Das Benchmark-Archiv lässt die Platzierung einzelner Operatoren und die unabhängige
NPU-Aktivität sowie Details zur Startallokation unbestätigt. Die festgelegten Fragen
und der aufgezeichnete ONNX-Runtime-Build identifizieren die Arbeitslast und die Laufzeitumgebung. Für die Wiederholung
derselben Installation sind außerdem die Revision des Herstellerpakets und die
Prüfsumme des verschlüsselten Modells erforderlich.

## Ergebnisse interpretieren

- Bei den vergleichbaren Danube-Durchläufen hatte die Neutron-Einstellung eine niedrigere mittlere TTFT und einen höheren
  mittleren Generierungsdurchsatz, aber eine längere Initialisierung und einen höheren mittleren Systemspeicherverbrauch.
  Diese Beobachtungen stammen aus jeweils einem Durchlauf pro Einstellung. Berücksichtigen Sie die Startkosten
  bei der Planung einer interaktiven App getrennt von der Latenz pro Frage.
- Vergleichen Sie den Durchsatz nur zwischen diesen beiden Danube-Einstellungen. Die
  Phasen mit llama.cpp verwenden ein anderes Modell, Quantisierungsformat, eine andere Laufzeitumgebung und Arbeitslast.
  Auch der systemweite durchschnittliche Speicherverbrauch von Danube und der erfasste Spitzenwert des Prozesses von llama.cpp
  messen unterschiedliche Dinge.

## Optionale Host-Übung: Qwen in Q4_K_M

Dieses auf dem Upstream-Projekt basierende Konvertierungsbeispiel ist für eine Linux-Workstation gedacht. Die
Konvertierung wurde für dieses Lab nicht vollständig ausgeführt. Der erfasste Benchmark verwendet
die lokal getestete, oben anhand ihres SHA-256-Werts identifizierte GGUF-Datei. Bereiten Sie die festgelegten Qwen-Gewichte vor,
installieren Sie die Abhängigkeiten für die Konvertierung und erstellen Sie `llama-quantize` aus dem
festgelegten llama.cpp-Quellcode gemäß der Anleitung. Führen Sie die Befehle im Quellcode-Checkout
aus.
[Festgelegte Qwen-Gewichte](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Anleitung zur Konvertierung mit dem festgelegten llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Verwenden Sie die eigene Prüfsumme und die Messwerte der neuen Datei, wenn Sie sie auf Ihrem Board ausprobieren.

[Zurück zu Modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->