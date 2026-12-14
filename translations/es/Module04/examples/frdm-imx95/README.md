# Laboratorio opcional: ejecutar modelos de lenguaje cuantizados en NXP FRDM-i.MX95

Este laboratorio opcional utiliza la NXP FRDM-i.MX95 para medir la inferencia local en
Linux. Cada ruta funciona de manera independiente, así que puedes completar cualquiera de las dos.
Los resultados provienen de capturas realizadas en una placa física. La configuración y los ejemplos de ejecución de
esta guía son instrucciones para reproducirlos. Las instrucciones completas no se han
vuelto a ejecutar en la placa.

- **Ruta A** compila llama.cpp y ejecuta un GGUF de Qwen2.5-0.5B-Instruct en la
  CPU ARM64. Medirás el procesamiento del prompt, la generación de texto y la memoria del proceso.
- **Ruta B** ejecuta dos veces el mismo modelo ONNX Danube-500M-q8 empaquetado y el mismo conjunto de preguntas
  en NXP eIQ GenAI Flow. Compararás la CPU y la configuración del proveedor de ejecución
  Neutron.

Este laboratorio, aportado por la comunidad, aplica [las opciones de cuantización y formato de modelo](../../01.Introduce.md)
y el [flujo de compilación y ejecución de llama.cpp](../../02.Llamacpp.md) a Linux embebido.
La [lección sobre Olive](../../03.MicrosoftOlive.md) abarca la optimización de ONNX y la selección del proveedor
de ejecución. Este laboratorio comienza con un modelo ya empaquetado por NXP. Usa la
[lección sobre síntesis de flujos de trabajo](../../06.workflow-synthesis.md) para relacionar las mediciones
con tus propios requisitos de latencia, rendimiento y memoria.

![Dos cargas de inferencia en una FRDM-i.MX95. llama.cpp ejecuta un Q4_K_M GGUF en la CPU ARM64. eIQ GenAI Flow ejecuta un modelo ONNX q8 empaquetado con el proveedor de ejecución CPU o Neutron seleccionado.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Requisitos previos de la placa y configuración registrada

Empieza con una FRDM-i.MX95 que ejecute NXP Linux y a la que puedas acceder mediante un shell.
Usa la guía de NXP para FRDM-IMX95 para instalar o arrancar un paquete de soporte de placa (BSP) en
una placa nueva. La Ruta A necesita un compilador de C para AArch64/y CMake en la placa.
El archivo fuente y el modelo se pueden descargar en una estación de trabajo Linux y
transferir a la placa. [Guía de inicio de NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Propiedad | Configuración según las notas de la placa y los registros de pruebas comparativas del colaborador |
| --- | --- |
| Placa | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribución de Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM y swap visibles para Linux | 7,5 GiB de RAM, sin swap |
| Asignador de memoria contigua (CMA) | `CmaTotal: 5177344 kB` según lo muestra Linux |
| Dispositivo y firmware Neutron | `/dev/neutron0` presentes, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime del proveedor | 1.24.3, confirmación de compilación `2412fcb81` |

Usa estas comprobaciones de solo lectura para comparar tu placa con la configuración registrada:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Requisitos previos de Neutron

NXP documenta la compatibilidad con LLM de Neutron para i.MX95 B0 con un BSP compatible,
un árbol de dispositivos habilitado para Neutron, el ONNX Runtime del BSP y CMA ampliada.
Se desconocen el DTB exacto y la configuración de U-Boot usados para las ejecuciones registradas.
`imx95-15x15-frdm-neutron.dtb` es un destino en el código fuente del kernel de NXP correspondiente.
El nombre del destino por sí solo no permite identificar qué inició la placa. Sigue las
instrucciones del BSP para tu placa si es necesario habilitar Neutron en la imagen actual.
Las cargas de trabajo de CPU pueden ejecutarse independientemente de Neutron.
[Solución de problemas de NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Destino DTB del kernel de NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Ruta A: ejecutar Qwen2.5-0.5B-Instruct con llama.cpp

### Descargar el código fuente y el modelo

La prueba comparativa en la placa usó un archivo Git de llama.cpp de la confirmación
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. El binario capturado muestra
`build_commit: "unknown"` porque el archivo no incluye el historial de Git. El archivo fuente registrado
tiene el SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Un archivo
recreado con una versión distinta de Git o de compresión puede tener un hash de archivo
diferente. [Código fuente fijado de llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

La versión más reciente [de llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
documenta las `llama-cli` opciones (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) y las `llama-bench` opciones (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) del laboratorio en sus referencias de
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
y [pruebas comparativas](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, pero no se probó en la placa y sus resultados pueden diferir.

Un modelo pequeño ajustado para seguir instrucciones mantiene moderados los requisitos de disco y RAM para
el ejercicio con CPU. Q4_K_M utiliza cuantización de 4 bits para muchos pesos y una precisión mayor
para ciertos tensores. El GGUF ocupa 491.400.032 bytes. La prueba comparativa
indica 630.167.424 parámetros y un `model_size` de 485.452.288
bytes, que contabiliza los datos de los tensores. El tamaño del archivo y la memoria del proceso contabilizan
cosas distintas, incluidos los metadatos del modelo en disco y las asignaciones de ejecución en
memoria.

El GGUF probado localmente se identifica mediante el SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
La descarga fijada de Qwen publica el mismo SHA-256 y la misma cantidad de bytes. El
distribuidor original y la vía de descarga de la copia usada en la placa siguen sin verificarse.
[Metadatos del archivo Qwen fijado](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Estos comandos de adquisición recrean el archivo fuente y descargan el
modelo cuya suma de comprobación coincide. Ejecútalos en una estación de trabajo Linux y luego copia
`llama-source.tar.gz` y el GGUF a `$HOME/imx95-lab` la placa.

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

### Verificar el modelo y compilar llama.cpp

En la placa, verifica el GGUF descargado o transferido. Continúa cuando
`sha256sum` muestre `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Los comandos siguientes configuran una compilación Release para la CPU y compilan los destinos
`llama-cli` y `llama-bench` . Son pasos para reproducir basados en
el código fuente fijado. No se disponía de la invocación original de compilación.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Ejecutar un prompt de ejemplo

Usa el mismo shell y directorio de trabajo para los comandos restantes de la Ruta A.
Esta es una prueba de humo ilustrativa para la CLI fijada. Los resultados capturados
provienen de `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Medir el rendimiento

La transcripción de la prueba comparativa del colaborador registra
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, donde
`<local GGUF>` representa la ruta del modelo en la placa. El ejemplo ejecutable siguiente
usa las mismas opciones con las rutas del laboratorio. Las pruebas de prompt de 128 tokens y
generación de 64 tokens son fases independientes, cada una ejecutada cinco veces con cuatro subprocesos. [Documentación de llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fase | Promedio de tokens/s | Desviación estándar, tokens/s |
| --- | ---: | ---: |
| Procesamiento del prompt, 128 tokens | 18.389055 | 0.004735 |
| Generación, 64 tokens | 11.970925 | 0.003726 |

La ejecución informó que se usó el backend de CPU. Cada valor es un promedio de cinco repeticiones
de su propia prueba. La desviación estándar describe cuánto variaron las cinco tasas.
Estas fases de la prueba comparativa no incluyen una medición interactiva del tiempo hasta el primer token
. [JSON de rendimiento](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Medir la memoria del proceso

En una ejecución independiente en la placa se registró una repetición por fase y se tomaron `VmHWM` muestras.
El bucle de sondeo y el intervalo de 0,2 segundos son una reconstrucción. El
bucle y el intervalo originales no se han verificado. `VmHWM` es el tamaño máximo del conjunto residente del proceso hasta el momento. Linux lo etiqueta como
y lo informa en unidades de `kB` 1.024 bytes
KiB (El valor más alto registrado fue).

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

758.624 KiB **740,84 MiB (El muestreo termina)**. cuando el proceso sale, así que informa el máximo observado. En esta imagen, la placa
devolvió cero para RSS y este resultado utiliza
`/usr/bin/time -v` las
muestras. `/proc` JSON de la ejecución de memoria
[Muestras de VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Ruta B: comparar el modelo Danube-500M-q8 empaquetado por NXP](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Comprobar el entorno del proveedor

### Instala NXP eIQ GenAI Flow y su modelo Danube-500M-q8 empaquetado siguiendo las

instrucciones del proveedor para tu BSP. NXP proporciona el mismo modelo ONNX INT8 empaquetado
para ambas configuraciones. La versión pública enlazada sirve como referencia de configuración.
Se desconocen la revisión del paquete y la suma de comprobación del modelo cifrado de las
ejecuciones registradas. No se verificó una instalación nueva para este laboratorio.
Guía de instalación de NXP
[Ejecuta las comprobaciones previas desde el directorio del demostrador instalado. Si lo](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

instalaste con
, ejecuta primero `./install.sh --venv`Para la instalación predeterminada en todo el sistema, ejecuta las comprobaciones directamente. Si `source ./venv/bin/activate`.
seleccionaste una versión de Python con
, usa ese intérprete para la comprobación de `--python`ONNX Runtime.
El colaborador informó tanto

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

como `CPUExecutionProvider` en el entorno del proveedor. Para la ejecución con Neutron,
`NeutronExecutionProvider` usa el ONNX Runtime proporcionado por el BSP y comprueba que exponga el proveedor.
Solución de problemas de NXP Runtime
[Ejecutar las mismas preguntas con ambos proveedores](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Comprueba el archivo de preguntas seleccionado por

en eIQ GenAI `benchmark_questions_file` Flow. Si el archivo instalado es diferente, configura ese ajuste para que apunte a una
copia local del archivo fijado para ambas ejecuciones. Los dos registros capturados coincidían con el archivo fijado `config.py`en el texto y el orden de las preguntas.
Conjunto fijado de 20 preguntas
Ejecuta los comandos por separado en el mismo entorno. [selecciona el modo de entrada por teclado,](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

selecciona la salida de texto, `-i keyb` selecciona el modelo y
ejecuta automáticamente el archivo de preguntas. `--output-mode text` solicita el proveedor `-m` Neutron para la segunda ejecución. La generación aumentada por recuperación
`-b` RAG `--use-neutron` , la conversión de voz a texto y la conversión de texto a voz están desactivadas en ambas ejecuciones.
El colaborador tiene una transcripción de las opciones de CLI para ambas ejecuciones, incluida (para la ejecución con Neutron. Los informes archivados confirman la configuración),
y los proveedores seleccionados. Las líneas de shell siguientes son ejemplos para reproducirlo,

reunidos a partir de esa configuración y de la sintaxis de CLI documentada por NXP.
`--use-neutron` Modo de prueba comparativa de NXP
Opción de NXP Neutron
Cada ejecución genera un resumen JSON y un registro detallado. Comprueba el campo [del registro para](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [la primera ejecución y](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

para la segunda. Las ejecuciones registradas también coincidían
`Actual ORT Execution Providers` en las cantidades de tokens de entrada y generados para cada pregunta. Los conteos de respuestas miden `CPUExecutionProvider` la finalización. La calidad de las respuestas no se ha evaluado.
Resultados registrados de Danube `NeutronExecutionProvider` Tiempo hasta el primer token
TTFT
es el retraso entre el inicio de una solicitud al LLM y la recepción

### del primer token generado. La tasa de generación del proveedor divide la cantidad de tokens de salida

por el tiempo de procesamiento posterior al TTFT. El tiempo de procesamiento del LLM abarca toda la (respuesta, incluido el TTFT. El tiempo de inicialización es el tiempo necesario para preparar el LLM antes) de ejecutar las preguntas. La memoria media del sistema abarca toda la placa, incluido el
sistema operativo y los demás procesos en ejecución.
Métrica
Configuración de CPU
Configuración de Neutron
Respuestas completadas

| TTFT medio | 0,37 s | 0,19 s |
| --- | ---: | ---: |
| Tasa media de generación | 20/20 | 20/20 |
| 10,54 tokens | s | 14,08 tokens |
| s | Tiempo medio de procesamiento del LLM por pregunta/9,37 s | 6,95 s/Tiempo de inicialización del LLM |
| 37,51 s | 221,14 s | Memoria media del sistema utilizada |
| MB, según lo informado por NXP | La carpeta de resultados contiene cinco archivos copiados de las capturas originales y | un JSON derivado por pregunta. El |
| resumen de CPU (y el) | 2,269.86 | 4,118.57 |

resumen de Neutron
conservan la salida JSON del proveedor. Los [datos derivados por pregunta](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
transcriben las cantidades de tokens de entrada y salida, el tiempo de procesamiento, la tasa de generación [y el TTFT de los dos registros, en el orden del archivo de preguntas fijado.](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) JSON
La carpeta de resultados contiene cinco archivos copiados de las capturas originales y [un JSON derivado por pregunta. El](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
resumen de CPU
y el resumen de Neutron

### Alcance de las pruebas recopiladas

Los registros confirman los proveedores seleccionados por la aplicación para las dos ejecuciones registradas.
El archivo del benchmark no permite verificar la asignación de operadores individuales, la actividad independiente de la
NPU ni los detalles de asignación durante el inicio. Las preguntas fijadas y la compilación registrada de ONNX Runtime identifican la carga de trabajo y el entorno de ejecución. Repetir
la instalación exacta también requiere la revisión del paquete del proveedor y
la suma de comprobación del modelo cifrado.
Interpretación de los resultados

## En las ejecuciones comparables de Danube, la configuración de Neutron tuvo un TTFT medio más bajo y un mayor rendimiento medio de generación, con una inicialización más larga y un mayor uso medio de memoria del sistema. Estas observaciones corresponden a una ejecución por configuración. Al planificar una aplicación interactiva, considere el costo del inicio por separado de la latencia por pregunta.

- Mantenga las comparaciones de rendimiento dentro de esas dos configuraciones de Danube. Las
  fases de llama.cpp usan un modelo, un formato de cuantización, un entorno de ejecución y una carga de trabajo diferentes.
  El promedio de memoria de todo el sistema de Danube y el pico de memoria muestreado del proceso de llama.cpp también
  miden cosas distintas.
- Ejercicio opcional en el equipo anfitrión: convierta Qwen a
  Este ejemplo de conversión basado en el proyecto upstream está pensado para una estación de trabajo Linux. La
  conversión no se ejecutó de principio a fin para este laboratorio. El benchmark registrado usa
  el GGUF probado localmente, identificado por la suma SHA-256 anterior. Prepare los pesos de Qwen fijados,

## instale las dependencias de conversión y compile Q4_K_M

a partir del
código fuente fijado de llama.cpp siguiendo su guía. Ejecute los comandos desde el
directorio del código fuente.
Pesos de Qwen fijados `llama-quantize` Guía de conversión de llama.cpp fijada
Si lo prueba en su placa, use la suma de comprobación y las mediciones propias del nuevo archivo.
Volver al Módulo 04
[Alcance de las pruebas recopiladas](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Interpretación de los resultados](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Ejercicio opcional en el equipo anfitrión: convierta Qwen a

[Volver al Módulo 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->