# Kabanata 03: Pag-deploy ng Small Language Models (SLMs)

Tinatalakay ng komprehensibong kabanatang ito ang buong siklo ng buhay ng Small Language Models (SLMs) na deployment, kabilang ang mga teoretikal na pundasyon, praktikal na estratehiya sa implementasyon, at mga naka-container na solusyong handa para sa produksyon. Hinati ang kabanata sa tatlong sunod-sunod na seksyon na gagabay sa mga mambabasa mula sa mga pangunahing konsepto hanggang sa mga mas masalimuot na sitwasyon ng deployment.

## Istruktura ng Kabanata at Landas ng Pagkatuto

### **[Seksyon 1: Advanced na Pagkatuto sa SLM — Mga Pundasyon at Pag-optimize](./01.SLMAdvancedLearning.md)**
Itinatatag sa pambungad na seksyon ang teoretikal na batayan para maunawaan ang Small Language Models at ang estratehikong kahalagahan ng mga ito sa mga edge AI deployment. Saklaw ng seksyong ito ang:

- **Balangkas ng Pag-uuri ng mga Parameter**: Detalyadong pagtalakay sa mga kategorya ng SLM, mula sa Micro SLM (100M-1.4B na parameter) hanggang sa Medium SLM (14B-30B na parameter), na may partikular na pagtutuon sa mga modelong gaya ng Phi-4-mini-3.8B, seryeng Qwen3, at Google Gemma3, kabilang ang mga kinakailangan sa hardware at pagsusuri sa konsumo ng memory para sa bawat antas ng modelo
- **Mga Advanced na Teknik sa Pag-optimize**: Komprehensibong pagtalakay sa mga pamamaraan ng quantization gamit ang mga framework na Llama.cpp, Microsoft Olive, at Apple MLX, kabilang ang makabagong 1-bit quantization ng BitNET at mga praktikal na halimbawa ng code na nagpapakita ng mga pipeline ng quantization at resulta ng benchmarking
- **Mga Estratehiya sa Pagkuha ng Modelo**: Masusing pagsusuri sa ecosystem ng Hugging Face at Model Catalog ng Azure AI Foundry para sa deployment ng SLM na pang-enterprise, kasama ang mga sample ng code para sa programatikong pag-download, pagpapatunay, at pag-convert ng format ng modelo
- **Mga API para sa Developer**: Mga halimbawa ng code sa Python, C++, at C# na nagpapakita kung paano mag-load ng mga modelo, magsagawa ng inference, at magsama sa mga sikat na framework gaya ng PyTorch, TensorFlow, at ONNX Runtime

Binibigyang-diin sa pundasyong seksyong ito ang balanse ng kahusayan sa operasyon, kakayahang umangkop sa deployment, at pagiging matipid na dahilan kung bakit mainam ang mga SLM para sa edge computing, kasama ang mga praktikal na halimbawa ng code na direktang maipapatupad ng mga developer sa kanilang mga proyekto.

### **[Seksyon 2: Deployment sa Lokal na Kapaligiran — Mga Solusyong Prayoridad ang Privacy](./02.DeployingSLMinLocalEnv.md)**
Mula sa teorya, tumutungo ang ikalawang seksyon sa praktikal na implementasyon, na nakatuon sa mga estratehiya ng lokal na deployment na nagbibigay-prayoridad sa soberanya ng datos at kalayaan sa operasyon. Kabilang sa mahahalagang paksa ang:

- **Pangkalahatang Platform ng Ollama**: Komprehensibong pagtalakay sa deployment sa iba't ibang platform, na nagbibigay-diin sa mga workflow na madaling gamitin ng mga developer, pamamahala sa siklo ng buhay ng modelo, at pag-customize gamit ang Modelfiles, kabilang ang kumpletong mga halimbawa ng integrasyon sa REST API at mga script para sa CLI automation
- **Microsoft Foundry Local**: Mga solusyon sa deployment na pang-enterprise, na may pag-optimize batay sa ONNX, integrasyon sa Windows ML, at komprehensibong mga tampok sa seguridad, kasama ang mga halimbawa ng code sa C# at Python para sa integrasyon sa mga native na application
- **Paghahambing na Pagsusuri**: Detalyadong paghahambing ng mga framework na sumasaklaw sa teknikal na arkitektura, mga katangian ng performance, at mga alituntunin sa pag-optimize para sa mga sitwasyon ng paggamit, kasama ang benchmark code para suriin ang bilis ng inference at paggamit ng memory sa iba't ibang hardware
- **Integrasyon ng API**: Mga sample na application na nagpapakita kung paano bumuo ng mga web service, chat application, at pipeline sa pagproseso ng datos gamit ang mga lokal na SLM deployment, na may mga halimbawa ng code sa Node.js at Python Flask/FastAPI, at ASP.NET Core
- **Mga Framework sa Pagsubok**: Mga awtomatikong paraan ng pagsubok para sa pagtitiyak ng kalidad ng modelo, kabilang ang mga halimbawa ng unit test at integration test para sa mga implementasyon ng SLM

Nagbibigay ang seksyong ito ng praktikal na gabay sa mga organisasyong nagnanais magpatupad ng mga solusyon sa AI na nangangalaga sa privacy habang pinananatili ang ganap na kontrol sa kanilang kapaligiran ng deployment, kasama ang mga handa nang gamiting sample ng code na maaaring iangkop ng mga developer sa kanilang partikular na mga kinakailangan.

### **[Seksyon 3: Deployment sa Cloud gamit ang mga Container — Mga Solusyon para sa Produksyong Malakihan](./03.DeployingSLMinCloud.md)**
Nagtatapos ang kabanata sa mga advanced na estratehiya sa deployment gamit ang mga container, na nagtatampok sa Phi-4-mini-instruct ng Microsoft bilang pangunahing case study. Saklaw ng seksyong ito ang:

- **Deployment gamit ang vLLM**: Pag-optimize ng high-performance inference gamit ang mga API na katugma ng OpenAI, advanced na pagpapabilis ng GPU, at konfigurasyong pang-produksyon, kabilang ang kumpletong Dockerfiles, mga manifest para sa Kubernetes, at mga parameter para sa pag-tune ng performance
- **Orkestrasyon ng Container ng Ollama**: Pinasimpleng mga workflow sa deployment gamit ang Docker Compose, mga variant para sa pag-optimize ng modelo, at integrasyon ng web UI, kasama ang mga halimbawa ng CI/at CD pipeline para sa awtomatikong deployment at pagsubok
- **Implementasyon ng ONNX Runtime**: Deployment na na-optimize para sa edge, kasama ang komprehensibong conversion ng modelo, mga estratehiya sa quantization, at pagiging tugma sa iba't ibang platform, kabilang ang mga detalyadong sample ng code para sa pag-optimize at pag-deploy ng modelo
- **Pagsubaybay at Observability**: Implementasyon ng mga dashboard ng Prometheus/at Grafana na may mga custom na sukatan para sa pagsubaybay sa performance ng SLM, kabilang ang mga konfigurasyon ng alerto at pagsasama-sama ng mga log
- **Pagbabalanse ng Load at Pag-scale**: Mga praktikal na halimbawa ng mga estratehiya sa horizontal at vertical scaling, kasama ang mga konfigurasyon ng autoscaling batay sa CPU/paggamit ng GPU at mga pattern ng kahilingan
- **Pagpapatibay ng Seguridad**: Mga pinakamahusay na kasanayan sa seguridad ng container, kabilang ang pagbabawas ng mga pribilehiyo, mga patakaran sa network, at pamamahala ng mga lihim para sa mga API key at kredensyal sa pag-access ng modelo

Inilalahad ang bawat paraan ng deployment kasama ang kumpletong mga halimbawa ng konfigurasyon, mga pamamaraan ng pagsubok, mga checklist para sa kahandaan sa produksyon, at mga template ng infrastructure-as-code na direktang magagamit ng mga developer sa kanilang mga workflow sa deployment.

## Mahahalagang Kinalabasan ng Pagkatuto

Sa pagtatapos ng kabanatang ito, magiging bihasa ang mga mambabasa sa:

1. **Estratehikong Pagpili ng Modelo**: Pag-unawa sa mga hangganan ng parameter at pagpili ng mga angkop na SLM batay sa mga limitasyon sa resource at kinakailangan sa performance
2. **Kahusayan sa Pag-optimize**: Pagpapatupad ng mga advanced na teknik sa quantization sa iba't ibang framework upang makamit ang pinakamainam na balanse ng performance at kahusayan
3. **Kakayahang Umangkop sa Deployment**: Pagpili sa pagitan ng mga lokal na solusyong nakatuon sa privacy at mga scalable na deployment gamit ang container, batay sa mga pangangailangan ng organisasyon
4. **Kahandaan para sa Produksyon**: Pag-configure ng mga sistema ng pagsubaybay, seguridad, at scaling para sa mga SLM deployment na pang-enterprise

## Praktikal na Pagtutuon at mga Aplikasyon sa Tunay na Mundo

Nanatiling lubos na nakatuon sa praktikal na aplikasyon ang buong kabanata, at nagtatampok ito ng:

- **Mga Halimbawa ng Aktuwal na Pagsasagawa**: Kumpletong mga configuration file, pamamaraan ng pagsubok sa API, at mga script para sa deployment
- **Benchmarking ng Performance**: Detalyadong paghahambing ng bilis ng inference, paggamit ng memory, at mga kinakailangan sa resource
- **Mga Pagsasaalang-alang sa Seguridad**: Mga kasanayan sa seguridad na pang-enterprise, mga framework para sa pagsunod sa mga pamantayan, at mga estratehiya sa proteksiyon ng datos
- **Mga Pinakamahusay na Kasanayan**: Mga alituntuning subok na sa produksyon para sa pagsubaybay, pag-scale, at pagpapanatili

## Pananaw na Handa sa Hinaharap

Nagtatapos ang kabanata sa mga pananaw tungkol sa mga umuusbong na trend sa hinaharap, kabilang ang:

- Mga advanced na arkitektura ng modelo na may mas mahusay na mga ratio ng kahusayan
- Mas malalim na integrasyon sa hardware gamit ang mga espesyal na AI accelerator
- Pag-unlad ng ecosystem tungo sa estandardisasyon at interoperability
- Mga pattern ng pag-aampon sa enterprise na dulot ng mga kinakailangan sa privacy at pagsunod sa mga regulasyon

Tinitiyak ng komprehensibong paraang ito na handang-handa ang mga mambabasa na harapin kapwa ang kasalukuyang mga hamon sa deployment ng SLM at ang mga pag-unlad sa teknolohiya sa hinaharap, at makagawa ng mga matalinong pasyang naaayon sa mga partikular na kinakailangan at limitasyon ng kanilang organisasyon.

Nagsisilbi ang kabanata kapwa bilang praktikal na gabay para sa agarang implementasyon at bilang estratehikong sanggunian para sa pangmatagalang pagpaplano ng deployment ng AI, at binibigyang-diin nito ang mahalagang balanse ng kakayahan, kahusayan, at kahusayan sa operasyon na siyang batayan ng matagumpay na mga SLM deployment.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->