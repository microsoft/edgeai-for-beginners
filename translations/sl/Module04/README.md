# Poglavje 04: Pretvorba formatov modelov in kvantizacija – pregled poglavja

Zaradi pojava umetne inteligence na robnih napravah sta pretvorba formatov modelov in kvantizacija postali ključni tehnologiji za uvajanje naprednih zmogljivosti strojnega učenja na napravah z omejenimi viri. To obsežno poglavje ponuja popoln vodnik za razumevanje, implementacijo in optimizacijo modelov za uvajanje na robnih napravah.

## 📚 Zgradba poglavja in učna pot

Poglavje je razdeljeno na sedem zaporednih razdelkov, pri čemer vsak nadgrajuje prejšnjega in tako zagotavlja celovito razumevanje optimizacije modelov za robno računalništvo:

---

## [1. razdelek: Temelji pretvorbe formatov modelov in kvantizacije](./01.Introduce.md)

### 🎯 Pregled
Ta temeljni razdelek postavlja teoretični okvir za optimizacijo modelov v okoljih robnega računalništva ter obravnava razpone kvantizacije od 1-bitne do 8-bitne natančnosti in ključne strategije pretvorbe formatov.

**Ključne teme:**
- Ogrodje za razvrščanje ravni natančnosti (ultra nizka, nizka in srednja natančnost)
- Prednosti formatov GGUF in ONNX ter primeri uporabe
- Prednosti kvantizacije za operativno učinkovitost in prilagodljivost uvajanja
- Primerjalna merila zmogljivosti in primerjave porabe pomnilnika

**Učni izidi:**
- Razumeti razpone kvantizacije in razvrstitve
- Prepoznati ustrezne tehnike pretvorbe formatov
- Spoznati napredne strategije optimizacije za uvajanje na robnih napravah

---

## [2. razdelek: Vodnik za implementacijo Llama.cpp](./02.Llamacpp.md)

### 🎯 Pregled
Obsežen vodnik za implementacijo Llama.cpp, zmogljivega ogrodja C++, ki omogoča učinkovito izvajanje velikih jezikovnih modelov z minimalno nastavitvijo na različnih konfiguracijah strojne opreme.

**Ključne teme:**
- Namestitev v okoljih Windows, macOS in Linux
- Pretvorba v format GGUF in različne ravni kvantizacije (Q2_K do Q8_0)
- Strojno pospeševanje s CUDA, Metal, OpenCL in Vulkan
- Integracija s Pythonom in strategije za uvajanje v produkcijo

**Učni izidi:**
- Obvladati namestitev na več platformah in gradnjo iz izvorne kode
- Implementirati tehnike kvantizacije in optimizacije modelov
- Uvajati modele v strežniškem načinu z integracijo REST API

---

## [3. razdelek: Zbirka orodij za optimizacijo Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Pregled
Spoznavanje zbirke orodij Microsoft Olive, ki upošteva strojno opremo in vključuje več kot 40 vgrajenih komponent za optimizacijo; namenjena je uvajanju modelov na ravni podjetij na različnih platformah strojne opreme.

**Ključne teme:**
- Funkcije samodejne optimizacije z dinamično in statično kvantizacijo
- Upoštevanje strojne opreme za uvajanje v okoljih CPU, GPU in NPU
- Podpora priljubljenim modelom (Llama, Phi, Qwen, Gemma) že pripravljeno
- Integracija v podjetniška okolja z Azure ML in produkcijskimi poteki dela

**Učni izidi:**
- Izkoristiti samodejno optimizacijo za različne arhitekture modelov
- Implementirati strategije uvajanja na več platformah
- Vzpostaviti optimizacijske cevovode, pripravljene za podjetniško uporabo

---

## [4. razdelek: Zbirka orodij za optimizacijo OpenVINO](./04.openvino.md)

### 🎯 Pregled
Celovit pregled Intelove zbirke orodij OpenVINO, odprtokodne platforme za uvajanje zmogljivih rešitev umetne inteligence v oblačnih okoljih, lokalnih podatkovnih središčih in robnih okoljih z naprednim ogrodjem za stiskanje nevronskih mrež (NNCF) zmožnostmi.

**Ključne teme:**
- Uvajanje na več platformah s strojnim pospeševanjem (CPU, GPU, VPU, pospeševalniki umetne inteligence)
- Ogrodje za stiskanje nevronskih mrež (NNCF) za napredno kvantizacijo in redčenje
- OpenVINO GenAI za optimizacijo in uvajanje velikih jezikovnih modelov
- Zmogljivosti strežnika modelov za podjetja in razširljive strategije uvajanja

**Učni izidi:**
- Obvladati poteke dela za pretvorbo in optimizacijo modelov OpenVINO
- Implementirati napredne tehnike kvantizacije z NNCF
- Uvajati optimizirane modele na različnih platformah strojne opreme s strežnikom modelov

---

## [5. razdelek: Podroben pregled ogrodja Apple MLX](./05.AppleMLX.md)

### 🎯 Pregled
Celovit pregled ogrodja Apple MLX, revolucionarnega ogrodja, zasnovanega posebej za učinkovito strojno učenje na čipih Apple Silicon, s poudarkom na zmogljivostih velikih jezikovnih modelov in lokalnem uvajanju.

**Ključne teme:**
- Prednosti poenotene pomnilniške arhitekture in Metal Performance Shaders
- Podpora modelom LLaMA, Mistral, Phi-3, Qwen in Code Llama
- Fino prilagajanje z LoRA za učinkovito prilagajanje modelov
- Integracija s Hugging Face in podpora za kvantizacijo (4-bitna in 8-bitna)

**Učni izidi:**
- Obvladati optimizacijo za Apple Silicon pri uvajanju velikih jezikovnih modelov
- Implementirati tehnike finega prilagajanja in prilagajanja modelov
- Graditi podjetniške aplikacije umetne inteligence z izboljšanimi funkcijami zasebnosti

---

## [6. razdelek: Sinteza delovnega postopka razvoja robne umetne inteligence](./06.workflow-synthesis.md)

### 🎯 Pregled
Celovita sinteza vseh ogrodij za optimizacijo v enotne delovne postopke, matrike odločanja in dobre prakse za uvajanje robne umetne inteligence v produkcijo na različnih platformah in za različne primere uporabe, vključno z mobilnimi, namiznimi in oblačnimi okolji.

**Ključne teme:**
- Enotna arhitektura delovnega postopka, ki povezuje več ogrodij za optimizacijo
- Odločitvena drevesa za izbiro ogrodja in analiza kompromisov pri zmogljivosti
- Preverjanje pripravljenosti za produkcijo in celovite strategije uvajanja
- Strategije za prihodnost, prilagojene nastajajoči strojni opremi in arhitekturam modelov

**Učni izidi:**
- Obvladati sistematično izbiro ogrodja na podlagi zahtev in omejitev
- Implementirati produkcijske cevovode robne umetne inteligence s celovitim nadzorom
- Načrtovati prilagodljive delovne postopke, ki se razvijajo skupaj z novimi tehnologijami in zahtevami

---

## [7. razdelek: Zbirka orodij za optimizacijo Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Pregled
Celovit pregled Qualcomm QNN (Qualcomm Neural Network), enotnega ogrodja za izvajanje sklepanja z umetno inteligenco, zasnovanega za izkoriščanje heterogene računalniške arhitekture Qualcomm, ki vključuje NPU Hexagon, GPU Adreno in CPU Kryo, za največjo zmogljivost in energijsko učinkovitost v mobilnih in robnih napravah.

**Ključne teme:**
- Heterogeno računalništvo z enotnim dostopom do NPU, GPU in CPU
- Optimizacija za strojno opremo platform Snapdragon z inteligentno porazdelitvijo delovnih obremenitev
- Napredne tehnike kvantizacije (INT8, INT16, mešana natančnost) za uvajanje v mobilnih napravah
- Energijsko učinkovito izvajanje sklepanja, optimizirano za naprave z baterijskim napajanjem in aplikacije v realnem času

**Učni izidi:**
- Obvladati strojno pospeševanje Qualcomm za uvajanje umetne inteligence v mobilnih napravah
- Implementirati strategije energijsko učinkovite optimizacije za robno računalništvo
- Uvajati modele, pripravljene za produkcijo, v ekosistemu Qualcomm z optimalno zmogljivostjo

---

## 🎯 Učni izidi poglavja

Po zaključku tega obsežnega poglavja bodo bralci dosegli naslednje:

### **Tehnično obvladovanje**
- Poglobljeno razumevanje razponov kvantizacije in praktičnih uporab
- Praktične izkušnje z več ogrodji za optimizacijo
- Veščine uvajanja v produkcijo za okolja robnega računalništva

### **Strateško razumevanje**
- Zmožnost izbire optimizacije ob upoštevanju strojne opreme
- Premišljeno odločanje o kompromisih pri zmogljivosti
- Strategije uvajanja in nadzora, pripravljene za podjetniško uporabo

### **Primerjalna merila zmogljivosti**

| Ogrodje | Kvantizacija | Poraba pomnilnika | Izboljšanje hitrosti | Primer uporabe |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3-krat | Uvajanje na več platformah |
| Olive | INT4 | 60–75 % zmanjšanje | 2–6-krat | Podjetniški delovni postopki |
| OpenVINO | INT8/INT4 | 50–75 % zmanjšanje | 2–5-krat | Optimizacija za strojno opremo Intel |
| QNN | INT8/INT4 | 50–80 % zmanjšanje | 5–15-krat | Mobilne naprave Qualcomm/robne naprave |
| MLX | 4-bitno | ~4 GB | 2–4-krat | Optimizacija za Apple Silicon |

## 🚀 Naslednji koraki in napredne uporabe

- [Izbirna vaja: Zaženite kvantizirane jezikovne modele na napravi NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Zaženite kvantizirani model GGUF na procesorju ARM64 z llama.cpp in preizkusite tudi
  ločeno primerjalno meritev ONNX z nastavitvami ponudnika CPU in Neutron.

To poglavje zagotavlja trdne temelje za:
- Razvoj modelov po meri za določena področja
- Raziskave optimizacije robne umetne inteligence
- Razvoj komercialnih aplikacij umetne inteligence
- Obsežne uvedbe robne umetne inteligence v podjetjih

Znanje iz teh sedmih razdelkov ponuja celovit nabor orodij za krmarjenje po hitro spreminjajočem se področju optimizacije in uvajanja modelov robne umetne inteligence.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->