# Poglavlje 04: Pretvorba formata modela i kvantizacija – pregled poglavlja

Pojava EdgeAI-ja učinila je pretvorbu formata modela i kvantizaciju ključnim tehnologijama za implementaciju naprednih mogućnosti strojnog učenja na uređajima s ograničenim resursima. Ovo sveobuhvatno poglavlje pruža cjelovit vodič za razumijevanje, implementaciju i optimizaciju modela za implementaciju na rubnim uređajima.

## 📚 Struktura poglavlja i put učenja

Ovo je poglavlje podijeljeno u sedam progresivnih odjeljaka, od kojih se svaki nadovezuje na prethodni kako bi se steklo sveobuhvatno razumijevanje optimizacije modela za rubno računalstvo:

---

## [Odjeljak 1: Osnove pretvorbe formata modela i kvantizacije](./01.Introduce.md)

### 🎯 Pregled
Ovaj temeljni odjeljak postavlja teorijski okvir za optimizaciju modela u okruženjima rubnog računalstva te obuhvaća kvantizaciju s preciznošću od 1 do 8 bita i ključne strategije pretvorbe formata.

**Ključne teme:**
- Okvir za klasifikaciju preciznosti (iznimno niska, niska i srednja preciznost)
- Prednosti formata GGUF i ONNX te primjeri njihove upotrebe
- Prednosti kvantizacije za operativnu učinkovitost i fleksibilnost implementacije
- Mjerila performansi i usporedbe memorijskog otiska

**Ishodi učenja:**
- Razumjeti granice i klasifikacije kvantizacije
- Prepoznati odgovarajuće tehnike pretvorbe formata
- Naučiti napredne strategije optimizacije za implementaciju na rubnim uređajima

---

## [Odjeljak 2: Vodič za implementaciju Llama.cpp](./02.Llamacpp.md)

### 🎯 Pregled
Sveobuhvatan vodič za implementaciju Llama.cpp, moćnog C++ okvira koji omogućuje učinkovito zaključivanje velikih jezičnih modela uz minimalno postavljanje na raznim hardverskim konfiguracijama.

**Ključne teme:**
- Instalacija na platformama Windows, macOS i Linux
- Pretvorba u format GGUF i različite razine kvantizacije (Q2_K do Q8_0)
- Hardversko ubrzanje uz CUDA, Metal, OpenCL i Vulkan
- Integracija s Pythonom i strategije za produkcijsku implementaciju

**Ishodi učenja:**
- Ovladati instalacijom na različitim platformama i izgradnjom iz izvornog koda
- Implementirati tehnike kvantizacije i optimizacije modela
- Implementirati modele u poslužiteljskom načinu rada uz integraciju REST API-ja

---

## [Odjeljak 3: Paket za optimizaciju Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Pregled
Upoznavanje s alatom Microsoft Olive, alatom za optimizaciju modela koji uvažava hardver i sadrži više od 40 ugrađenih komponenti za optimizaciju, namijenjenim implementaciji modela na različitim hardverskim platformama na razini poduzeća.

**Ključne teme:**
- Značajke automatske optimizacije s dinamičkom i statičkom kvantizacijom
- Inteligencija koja uvažava hardver za implementaciju na CPU-u, GPU-u i NPU-u
- Podrška za popularne modele (Llama, Phi, Qwen, Gemma) spremno za upotrebu
- Integracija za poduzeća s Azure ML-om i produkcijskim tijekovima rada

**Ishodi učenja:**
- Iskoristiti automatiziranu optimizaciju za različite arhitekture modela
- Implementirati strategije za višeplatformsku implementaciju
- Uspostaviti cjevovode za optimizaciju spremne za poduzeća

---

## [Odjeljak 4: Paket za optimizaciju alata OpenVINO](./04.openvino.md)

### 🎯 Pregled
Sveobuhvatan pregled Intelova alata OpenVINO, platforme otvorenog koda za implementaciju AI rješenja visokih performansi u oblaku, lokalnim okruženjima i na rubnim uređajima, s naprednim okvirom za kompresiju neuronskih mreža (NNCF) mogućnostima.

**Ključne teme:**
- Višeplatformska implementacija s hardverskim ubrzanjem (CPU, GPU, VPU, AI akceleratori)
- Okvir za kompresiju neuronskih mreža (NNCF) za naprednu kvantizaciju i obrezivanje
- OpenVINO GenAI za optimizaciju i implementaciju velikih jezičnih modela
- Mogućnosti poslužitelja modela na razini poduzeća i skalabilne strategije implementacije

**Ishodi učenja:**
- Ovladati tijekovima rada za pretvorbu i optimizaciju modela u OpenVINO-u
- Implementirati napredne tehnike kvantizacije uz NNCF
- Implementirati optimizirane modele na različitim hardverskim platformama uz Model Server

---

## [Odjeljak 5: Detaljan pregled okvira Apple MLX](./05.AppleMLX.md)

### 🎯 Pregled
Sveobuhvatan pregled okvira Apple MLX, revolucionarnog okvira posebno osmišljenog za učinkovito strojno učenje na uređajima Apple Silicon, s naglaskom na mogućnosti velikih jezičnih modela i lokalnu implementaciju.

**Ključne teme:**
- Prednosti arhitekture objedinjene memorije i Metal Performance Shaders
- Podrška za modele LLaMA, Mistral, Phi-3, Qwen i Code Llama
- Fino ugađanje LoRA-om za učinkovitu prilagodbu modela
- Integracija s Hugging Faceom i podrška za kvantizaciju (4-bitna i 8-bitna)

**Ishodi učenja:**
- Ovladati optimizacijom za Apple Silicon pri implementaciji LLM-ova
- Implementirati tehnike finog ugađanja i prilagodbe modela
- Izraditi poslovne AI aplikacije s poboljšanim značajkama zaštite privatnosti

---

## [Odjeljak 6: Sinteza tijeka rada za razvoj Edge AI-ja](./06.workflow-synthesis.md)

### 🎯 Pregled
Sveobuhvatna sinteza svih okvira za optimizaciju u objedinjene tijekove rada, matrice odlučivanja i najbolje prakse za produkcijski spremnu implementaciju Edge AI-ja na različitim platformama i za različite slučajeve upotrebe, uključujući mobilna, stolna i oblačna okruženja.

**Ključne teme:**
- Arhitektura objedinjenog tijeka rada koja integrira više okvira za optimizaciju
- Stabla odlučivanja za odabir okvira i analiza kompromisa u performansama
- Provjera spremnosti za produkciju i sveobuhvatne strategije implementacije
- Strategije za prilagodbu budućim hardverskim platformama i arhitekturama modela

**Ishodi učenja:**
- Ovladati sustavnim odabirom okvira na temelju zahtjeva i ograničenja
- Implementirati produkcijske cjevovode Edge AI-ja uz sveobuhvatan nadzor
- Osmisliti prilagodljive tijekove rada koji se razvijaju u skladu s novim tehnologijama i zahtjevima

---

## [Odjeljak 7: Paket za optimizaciju Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Pregled
Sveobuhvatan pregled Qualcomma QNN-a (Qualcommove neuronske mreže), objedinjenog okvira za zaključivanje umjetne inteligencije osmišljenog za iskorištavanje heterogene računalne arhitekture Qualcomma, uključujući NPU Hexagon, GPU Adreno i CPU Kryo, radi maksimalnih performansi i energetske učinkovitosti na mobilnim i rubnim uređajima.

**Ključne teme:**
- Heterogeno računalstvo s objedinjenim pristupom NPU-u, GPU-u i CPU-u
- Optimizacija za platforme Snapdragon koja uvažava hardver i omogućuje inteligentnu raspodjelu radnih opterećenja
- Napredne tehnike kvantizacije (INT8, INT16, mješovita preciznost) za implementaciju na mobilnim uređajima
- Energetski učinkovito zaključivanje optimizirano za uređaje na baterijsko napajanje i aplikacije u stvarnom vremenu

**Ishodi učenja:**
- Ovladati hardverskim ubrzanjem Qualcomm za implementaciju mobilnog AI-ja
- Implementirati strategije energetski učinkovite optimizacije za rubno računalstvo
- Implementirati produkcijski spremne modele u cijelom ekosustavu Qualcomma uz optimalne performanse

---

## 🎯 Ishodi učenja poglavlja

Po završetku ovog sveobuhvatnog poglavlja čitatelji će steći:

### **Tehnička stručnost**
- Duboko razumijevanje granica kvantizacije i praktične primjene
- Praktično iskustvo s više okvira za optimizaciju
- Vještine produkcijske implementacije u okruženjima rubnog računalstva

### **Strateško razumijevanje**
- Sposobnost odabira optimizacije koja uvažava hardver
- Informirano donošenje odluka o kompromisima u performansama
- Strategije implementacije i nadzora spremne za poduzeća

### **Mjerila performansi**

| Okvir | Kvantizacija | Potrošnja memorije | Povećanje brzine | Slučaj upotrebe |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3x | Višeplatformska implementacija |
| Olive | INT4 | Smanjenje za 60–75 % | 2–6x | Tijekovi rada za poduzeća |
| OpenVINO | INT8/INT4 | Smanjenje za 50–75 % | 2–5x | Optimizacija za Intelov hardver |
| QNN | INT8/INT4 | Smanjenje za 50–80 % | 5–15x | Mobilni uređaji Qualcomm/rubni uređaji |
| MLX | 4-bitna | ~4 GB | 2–4x | Optimizacija za Apple Silicon |

## 🚀 Sljedeći koraci i napredne primjene

- [Neobvezna vježba: pokrenite kvantizirane jezične modele na uređaju NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Pokrenite kvantizirani model GGUF na procesoru ARM64 uz llama.cpp i isprobajte
  zasebno mjerilo ONNX-a s postavkama CPU-a i pružatelja Neutron.

Ovo poglavlje pruža cjelovite temelje za:
- Razvoj prilagođenih modela za određena područja
- Istraživanje optimizacije rubnog AI-ja
- Razvoj komercijalnih AI aplikacija
- Opsežne implementacije rubnog AI-ja u poduzećima

Znanje iz ovih sedam odjeljaka pruža sveobuhvatan skup alata za snalaženje u krajoliku optimizacije i implementacije modela rubnog AI-ja koji se brzo razvija.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->