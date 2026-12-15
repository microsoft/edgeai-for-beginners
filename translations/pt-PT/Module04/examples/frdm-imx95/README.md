# Laboratório opcional: executar modelos de linguagem quantizados no NXP FRDM-i.MX95

Este laboratório opcional utiliza o NXP FRDM-i.MX95 para medir a inferência local em
Linux incorporado. Cada percurso funciona de forma independente, pelo que pode concluir qualquer um deles.
Os resultados provêm de capturas feitas numa placa física. A configuração e os exemplos de execução neste
guia são instruções para reproduzir os testes. As instruções completas não foram
reexecutadas na placa.

- **Percurso A** compila o llama.cpp e executa um GGUF Qwen2.5-0.5B-Instruct na
  CPU ARM64. Irá medir o processamento do prompt, a geração de texto e a memória do processo.
- **Percurso B** executa duas vezes o mesmo modelo ONNX Danube-500M-q8 empacotado e o mesmo conjunto de perguntas
  no NXP eIQ GenAI Flow. Irá comparar as definições dos fornecedores de execução
  CPU e Neutron.

Este laboratório, contribuído pela comunidade, aplica [opções de quantização e formato de modelo](../../01.Introduce.md)
e o [fluxo de compilação e execução do llama.cpp](../../02.Llamacpp.md) ao Linux incorporado.
A [lição sobre o Olive](../../03.MicrosoftOlive.md) aborda a otimização de ONNX e a
seleção do fornecedor. Este laboratório começa com um modelo já empacotado pela NXP. Utilize a
[lição de síntese de fluxos de trabalho](../../06.workflow-synthesis.md) para relacionar as medições
com os seus próprios requisitos de latência, débito e memória.

![Duas cargas de trabalho de inferência numa só FRDM-i.MX95. O llama.cpp executa um Q4_K_M GGUF na CPU ARM64. O eIQ GenAI Flow executa um modelo ONNX q8 empacotado com o fornecedor de execução CPU ou Neutron selecionado.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Pré-requisitos da placa e configuração registada

Comece com uma FRDM-i.MX95 com NXP Linux em execução e acessível através de uma shell.
Utilize o guia da NXP para FRDM-IMX95 para instalar ou arrancar um pacote de suporte da placa ((BSP)) numa
placa nova. O Percurso A requer um compilador C/C++ e o CMake na placa.
O arquivo de código-fonte e o modelo podem ser transferidos para a placa a partir de
uma estação de trabalho Linux. [Guia de introdução à NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Propriedade | Configuração indicada nas notas da placa e nos registos de testes de desempenho do colaborador |
| --- | --- |
| Placa | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribuição Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM e swap visíveis ao Linux | 7,5 GiB de RAM, sem swap |
| Alocador de memória contígua (CMA) | `CmaTotal: 5177344 kB` conforme apresentado pelo Linux |
| Dispositivo e firmware Neutron | `/dev/neutron0` presente, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime do fornecedor | 1.24.3, commit de compilação `2412fcb81` |

Utilize estas verificações só de leitura para comparar a sua placa com a configuração registada:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Pré-requisitos do Neutron

A NXP documenta o suporte de LLM do Neutron para o i.MX95 B0 com um BSP compatível,
uma árvore de dispositivos com Neutron ativado, o ONNX Runtime do BSP e CMA alargado.
Não se conhece o DTB exato nem as definições do U-Boot utilizadas nas execuções registadas.
`imx95-15x15-frdm-neutron.dtb` é um destino no código-fonte correspondente do kernel da NXP.
Só o nome do destino não permite identificar o que foi arrancado na placa. Siga as
instruções do BSP para a sua placa se a imagem atual precisar de ativar o Neutron.
As cargas de trabalho da CPU podem ser executadas independentemente do Neutron.
[Resolução de problemas do NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Destino DTB do kernel da NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Percurso A: executar o Qwen2.5-0.5B-Instruct com o llama.cpp

### Transferir o código-fonte e o modelo

O teste de desempenho na placa utilizou um arquivo Git do commit do llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. O binário capturado indica
`build_commit: "unknown"` porque o arquivo não inclui o histórico do Git. O arquivo de código-fonte registado
tem o SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Um arquivo
recriado com uma versão diferente do Git ou da compressão pode ter um hash de ficheiro
diferente. [Código-fonte do llama.cpp fixado](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

A versão mais recente [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
documenta as `llama-cli` opções (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) e as `llama-bench` opções (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) do laboratório nas respetivas
[referências da CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
e de [testes de desempenho](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, mas não foi testada na placa e os resultados podem diferir.

Um modelo pequeno ajustado para instruções mantém modestos os requisitos de armazenamento e RAM para
o exercício com a CPU. Q4_K_M utiliza quantização de 4 bits para muitos pesos e maior
precisão para tensores selecionados. O GGUF tem 491 400 032 bytes. O teste de desempenho
indica 630 167 424 parâmetros e um valor `model_size` de 485 452 288
bytes, que contabiliza os dados dos tensores. O tamanho do ficheiro e a memória do processo contabilizam coisas
diferentes, incluindo os metadados do modelo no disco e as alocações de execução na
memória.

O GGUF testado localmente é identificado pelo SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
A transferência do Qwen fixado publica o mesmo SHA-256 e a mesma contagem de bytes. O
distribuidor original e a origem da transferência da cópia da placa não foram verificados.
[Metadados do ficheiro Qwen fixado](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Estes comandos de aquisição recriam o arquivo do código-fonte e transferem o
modelo cujo checksum corresponde. Execute-os numa estação de trabalho Linux e, em seguida, copie
`llama-source.tar.gz` e o GGUF para `$HOME/imx95-lab` a placa.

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

### Verificar o modelo e compilar o llama.cpp

Na placa, verifique o GGUF transferido ou copiado. Prossiga quando
`sha256sum` indicar `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Os comandos abaixo configuram uma compilação Release para a CPU e compilam os destinos
`llama-cli` e `llama-bench` . São passos para reproduzir o processo com base no
código-fonte fixado. O comando original de compilação não estava disponível.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Executar um prompt de exemplo

Utilize a mesma shell e o mesmo diretório de trabalho para os restantes comandos do Percurso A.
Este é um teste ilustrativo de funcionamento básico para a CLI fixada. Os resultados capturados
provêm de `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Medir o débito

A transcrição do teste de desempenho do colaborador regista
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, em que
`<local GGUF>` representa o caminho do modelo na placa. O exemplo executável abaixo
utiliza as mesmas opções com os caminhos do laboratório. Os testes de prompt de 128 tokens e de
geração de 64 tokens são fases separadas, cada uma executada cinco vezes em quatro threads. [Documentação do llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fase | Média de tokens/s | Desvio-padrão, tokens/s |
| --- | ---: | ---: |
| Processamento do prompt, 128 tokens | 18.389055 | 0.004735 |
| Geração, 64 tokens | 11.970925 | 0.003726 |

A execução indicou o backend da CPU. Cada valor é a média de cinco repetições
do respetivo teste. O desvio-padrão descreve a variação das cinco taxas.
Estas fases do teste de desempenho não incluem uma medição interativa do tempo até ao primeiro token
. [JSON do débito](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Medir a memória do processo

Uma execução separada na placa registou uma repetição por fase e `VmHWM` amostras.
O ciclo de consulta e o intervalo de 0,2 segundos abaixo são uma reconstrução. O
ciclo e o intervalo originais não foram verificados. `VmHWM` é o tamanho máximo do conjunto residente do processo até ao momento. O Linux identifica-o como
e comunica-o em unidades de `kB` 1 024 bytes
KiB (O valor).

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

mais elevado registado foi **758 624 KiB (740,84 MiB)**. A amostragem termina
quando o processo termina, pelo que deve comunicar o máximo que observou. A
`/usr/bin/time -v` função devolveu zero para o RSS nesta imagem, e este resultado utiliza
as `/proc` amostras.
[JSON da execução de memória](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [amostras de VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Percurso B: testar o modelo Danube-500M-q8 empacotado pela NXP

### Verificar o ambiente do fornecedor

Instale o NXP eIQ GenAI Flow e o respetivo modelo Danube-500M-q8 empacotado seguindo as
instruções do fornecedor para o seu BSP. A NXP fornece o mesmo modelo ONNX INT8
empacotado para ambas as definições. A versão pública associada serve de referência de configuração.
A revisão do pacote e o checksum do modelo encriptado utilizados nas
execuções registadas são desconhecidos. Não foi verificada uma nova instalação para este laboratório.
[Guia de instalação da NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Execute as verificações preliminares a partir do diretório da demonstração instalada. Se
instalou com `./install.sh --venv`, execute primeiro `source ./venv/bin/activate`.
Para a instalação predefinida em todo o sistema, execute diretamente as verificações. Se
selecionou uma versão de Python com `--python`, utilize esse interpretador para a verificação do
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

O colaborador indicou ambos os `CPUExecutionProvider` e
`NeutronExecutionProvider` no ambiente do fornecedor. Para a execução com Neutron,
utilize o ONNX Runtime fornecido com o BSP e verifique se expõe o fornecedor.
[Resolução de problemas do runtime da NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Executar as mesmas perguntas com ambos os fornecedores

Verifique o ficheiro de perguntas selecionado por `benchmark_questions_file` no eIQ GenAI
Flow `config.py`. Se o ficheiro instalado for diferente, altere essa definição para apontar para uma cópia local
do ficheiro fixado, em ambas as execuções. Os dois registos capturados corresponderam ao ficheiro fixado
no texto e na ordem das perguntas. [Conjunto fixado de 20 perguntas](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Execute os comandos separadamente, no mesmo ambiente. `-i keyb` seleciona o modo de
entrada pelo teclado, `--output-mode text` seleciona a saída de texto, `-m` seleciona o modelo e
`-b` executa automaticamente o ficheiro de perguntas. `--use-neutron` solicita o fornecedor
Neutron na segunda execução. A geração aumentada por recuperação ((RAG),),
a conversão de voz em texto e a conversão de texto em voz estão desativadas em ambas as execuções.

O colaborador dispõe de uma transcrição das opções da CLI para ambas as execuções, incluindo
`--use-neutron` para a execução com Neutron. Os relatórios arquivados confirmam as definições
e os fornecedores selecionados. As linhas de shell abaixo são exemplos para reproduzir a execução,
compostos a partir dessas definições e da sintaxe documentada da CLI da NXP. [Modo de teste de desempenho da NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Opção NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Cada execução produz um JSON de resumo e um registo detalhado. Verifique o campo
`Actual ORT Execution Providers` do registo para `CPUExecutionProvider` na primeira execução
e `NeutronExecutionProvider` na segunda. As execuções registadas também corresponderam
nas contagens de tokens de entrada e gerados para cada pergunta. As contagens de respostas medem
a conclusão. A qualidade das respostas não foi avaliada.

### Resultados registados do Danube

Tempo até ao primeiro token ((TTFT)) é o atraso entre o início de um pedido a um LLM e a receção
do primeiro token gerado. A taxa de geração do fornecedor divide a contagem de tokens de saída
pelo tempo de processamento após o TTFT. O tempo de processamento do LLM cobre toda a
resposta, incluindo o TTFT. O tempo de inicialização é o tempo necessário para preparar o LLM antes da execução
das perguntas. A memória média do sistema abrange toda a placa, incluindo o
sistema operativo e outros processos em execução.

| Métrica | Definição CPU | Definição Neutron |
| --- | ---: | ---: |
| Respostas concluídas | 20/20 | 20/20 |
| TTFT médio | 0,37 s | 0,19 s |
| Taxa média de geração | 10,54 tokens/s | 14,08 tokens/s |
| Tempo médio de processamento do LLM por pergunta | 9,37 s | 6,95 s |
| Tempo de inicialização do LLM | 37,51 s | 221,14 s |
| Utilização média da memória do sistema (MB, conforme indicado pela NXP) | 2,269.86 | 4,118.57 |

A pasta de resultados contém cinco ficheiros copiados das capturas originais e
um JSON derivado por pergunta. O [resumo da CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
e o [resumo do Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) preservam a saída JSON do fornecedor. Os
dados JSON [derivados por pergunta](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
transcrevem as contagens de tokens de entrada e saída, o tempo de processamento, a taxa de geração
e o TTFT, pela ordem do ficheiro de perguntas fixado.

### Âmbito das evidências recolhidas

Os registos confirmam os fornecedores selecionados pela aplicação para as duas execuções registadas.
O arquivo de benchmark não permite verificar a colocação de operadores individuais, a
atividade independente da NPU e os detalhes da alocação no arranque. As perguntas fixadas
e a compilação registada do ONNX Runtime identificam a carga de trabalho e o runtime. Para repetir
a instalação exata, são também necessárias a revisão do pacote do fornecedor e a
soma de verificação do modelo encriptado.

## Interpretar os resultados

- Nas execuções Danube comparáveis, a configuração Neutron teve um TTFT médio inferior e um débito
  médio de geração superior, com uma inicialização mais demorada e maior utilização média de memória do
  sistema. Estas observações baseiam-se numa execução por configuração. Considere separadamente o custo
  de arranque e a latência por pergunta ao planear uma aplicação interativa.
- Compare o débito apenas entre estas duas configurações Danube. As fases do llama.cpp
  usam um modelo, um formato de quantização, um runtime e uma carga de trabalho diferentes.
  A memória média do sistema do Danube e o pico de memória do processo, medido por amostragem, do llama.cpp também
  medem coisas diferentes.

## Exercício opcional no anfitrião: Converter Qwen para Q4_K_M

Este exemplo de conversão baseado no código upstream destina-se a uma estação de trabalho Linux. A
conversão não foi executada de ponta a ponta para este laboratório. O benchmark recolhido usa
o GGUF testado localmente, identificado acima pela soma de verificação SHA-256. Prepare os pesos Qwen fixados,
instale as dependências de conversão e compile `llama-quantize` a partir do
código-fonte fixado do llama.cpp, seguindo o respetivo guia. Execute os comandos a partir da
cópia de trabalho do repositório.
[Pesos Qwen fixados](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Guia de conversão do llama.cpp fixado](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Se experimentar no seu dispositivo, use a soma de verificação e as medições próprias do novo ficheiro.

[Voltar ao Módulo 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->