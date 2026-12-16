# Kapitel 05: SLMOps – en omfattende guide til drift af små sprogmodeller

## Oversigt

SLMOps (Drift af små sprogmodeller) repræsenterer en revolutionerende tilgang til implementering af AI, der prioriterer effektivitet, omkostningseffektivitet og muligheder for edge computing. Denne omfattende guide gennemgår hele livscyklussen for SLM-drift, fra forståelse af de grundlæggende begreber til implementering af produktionsklare løsninger.

---

## [Afsnit 1: Introduktion til SLMOps](./01.IntroduceSLMOps.md)

**Revolutionering af AI-drift på kanten**

Dette grundlæggende kapitel introducerer paradigmeskiftet fra traditionel AI-drift i stor skala til drift af små sprogmodeller (SLMOps). Du lærer, hvordan SLMOps løser de kritiske udfordringer ved at implementere AI i stor skala, samtidig med at omkostningseffektivitet og overholdelse af krav til beskyttelse af personlige oplysninger opretholdes.

**Dette lærer du:**
- Fremkomsten af og betydningen af SLMOps i moderne AI-strategi
- Hvordan SLM'er bygger bro mellem ydeevne og ressourceeffektivitet
- Grundlæggende driftsprincipper, herunder intelligent ressourcestyring og en arkitektur, hvor beskyttelse af personlige oplysninger prioriteres
- Udfordringer ved implementering i praksis og deres løsninger
- Strategisk forretningsmæssig indvirkning og konkurrencemæssige fordele

**Vigtig pointe:** SLMOps demokratiserer implementeringen af AI ved at gøre avancerede sprogbehandlingsfunktioner tilgængelige for organisationer med begrænset teknisk infrastruktur. Det muliggør hurtigere udviklingscyklusser og mere forudsigelige driftsomkostninger.

---

## [Afsnit 2: Modeldestillation – fra teori til praksis](./02.SLMOps-Distillation.md)

**Skab effektive modeller gennem videnoverførsel**

Modeldestillation er den centrale teknik til at skabe mindre og mere effektive modeller, der bevarer ydeevnen fra deres større modstykker. Dette kapitel indeholder en omfattende guide til implementering af destilleringsarbejdsgange, der overfører viden fra store lærermodeller til kompakte elevmodeller.

**Dette lærer du:**
- De grundlæggende begreber og fordele ved modeldestillation
- Destillering i to trin: generering af syntetiske data og træning af elevmodellen
- Praktiske implementeringsstrategier med avancerede modeller som DeepSeek V3 og Phi-4-mini
- Destilleringsarbejdsgange i Azure ML med praktiske eksempler
- Bedste praksis for justering af hyperparametre og evalueringsstrategier
- Casestudier fra virkeligheden, der viser markante forbedringer af omkostninger og ydeevne

**Vigtig pointe:** Modeldestillation gør det muligt for organisationer at reducere inferenstiden med 85 % og hukommelseskravene med 95 %, samtidig med at 92 % af den oprindelige modelnøjagtighed bevares. Dermed bliver avancerede AI-funktioner praktisk anvendelige.

---

## [Afsnit 3: Finjustering – tilpasning af modeller til specifikke opgaver](./03.SLMOps-Finetuing.md)

**Tilpas prætrænede modeller til dine unikke behov**

Finjustering omdanner modeller til generelle formål til specialiserede løsninger, der er skræddersyet til dine specifikke anvendelser og domæner. Dette kapitel dækker alt fra grundlæggende parameterjustering til avancerede teknikker som LoRA og QLoRA til effektiv modeltilpasning.

**Dette lærer du:**
- Omfattende oversigt over metoder til finjustering og deres anvendelser
- Forskellige typer finjustering: fuld finjustering og parameter-effektiv finjustering (PEFT), og opgavespecifikke tilgange
- Praktisk implementering med Microsoft Olive og konkrete eksempler
- Avancerede teknikker, herunder træning med flere adaptere og optimering af hyperparametre
- Bedste praksis for dataforberedelse, træningskonfiguration og ressourcestyring
- Almindelige udfordringer og gennemprøvede løsninger til vellykkede finjusteringsprojekter

**Vigtig pointe:** Finjustering med værktøjer som Microsoft Olive gør det muligt for organisationer effektivt at tilpasse prætrænede modeller til specifikke behov og samtidig optimere ydeevnen og ressourceforbruget, så avanceret AI bliver tilgængelig på tværs af forskellige anvendelser.

---

## [Afsnit 4: Implementering – klargøring af modeller til produktion](./04.SLMOps.Deployment.md)

**Bring finjusterede modeller i produktion med Foundry Local**

Det sidste kapitel fokuserer på den kritiske implementeringsfase og dækker modelkonvertering, kvantisering og produktionskonfiguration. Du lærer, hvordan du implementerer finjusterede, kvantiserede modeller med Foundry Local for at opnå optimal ydeevne og ressourceudnyttelse.

**Dette lærer du:**
- Komplet opsætning af miljøet og fremgangsmåder til installation af værktøjer
- Teknikker til modelkonvertering og kvantisering i forskellige implementeringsscenarier
- Konfiguration af implementering med Foundry Local og modelspecifikke optimeringer
- Metoder til benchmarking af ydeevne og validering af kvalitet
- Fejlfinding af almindelige implementeringsproblemer og optimeringsstrategier
- Bedste praksis for overvågning og vedligeholdelse i produktion

**Vigtig pointe:** Korrekt implementeringskonfiguration med kvantiseringsteknikker kan reducere størrelsen med op til 75 % og samtidig bevare en acceptabel modelkvalitet, hvilket muliggør effektiv implementering i produktion på tværs af forskellige hardwarekonfigurationer.

---

## Kom godt i gang

Denne guide fører dig gennem hele SLMOps-forløbet, fra forståelse af de grundlæggende begreber til implementering af produktionsklare løsninger. Hvert kapitel bygger videre på det foregående og giver både teoretisk forståelse og praktiske implementeringsfærdigheder.

Uanset om du er dataforsker og ønsker at optimere modelimplementering, DevOps-ingeniør og skal implementere AI-drift eller teknisk leder, der vurderer SLMOps for din organisation, giver denne omfattende guide dig den viden og de værktøjer, der er nødvendige for at implementere drift af små sprogmodeller med succes.

**Klar til at begynde?** Start med kapitel 1 for at forstå de grundlæggende principper for SLMOps og opbygge det fundament, du skal bruge til de avancerede implementeringsteknikker i de følgende kapitler.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->