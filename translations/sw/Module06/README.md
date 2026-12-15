# Sura ya 06: Mifumo ya Mawakala wa SLM: Muhtasari wa Kina

Sura hii inatambulisha mawakala wa AI na Modeli Ndogo za Lugha (SLM) kupitia masomo matatu: dhana za mawakala na muunganisho wa ndani ulioandikwa nyaraka, kuita vitendaji, na Itifaki ya Muktadha wa Modeli (MCP). Mifano inatofautisha Python inayoweza kuendeshwa na ulinganisho wa dhana ili uweze kuhakiki kila API kulingana na nyaraka zake za sasa.

## [Sehemu ya 1: Misingi ya Mawakala wa AI na Modeli Ndogo za Lugha](./01.IntroduceAgent.md)

Sehemu ya kwanza inatambulisha dhana za mawakala, modeli ndogo, na changamoto za uwekaji kwenye vifaa vya pembeni. Inajumuisha mfano mmoja wa Python wenye nyaraka unaotumia Microsoft Agent Framework pamoja na Foundry Local. Ulinganisho na mazingira mengine ya utekelezaji ni wa dhana tu, si maagizo ya usakinishaji wala mifano ya API iliyothibitishwa.

### Dhana Muhimu Zinazoshughulikiwa:
- **Dhana za mawakala**: Jinsi modeli, zana na programu zinavyofanya kazi pamoja
- **Misingi ya SLM**: Jinsi ukubwa na uwezo wa modeli ya ndani unavyoathiri mahitaji ya kifaa
- **Changamoto za uwekaji kwenye vifaa vya pembeni**: Mazingatio kuhusu miundo ya modeli, maunzi na uendeshaji wa modeli za ndani
- **Muunganisho wenye nyaraka**: Mfano wa Python wa kuunganisha wakala na Foundry Local

Somo linaeleza mbinu nyingine za mazingira ya utekelezaji kwa kiwango cha dhana. Halidai kwamba uchakataji wa ndani pekee huhakikisha faragha, usalama au utendakazi bila muunganisho wa intaneti.

## [Sehemu ya 2: Kuita Vitendaji katika Modeli Ndogo za Lugha](./02.FunctionCalling.md)

Sehemu ya pili inachunguza kwa kina **uwezo wa kuita vitendaji**, utaratibu unaobadilisha modeli tuli za lugha kuwa mawakala mahiri wa AI wanaoweza kuingiliana na ulimwengu halisi. Uchambuzi huu wa kina wa kiufundi unashughulikia mtiririko mzima wa kazi, kuanzia kugundua nia hadi kuunganisha majibu.

### Maeneo Muhimu ya Utekelezaji:
- **Mtiririko wa Kazi wa Kimfumo**: Uchunguzi wa kina wa uunganishaji wa zana, ufafanuzi wa vitendaji, ugunduzi wa nia, utengenezaji wa matokeo ya JSON na utekelezaji wa nje
- **Muunganisho wa Foundry Local**: Mfano wa Python unaotumia SDK ya sasa na muundo wa ombi la kuita zana unaooana na OpenAI
- **Miundo ya Dhana**: Mifano ya zana maalum, mtiririko wa kazi wa hatua nyingi na uthibitishaji unaofanywa na programu
- **Mazingatio ya Uzalishaji**: Udhibiti wa kiwango cha maombi, uwekaji wa kumbukumbu za ukaguzi, hatua za usalama na mikakati ya kuboresha utendaji

Somo linatofautisha mfano wa Foundry Local unaoweza kuendeshwa na miunganisho ya dhana au inayopangishwa nje, ambayo huhitaji usanidi wake wa sasa wa vifurushi na huduma.

## [Sehemu ya 3: Itifaki ya Muktadha wa Modeli (MCP) Muunganisho](./03.IntroduceMCP.md)

Sehemu ya mwisho inatambulisha **Itifaki ya Muktadha wa Modeli (MCP)**, kiwango huria cha kuunganisha programu za AI na zana na data. Mifano yake inatumia SDK rasmi ya Python `mcp` 2.3.0 na inashughulikia stdio pamoja na usafirishaji wa sasa wa Streamable HTTP.

### Mambo Muhimu ya Muunganisho:
- **Muundo wa itifaki**: Wapangishaji, wateja, seva, na zana, rasilimali na vidokezo wanavyotoa
- **Mtiririko wa sasa wa itifaki**: Metadata ya ugunduzi, maombi ya HTTP POST yasiyo na hali, na majibu yanayohusiana na ombi
- **Usafirishaji**: stdio kwa michakato midogo ya ndani na Streamable HTTP kwa ufikiaji wa mtandao; mkondo wa zamani wa GET ni wa urithi
- **Usalama**: Uthibitishaji wa Origin, uunganishaji wa ndani, uthibitishaji wa utambulisho, matokeo ya zana zisizoaminika na utenganishaji salama

MCP haitegemei ukubwa wa modeli wala mtoa huduma. Kuunganisha seva hakufanyi zana zake kuwa salama moja kwa moja; programu mwenyeji lazima ithibitishe matokeo na kudhibiti ruhusa.

## Athari za Kimkakati

Kwa pamoja, sehemu hizi tatu hujenga uelewa kuanzia misingi ya mawakala, kupitia kuita vitendaji, hadi utangamano wa MCP:

- **Uchaguzi wa modeli** husawazisha ubora wa kazi na vikwazo vya kifaa
- **Zana zinazodhibitiwa na programu** zinaweza kupanua uwezo wa modeli
- **MCP** hutoa itifaki ya pamoja ya kuunganisha wateja na seva
- **Vidhibiti vya usalama** hubaki kuwa jukumu la programu na seva

Masomo yanatumia muunganisho wa ndani wenye nyaraka pale unapopatikana na kubainisha wazi miundo ya msimbo ambayo haijathibitishwa kuwa ni ya dhana tu. Thibitisha matoleo ya vifurushi, uwezo wa modeli na tabia ya usalama kabla ya kurekebisha mifano ili itumike kwenye programu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->