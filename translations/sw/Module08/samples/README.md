# Sampuli za Moduli ya 08: Mwongozo wa Uendelezaji wa Foundry Local

## Muhtasari

Mkusanyiko huu wa kina unaonyesha mbinu zote mbili za **Foundry Local SDK** na **Shell Command** kwa ajili ya kujenga programu za AI zilizo tayari kwa matumizi ya uzalishaji. Kila sampuli inaonyesha vipengele tofauti vya uendelezaji wa AI ya ukingoni, kuanzia muunganisho wa msingi wa REST hadi mifumo ya hali ya juu ya mawakala wengi.

Mifano ya Python hutumia Foundry Local Python SDK 2.5.0. Huanzisha
`FoundryLocalManager`, hupakua waziwazi/na kupakia modeli kutoka katalogi, na kuanzisha
huduma ya hiari ya HTTP, na kutumia `manager.urls[0]` kwa maombi yanayooana na OpenAI.
Wateja wa nje wanaweza kutumia ncha ya muunganisho inayoripotiwa na `foundry server status`.

## Mbinu ya Uendelezaji: SDK dhidi ya Amri za Shell

### Tumia Foundry Local SDK Wakati:

- **Udhibiti wa Kiprogramu**: Unapohitaji udhibiti kamili wa mzunguko wa maisha wa wakala, tathmini, au michakato ya uwekaji
- **Zana Maalum**: Unapotengeneza otomatiki zinazotumia Foundry Local (CI/Muunganisho wa CD, upangaji wa mawakala wengi)
- **Ufikiaji wa Kina**: Unapohitaji metadata ya kina ya wakala, udhibiti wa matoleo, au udhibiti wa kiendeshaji cha tathmini
- **Muunganisho wa Python**: Unapofanya kazi katika mazingira yanayotumia Python kwa wingi au kupachika mantiki ya Foundry katika programu pana zaidi
- **Michakato ya Kazi ya Biashara**: Unapotekeleza michakato ya kazi ya moduli na njia za tathmini zinazoweza kurudiwa, zinazoendana na usanifu rejelewa wa Microsoft

### Tumia Amri za Shell Wakati:

- **Majaribio ya Haraka**: Unapofanya majaribio ya haraka ya ndani, kuzindua mawakala mwenyewe, au kuthibitisha usanidi
- **Urahisi wa CLI**: Unapohitaji shughuli rahisi za CLI za kuanzisha/na kusimamisha mawakala, kuangalia kumbukumbu, au kufanya tathmini za msingi
- **Otomatiki Nyepesi**: Unapoandika hati za otomatiki rahisi bila kuhitaji muunganisho kamili wa SDK
- **Urudiaji wa Haraka**: Unapofanya utatuzi na mizunguko ya uendelezaji, hasa katika mazingira yenye vizuizi au uwekaji katika kiwango cha kikundi cha rasilimali
- **Usanidi na Uthibitishaji**: Usanidi wa awali wa mazingira na kazi za uthibitishaji wa haraka

## Mbinu Bora na Mtiririko wa Kazi Unaopendekezwa

Kwa kuzingatia usimamizi wa mzunguko wa maisha wa wakala, ufuatiliaji wa vitegemezi, na kanuni za uwezo mdogo zaidi na urudufu unaoweza kutekelezwa:

### Awamu ya 1: Msingi na Usanidi
1. **Anza na Amri za Shell** kwa usanidi wa awali na uthibitishaji wa haraka
2. **Thibitisha Mazingira** kwa kutumia zana za CLI na uwekaji wa modeli wa msingi
3. **Jaribu Muunganisho** kwa maombi rahisi ya REST na ukaguzi wa afya

### Awamu ya 2: Uendelezaji na Muunganisho
1. **Hamishia kwenye SDK** kwa michakato inayoweza kupanuliwa na kufuatiliwa
2. **Tekeleza Udhibiti wa Kiprogramu** kwa mwingiliano changamano wa mawakala
3. **Tengeneza Zana Maalum** kwa violezo vinavyofaa kutumiwa na jumuiya na muunganisho wa Azure OpenAI

### Awamu ya 3: Uzalishaji na Upanuzi
1. **Mbinu Mseto** inayochanganya CLI kwa shughuli na SDK kwa mantiki ya programu
2. **Muunganisho wa Biashara** wenye ufuatiliaji, kumbukumbu na mifumo ya uwekaji
3. **Mchango wa Jumuiya** kupitia violezo vinavyoweza kutumiwa tena na mbinu bora

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->