# Laboratorio facoltativo: eseguire modelli linguistici quantizzati su NXP FRDM-i.MX95

Questo laboratorio facoltativo usa NXP FRDM-i.MX95 per misurare l'inferenza locale su
Linux. Ogni percorso è indipendente, quindi puoi completarli entrambi o sceglierne uno.
I risultati provengono da acquisizioni effettuate su una scheda fisica. La configurazione e gli esempi di esecuzione in
questa guida sono istruzioni per riprodurli. Le istruzioni complete non sono state
rieseguite sulla scheda.

- **Percorso A** compila llama.cpp ed esegue un GGUF Qwen2.5-0.5B-Instruct sulla
  CPU ARM64. Misurerai l'elaborazione del prompt, la generazione di testo e la memoria del processo.
- **Percorso B** esegue due volte lo stesso modello ONNX Danube-500M-q8 incluso nel pacchetto e lo stesso insieme di domande
  in NXP eIQ GenAI Flow. Confronterai le impostazioni del provider di esecuzione
  CPU e Neutron.

Questo laboratorio, realizzato dalla community, applica [le scelte di quantizzazione e formato del modello](../../01.Introduce.md)
e il [flusso di compilazione ed esecuzione di llama.cpp](../../02.Llamacpp.md) a Linux embedded.
La [lezione su Olive](../../03.MicrosoftOlive.md) tratta l'ottimizzazione ONNX e la selezione del provider
di esecuzione. Questo laboratorio parte da un modello già incluso nel pacchetto NXP. Usa la
[lezione sulla sintesi del flusso di lavoro](../../06.workflow-synthesis.md) per mettere in relazione le misurazioni
con i tuoi requisiti di latenza, throughput e memoria.

![Due carichi di lavoro di inferenza su un FRDM-i.MX95. llama.cpp esegue un Q4_K_M GGUF sulla CPU ARM64. eIQ GenAI Flow esegue un modello ONNX q8 incluso nel pacchetto, selezionando il provider di esecuzione CPU o Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Prerequisiti della scheda e configurazione registrata

Per iniziare, usa un FRDM-i.MX95 con NXP Linux e accessibile tramite una shell.
Usa la guida NXP per FRDM-IMX95 per installare o avviare un board support package (BSP) su
una scheda nuova. Il percorso A richiede un compilatore C AArch64/C++ e CMake sulla scheda.
L'archivio sorgente e il modello possono essere scaricati su una workstation Linux e
trasferiti sulla scheda. [Guida introduttiva NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Proprietà | Configurazione riportata nelle note sulla scheda e nei dati di benchmark del collaboratore |
| --- | --- |
| Scheda | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribuzione Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM e swap visibili a Linux | 7,5 GiB di RAM, nessuno swap |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` come mostrato da Linux |
| Dispositivo e firmware Neutron | `/dev/neutron0` presenti, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime del produttore | 1.24.3, commit di build `2412fcb81` |

Usa questi controlli in sola lettura per confrontare la tua scheda con la configurazione registrata:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Prerequisiti di Neutron

NXP documenta il supporto LLM Neutron per i.MX95 B0 con un BSP compatibile,
un device tree abilitato per Neutron, l'ONNX Runtime del BSP e una CMA estesa.
Il DTB esatto e le impostazioni di U-Boot usati per le esecuzioni registrate non sono noti.
`imx95-15x15-frdm-neutron.dtb` è un target nel codice sorgente del kernel NXP corrispondente.
Il solo nome del target non consente di identificare cosa è stato avviato sulla scheda. Segui le
istruzioni BSP per la tua scheda se è necessario abilitare Neutron nell'immagine corrente.
I carichi di lavoro CPU possono essere eseguiti indipendentemente da Neutron.
[Risoluzione dei problemi di NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Target DTB del kernel NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Percorso A: eseguire Qwen2.5-0.5B-Instruct con llama.cpp

### Scaricare il codice sorgente e il modello

Il benchmark sulla scheda ha usato un archivio Git del commit di llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Il binario acquisito riporta
`build_commit: "unknown"` perché l'archivio non include la cronologia Git. L'archivio sorgente registrato
ha SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Un archivio
ricreato con una versione diversa di Git o della compressione può avere un hash del file
diverso. [Codice sorgente di llama.cpp bloccato a una versione specifica](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

La versione più recente [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
documenta i `llama-cli` flag (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) e i `llama-bench` flag (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) del laboratorio nei riferimenti
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
e di [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
ma non è stata testata sulla scheda e i risultati potrebbero differire.

Un modello compatto ottimizzato per le istruzioni mantiene modeste le esigenze di spazio su disco e RAM per
l'esercizio sulla CPU. Q4_K_M usa una quantizzazione a 4 bit per molti pesi e una precisione maggiore
per tensori selezionati. Il GGUF è di 491.400.032 byte. Il benchmark
riporta 630.167.424 parametri e una `model_size` di 485.452.288
byte, che conta i dati dei tensori. Dimensioni del file e memoria del processo riguardano
aspetti diversi, tra cui i metadati del modello su disco e le allocazioni in fase di esecuzione
in memoria.

Il GGUF testato localmente è identificato dall'hash SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Il download Qwen bloccato a una versione specifica pubblica lo stesso SHA-256 e lo stesso numero di byte. Il
distributore originale e il percorso di download della copia sulla scheda non sono stati verificati.
[Metadati del file Qwen bloccato a una versione specifica](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Questi comandi di acquisizione ricreano l'archivio sorgente e scaricano il
modello con checksum corrispondente. Eseguili su una workstation Linux, poi copia
`llama-source.tar.gz` e il GGUF in `$HOME/imx95-lab` sulla scheda.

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

### Verificare il modello e compilare llama.cpp

Sulla scheda, verifica il GGUF scaricato o trasferito. Procedi quando
`sha256sum` riporta `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

I comandi seguenti configurano una build Release per la CPU e compilano i target
`llama-cli` e `llama-bench` . Sono passaggi per riprodurre i risultati basati sul
codice sorgente bloccato a una versione specifica. Il comando di compilazione originale non era disponibile.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Eseguire un prompt di esempio

Per i restanti comandi del percorso A, usa la stessa shell e la stessa directory di lavoro.
Questo è un test di verifica illustrativo per la CLI bloccata a una versione specifica. I risultati acquisiti
provengono da `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Misurare il throughput

La trascrizione del benchmark del collaboratore registra
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, dove
`<local GGUF>` indica il percorso del modello sulla scheda. L'esempio eseguibile seguente
usa le stesse opzioni con i percorsi del laboratorio. I test con prompt di 128 token e generazione di 64 token
sono fasi separate, ciascuna eseguita cinque volte con quattro thread. [Documentazione di llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fase | Media token/s | Deviazione standard, token/s |
| --- | ---: | ---: |
| Elaborazione del prompt, 128 token | 18.389055 | 0.004735 |
| Generazione, 64 token | 11.970925 | 0.003726 |

L'esecuzione ha riportato il backend CPU. Ogni valore è la media di cinque ripetizioni
del test corrispondente. La deviazione standard descrive quanto sono variati i cinque valori di velocità.
Queste fasi del benchmark non includono una misurazione interattiva del tempo
al primo token. [JSON del throughput](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Misurare la memoria del processo

Un'esecuzione separata sulla scheda ha registrato una ripetizione per fase e `VmHWM` campioni.
Il ciclo di campionamento e l'intervallo di 0,2 secondi sono una ricostruzione. Il
ciclo e l'intervallo originali non sono verificati. `VmHWM` è la dimensione massima raggiunta dal set residente del processo
. Linux la chiama `kB` e la riporta in unità di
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

Il campione registrato più alto è stato **758.624 KiB (740,84 MiB)**. Il campionamento termina
quando il processo esce, quindi riporta il massimo osservato. In questa immagine,
`/usr/bin/time -v` ha restituito zero per RSS e questo risultato usa
i `/proc` campioni.
[JSON dell'esecuzione di memoria](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Campioni VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Percorso B: eseguire il benchmark del modello Danube-500M-q8 incluso nel pacchetto NXP

### Verificare l'ambiente del produttore

Installa NXP eIQ GenAI Flow e il relativo modello Danube-500M-q8 incluso nel pacchetto seguendo le
istruzioni del produttore per il tuo BSP. NXP fornisce lo stesso modello ONNX INT8 incluso nel pacchetto
per entrambe le impostazioni. La release pubblica collegata è un riferimento per la configurazione.
La revisione del pacchetto e il checksum del modello cifrato delle
esecuzioni registrate non sono noti. Per questo laboratorio non è stata verificata una nuova installazione.
[Guida all'installazione NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Esegui i controlli preliminari dalla directory del dimostratore installato. Se hai
installato con `./install.sh --venv`, esegui prima `source ./venv/bin/activate`.
Per l'installazione predefinita a livello di sistema, esegui direttamente i controlli. Se hai
selezionato una versione di Python con `--python`, usa quell'interprete per il controllo di
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Il collaboratore ha segnalato sia `CPUExecutionProvider` sia
`NeutronExecutionProvider` nell'ambiente del produttore. Per l'esecuzione Neutron,
usa l'ONNX Runtime fornito dal BSP e verifica che esponga il provider.
[Risoluzione dei problemi di NXP Runtime](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Eseguire le stesse domande con entrambi i provider

Controlla il file delle domande selezionato da `benchmark_questions_file` in eIQ GenAI
Flow `config.py`. Se il file installato è diverso, imposta quel parametro affinché punti a una copia locale
del file bloccato a una versione specifica per entrambe le esecuzioni. I due log acquisiti corrispondevano al file
per testo e ordine delle domande. [Insieme di 20 domande bloccato a una versione specifica](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Esegui i comandi separatamente nello stesso ambiente. `-i keyb` seleziona la modalità di
input da tastiera, `--output-mode text` seleziona l'output di testo, `-m` seleziona il modello e
`-b` esegue automaticamente il file delle domande. `--use-neutron` richiede il provider
Neutron per la seconda esecuzione. La generazione aumentata con recupero (RAG),
la conversione del parlato in testo e la sintesi vocale sono disattivate in entrambe le esecuzioni.

Il collaboratore dispone di una trascrizione delle opzioni CLI per entrambe le esecuzioni, inclusa
`--use-neutron` per l'esecuzione Neutron. I report archiviati confermano le impostazioni
e i provider selezionati. Le righe di shell seguenti sono esempi per riprodurre i risultati,
assemblati a partire da tali impostazioni e dalla sintassi CLI documentata da NXP. [Modalità benchmark NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Opzione NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Ogni esecuzione produce un JSON riepilogativo e un log dettagliato. Controlla nel log il campo
`Actual ORT Execution Providers` per `CPUExecutionProvider` nella prima
esecuzione e `NeutronExecutionProvider` nella seconda. Le esecuzioni registrate corrispondevano anche
al numero di token in input e generati per ogni domanda. I conteggi delle risposte misurano
il completamento. La qualità dell'output non è stata valutata.

### Risultati Danube registrati

Tempo al primo token (TTFT) è il ritardo tra l'avvio di una richiesta LLM e la ricezione
del primo token generato. La velocità di generazione del produttore divide il numero di token in output
per il tempo di elaborazione successivo al TTFT. Il tempo di elaborazione LLM copre l'intera
risposta, incluso il TTFT. L'inizializzazione è il tempo necessario a preparare l'LLM prima
dell'esecuzione delle domande. La memoria media del sistema riguarda l'intera scheda, compresi
il sistema operativo e gli altri processi in esecuzione.

| Metrica | Impostazione CPU | Impostazione Neutron |
| --- | ---: | ---: |
| Risposte completate | 20/20 | 20/20 |
| TTFT medio | 0,37 s | 0,19 s |
| Velocità media di generazione | 10,54 token/s | 14,08 token/s |
| Tempo medio di elaborazione LLM per domanda | 9,37 s | 6,95 s |
| Tempo di inizializzazione LLM | 37,51 s | 221,14 s |
| Memoria di sistema media utilizzata (MB, come riportato da NXP) | 2,269.86 | 4,118.57 |

La cartella dei risultati contiene cinque file copiati dalle acquisizioni originali e
un JSON derivato per domanda. Il [riepilogo CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
e il [riepilogo Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) conservano l'output JSON del produttore
. L'output JSON [derivato per domanda](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
trascrive i conteggi dei token in input e in output, il tempo di elaborazione, la velocità di generazione
e il TTFT dai due log, nell'ordine del file di domande bloccato a una versione specifica.

### Ambito delle evidenze raccolte

I log confermano i provider selezionati dall'applicazione per le due esecuzioni registrate.
L'archivio del benchmark lascia senza verifica la collocazione dei singoli operatori, l'attività
indipendente della NPU e i dettagli delle allocazioni all'avvio. Le domande fissate
e la build registrata di ONNX Runtime identificano il carico di lavoro e il runtime. Per ripetere
l'installazione esatta sono necessari anche la revisione del pacchetto del fornitore e
il checksum del modello cifrato.

## Interpretare i risultati

- Nelle esecuzioni Danube confrontabili, la configurazione Neutron ha mostrato un TTFT medio inferiore e un
  throughput medio di generazione superiore, con un'inizializzazione più lunga e un utilizzo medio della memoria di sistema
  maggiore. Queste osservazioni provengono da una sola esecuzione per configurazione. Considera il costo di avvio
  separatamente dalla latenza per domanda quando pianifichi un'app interattiva.
- Limita i confronti del throughput a queste due configurazioni Danube. Le fasi di llama.cpp
  utilizzano un modello, un formato di quantizzazione, un runtime e un carico di lavoro diversi.
  Anche la memoria media complessiva del sistema per Danube e il picco campionato del processo per llama.cpp
  misurano aspetti diversi.

## Esercitazione facoltativa sull'host: convertire Qwen in Q4_K_M

Questo esempio di conversione basato sul progetto upstream è destinato a una workstation Linux. La
conversione non è stata eseguita dall'inizio alla fine per questo laboratorio. Il benchmark registrato utilizza
il GGUF testato localmente e identificato dal checksum SHA-256 sopra. Prepara i pesi Qwen fissati,
installa le dipendenze per la conversione e compila `llama-quantize` a partire dal
codice sorgente fissato di llama.cpp, seguendo la relativa guida. Esegui i comandi dalla copia locale
del codice sorgente.
[Pesi Qwen fissati](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Guida alla conversione fissata di llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Se lo provi sulla tua scheda, usa il checksum e le misurazioni del nuovo file.

[Torna al Modulo 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->