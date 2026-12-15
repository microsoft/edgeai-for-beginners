# Laboratório opcional: execute modelos de linguagem quantizados no NXP FRDM-i.MX95

Este laboratório opcional usa o NXP FRDM-i.MX95 para medir a inferência local em Linux
embarcado. Cada caminho funciona de forma independente, então você pode concluir qualquer um deles.
Os resultados vêm de capturas feitas em uma placa física. A configuração e os exemplos de execução deste
guia são instruções para reproduzir os testes. As instruções completas não
foram executadas novamente na placa.

- **Caminho A** compila o llama.cpp e executa um GGUF do Qwen2.5-0.5B-Instruct na
  CPU ARM64. Você medirá o processamento do prompt, a geração de texto e a memória do processo.
- **Caminho B** executa duas vezes o mesmo modelo ONNX Danube-500M-q8 empacotado e o mesmo conjunto de perguntas
  no NXP eIQ GenAI Flow. Você comparará as configurações dos provedores de execução
  CPU e Neutron.

Este laboratório, uma contribuição da comunidade, aplica [escolhas de quantização e formato de modelo](../../01.Introduce.md)
e o fluxo de trabalho de [compilação e execução do llama.cpp](../../02.Llamacpp.md) ao Linux embarcado.
A [lição sobre o Olive](../../03.MicrosoftOlive.md) aborda a otimização ONNX e a seleção de provedores
de execução. Este laboratório começa com um modelo já empacotado pela NXP. Use a
[lição sobre síntese de fluxo de trabalho](../../06.workflow-synthesis.md) para relacionar as medições
aos seus próprios requisitos de latência, taxa de transferência e memória.

![Duas cargas de trabalho de inferência em um FRDM-i.MX95. O llama.cpp executa um Q4_K_M GGUF na CPU ARM64. O eIQ GenAI Flow executa um modelo ONNX q8 empacotado, com o provedor de execução CPU ou Neutron selecionado.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Pré-requisitos da placa e configuração registrada

Comece com um FRDM-i.MX95 executando o Linux da NXP e acessível por um shell.
Use o guia do FRDM-IMX95 da NXP para instalar ou inicializar um pacote de suporte à placa ((BSP)) em
uma placa nova. O Caminho A requer um compilador C/C++ para AArch64 e CMake na placa.
O arquivo-fonte e o modelo podem ser baixados em uma estação de trabalho Linux e
transferidos para a placa. [Guia de introdução ao NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Propriedade | Configuração conforme as anotações da placa do colaborador e os registros de benchmark |
| --- | --- |
| Placa | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribuição Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM e swap visíveis ao Linux | 7,5 GiB de RAM, sem swap |
| Alocador de memória contígua ((CMA)) | `CmaTotal: 5177344 kB` conforme exibido pelo Linux |
| Dispositivo Neutron e firmware | `/dev/neutron0` presentes, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime do fornecedor | 1.24.3, commit de build `2412fcb81` |

Use estas verificações somente para leitura para comparar sua placa com a configuração registrada:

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

A NXP documenta o suporte do Neutron a LLM no i.MX95 B0 com um BSP compatível,
uma árvore de dispositivos habilitada para Neutron, o ONNX Runtime do BSP e CMA estendida.
Não se sabe qual DTB e quais configurações do U-Boot foram usados nas execuções registradas.
`imx95-15x15-frdm-neutron.dtb` é um alvo no código-fonte correspondente do kernel da NXP.
O nome do alvo, por si só, não permite identificar o que foi inicializado na placa. Siga as
instruções do BSP da sua placa se a imagem atual precisar que o Neutron seja habilitado.
As cargas de trabalho de CPU podem ser executadas independentemente do Neutron.
[Solução de problemas do NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Alvo de DTB do kernel da NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Caminho A: execute o Qwen2.5-0.5B-Instruct com o llama.cpp

### Baixe o código-fonte e o modelo

O benchmark da placa usou um arquivo Git do commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. O binário capturado informa
`build_commit: "unknown"` porque o arquivo não inclui o histórico do Git. O arquivo-fonte registrado
tem SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Um arquivo
recriado com outra versão do Git ou da compressão pode ter um hash de arquivo
diferente. [Código-fonte fixado do llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

A versão mais recente [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
documenta as `llama-cli` opções (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) e as `llama-bench` opções (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) do laboratório nas referências de
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
e [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, mas não foi testada na placa e seus resultados podem ser diferentes.

Um modelo pequeno ajustado para seguir instruções mantém modestos os requisitos de disco e RAM para
o exercício de CPU. Q4_K_M usa quantização de 4 bits para muitos pesos e maior
precisão para tensores selecionados. O GGUF tem 491.400.032 bytes. O benchmark
informa 630.167.424 parâmetros e um `model_size` de 485.452.288
bytes, que contabiliza os dados dos tensores. O tamanho do arquivo e a memória do processo contabilizam
elementos diferentes, incluindo metadados do modelo no disco e alocações de tempo de execução na
memória.

O GGUF testado localmente é identificado pelo SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
O download fixado do Qwen publica o mesmo SHA-256 e a mesma quantidade de bytes. O
distribuidor original e a rota de download da cópia usada na placa não foram verificados.
[Metadados fixados do arquivo Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Estes comandos de obtenção recriam o arquivo-fonte e baixam o modelo correspondente ao
checksum. Execute-os em uma estação de trabalho Linux e, em seguida, copie
`llama-source.tar.gz` e o GGUF para `$HOME/imx95-lab` na placa.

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

### Verifique o modelo e compile o llama.cpp

Na placa, verifique o GGUF baixado ou transferido. Prossiga quando
`sha256sum` retornar `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Os comandos abaixo configuram uma compilação Release para a CPU e compilam os alvos
`llama-cli` e `llama-bench` . São etapas de reprodução baseadas no
código-fonte fixado. O comando de compilação original não estava disponível.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Execute um prompt de exemplo

Use o mesmo shell e diretório de trabalho nos comandos restantes do Caminho A.
Este é um teste ilustrativo de funcionamento básico para a CLI fixada. Os resultados capturados
vêm de `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Meça a taxa de transferência

A transcrição do benchmark do colaborador registra
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, em que
`<local GGUF>` representa o caminho do modelo na placa. O exemplo executável abaixo
usa as mesmas opções com os caminhos deste laboratório. Os testes de prompt de 128 tokens e de geração de 64 tokens
são fases separadas, cada uma executada cinco vezes com quatro threads. [Documentação do llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fase | Média de tokens/s | Desvio padrão, tokens/s |
| --- | ---: | ---: |
| Processamento do prompt, 128 tokens | 18.389055 | 0.004735 |
| Geração, 64 tokens | 11.970925 | 0.003726 |

A execução informou o backend de CPU. Cada valor é a média de cinco repetições
do teste correspondente. O desvio padrão descreve quanto as taxas variaram entre as cinco execuções.
Essas fases do benchmark não incluem uma medição interativa do tempo até o primeiro token
. [JSON da taxa de transferência](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Meça a memória do processo

Uma execução separada na placa registrou uma repetição por fase e `VmHWM` amostras.
O loop de consulta e o intervalo de 0,2 segundo abaixo são uma reconstrução. O
loop e o intervalo originais não foram verificados. `VmHWM` é o tamanho máximo do conjunto residente do processo
até o momento. O Linux o identifica como `kB` e o informa em unidades de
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

A amostra mais alta registrada foi **758.624 KiB (740,84 MiB)**. A amostragem termina
quando o processo é encerrado; portanto, informe o máximo que você observou. O
`/usr/bin/time -v` retornou zero para RSS nesta imagem, e este resultado usa
as `/proc` amostras.
[JSON da execução de memória](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Amostras de VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Caminho B: faça benchmark do modelo Danube-500M-q8 empacotado pela NXP

### Verifique o ambiente do fornecedor

Instale o NXP eIQ GenAI Flow e seu modelo Danube-500M-q8 empacotado usando as
instruções do fornecedor para seu BSP. A NXP fornece o mesmo modelo ONNX INT8
empacotado para ambas as configurações. A versão pública vinculada serve como referência de configuração.
A revisão do pacote e o checksum do modelo criptografado usados nas
execuções registradas são desconhecidos. Uma nova instalação não foi verificada para este laboratório.
[Guia de instalação da NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Execute as verificações preliminares no diretório do demonstrador instalado. Se você
instalou com `./install.sh --venv`, execute primeiro `source ./venv/bin/activate`.
Para a instalação padrão em todo o sistema, execute as verificações diretamente. Se você
selecionou uma versão do Python com `--python`, use esse interpretador para a
verificação do ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

O colaborador informou tanto `CPUExecutionProvider` quanto
`NeutronExecutionProvider` no ambiente do fornecedor. Para a execução com Neutron,
use o ONNX Runtime fornecido pelo BSP e verifique se ele disponibiliza o provedor.
[Solução de problemas do runtime da NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Execute as mesmas perguntas com os dois provedores

Verifique o arquivo de perguntas selecionado por `benchmark_questions_file` em eIQ GenAI
Flow `config.py`. Se o arquivo instalado for diferente, aponte essa configuração para uma cópia local
do arquivo fixado para ambas as execuções. Os dois registros capturados coincidiram com o arquivo fixado
quanto ao texto e à ordem das perguntas. [Conjunto de 20 perguntas fixado](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Execute os comandos separadamente no mesmo ambiente. `-i keyb` seleciona o modo de
entrada pelo teclado, `--output-mode text` seleciona a saída de texto, `-m` seleciona o modelo e
`-b` executa o arquivo de perguntas automaticamente. `--use-neutron` solicita o provedor Neutron
para a segunda execução. A geração aumentada por recuperação ((RAG),),
o reconhecimento de fala em texto e a conversão de texto em fala ficam desativados em ambas as execuções.

O colaborador tem uma transcrição das opções da CLI para ambas as execuções, incluindo
`--use-neutron` para a execução com Neutron. Os relatórios arquivados confirmam as configurações
e os provedores selecionados. As linhas de shell abaixo são exemplos de reprodução
montados a partir dessas configurações e da sintaxe de CLI documentada pela NXP. [Modo de benchmark da NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Opção Neutron da NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Cada execução gera um JSON de resumo e um registro detalhado. Verifique o campo
`Actual ORT Execution Providers` do registro para `CPUExecutionProvider` na primeira
execução e `NeutronExecutionProvider` na segunda. As execuções registradas também coincidiram
na quantidade de tokens de entrada e gerados para cada pergunta. As contagens de respostas medem
a conclusão. A qualidade das respostas não foi avaliada.

### Resultados registrados do Danube

Tempo até o primeiro token ((TTFT)) é o atraso entre o início de uma solicitação ao LLM e o recebimento
do primeiro token gerado. A taxa de geração do fornecedor divide a quantidade de tokens de saída
pelo tempo de processamento após o TTFT. O tempo de processamento do LLM abrange toda a
resposta, incluindo o TTFT. O tempo de inicialização é o necessário para preparar o LLM antes da execução
das perguntas. A memória média do sistema abrange toda a placa, incluindo o
sistema operacional e outros processos em execução.

| Métrica | Configuração CPU | Configuração Neutron |
| --- | ---: | ---: |
| Respostas concluídas | 20/20 | 20/20 |
| TTFT médio | 0,37 s | 0,19 s |
| Taxa média de geração | 10,54 tokens/s | 14,08 tokens/s |
| Tempo médio de processamento do LLM por pergunta | 9,37 s | 6,95 s |
| Tempo de inicialização do LLM | 37,51 s | 221,14 s |
| Uso médio de memória do sistema (MB, conforme informado pela NXP) | 2,269.86 | 4,118.57 |

A pasta de resultados contém cinco arquivos copiados das capturas originais e
um JSON derivado por pergunta. O [resumo da CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
e o [resumo do Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) preservam a saída JSON do fornecedor. Os dados
JSON. Os [dados derivados por pergunta](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
transcrevem as contagens de tokens de entrada e saída, o tempo de processamento, a taxa de geração
e o TTFT na ordem do arquivo de perguntas fixado.

### Escopo das evidências capturadas

Os logs confirmam os provedores selecionados pelo aplicativo nas duas execuções registradas.
O arquivo do benchmark não confirma o posicionamento de operadores individuais nem a atividade independente
da NPU nem os detalhes de alocação na inicialização. As perguntas predefinidas
e a compilação registrada do ONNX Runtime identificam a carga de trabalho e o runtime. Repetir
a instalação exata também exige a revisão do pacote do fornecedor e o checksum do modelo
criptografado.

## Interpretação dos resultados

- Nas execuções correspondentes do Danube, a configuração Neutron apresentou TTFT médio menor e maior
  vazão média de geração, além de maior tempo de inicialização e maior uso médio de memória do sistema.
  Essas observações vêm de uma execução por configuração. Ao planejar um aplicativo interativo, considere o custo
  de inicialização separadamente da latência por pergunta.
- Mantenha as comparações de vazão restritas a essas duas configurações do Danube. As fases do llama.cpp
  usam um modelo, formato de quantização, runtime e carga de trabalho diferentes.
  A memória média do sistema inteiro do Danube e o pico amostrado do processo do llama.cpp também
  medem coisas diferentes.

## Exercício opcional no host: converter Qwen para Q4_K_M

Este exemplo de conversão baseado no upstream é para uma estação de trabalho Linux. A
conversão não foi executada de ponta a ponta neste laboratório. O benchmark registrado usa
os pesos Qwen fixados, identificados pelo SHA-256 acima. Prepare os pesos Qwen fixados,
instale as dependências de conversão e compile `llama-quantize` a partir do
código-fonte fixado do llama.cpp, seguindo o guia. Execute os comandos a partir do checkout
do código-fonte.
[Pesos Qwen fixados](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Guia de conversão fixado do llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Se você tentar isso na sua placa, use o checksum e as medições próprios do novo arquivo.

[Voltar ao Módulo 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->