# Sura ya 05: SLMOps - Mwongozo Kamili wa Uendeshaji wa Miundo Midogo ya Lugha

## Muhtasari

SLMOps (Uendeshaji wa Miundo Midogo ya Lugha) inawakilisha mbinu bunifu ya kupeleka AI inayotanguliza ufanisi, gharama nafuu na uwezo wa kompyuta za pembeni. Mwongozo huu wa kina unashughulikia mzunguko mzima wa maisha ya uendeshaji wa SLM, kuanzia kuelewa dhana za msingi hadi kutekeleza mifumo iliyo tayari kwa uzalishaji.

---

## [Sehemu ya 1: Utangulizi wa SLMOps](./01.IntroduceSLMOps.md)

**Kubadilisha Uendeshaji wa AI kwenye Vifaa vya Pembeni**

Sura hii ya msingi inatanguliza mabadiliko ya dhana kutoka kwa uendeshaji wa kawaida wa AI wa kiwango kikubwa hadi Uendeshaji wa Miundo Midogo ya Lugha (SLMOps). Utajifunza jinsi SLMOps inavyoshughulikia changamoto muhimu za kupeleka AI kwa kiwango kikubwa huku ikidumisha ufanisi wa gharama na uzingatiaji wa faragha.

**Utajifunza Nini:**
- Kujitokeza na umuhimu wa SLMOps katika mkakati wa kisasa wa AI
- Jinsi SLM zinavyounganisha pengo kati ya utendaji na ufanisi wa rasilimali
- Kanuni kuu za uendeshaji, zikiwemo usimamizi mahiri wa rasilimali na usanifu unaotanguliza faragha
- Changamoto za utekelezaji katika mazingira halisi na suluhisho zake
- Athari za kimkakati kwa biashara na faida za ushindani

**Jambo Muhimu la Kukumbuka:** SLMOps inafanya upelekaji wa AI upatikane kwa wengi kwa kuwezesha mashirika yenye miundombinu ya kiufundi yenye mipaka kutumia uwezo wa hali ya juu wa uchakataji wa lugha. Hili huwezesha mizunguko ya uendelezaji kuwa ya haraka na gharama za uendeshaji kutabirika zaidi.

---

## [Sehemu ya 2: Ufinyazi wa Miundo - Kutoka Nadharia hadi Vitendo](./02.SLMOps-Distillation.md)

**Kuunda Miundo Yenye Ufanisi Kupitia Uhamishaji wa Maarifa**

Ufinyazi wa modeli ndiyo mbinu ya msingi ya kuunda modeli ndogo na zenye ufanisi zaidi zinazohifadhi utendaji wa modeli zake kubwa. Sura hii inatoa mwongozo wa kina wa kutekeleza mtiririko wa kazi wa ufinyazi unaohamisha maarifa kutoka kwa modeli kubwa za mwalimu hadi modeli ndogo za mwanafunzi.

**Utajifunza Nini:**
- Dhana za msingi na manufaa ya ufinyazi wa modeli
- Mchakato wa ufinyazi wa hatua mbili: uzalishaji wa data sanisi na mafunzo ya modeli ya mwanafunzi
- Mikakati ya utekelezaji kwa vitendo kwa kutumia modeli za kisasa kama DeepSeek V3 na Phi-4-mini
- Mtiririko wa kazi wa ufinyazi wa Azure ML wenye mifano ya vitendo
- Mbinu bora za kurekebisha vigezo vya hyperparameter na mikakati ya tathmini
- Uchunguzi wa matukio halisi unaoonyesha maboresho makubwa ya gharama na utendaji

**Jambo Muhimu la Kukumbuka:** Ufinyazi wa modeli huwezesha mashirika kupunguza muda wa uhitimishaji kwa 85% na mahitaji ya kumbukumbu kwa 95%, huku yakihifadhi 92% ya usahihi wa modeli ya awali. Hivyo, uwezo wa hali ya juu wa AI unaweza kutumika kwa vitendo.

---

## [Sehemu ya 3: Urekebishaji wa Ziada - Kubinafsisha Miundo kwa Kazi Mahususi](./03.SLMOps-Finetuing.md)

**Kurekebisha Miundo Iliyofunzwa Awali Ili Kukidhi Mahitaji Yako Mahususi**

Urekebishaji wa ziada hubadilisha modeli za matumizi ya jumla kuwa suluhisho maalumu yanayolenga matumizi na nyanja zako mahususi. Sura hii inashughulikia kila kitu kuanzia marekebisho ya msingi ya vigezo hadi mbinu za hali ya juu kama LoRA na QLoRA za kubinafsisha modeli kwa ufanisi.

**Utajifunza Nini:**
- Muhtasari wa kina wa mbinu za urekebishaji wa ziada na matumizi yake
- Aina tofauti za urekebishaji wa ziada: urekebishaji kamili wa ziada, urekebishaji wa ziada unaotumia vigezo kwa ufanisi (PEFT), na mbinu zinazolenga kazi mahususi
- Utekelezaji wa vitendo kwa kutumia Microsoft Olive pamoja na mifano halisi
- Mbinu za hali ya juu zikiwemo mafunzo ya adapta nyingi na uboreshaji wa vigezo vya hyperparameter
- Mbinu bora za utayarishaji wa data, usanidi wa mafunzo na usimamizi wa rasilimali
- Changamoto za kawaida na suluhisho zilizothibitishwa kwa miradi yenye mafanikio ya urekebishaji wa ziada

**Jambo Muhimu la Kukumbuka:** Urekebishaji wa ziada kwa kutumia zana kama Microsoft Olive huwezesha mashirika kurekebisha modeli zilizofunzwa awali ili kukidhi mahitaji mahususi kwa ufanisi, huku yakiboresha utendaji na kuzingatia mipaka ya rasilimali. Hivyo, AI ya kisasa inapatikana kwa matumizi mbalimbali.

---

## [Sehemu ya 4: Upelekaji - Utekelezaji wa Miundo Iliyo Tayari kwa Uzalishaji](./04.SLMOps.Deployment.md)

**Kuweka Miundo Iliyorekebishwa kwa Ziada katika Uzalishaji kwa Foundry Local**

Sura ya mwisho inalenga awamu muhimu ya upelekaji, ikijumuisha ubadilishaji wa modeli, upimaji wa kvantishaji na usanidi wa uzalishaji. Utajifunza jinsi ya kupeleka modeli zilizorekebishwa kwa ziada na kupimwa kvantishaji kwa kutumia Foundry Local ili kupata utendaji na matumizi bora ya rasilimali.

**Utajifunza Nini:**
- Taratibu kamili za usanidi wa mazingira na usakinishaji wa zana
- Mbinu za ubadilishaji na upimaji wa kvantishaji wa modeli kwa hali tofauti za upelekaji
- Usanidi wa upelekaji wa Foundry Local wenye uboreshaji mahususi kwa modeli
- Mbinu za kulinganisha utendaji na kuthibitisha ubora
- Utatuzi wa matatizo ya kawaida ya upelekaji na mikakati ya uboreshaji
- Mbinu bora za ufuatiliaji na matengenezo ya uzalishaji

**Jambo Muhimu la Kukumbuka:** Usanidi sahihi wa upelekaji pamoja na mbinu za upimaji wa kvantishaji unaweza kupunguza ukubwa kwa hadi 75% huku ukidumisha ubora unaokubalika wa modeli, na hivyo kuwezesha upelekaji bora wa uzalishaji kwenye usanidi mbalimbali wa maunzi.

---

## Kuanza

Mwongozo huu umeundwa kukuongoza katika safari nzima ya SLMOps, kuanzia kuelewa dhana za msingi hadi kutekeleza mifumo iliyo tayari kwa uzalishaji. Kila sura hujengwa juu ya ile iliyotangulia, ikitoa uelewa wa kinadharia pamoja na ujuzi wa utekelezaji wa vitendo.

Iwe wewe ni mwanasayansi wa data unayetaka kuboresha upelekaji wa modeli, mhandisi wa DevOps anayetekeleza uendeshaji wa AI, au kiongozi wa kiufundi anayetathmini SLMOps kwa shirika lako, mwongozo huu wa kina unatoa maarifa na zana zinazohitajika ili kutekeleza Uendeshaji wa Miundo Midogo ya Lugha kwa mafanikio.

**Uko tayari kuanza?** Anza na Sura ya 1 ili kuelewa kanuni za msingi za SLMOps na kujenga msingi wako wa mbinu za utekelezaji wa hali ya juu zinazoshughulikiwa katika sura zinazofuata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->