# 05 skyrius: SLMOps – išsamus mažųjų kalbos modelių operacijų vadovas

## Apžvalga

SLMOps (mažųjų kalbos modelių operacijos) reiškia revoliucinį požiūrį į DI diegimą, kuriame pirmenybė teikiama efektyvumui, ekonomiškumui ir veikimui kraštiniuose įrenginiuose. Šiame išsamiame vadove aptariamas visas SLM operacijų ciklas – nuo pagrindinių sąvokų supratimo iki paruoštų naudoti diegimų įgyvendinimo.

---

## [1 skyrius: Įvadas į SLMOps](./01.IntroduceSLMOps.md)

**DI operacijų revoliucija kraštiniuose įrenginiuose**

Šiame įvadiniame skyriuje pristatomas perėjimas nuo tradicinių didelio masto DI operacijų prie mažųjų kalbos modelių operacijų (SLMOps). Sužinosite, kaip SLMOps padeda spręsti svarbiausius DI diegimo dideliu mastu iššūkius, kartu užtikrinant ekonomiškumą ir privatumo reikalavimų laikymąsi.

**Ką sužinosite:**
- SLMOps atsiradimas ir svarba šiuolaikinėje DI strategijoje
- Kaip SLM užpildo našumo ir išteklių naudojimo efektyvumo spragą
- Pagrindiniai veiklos principai, įskaitant išmanųjį išteklių valdymą ir architektūrą, kurioje privatumas yra prioritetas
- Praktiniai įgyvendinimo iššūkiai ir jų sprendimai
- Strateginis poveikis verslui ir konkurenciniai pranašumai

**Svarbiausia mintis:** SLMOps demokratizuoja DI diegimą, suteikdama pažangias kalbos apdorojimo galimybes organizacijoms, turinčioms ribotą techninę infrastruktūrą, ir leidžia greičiau kurti sprendimus bei tiksliau numatyti veiklos sąnaudas.

---

## [2 skyrius: Modelių distiliavimas – nuo teorijos iki praktikos](./02.SLMOps-Distillation.md)

**Efektyvių modelių kūrimas perduodant žinias**

Modelių distiliavimas yra pagrindinis metodas, leidžiantis kurti mažesnius ir efektyvesnius modelius, išlaikančius didesnių modelių našumą. Šiame skyriuje pateikiamas išsamus distiliavimo darbo procesų įgyvendinimo vadovas, paaiškinantis, kaip žinios perduodamos iš didelių mokytojų modelių kompaktiškiems mokinių modeliams.

**Ką sužinosite:**
- Pagrindinės modelių distiliavimo sąvokos ir privalumai
- Dviejų etapų distiliavimo procesas: sintetinių duomenų generavimas ir mokinio modelio mokymas
- Praktinės įgyvendinimo strategijos, naudojant pažangiausius modelius, tokius kaip DeepSeek V3 ir Phi-4-mini
- Azure ML distiliavimo darbo procesai su praktiniais pavyzdžiais
- Geriausios hiperparametrų derinimo ir vertinimo strategijų praktikos
- Praktiniai atvejų tyrimai, parodantys reikšmingą sąnaudų sumažėjimą ir našumo pagerėjimą

**Svarbiausia mintis:** Modelių distiliavimas leidžia organizacijoms 85 % sutrumpinti išvadų generavimo laiką ir 95 % sumažinti atminties poreikį, išlaikant 92 % pradinio modelio tikslumo, todėl pažangias DI galimybes galima praktiškai įdiegti.

---

## [3 skyrius: Tikslusis derinimas – modelių pritaikymas konkrečioms užduotims](./03.SLMOps-Finetuing.md)

**Iš anksto paruoštų modelių pritaikymas jūsų unikaliems poreikiams**

Tikslusis derinimas bendrosios paskirties modelius paverčia specializuotais sprendimais, pritaikytais konkretiems jūsų naudojimo atvejams ir sritims. Šiame skyriuje aptariama viskas – nuo pagrindinio parametrų koregavimo iki pažangių metodų, tokių kaip LoRA ir QLoRA, skirtų efektyviam modelių pritaikymui.

**Ką sužinosite:**
- Išsami tiksliojo derinimo metodikų ir jų taikymo apžvalga
- Įvairūs tiksliojo derinimo tipai: visas tikslusis derinimas, parametrų požiūriu efektyvus tikslusis derinimas (PEFT), ir konkrečioms užduotims pritaikyti metodai
- Praktinis įgyvendinimas naudojant Microsoft Olive ir praktinius pavyzdžius
- Pažangūs metodai, įskaitant kelių adapterių mokymą ir hiperparametrų optimizavimą
- Geriausios duomenų paruošimo, mokymo konfigūravimo ir išteklių valdymo praktikos
- Dažniausi iššūkiai ir patikrinti sėkmingo tiksliojo derinimo projektų sprendimai

**Svarbiausia mintis:** Tikslusis derinimas naudojant tokius įrankius kaip Microsoft Olive leidžia organizacijoms efektyviai pritaikyti iš anksto paruoštus modelius konkretiems poreikiams, optimizuojant našumą ir išteklių naudojimą, todėl pažangiausi DI sprendimai tampa prieinami įvairiose taikymo srityse.

---

## [4 skyrius: Diegimas – paruoštų naudoti modelių įgyvendinimas](./04.SLMOps.Deployment.md)

**Tiksliai suderintų modelių parengimas naudoti su Foundry Local**

Paskutiniame skyriuje daugiausia dėmesio skiriama svarbiam diegimo etapui: aptariamas modelių konvertavimas, kvantavimas ir gamybinės aplinkos konfigūravimas. Sužinosite, kaip diegti tiksliai suderintus kvantuotus modelius naudojant Foundry Local, kad būtų užtikrintas optimalus našumas ir išteklių naudojimas.

**Ką sužinosite:**
- Išsamios aplinkos parengimo ir įrankių įdiegimo procedūros
- Modelių konvertavimo ir kvantavimo metodai skirtingiems diegimo scenarijams
- Foundry Local diegimo konfigūravimas su konkretiems modeliams pritaikytais optimizavimais
- Našumo lyginamojo testavimo ir kokybės patvirtinimo metodikos
- Dažniausių diegimo problemų šalinimas ir optimizavimo strategijos
- Geriausios gamybinės aplinkos stebėjimo ir priežiūros praktikos

**Svarbiausia mintis:** Tinkama diegimo konfigūracija ir kvantavimo metodai gali sumažinti modelio dydį iki 75 %, išlaikant priimtiną modelio kokybę, ir padėti efektyviai diegti sprendimus gamybinėje aplinkoje įvairiose aparatinės įrangos konfigūracijose.

---

## Pradžia

Šis vadovas padės jums pereiti visą SLMOps kelią – nuo pagrindinių sąvokų supratimo iki paruoštų naudoti diegimų įgyvendinimo. Kiekvienas skyrius remiasi ankstesniu, suteikdamas tiek teorinių žinių, tiek praktinių įgyvendinimo įgūdžių.

Nesvarbu, ar esate duomenų mokslininkas, norintis optimizuoti modelių diegimą, „DevOps“ inžinierius, diegiantis DI operacijas, ar techninis vadovas, vertinantis SLMOps taikymą savo organizacijoje – šiame išsamiame vadove rasite žinių ir įrankių, reikalingų sėkmingai įgyvendinti mažųjų kalbos modelių operacijas.

**Pasirengę pradėti?** Pradėkite nuo 1 skyriaus, kuriame susipažinsite su pagrindiniais SLMOps principais ir pasirengsite pažangiems įgyvendinimo metodams, aptariamiems tolesniuose skyriuose.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->