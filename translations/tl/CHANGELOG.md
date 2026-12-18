# Talaan ng mga pagbabago

Nakadokumento rito ang lahat ng mahahalagang pagbabago sa EdgeAI for Beginners. Gumagamit ang proyektong ito ng mga entry ayon sa petsa at estilo ng Keep a Changelog (Idinagdag, Binago, Inayos, Inalis, Dokumentasyon, Inilipat).

## 2026-12-13

### Binago
- Inilipat ang mga halimbawa ng Azure cloud mula sa may-petsang `2024-08-01-preview` endpoint patungo sa pangkalahatang magagamit na Microsoft Foundry Models v1 API sa `/openai/v1/`.
- Itinaas sa 3.68.0 ang minimum na bersyon ng Python OpenAI SDK sa mga kinakailangan ng kurso at mga halimbawa ng pag-install.
- Idinokumento na produktong GA ang Foundry Local, samantalang Alpha pa rin sa PyPI ang kasalukuyang Python SDK package nito at Preview pa rin ang CLI nito; pinananatili ng kurso ang pinakabagong Python package pin dahil wala pang nabeberipikang GA na release ng Python SDK.
- In-update ang mga dependency pin ng Workshop sa mga pinakabagong release na sumusuporta sa minimum na Python 3.11 ng kurso: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1, at Rich 15.0.0. Nangangailangan ng Python 3.12 ang NumPy 2.5 at scikit-learn 1.10.
- In-update ang `requests` pin ng Module08 sa 2.34.2.
- Inilipat ang RAGAS sample at notebook ng Workshop Session 2 mula sa hindi na ginagamit na `ragas.metrics` mga instance at `evaluate()` tawag tungo sa `ragas.metrics.collections` gamit ang `llm_factory`.
- In-update ang mga halimbawa ng LangChain at Semantic Kernel sa Module08 sample 10 upang gamitin ang LangChain 1.x `create_agent` at ang `async_client` at mga argumentong keyword ng Semantic Kernel `kernel.invoke` , at itinaas ang katugmang minimum na mga kinakailangan.

### Inalis
- Inalis ang hindi na ginagamit na `asyncio` PyPI backport mula sa Module08 samples 09 at 10; kasama na ang `asyncio` sa Python.
- Inalis ang hindi ginagamit na `langchain-community` dependency mula sa Module08 sample 10.

## 2026-12-12

### Binago
- In-update ang mga halimbawa ng Foundry Local CLI upang gamitin ang kasalukuyang `foundry run`, `foundry server`, at mga command na/para sa model cache.
- Nilinaw na nagtatalaga ang Foundry Local ng dynamic na port at dapat gamitin ng mga sample ang endpoint na ipinapakita ng `foundry server status`.
- Inalis ang mga hindi suportadong pahayag tungkol sa pinagsama-samang tagal ng kurso at performance ng Phi Silica.
- In-update ang gabay sa Gemma at Qwen upang maiba ang mga available na timbang ng modelo sa mga tuntunin ng lisensya at tumukoy sa mga kasalukuyang model card.

### Inayos
- Inayos ang pagtutugma ng import sa validation script ng Workshop at ang isang syntax error sa Python.
- In-update ang smoke runner ng Workshop upang patakbuhin ang mga sample bilang mga module at gumamit ng kasalukuyang mga command ng status ng Foundry Local.
- Inayos ang Markdown CLI linter upang payagan ang mga sinusuportahang `foundry model info`, `download`, at mga command na `unload` ; ibinalik ang mga halimbawa ng mga ito sa Ingles at nagdagdag ng mga regression test.
- In-update ang dependency ng Chainlit sa chat sample ng Module08 sa isang kasalukuyang patched release.

## 2025-10-30

### Idinagdag - Komprehensibong Pagpapahusay sa AI Agents ng Module06
- **Integrasyon sa Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Kumpletong seksyon tungkol sa Microsoft Agent Framework para sa pagbuo ng mga agent na handa sa produksyon
  - Mga detalyadong pattern ng integrasyon sa Foundry Local para sa edge deployment
  - Mga halimbawa ng multi-agent orchestration gamit ang mga espesyalisadong SLM model
  - Mga pattern ng enterprise deployment na may pamamahala ng resource at pagsubaybay
  - Mga feature ng seguridad at pagsunod sa pamantayan para sa mga edge agent system
  - Mga halimbawa ng implementasyon sa totoong mundo (retail, healthcare, customer service)

- **Mga Estratehiya sa Pag-deploy ng SLM na Pangproduksiyon**:
  - **Foundry Local**: Kumpletong dokumentasyon ng edge AI runtime na pang-enterprise, kasama ang pag-install, configuration, at mga pattern para sa produksyon
  - **Ollama**: Pinahusay na deployment na nakatuon sa komunidad, na may komprehensibong pagsubaybay at pamamahala ng modelo
  - **VLLM**: Mataas ang performance na inference engine na may mga advanced na pamamaraan sa pag-optimize at mga feature para sa enterprise
  - Mga checklist ng deployment sa produksyon at mga talahanayan ng paghahambing para sa tatlong platform

- **Pagpapahusay sa mga Framework ng SLM na In-optimize para sa Edge**:
  - **ONNX Runtime**: Bagong komprehensibong seksyon para sa cross-platform na deployment ng SLM agent
  - Mga pangkalahatang pattern ng deployment sa Windows, Linux, macOS, iOS, at Android
  - Mga opsyon sa hardware acceleration (CPU, GPU, NPU) na may awtomatikong pagtukoy
  - Mga feature na handa sa produksyon at mga pag-optimize na partikular sa agent
  - Kumpletong mga halimbawa ng implementasyon na isinama sa Microsoft Agent Framework

- **Mga Sanggunian at Karagdagang Babasahin**:
  - Komprehensibong koleksiyon ng mapagkukunan na may mahigit 100 mapagkakatiwalaang sanggunian
  - Mga pangunahing papel sa pananaliksik tungkol sa AI agent at Small Language Model
  - Opisyal na dokumentasyon para sa lahat ng pangunahing framework at tool
  - Mga ulat sa industriya, pagsusuri sa merkado, at teknikal na benchmark
  - Mga mapagkukunang pang-edukasyon, kumperensya, at forum ng komunidad
  - Mga pamantayan, espesipikasyon, at framework para sa pagsunod

### Binago - Pagpapanahon ng Nilalaman ng Module06
- **Pinahusay na mga Layunin sa Pagkatuto**: Idinagdag ang kahusayan sa Microsoft Agent Framework at mga kakayahan sa edge deployment
- **Pagtuon sa Produksyon**: Inilipat ang gabay mula sa mga konsepto tungo sa mga handa nang ipatupad na gabay na may mga halimbawa sa produksyon
- **Mga Halimbawa ng Code**: In-update ang lahat ng halimbawa upang gumamit ng mga makabagong pattern ng SDK at pinakamahuhusay na kasanayan
- **Mga Pattern ng Arkitektura**: Idinagdag ang mga hierarchical na arkitektura ng agent at koordinasyon mula edge hanggang cloud
- **Pag-optimize ng Performance**: Pinahusay gamit ang mga rekomendasyon para sa pamamahala ng resource at awtomatikong pag-scale

### Dokumentasyon - Pagpapahusay sa Estruktura ng Module06
- **Komprehensibong Saklaw sa Agent Framework**: Mula sa mga pangunahing konsepto hanggang sa enterprise deployment
- **Mga Estratehiya sa Deployment para sa Produksyon**: Kumpletong mga gabay para sa Foundry Local, Ollama, at VLLM
- **Cross-Platform na Pag-optimize**: Idinagdag ang ONNX Runtime para sa pangkalahatang deployment
- **Koleksiyon ng mga Mapagkukunan**: Maraming sanggunian para sa patuloy na pagkatuto at implementasyon

### Idinagdag - Pag-update ng Dokumentasyon ng Model Context Protocol sa Module06 (MCP) Dokumentasyon
- **Pagpapanahon ng Panimula sa MCP** (`Module06/03.IntroduceMCP.md`):
  - In-update batay sa pinakabagong espesipikasyon ng MCP mula sa modelcontextprotocol.io (bersyon noong 2025-06-18)
  - Idinagdag ang opisyal na analohiya ng USB-C para sa mga standardized na koneksyon ng AI application
  - In-update ang seksyon ng arkitektura gamit ang opisyal na disenyong may dalawang layer (Data Layer + Transport Layer)
  - Pinahusay ang dokumentasyon ng mga pangunahing primitive sa pamamagitan ng pagdaragdag ng mga server primitive (Tools, Resources, Prompts) at mga client primitive (Sampling, Elicitation, Logging)

- **Komprehensibong mga Sanggunian at Mapagkukunan para sa MCP**:
  - Idinagdag ang **MCP para sa mga Nagsisimula** link (https://aka.ms/mcp-for-beginners) 
  - Opisyal na dokumentasyon at mga espesipikasyon ng MCP (modelcontextprotocol.io)
  - Mga mapagkukunan para sa pag-develop, kabilang ang MCP Inspector at mga reference implementation
  - Mga teknikal na pamantayan (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Idinagdag - Integrasyon ng Qualcomm QNN sa Module04
- **Bagong Seksyon 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Komprehensibong gabay na mahigit 400 linya tungkol sa pinag-isang AI inference framework ng Qualcomm
  - Detalyadong talakayan sa heterogeneous computing (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Pag-optimize na isinasaalang-alang ang hardware para sa mga platform ng Snapdragon, na may matalinong pamamahagi ng workload
  - Mga advanced na pamamaraan ng quantization (INT8, INT16, mixed-precision) para sa deployment sa mobile
  - Pag-optimize ng inference na matipid sa enerhiya para sa mga device na pinatatakbo ng baterya at mga real-time na application
  - Kumpletong gabay sa pag-install, kasama ang pag-set up ng QNN SDK at pag-configure ng kapaligiran
  - Mga praktikal na halimbawa: pag-convert ng PyTorch sa QNN, pag-optimize ng maraming backend, pagbuo ng context binary
  - Mga advanced na pattern ng paggamit: custom na configuration ng backend, dynamic na quantization, pag-profile ng performance
  - Komprehensibong seksyon para sa pag-troubleshoot at mga mapagkukunan ng komunidad

- **Pinahusay na estruktura ng Module04**:
  - In-update ang README.md upang maisama ang 7 progresibong seksyon (dating 6)
  - Idinagdag ang Qualcomm QNN sa talahanayan ng mga benchmark ng performance (5-15x na pagbilis, 50-80% na pagbawas sa memory)
  - Komprehensibong mga resulta ng pagkatuto para sa deployment ng mobile AI at pag-optimize ng enerhiya

### Binago - Mga Update sa Dokumentasyon ng Module04
- **Pagpapahusay sa dokumentasyon ng Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Idinagdag ang komprehensibong seksyong "Olive Recipes Repository" na sumasaklaw sa mahigit 100 paunang binuong recipe para sa pag-optimize
  - Detalyadong saklaw sa mga sinusuportahang pamilya ng modelo (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Mga praktikal na halimbawa ng pag-customize ng recipe at mga ambag ng komunidad
  - Pinahusay gamit ang mga benchmark ng performance at gabay sa integrasyon

- **Muling pagsasaayos ng mga seksyon sa Module04**:
  - Inilipat ang Apple MLX sa Seksyon 5 (dating Seksyon 6)
  - Inilipat ang Workflow Synthesis sa Seksyon 6 (dating Seksyon 7)  
  - Inilagay ang Qualcomm QNN bilang Seksyon 7 (espesyalisadong mobile/pagtuon sa edge)
  - In-update nang naaayon ang lahat ng reference ng file at link sa navigation

### Inayos - Pagpapatunay ng mga Workshop Sample
- **chat_bootstrap.py: pagpapatunay at pagkukumpuni**:
  - Inayos ang sirang import statement (`util.util.workshop_utils` → `util.workshop_utils`)
  - Nilikha ang nawawalang `__init__.py` sa util package para sa wastong paglutas ng Python module
  - Na-install ang mga kinakailangang dependency (openai, foundry-local-sdk) sa kapaligiran ng conda
  - Matagumpay na napatunayan ang pagpapatakbo ng sample gamit ang default at custom na prompt
  - Kinumpirma ang integrasyon sa serbisyo ng Foundry Local at paglo-load ng modelo (phi-4-mini na may CUDA optimization)

### Dokumentasyon - Komprehensibong mga Update sa Gabay
- **Kumpletong muling pagsasaayos ng README.md ng Module04**:
  - Idinagdag ang Qualcomm QNN bilang pangunahing framework ng pag-optimize, kasama ng OpenVINO, Olive, MLX
  - In-update ang mga resulta ng pagkatuto sa kabanata upang maisama ang deployment ng mobile AI at pag-optimize ng enerhiya
  - Pinahusay ang talahanayan ng paghahambing ng performance gamit ang mga sukatan ng QNN at mga kaso ng paggamit sa mobile/at edge
  - Pinanatili ang lohikal na pagkakasunod-sunod mula sa mga solusyon para sa enterprise hanggang sa mga pag-optimize na partikular sa platform

- **Mga cross-reference at navigation**:
  - In-update ang lahat ng panloob na link at reference ng file para sa bagong pagnunumero ng mga seksyon
  - Pinahusay ang paglalarawan ng workflow synthesis upang maisama ang mga kapaligiran sa mobile, desktop, at cloud
  - Idinagdag ang komprehensibong mga link ng mapagkukunan para sa ecosystem ng developer ng Qualcomm

## 2025-10-08

### Idinagdag - Komprehensibong Pag-update ng Workshop
- **Kumpletong muling pagsulat ng README.md ng Workshop**:
  - Idinagdag ang komprehensibong panimula na nagpapaliwanag sa halaga ng Edge AI (privacy, performance, gastos)
  - Bumuo ng 6 na pangunahing layunin sa pagkatuto na may detalyadong mga kakayahan
  - Idinagdag ang talahanayan ng mga resulta ng pagkatuto kasama ang mga maihahatid na output at matriks ng kakayahan
  - Isinama ang seksyon ng mga kasanayang handa para sa karera, na may kaugnayan sa industriya
  - Idinagdag ang gabay sa mabilisang pagsisimula kasama ang mga paunang kailangan at 3-hakbang na pag-setup
  - Gumawa ng mga talahanayan ng mapagkukunan para sa mga Python sample (8 file na may mga oras ng pagpapatakbo)
  - Idinagdag ang talahanayan ng mga Jupyter notebook (8 notebook na may mga antas ng kahirapan)
  - Gumawa ng talahanayan ng dokumentasyon (7 pangunahing dokumento na may gabay na "Kailan Gagamitin")
  - Idinagdag ang mga rekomendasyon sa landas ng pagkatuto para sa iba't ibang antas ng kasanayan

- **Imprastraktura para sa pagpapatunay at pagsubok ng Workshop**:
  - Nilikha ang `scripts/validate_samples.py` - Komprehensibong tool sa pagpapatunay para sa syntax, mga import, at pinakamahuhusay na kasanayan
  - Nilikha ang `scripts/test_samples.py` - Smoke test runner para sa lahat ng Python sample
  - Idinagdag ang dokumentasyon ng pagpapatunay sa `scripts/README.md`

- **Komprehensibong dokumentasyon**:
  - Nilikha ang `SAMPLES_UPDATE_SUMMARY.md` - Detalyadong gabay na mahigit 400 linya na sumasaklaw sa lahat ng pagpapahusay
  - Nilikha ang `UPDATE_COMPLETE.md` - Buod para sa ehekutibo ng pagkumpleto ng update
  - Nilikha ang `QUICK_REFERENCE.md` - Mabilisang sanggunian para sa Workshop

### Binago - Pagpapanahon ng mga Python Sample ng Workshop
- **In-update ang lahat ng 8 Python sample gamit ang pinakamahuhusay na kasanayan**:
  - Pinahusay ang paghawak ng error sa pamamagitan ng mga try-except block sa lahat ng I/at O operation
  - Idinagdag ang mga type hint at komprehensibong docstring
  - Ipinatupad ang pare-parehong pattern ng [INFO]/[ERROR]/[RESULT] pag-log
  - Pinrotektahan ang mga opsyonal na import at nagdagdag ng mga tagubilin sa pag-install
  - Pinahusay ang feedback sa user sa lahat ng sample

- **session01/chat_bootstrap.py**:
  - Pinahusay ang pagsisimula ng client gamit ang komprehensibong mga mensahe ng error
  - Pinahusay ang paghawak ng error sa streaming sa pamamagitan ng pagpapatunay ng chunk
  - Pinahusay ang paghawak ng exception kapag hindi available ang serbisyo

- **session02/rag_pipeline.py**:
  - Idinagdag ang mga import guard para sa sentence-transformers kasama ang mga tagubilin sa pag-install
  - Pinahusay ang paghawak ng error sa mga operasyon ng embedding at generation
  - Pinahusay ang pag-format ng output gamit ang mga nakabalangkas na resulta

- **session02/rag_eval_ragas.py**:
  - Pinrotektahan ang mga opsyonal na import (ragas, datasets) gamit ang mga mensahe ng error na madaling maunawaan ng user
  - Idinagdag ang paghawak ng error para sa mga sukatan ng pagsusuri
  - Pinahusay ang pag-format ng output para sa mga resulta ng pagsusuri

- **session03/benchmark_oss_models.py**:
  - Ipinatupad ang maayos na pagpapahina ng paggana (nagpapatuloy kahit pumalya ang mga modelo)
  - Idinagdag ang detalyadong pag-uulat ng progreso at paghawak ng error para sa bawat modelo
  - Pinahusay ang pagkalkula ng mga estadistika gamit ang komprehensibong pagbawi mula sa error

- **session04/model_compare.py**:
  - Idinagdag ang mga type hint (Mga uri ng ibinabalik na Tuple)
  - Pinahusay ang pag-format ng output gamit ang mga nakabalangkas na resulta ng JSON
  - Ipinatupad ang paghawak ng error para sa bawat modelo kasama ang pagbawi mula sa error

- **session05/agents_orchestrator.py**:
  - Pinahusay ang Agent.act() gamit ang komprehensibong mga docstring
  - Idinagdag ang paghawak ng error sa pipeline kasama ang sunod-sunod na pag-log sa bawat yugto
  - Pinahusay ang pamamahala ng memory at pagsubaybay sa estado

- **session06/models_router.py**:
  - Pinahusay ang dokumentasyon ng function para sa lahat ng component ng routing
  - Idinagdag ang detalyadong pag-log sa() function na route
  - Pinahusay ang output ng test gamit ang mga nakabalangkas na resulta

- **session06/models_pipeline.py**:
  - Idinagdag ang paghawak ng error sa chat() helper function
  - Pinahusay ang pipeline() sa pamamagitan ng pag-log sa bawat yugto at pag-uulat ng progreso
  - Pinahusay ang main() gamit ang komprehensibong pagbawi mula sa error

### Dokumentasyon - Pagpapahusay sa Dokumentasyon ng Workshop
- In-update ang pangunahing README.md at idinagdag ang seksyon ng Workshop na nagbibigay-diin sa praktikal na landas ng pagkatuto
- Pinahusay ang STUDY_GUIDE.md sa pamamagitan ng komprehensibong seksyon ng Workshop, na kinabibilangan ng:
  - Mga layunin sa pagkatuto at mga pokus na pag-aaralan
  - Mga tanong para sa sariling pagtatasa
  - Mga praktikal na pagsasanay na may pagtatantiya ng oras
  - Paglalaan ng oras para sa masinsinan at part-time na pag-aaral
  - Idinagdag ang Workshop sa template ng pagsubaybay sa progreso
- In-update ang gabay sa paglalaan ng oras mula 20 oras tungo sa 30 oras (kasama ang Workshop)
- Idinagdag sa README ang mga paglalarawan ng Workshop sample at mga resulta ng pagkatuto

### Inayos
- Nilutas ang hindi magkakatugmang pattern ng paghawak ng error sa mga Workshop sample
- Inayos ang mga error sa pag-import ng opsyonal na dependency sa pamamagitan ng wastong guard
- Itinama ang mga nawawalang type hint sa mahahalagang function
- Tinugunan ang kakulangan ng feedback sa user sa mga sitwasyon ng error
- Inayos ang mga isyu sa pagpapatunay sa pamamagitan ng komprehensibong imprastraktura ng pagsubok

---

## 2025-09-23

### Mga pagbabago - Modernisasyon ng Major Module 08
- **Komprehensibong pag-aayon sa mga pattern ng Microsoft Foundry-Local repository**
  - In-update ang lahat ng halimbawa ng code upang gamitin ang makabago `FoundryLocalManager` at integrasyon ng OpenAI SDK
  - Pinalitan ang hindi na ginagamit na manu-manong `requests` mga tawag gamit ang wastong paggamit ng SDK
  - Iniayon ang mga pattern ng implementasyon sa opisyal na dokumentasyon at mga sample ng Microsoft

- **Modernisasyon ng 05.AIPoweredAgents.md**:
  - In-update ang orkestrasyon ng maraming ahente upang gumamit ng mga makabagong pattern ng SDK
  - Pinahusay ang implementasyon ng coordinator gamit ang mga advanced na feature (mga feedback loop, pagsubaybay sa performance)
  - Nagdagdag ng komprehensibong paghawak ng error at pagsusuri sa kalusugan ng serbisyo
  - Isinama ang wastong mga sanggunian sa mga lokal na sample (`samples/05/multi_agent_orchestration.ipynb`)
  - In-update ang mga halimbawa ng pagtawag ng function upang gumamit ng makabagong `tools` parameter sa halip na hindi na ginagamit na `functions`
  - Nagdagdag ng mga pattern na handa para sa produksyon, kasama ang pagsubaybay at pagtatala ng mga istatistika

- **Kumpletong muling pagsulat ng 06.ModelsAsTools.md**:
  - Pinalitan ang batayang registry ng tool ng matalinong router ng modelo
  - Nagdagdag ng pagpili ng modelo batay sa mga keyword para sa iba't ibang uri ng gawain (pangkalahatan, pangangatwiran, code, malikhain)
  - Isinama ang configuration batay sa environment na may nababagong pagtatalaga ng modelo
  - Pinahusay gamit ang komprehensibong pagsubaybay sa kalusugan ng serbisyo at paghawak ng error
  - Nagdagdag ng mga pattern para sa deployment sa produksyon, kasama ang pagsubaybay sa mga kahilingan at performance
  - Iniayon sa lokal na implementasyon sa `samples/06/router.py` at `samples/06/model_router.ipynb`

- **Mga pagpapahusay sa istruktura ng dokumentasyon**:
  - Nagdagdag ng mga seksyong pangkalahatang-ideya na nagbibigay-diin sa modernisasyon at pag-aayon sa SDK
  - Pinahusay gamit ang mga emoji at mas maayos na pag-format para mas madaling basahin
  - Nagdagdag ng wastong mga sanggunian sa mga lokal na sample file sa buong dokumentasyon
  - Nagsama ng gabay sa implementasyon at pinakamahuhusay na kagawian na handa para sa produksyon

### Idinagdag
- Mga komprehensibong seksyong pangkalahatang-ideya sa mga file ng Module 08 na nagbibigay-diin sa integrasyon ng makabagong SDK
- Mga tampok ng arkitektura na nagpapakita ng mga advanced na feature (mga sistemang maraming ahente, matalinong pagruruta)
- Mga direktang sanggunian sa mga lokal na implementasyon ng sample para sa aktuwal na pagsubok
- Gabay sa deployment sa produksyon na may mga pattern para sa pagsubaybay at paghawak ng error
- Mga interaktibong halimbawa ng Jupyter notebook na may mga advanced na feature at benchmark

### Inayos
- Mga hindi pagtutugma sa pagitan ng dokumentasyon at aktuwal na mga implementasyon ng sample
- Mga lumang pattern ng paggamit ng SDK sa buong Module 08
- Mga nawawalang sanggunian sa komprehensibong lokal na library ng sample
- Hindi magkakatugmang paraan ng implementasyon sa iba't ibang seksyon

---

## 2025-09-18

### Idinagdag
- Module 08: Microsoft Foundry Local – Kumpletong Toolkit para sa Developer
  - Anim na sesyon: pag-setup, integrasyon ng Azure AI Foundry, mga open-source na modelo, mga makabagong demo, mga ahente, at mga modelo bilang tool
  - Mga sample na maaaring patakbuhin sa `Module08/samples/01`–`06` na may mga tagubilin para sa Windows cmd
    - `01` Mabilisang REST chat (`chat_quickstart.py`)
    - `02` Mabilisang pagsisimula ng SDK gamit ang OpenAI/Suporta para sa Foundry Local at Azure OpenAI (`sdk_quickstart.py`)
    - `03` Paglilista at pag-benchmark gamit ang CLI (`list_and_bench.cmd`)
    - `04` Demo ng Chainlit (`app.py`)
    - `05` Orkestrasyon ng maraming ahente (`python -m samples.05.agents.coordinator`)
    - `06` Router ng mga modelo bilang tool (`router.py`)
- Suporta para sa Azure OpenAI sa sample ng SDK ng Session 2, na may configuration ng mga environment variable
- `.vscode/settings.json` upang ituro sa `Module08/.venv` at mapahusay ang resolusyon ng pagsusuri sa Python
- `.env` gamit ang `PYTHONPATH` pahiwatig para sa VS Code/kaalaman ng Pylance

### Binago
- Na-update ang default na modelo sa `phi-4-mini` sa dokumentasyon at mga sample ng Module 08; inalis ang mga natitirang `phi-3.5` pagbanggit sa loob ng Module 08
- Mga pagpapahusay sa router (`Module08/samples/06/router.py`) :
  - Pagtuklas ng endpoint sa pamamagitan ng `foundry service status` gamit ang pag-parse ng regex
  - `/v1/models` pagsusuri sa kalusugan sa pagsisimula
  - Registry ng modelo na maaaring i-configure sa pamamagitan ng environment (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Na-update ang mga kinakailangan: `Module08/requirements.txt` kasama na ngayon ang `openai` (kasama ng `requests`, `chainlit`)
- Nilinaw ang gabay sa sample ng Chainlit at nagdagdag ng gabay sa pag-troubleshoot; resolusyon ng import gamit ang mga setting ng workspace

### Inayos
- Nalutas ang mga isyu sa import:
  - Hindi na umaasa ang router sa hindi umiiral na `utils` module; isinama na rito ang mga function
  - Gumagamit ang coordinator ng relative import (`from .specialists import ...`) at tinatawag ito sa pamamagitan ng path ng module
  - VS Code/Configuration ng Pylance upang malutas ang `chainlit` at mga import ng package
- Itinama ang maliit na typo sa `STUDY_GUIDE.md` at nagdagdag ng saklaw para sa Module 08

### Inalis
- Tinanggal ang hindi ginagamit na `Module08/infra/obs.py` at inalis ang walang laman na `infra/` direktoryo; pinanatili sa dokumentasyon bilang opsyonal ang mga pattern ng observability

### Inilipat
- Pinagsama-sama ang mga demo ng Module 08 sa ilalim ng `Module08/samples` na may mga folder na nakaayos ayon sa numero ng sesyon
  - Inilipat ang Chainlit app sa `samples/04`
  - Inilipat ang mga ahente sa `samples/05` at nagdagdag ng `__init__.py` mga file para sa resolusyon ng package

### Mga dokumento
- Pinayaman ang mga dokumento ng sesyon ng Module 08 at lahat ng README ng sample gamit ang mga sanggunian sa Microsoft Learn at mga pinagkakatiwalaang vendor
- `Module08/README.md` na-update kasama ang Pangkalahatang-ideya ng mga Sample, configuration ng router, at mga tip sa pagpapatunay
- `Module07/README.md` Pinatunayan ang seksyon ng Windows Foundry Local batay sa dokumentasyon ng Learn
- `STUDY_GUIDE.md` na-update:
  - Idinagdag ang Module 08 sa pangkalahatang-ideya, mga iskedyul, at tracker ng progreso
  - Nagdagdag ng komprehensibong seksyon ng Mga Sanggunian (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Pangkasaysayan (buod)
- Itinatag ang arkitektura ng kurso at mga module (Mga Module 01–07)
- Paulit-ulit na modernisasyon ng nilalaman, estandardisasyon ng pag-format, at pagdaragdag ng mga case study
- Pinalawak ang saklaw ng mga framework para sa optimization (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Hindi pa inilalabas / Backlog (mga panukala)
- Opsyonal na mga smoke test sa bawat sample upang patunayan ang availability ng Foundry Local
- Suriin ang mga salin upang maiayon ang mga pagtukoy sa modelo (hal., `phi-4-mini`) kung naaangkop
- Magdagdag ng minimum na configuration ng pyright kung mas gusto ng mga team ang mahigpit na pagsusuri sa buong workspace

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->