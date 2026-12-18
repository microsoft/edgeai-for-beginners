# Mga Sample ng Module 08: Gabay sa Lokal na Pag-develop gamit ang Foundry

## Pangkalahatang-ideya

Ipinapakita ng komprehensibong koleksiyong ito ang parehong **Foundry Local SDK** at **Mga Utos ng Shell** mga paraan ng pagbuo ng mga AI application na handa para sa produksyon. Ipinakikita ng bawat sample ang iba’t ibang aspeto ng pag-develop ng edge AI, mula sa pangunahing integrasyon ng REST hanggang sa mga advanced na multi-agent system.

Gumagamit ang mga halimbawang Python ng Foundry Local Python SDK 2.5.0. Sinisimulan ng mga ito ang
`FoundryLocalManager`, tahasang dina-download ang/at nilo-load ang isang modelo mula sa catalog, sinisimulan ang
opsyonal na serbisyo ng HTTP, at ginagamit ang `manager.urls[0]` para sa mga kahilingang tugma sa OpenAI.
Maaaring gamitin ng mga panlabas na client ang endpoint na iniulat ng `foundry server status`.

## Paraan ng Pag-develop: SDK kumpara sa Mga Utos ng Shell

### Gamitin ang Foundry Local SDK Kapag:

- **Programatikong Kontrol**: Kailangan mo ng ganap na kontrol sa lifecycle ng agent, pagsusuri, o mga workflow ng deployment
- **Mga Custom na Tool**: Bumubuo ka ng automation gamit ang Foundry Local (CI/Integrasyon ng CD, orkestrasyon ng maraming agent)
- **Detalyadong Access**: Nangangailangan ng detalyadong metadata ng agent, pag-bersiyon, o kontrol sa runner ng pagsusuri
- **Integrasyon sa Python**: Nagtatrabaho ka sa mga environment na nakasentro sa Python o nag-e-embed ng lohika ng Foundry sa mas malawak na mga application
- **Mga Workflow ng Enterprise**: Nagpapatupad ka ng mga modular na workflow at reproducible na pipeline ng pagsusuri na umaayon sa mga reference architecture ng Microsoft

### Gamitin ang Mga Utos ng Shell Kapag:

- **Mabilisang Pagsubok**: Nagsasagawa ka ng mabilisang lokal na pagsubok, manu-manong pagsisimula ng mga agent, o pag-verify ng setup
- **Pagiging Simple ng CLI**: Kailangan mo ng mga payak na operasyon ng CLI para simulan/at ihinto ang mga agent, tingnan ang mga log, o magsagawa ng mga pangunahing pagsusuri
- **Magaan na Automation**: Gumagawa ka ng mga script para sa simpleng automation nang hindi nangangailangan ng ganap na integrasyon ng SDK
- **Mabilis na Pag-ulit**: Mga siklo ng pag-debug at pag-develop, lalo na sa mga limitadong environment o deployment sa antas ng resource group
- **Pag-setup at Pagpapatunay**: Paunang pag-configure ng environment at mabilisang mga gawain sa pag-verify

## Mga Pinakamahuhusay na Kasanayan at Inirerekomendang Workflow

Batay sa mga prinsipyo ng pamamahala sa lifecycle ng agent, pagsubaybay sa mga dependency, at reproducibility na may pinakamababang kinakailangang pribilehiyo:

### Yugto 1: Mga Pundasyon at Pag-setup
1. **Magsimula sa Mga Utos ng Shell** para sa paunang pag-setup at mabilisang pagpapatunay
2. **I-verify ang Environment** gamit ang mga tool ng CLI at pangunahing deployment ng modelo
3. **Subukan ang Konektibidad** sa pamamagitan ng mga simpleng REST call at pagsusuri sa kalusugan

### Yugto 2: Pag-develop at Integrasyon
1. **Lumipat sa SDK** para sa mga workflow na nasusukat at nasusubaybayan
2. **Magpatupad ng Programatikong Kontrol** para sa masalimuot na pakikipag-ugnayan sa mga agent
3. **Bumuo ng Mga Custom na Tool** para sa mga template na handa para sa komunidad at integrasyon sa Azure OpenAI

### Yugto 3: Produksyon at Pagpapalawak
1. **Pinaghalong Paraan** gamit ang CLI para sa mga operasyon at SDK para sa lohika ng application
2. **Integrasyon sa Enterprise** na may pagsubaybay, pag-log, at mga pipeline ng deployment
3. **Kontribusyon sa Komunidad** sa pamamagitan ng mga template na maaaring muling gamitin at pinakamahuhusay na kasanayan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->