# Kabanata 07: Mga Halimbawa ng EdgeAI

Pinagsasama ng Edge AI ang artificial intelligence at edge computing, kaya nagiging posible ang matalinong pagproseso mismo sa mga device nang hindi umaasa sa koneksyon sa cloud. Sinusuri sa kabanatang ito ang limang magkakaibang implementasyon ng EdgeAI sa iba't ibang platform at framework, na nagpapakita ng kakayahang umangkop at kapangyarihan ng pagpapatakbo ng mga AI model sa edge.

## 1. EdgeAI sa NVIDIA Jetson Orin Nano

Kahanga-hangang pagsulong sa abot-kayang edge AI computing ang NVIDIA Jetson Orin Nano, na naghahatid ng hanggang 67 TOPS na AI performance sa isang maliit na anyong kasinlaki ng credit card. Ginagawang abot-kaya at naaabot ng makapangyarihang edge AI platform na ito ang pagbuo ng generative AI para sa mga libangan, estudyante, at propesyonal na developer.

### Mga Pangunahing Tampok
- Naghahatid ng hanggang 67 TOPS na AI performance—1.7X na pagbuti kumpara sa naunang modelo
- 1024 CUDA core at hanggang 32 Tensor Core para sa pagproseso ng AI
- 6-core na 64-bit Arm Cortex-A78AE v8.2 CPU na may pinakamataas na frequency na 1.5 GHz
- Presyong $249 lang, na nagbibigay sa mga developer, estudyante, at gumagawa ng pinakamatipid at madaling maabot na platform

### Mga Application
Mahusay ang Jetson Orin Nano sa pagpapatakbo ng mga makabagong generative AI model, kabilang ang mga vision transformer, large language model, at vision-language model. Partikular itong idinisenyo para sa mga gamit ng GenAI at maaari ka na ngayong magpatakbo ng ilang LLM sa isang device na kasya sa palad. Kabilang sa mga popular na gamit nito ang robotics na pinapagana ng AI, mga smart drone, matatalinong camera, at mga autonomous na edge device.

**Alamin Pa**: [SuperComputer ng Jetson Orin Nano ng NVIDIA: Ang Susunod na Malaking Bagay sa EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI sa mga Mobile Application gamit ang .NET MAUI at ONNX Runtime GenAI

Ipinapakita ng solusyong ito kung paano isama ang Generative AI at Large Language Model (LLM) sa mga cross-platform na mobile application gamit ang .NET MAUI (Multi-platform App UI) at ONNX Runtime GenAI. Nagbibigay-daan ang pamamaraang ito sa mga .NET developer na bumuo ng mga sopistikadong mobile application na pinapagana ng AI at katutubong tumatakbo sa mga Android at iOS device.

### Mga Pangunahing Tampok
- Binuo gamit ang .NET MAUI framework, na nagbibigay ng iisang codebase para sa mga Android at iOS application
- Nagbibigay-daan ang integrasyon ng ONNX Runtime GenAI na magpatakbo ng mga generative AI model mismo sa mga mobile device
- Sumusuporta sa iba't ibang hardware accelerator na iniangkop para sa mga mobile device, kabilang ang CPU, GPU, at mga espesyalisadong mobile AI processor
- Mga pag-optimize na partikular sa platform, gaya ng CoreML para sa iOS at NNAPI para sa Android sa pamamagitan ng ONNX Runtime
- Ipinapatupad ang kumpletong siklo ng generative AI, kabilang ang paunang at panghuling pagproseso, inference, pagproseso ng logits, paghahanap at sampling, at pamamahala ng KV cache

### Mga Pakinabang sa Pagbuo
Nagbibigay-daan ang pamamaraan ng .NET MAUI sa mga developer na gamitin ang dati na nilang C# at mga kasanayan sa .NET habang bumubuo ng mga cross-platform na AI application. Sinusuportahan ng ONNX Runtime GenAI framework ang maraming arkitektura ng modelo, kabilang ang Llama, Mistral, Phi, Gemma, at marami pang iba. Pinabibilis ng mga naka-optimize na ARM64 kernel ang INT4 quantized matrix multiplication, kaya mahusay ang performance sa mobile hardware habang napapanatili ang pamilyar na karanasan sa pagbuo gamit ang .NET.

### Mga Gamit
Tamang-tama ang solusyong ito para sa mga developer na gustong bumuo ng mga mobile application na pinapagana ng AI gamit ang mga teknolohiya ng .NET, kabilang ang mga matatalinong chatbot, app para sa pagkilala ng larawan, tool para sa pagsasalin ng wika, at mga sistemang nagbibigay ng personalisadong rekomendasyon na ganap na tumatakbo sa device para sa mas mahusay na pagkapribado at kakayahang gumana offline.

**Alamin Pa**: [Halimbawa ng .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI sa Azure gamit ang Small Language Models Engine

Nakatuon ang EdgeAI solution ng Microsoft na nakabatay sa Azure sa mahusay na pag-deploy ng Small Language Model (SLM) sa mga hybrid na kapaligirang cloud-edge. Pinagdurugtong ng pamamaraang ito ang mga serbisyo ng AI na may lawak ng cloud at ang mga pangangailangan ng pag-deploy sa edge.

### Mga Bentahe ng Arkitektura
- Maayos na integrasyon sa mga serbisyo ng Azure AI
- Magpatakbo ng SLM/LLM at mga multimodal na modelo sa device at sa cloud gamit ang ONNX Runtime
- Na-optimize para sa pag-deploy sa antas ng enterprise
- Suporta para sa tuloy-tuloy na pag-update at pamamahala ng mga modelo

### Mga Gamit
Mahusay ang implementasyon ng Azure EdgeAI sa mga sitwasyong nangangailangan ng pag-deploy ng AI na pang-enterprise at mga kakayahan sa pamamahala sa cloud. Kabilang dito ang matalinong pagproseso ng dokumento, real-time na analytics, at mga hybrid na daloy ng trabaho ng AI na gumagamit kapwa ng mga resource sa cloud at edge computing.

**Alamin Pa**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI gamit ang Windows ML](./windowdeveloper.md)

Ang Windows ML ay makabagong runtime ng Microsoft na na-optimize para sa mabilis na inference ng mga modelo sa device at pinasimpleng pag-deploy; nagsisilbi rin itong pundasyon ng Windows AI Foundry. Nagbibigay-daan ang platform na ito sa mga developer na lumikha ng mga Windows application na pinapagana ng AI at gumagamit sa buong kakayahan ng PC hardware.

### Mga Kakayahan ng Platform
- Gumagana sa lahat ng Windows 11 PC na nagpapatakbo ng bersyong 24H2 (build 26100) o mas bago
- Gumagana sa lahat ng x64 at ARM64 PC hardware, kahit sa mga PC na walang NPU o GPU
- Nagbibigay-daan sa mga developer na gumamit ng sarili nilang mga modelo at mahusay na i-deploy ang mga ito sa iba't ibang silicon partner, kabilang ang AMD, Intel, NVIDIA, at Qualcomm, para sa CPU, GPU, at NPU
- Sa paggamit ng mga infrastructure API, hindi na kailangang gumawa ng maraming build ng app ang mga developer para suportahan ang iba't ibang silicon

### Mga Pakinabang sa Developer
Inililihim ng Windows ML ang mga detalye ng hardware at execution provider, kaya makapagtutuon ka sa pagsusulat ng code mo. Awtomatiko ring ina-update ang Windows ML para suportahan ang pinakabagong mga NPU, GPU, at CPU sa oras na mailabas ang mga ito. Nagbibigay ang platform ng pinag-isang framework para sa pagbuo ng AI sa iba't ibang hardware ecosystem ng Windows.

**Alamin Pa**: 
- [Pangkalahatang-ideya ng Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Gabay sa Pagbuo ng Windows EdgeAI](./windowdeveloper.md) - Komprehensibong gabay sa pagbuo ng Windows Edge AI

## [5. EdgeAI gamit ang mga Foundry Local Application](./foundrylocal.md)

Nagbibigay-daan ang Foundry Local sa mga developer ng Windows at Mac na bumuo ng mga application na Retrieval Augmented Generation (RAG) gamit ang mga lokal na resource sa .NET, na pinagsasama ang mga lokal na language model at kakayahan sa semantic search. Nagbibigay ang pamamaraang ito ng mga solusyon sa AI na nakatuon sa pagkapribado at ganap na gumagana sa lokal na imprastraktura.

### Teknikal na Arkitektura
- Pinagsasama ang Phi language model, Local Embeddings, at Semantic Kernel upang lumikha ng RAG scenario
- Gumagamit ng mga embedding bilang mga vector (array) ng mga floating-point value na kumakatawan sa nilalaman at sa semantikong kahulugan nito
- Nagsisilbing pangunahing tagapag-ugnay ang Semantic Kernel, na pinagsasama ang Phi at Smart Components upang makabuo ng maayos na RAG pipeline
- Suporta para sa mga lokal na vector database, kabilang ang SQLite at Qdrant

### Mga Pakinabang sa Implementasyon
Ang RAG, o Retrieval Augmented Generation, ay magarbong tawag lamang sa “maghanap ng ilang impormasyon at ilagay ito sa prompt.” Tinitiyak ng lokal na implementasyong ito ang pagkapribado ng datos habang nagbibigay ng matatalinong sagot na nakabatay sa mga pasadyang knowledge base. Partikular na kapaki-pakinabang ang paraang ito sa mga sitwasyong pang-enterprise na nangangailangan ng soberanya ng datos at kakayahang gumana offline.

**Alamin Pa**: 
- [Foundry Local](./foundrylocal.md)
- [Mga Halimbawa ng Foundry Local RAG](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Nagbibigay ang Microsoft Foundry Local ng REST server na tugma sa OpenAI at pinapagana ng ONNX Runtime para sa lokal na pagpapatakbo ng mga modelo sa Windows. Nasa ibaba ang isang maikling buod na napatunayan na; sumangguni sa opisyal na dokumentasyon para sa buong detalye.

- Magsimula: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Sanggunian ng CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Buong gabay sa Windows sa repository na ito: [foundrylocal.md](./foundrylocal.md)

Mag-install o mag-upgrade sa Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Tingnan ang mga kategorya ng CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Magpatakbo ng modelo at tuklasin ang dynamic na endpoint:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Para sa halimbawa ng Windows Foundry Local v2.5.0, `qwen3-0.6b` ang CLI alias ang ginagamit. Maaaring mag-iba ang mga model at variant na available depende sa target na device; tingnan ang [gabay sa Foundry Local](./foundrylocal.md) para sa mga detalye ng catalog.

Mabilis na REST check para ilista ang mga modelo (palitan ang PORT batay sa status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Mga tip:
- Integrasyon ng SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Gamitin ang sarili mong modelo (i-compile): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Mga Resource sa Pagbuo ng Windows EdgeAI

Para sa mga developer na partikular na nagta-target sa Windows platform, gumawa kami ng komprehensibong gabay na sumasaklaw sa buong ecosystem ng Windows EdgeAI. Nagbibigay ang resource na ito ng detalyadong impormasyon tungkol sa Windows AI Foundry, kabilang ang mga API, tool, at pinakamahuhusay na kasanayan sa pagbuo ng EdgeAI sa Windows.

### Platform ng Windows AI Foundry
Nagbibigay ang platform ng Windows AI Foundry ng komprehensibong hanay ng mga tool at API na partikular na idinisenyo para sa pagbuo ng Edge AI sa mga Windows device. Kabilang dito ang espesyalisadong suporta para sa hardware na pinabibilis ng NPU, integrasyon ng Windows ML, at mga teknik sa pag-optimize na partikular sa platform.

**Komprehensibong Gabay**: [Gabay sa Pagbuo ng Windows EdgeAI](./windowdeveloper.md)

Saklaw ng gabay na ito ang:
- Pangkalahatang-ideya ng platform ng Windows AI Foundry at mga bahagi nito
- Phi Silica API para sa mahusay na inference sa hardware ng NPU
- Mga Computer Vision API para sa pagproseso ng larawan at OCR
- Integrasyon at pag-optimize ng Windows ML runtime
- Foundry Local CLI para sa lokal na pagbuo at pagsubok
- Mga estratehiya sa pag-optimize ng hardware para sa mga Windows device
- Mga praktikal na halimbawa ng implementasyon at pinakamahuhusay na kasanayan

### [AI Toolkit para sa Pagbuo ng Edge AI](./aitoolkit.md)
Para sa mga developer na gumagamit ng Visual Studio Code, nagbibigay ang AI Toolkit extension ng komprehensibong kapaligiran sa pagbuo na partikular na idinisenyo para sa paggawa, pagsubok, at pag-deploy ng mga Edge AI application. Pinapasimple ng toolkit na ito ang buong daloy ng trabaho sa pagbuo ng Edge AI sa loob ng VS Code.

**Gabay sa Pagbuo**: [AI Toolkit para sa Pagbuo ng Edge AI](./aitoolkit.md)

Saklaw ng gabay ng AI Toolkit ang:
- Pagtuklas at pagpili ng modelo para sa pag-deploy sa edge
- Mga daloy ng trabaho para sa lokal na pagsubok at pag-optimize
- Integrasyon ng ONNX at Ollama para sa mga edge model
- Mga teknik sa pag-convert at quantization ng modelo
- Pagbuo ng agent para sa mga edge scenario
- Pagsusuri at pagsubaybay sa performance
- Paghahanda sa pag-deploy at pinakamahuhusay na kasanayan

## Konklusyon

Ipinapakita ng limang implementasyong ito ng EdgeAI ang pagiging ganap at pagkakaiba-iba ng mga solusyon sa edge AI na makukuha ngayon. Mula sa mga edge device na pinabibilis ng hardware gaya ng Jetson Orin Nano hanggang sa mga software framework gaya ng ONNX Runtime GenAI at Windows ML, walang kapantay ang mga pagpipilian ng mga developer para mag-deploy ng matatalinong application sa edge. 

Ang iisang katangiang taglay ng lahat ng platform na ito ay ang pagpapalawak ng akses sa mga kakayahan ng AI, upang maging abot-kamay ang sopistikadong machine learning para sa mga developer na may iba't ibang antas ng kasanayan at gamit. Bumuo man ng mga mobile application, desktop software, o embedded system, nagbibigay ang mga EdgeAI solution na ito ng pundasyon para sa susunod na henerasyon ng mga matatalinong application na mahusay at pribadong gumagana sa edge.

May natatanging bentahe ang bawat platform: Jetson Orin Nano para sa edge computing na pinabibilis ng hardware, ONNX Runtime GenAI para sa cross-platform na pagbuo ng mobile, Azure EdgeAI para sa integrasyon ng cloud-edge sa enterprise, Windows ML para sa mga katutubong Windows application, at Foundry Local para sa mga implementasyon ng RAG na nakatuon sa pagkapribado. Sama-sama, bumubuo ang mga ito ng komprehensibong ecosystem para sa pagbuo ng EdgeAI.

[Susunod: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->