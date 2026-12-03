# LexisNexis — data lineage diagrams

5 integration(s) · 171 mapping(s). [← all systems](../README.md)

## Routing overview

```mermaid
flowchart LR
  INS["Instanda"]
  subgraph SYS_lexisnexis["LexisNexis"]
    n0["lexisnexis-cc-riskdata-construct-request<br/>R1 · requ · 34"]
    n1["lexisnexis-cc-riskdata-transform-respon…<br/>R1 · resp · 72"]
    n2["lexisnexis-cc-riskdata-transform-subjec…<br/>R1 · unkn · 21"]
    n3["lexisnexis-cc-riskdata-transform-subjec…<br/>R1 · unkn · 21"]
    n4["lexisnexis-cc-riskdata-transform-subjec…<br/>R1 · unkn · 23"]
  end
  INS --> n0
  n1 --> INS
  INS --> n2
  INS --> n3
  INS --> n4
```

## lexisnexis-cc-riskdata-construct-request.liquid

**R1** · request · 34 mappings · 11 in dictionary

```mermaid
flowchart LR
  subgraph SRC["Source — Instanda"]
    s0["content.header_type"]
    s1["content.header_channel"]
    s2["content.header_client"]
    s3["content.header_insurer_scid"]
    s4["content.header_PolicyInceptionDate"]
    s5["content.header_QuoteRef"]
    s6["content.header_productType"]
    s7["content.header_eventType"]
    s8["content.subjectType"]
    s9["content.name_InsuredName"]
    s10["content.name_TradingName"]
    s11["content.CompanyRegNumber"]
    s12["content.name_nameString"]
    s13["content.CustomerAddressCountryCode"]
    s14["content.CustomerAddressCity"]
    s15["content.CustomerAddressCountry"]
    s16["content.CustomerAddressLine1"]
    s17["content.CustomerAddressLine2"]
    s18["content.CustomerAddressPostcode"]
    s19["content.name_CustomerTitle"]
    s20["content.name_CustomerFirstName"]
    s21["content.name_middleNames"]
  end
  subgraph TGT["Target — LexisNexis"]
    t0["header_type"]
    t1["header_channel"]
    t2["header_client"]
    t3["header_insurer_scid"]
    t4["header_PolicyInceptionDate"]
    t5["header_QuoteRef"]
    t6["header_productType"]
    t7["header_eventType"]
    t8["subjectType"]
    t9["name_InsuredName"]
    t10["name_TradingName"]
    t11["CompanyRegNumber"]
    t12["name_nameString"]
    t13["CustomerAddressCountryCode"]
    t14["CustomerAddressCity"]
    t15["CustomerAddressCountry"]
    t16["CustomerAddressLine1"]
    t17["CustomerAddressLine2"]
    t18["CustomerAddressPostcode"]
    t19["name_CustomerTitle"]
    t20["name_CustomerFirstName"]
    t21["name_middleNames"]
  end
  s0 --> t0
  s1 --> t1
  s2 --> t2
  s3 --> t3
  s4 --> t4
  s5 --> t5
  s6 --> t6
  s7 --> t7
  s8 --> t8
  s9 --> t9
  s10 --> t10
  s11 --> t11
  s12 --> t12
  s13 --> t13
  s14 --> t14
  s15 --> t15
  s16 --> t16
  s17 --> t17
  s18 --> t18
  s19 --> t19
  s20 --> t20
  s21 --> t21
```

> Diagram shows the first 22 of 34 mappings for readability. Full detail in the table below and the interactive viewer.

<details><summary>Full mapping table</summary>

| Source variable | ƒ transform | Target key | Type | In dictionary |
| --- | --- | --- | --- | --- |
| `content.header_type` | — | `header_type` | — | — |
| `content.header_channel` | — | `header_channel` | — | — |
| `content.header_client` | — | `header_client` | — | — |
| `content.header_insurer_scid` | — | `header_insurer_scid` | — | — |
| `content.header_PolicyInceptionDate` | — | `header_PolicyInceptionDate` | — | — |
| `content.header_QuoteRef` | — | `header_QuoteRef` | — | — |
| `content.header_productType` | — | `header_productType` | — | — |
| `content.header_eventType` | — | `header_eventType` | — | — |
| `content.subjectType` | — | `subjectType` | — | — |
| `content.name_InsuredName` | — | `name_InsuredName` | — | — |
| `content.name_TradingName` | — | `name_TradingName` | — | — |
| `content.CompanyRegNumber` | — | `CompanyRegNumber` | — | ✓ Main Calculations |
| `content.name_nameString` | — | `name_nameString` | — | — |
| `content.CustomerAddressCountryCode` | — | `CustomerAddressCountryCode` | — | — |
| `content.CustomerAddressCity` | — | `CustomerAddressCity` | — | ✓ Question Set |
| `content.CustomerAddressCountry` | — | `CustomerAddressCountry` | — | ✓ Question Set |
| `content.CustomerAddressLine1` | — | `CustomerAddressLine1` | — | ✓ Question Set |
| `content.CustomerAddressLine2` | — | `CustomerAddressLine2` | — | ✓ Question Set |
| `content.CustomerAddressPostcode` | — | `CustomerAddressPostcode` | — | ✓ Question Set |
| `content.name_CustomerTitle` | — | `name_CustomerTitle` | — | — |
| `content.name_CustomerFirstName` | — | `name_CustomerFirstName` | — | — |
| `content.name_middleNames` | — | `name_middleNames` | — | — |
| `content.name_CustomerSurname` | — | `name_CustomerSurname` | — | — |
| `content.dateOfBirth` | — | `dateOfBirth` | — | — |
| `addr.PremisesAddressAddressLine1` | — | `PremisesAddressAddressLine1` | — | ✓ Question Set |
| `addr.PremisesAddressAddressLine2` | — | `PremisesAddressAddressLine2` | — | ✓ Question Set |
| `addr.PremisesAddressCity` | — | `PremisesAddressCity` | — | ✓ Question Set |
| `addr.addressLine4` | — | `addressLine4` | — | — |
| `addr.PremisesAddressCountry` | — | `PremisesAddressCountry` | — | ✓ Question Set |
| `addr.PremisesAddressPostcode` | — | `PremisesAddressPostcode` | — | ✓ Question Set |
| `addr.countryCode` | — | `countryCode` | — | — |
| `addr.addressType` | — | `addressType` | — | — |
| `addr.FullAddress` | — | `FullAddress` | — | — |
| `forloop.index \| Plus: 1` | — | `addressID` | — | — |

</details>

## lexisnexis-cc-riskdata-transform-response.liquid

**R1** · response · 72 mappings · 0 in dictionary

```mermaid
flowchart LR
  subgraph SRC["Source — system"]
    s0["response.response.header.client"]
    s1["response.response.header.clientReference"]
    s2["message.type"]
    s3["message.code"]
    s4["message.description"]
    s5["msg.type"]
    s6["msg.code"]
    s7["msg.description"]
    s8["response.response.insurer(@client')'"]
    s9["response.response.insurer(@iilReference')'"]
    s10["data"]
    s11["output(@v1')'"]
    s12["output(@v2')'"]
    s13["output(@v3')'"]
    s14["output(@v4')'"]
    s15["output(@v5')'"]
    s16["output(@v6')'"]
    s17["output(@v7')'"]
    s18["output(@v8')'"]
  end
  subgraph TGT["Target — Instanda"]
    t0["header_client"]
    t1["header_clientReference"]
    t2["header_Message_type(( count ))"]
    t3["header_Message_code(( count ))"]
    t4["header_Message_description(( count ))"]
    t5["insurer_client"]
    t6["insurer_iilReference"]
    t7["insurer_capstone_enrichmentData((count))"]
    t8["UDPRN"]
    t9["UPRN"]
    t10["ParentUPRN"]
    t11["rhighscore"]
    t12["chighscore"]
    t13["swhighscore"]
    t14["gwhighscore"]
    t15["combinedscore"]
  end
  s0 --> t0
  s1 --> t1
  s2 --> t2
  s3 --> t3
  s4 --> t4
  s2 --> t2
  s3 --> t3
  s4 --> t4
  s5 --> t2
  s6 --> t3
  s7 --> t4
  s8 --> t5
  s9 --> t6
  s10 --> t7
  s11 --> t8
  s12 --> t9
  s13 --> t10
  s14 --> t11
  s15 --> t12
  s16 --> t13
  s17 --> t14
  s18 --> t15
```

> Diagram shows the first 22 of 72 mappings for readability. Full detail in the table below and the interactive viewer.

<details><summary>Full mapping table</summary>

| Source variable | ƒ transform | Target key | Type | In dictionary |
| --- | --- | --- | --- | --- |
| `response.response.header.client` | — | `header_client` | — | — |
| `response.response.header.clientReference` | — | `header_clientReference` | — | — |
| `message.type` | — | `header_Message_type{{ count }}` | — | — |
| `message.code` | — | `header_Message_code{{ count }}` | — | — |
| `message.description` | — | `header_Message_description{{ count }}` | — | — |
| `message.type` | — | `header_Message_type{{ count }}` | — | — |
| `message.code` | — | `header_Message_code{{ count }}` | — | — |
| `message.description` | — | `header_Message_description{{ count }}` | — | — |
| `msg.type` | — | `header_Message_type{{ count }}` | — | — |
| `msg.code` | — | `header_Message_code{{ count }}` | — | — |
| `msg.description` | — | `header_Message_description{{ count }}` | — | — |
| `response.response.insurer[@client"]"` | — | `insurer_client` | — | — |
| `response.response.insurer[@iilReference"]"` | — | `insurer_iilReference` | — | — |
| `data` | — | `insurer_capstone_enrichmentData{{count}}` | — | — |
| `output[@v1"]"` | — | `UDPRN` | — | — |
| `output[@v2"]"` | — | `UPRN` | — | — |
| `output[@v3"]"` | — | `ParentUPRN` | — | — |
| `output[@v4"]"` | — | `rhighscore` | — | — |
| `output[@v5"]"` | — | `chighscore` | — | — |
| `output[@v6"]"` | — | `swhighscore` | — | — |
| `output[@v7"]"` | — | `gwhighscore` | — | — |
| `output[@v8"]"` | — | `combinedscore` | — | — |
| `output[@v9"]"` | — | `OS_HEaves` | — | — |
| `output[@v10"]"` | — | `OS_HMax` | — | — |
| `output[@v11"]"` | — | `BS_HMin` | — | — |
| `output[@v12"]"` | — | `BS_HMean` | — | — |
| `output[@v13"]"` | — | `BS_HMax` | — | — |
| `output[@v14"]"` | — | `HSource` | — | — |
| `output[@v15"]"` | — | `MainBldA` | — | — |
| `output[@v16"]"` | — | `Bld_Plots` | — | — |
| `output[@v17"]"` | — | `S_PlotID` | — | — |
| `output[@v18"]"` | — | `S_NumBld` | — | — |
| `output[@v19"]"` | — | `S_PBldA` | — | — |
| `output[@v20"]"` | — | `S_PlotA` | — | — |
| `output[@v21"]"` | — | `S_BigBld` | — | — |
| `output[@v22"]"` | — | `L_PlotID` | — | — |
| `output[@v23"]"` | — | `L_NumBld` | — | — |
| `output[@v24"]"` | — | `L_PBldA` | — | — |
| `output[@v25"]"` | — | `L_PlotA` | — | — |
| `output[@v26"]"` | — | `L_BigBld` | — | — |
| `output[@v27"]"` | — | `Listed` | — | — |
| `output[@v28"]"` | — | `Country` | — | — |
| `output[@v29"]"` | — | `Foot_10m` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v1"]"` | — | `UDPRN` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v2"]"` | — | `UPRN` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v3"]"` | — | `ParentUPRN` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v4"]"` | — | `rhighscore` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v5"]"` | — | `chighscore` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v6"]"` | — | `swhighscore` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v7"]"` | — | `gwhighscore` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v8"]"` | — | `combinedscore` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v9"]"` | — | `OS_HEaves` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v10"]"` | — | `OS_HMax` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v11"]"` | — | `BS_HMin` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v12"]"` | — | `BS_HMean` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v13"]"` | — | `BS_HMax` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v14"]"` | — | `HSource` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v15"]"` | — | `MainBldA` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v16"]"` | — | `Bld_Plots` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v17"]"` | — | `S_PlotID` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v18"]"` | — | `S_NumBld` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v19"]"` | — | `S_PBldA` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v20"]"` | — | `S_PlotA` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v21"]"` | — | `S_BigBld` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v22"]"` | — | `L_PlotID` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v23"]"` | — | `L_NumBld` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v24"]"` | — | `L_PBldA` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v25"]"` | — | `L_PlotA` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v26"]"` | — | `L_BigBld` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v27"]"` | — | `Listed` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v28"]"` | — | `Country` | — | — |
| `response.response.insurer.strategyOutput.outputs[@v29"]"` | — | `Foot_10m` | — | — |

</details>

## lexisnexis-cc-riskdata-transform-subject-B.liquid

**R1** · unknown · 21 mappings · 11 in dictionary

```mermaid
flowchart LR
  subgraph SRC["Source — Instanda"]
    s0["content.subjectType"]
    s1["content.name_InsuredName"]
    s2["content.name_TradingName"]
    s3["content.CompanyRegNumber"]
    s4["content.CustomerAddressLine1"]
    s5["content.CustomerAddressLine2"]
    s6["content.CustomerAddressCity"]
    s7["content.addressLine4"]
    s8["content.CustomerAddressCountry"]
    s9["content.CustomerAddressPostcode"]
    s10["content.CustomerAddressCountryCode"]
    s11["content.addressID"]
    s12["addr.PremisesAddressAddressLine1"]
    s13["addr.PremisesAddressAddressLine2"]
    s14["addr.PremisesAddressCity"]
    s15["addr.addressLine4"]
    s16["addr.PremisesAddressCountry"]
    s17["addr.PremisesAddressPostcode"]
    s18["addr.countryCode"]
    s19["addr.addressType"]
    s20["addr.addressID"]
  end
  subgraph TGT["Target — LexisNexis"]
    t0["subject"]
    t1["companyName"]
    t2["tradingAsName"]
    t3["companyRegistrationNumber"]
    t4["addressLine1"]
    t5["addressLine2"]
    t6["addressLine3"]
    t7["addressLine4"]
    t8["addressLine5"]
    t9["postcode"]
    t10["countryCode"]
    t11["addressID"]
    t12["addressType"]
  end
  s0 --> t0
  s1 --> t1
  s2 --> t2
  s3 --> t3
  s4 --> t4
  s5 --> t5
  s6 --> t6
  s7 --> t7
  s8 --> t8
  s9 --> t9
  s10 --> t10
  s11 --> t11
  s12 --> t4
  s13 --> t5
  s14 --> t6
  s15 --> t7
  s16 --> t8
  s17 --> t9
  s18 --> t10
  s19 --> t12
  s20 --> t11
```

<details><summary>Full mapping table</summary>

| Source variable | ƒ transform | Target key | Type | In dictionary |
| --- | --- | --- | --- | --- |
| `content.subjectType` | — | `subject` | — | — |
| `content.name_InsuredName` | — | `companyName` | — | — |
| `content.name_TradingName` | — | `tradingAsName` | — | — |
| `content.CompanyRegNumber` | — | `companyRegistrationNumber` | — | ✓ Main Calculations |
| `content.CustomerAddressLine1` | — | `addressLine1` | — | ✓ Question Set |
| `content.CustomerAddressLine2` | — | `addressLine2` | — | ✓ Question Set |
| `content.CustomerAddressCity` | — | `addressLine3` | — | ✓ Question Set |
| `content.addressLine4` | — | `addressLine4` | — | — |
| `content.CustomerAddressCountry` | — | `addressLine5` | — | ✓ Question Set |
| `content.CustomerAddressPostcode` | — | `postcode` | — | ✓ Question Set |
| `content.CustomerAddressCountryCode` | — | `countryCode` | — | — |
| `content.addressID` | — | `addressID` | — | — |
| `addr.PremisesAddressAddressLine1` | — | `addressLine1` | — | ✓ Question Set |
| `addr.PremisesAddressAddressLine2` | — | `addressLine2` | — | ✓ Question Set |
| `addr.PremisesAddressCity` | — | `addressLine3` | — | ✓ Question Set |
| `addr.addressLine4` | — | `addressLine4` | — | — |
| `addr.PremisesAddressCountry` | — | `addressLine5` | — | ✓ Question Set |
| `addr.PremisesAddressPostcode` | — | `postcode` | — | ✓ Question Set |
| `addr.countryCode` | — | `countryCode` | — | — |
| `addr.addressType` | — | `addressType` | — | — |
| `addr.addressID` | — | `addressID` | — | — |

</details>

## lexisnexis-cc-riskdata-transform-subject-N.liquid

**R1** · unknown · 21 mappings · 11 in dictionary

```mermaid
flowchart LR
  subgraph SRC["Source — Instanda"]
    s0["content.subjectType"]
    s1["content.name_nameString"]
    s2["content.dateOfBirth"]
    s3["content.CompanyRegNumber"]
    s4["content.CustomerAddressLine1"]
    s5["content.CustomerAddressLine2"]
    s6["content.CustomerAddressCity"]
    s7["content.addressLine4"]
    s8["content.CustomerAddressCountry"]
    s9["content.CustomerAddressPostcode"]
    s10["content.CustomerAddressCountryCode"]
    s11["content.addressID"]
    s12["addr.PremisesAddressAddressLine1"]
    s13["addr.PremisesAddressAddressLine2"]
    s14["addr.PremisesAddressCity"]
    s15["addr.addressLine4"]
    s16["addr.PremisesAddressCountry"]
    s17["addr.PremisesAddressPostcode"]
    s18["addr.countryCode"]
    s19["addr.addressType"]
    s20["addr.addressID"]
  end
  subgraph TGT["Target — LexisNexis"]
    t0["subject"]
    t1["nameString"]
    t2["dateOfBirth"]
    t3["companyRegistrationNumber"]
    t4["addressLine1"]
    t5["addressLine2"]
    t6["addressLine3"]
    t7["addressLine4"]
    t8["addressLine5"]
    t9["postcode"]
    t10["countryCode"]
    t11["addressID"]
    t12["addressType"]
  end
  s0 --> t0
  s1 --> t1
  s2 --> t2
  s3 --> t3
  s4 --> t4
  s5 --> t5
  s6 --> t6
  s7 --> t7
  s8 --> t8
  s9 --> t9
  s10 --> t10
  s11 --> t11
  s12 --> t4
  s13 --> t5
  s14 --> t6
  s15 --> t7
  s16 --> t8
  s17 --> t9
  s18 --> t10
  s19 --> t12
  s20 --> t11
```

<details><summary>Full mapping table</summary>

| Source variable | ƒ transform | Target key | Type | In dictionary |
| --- | --- | --- | --- | --- |
| `content.subjectType` | — | `subject` | — | — |
| `content.name_nameString` | — | `nameString` | — | — |
| `content.dateOfBirth` | — | `dateOfBirth` | — | — |
| `content.CompanyRegNumber` | — | `companyRegistrationNumber` | — | ✓ Main Calculations |
| `content.CustomerAddressLine1` | — | `addressLine1` | — | ✓ Question Set |
| `content.CustomerAddressLine2` | — | `addressLine2` | — | ✓ Question Set |
| `content.CustomerAddressCity` | — | `addressLine3` | — | ✓ Question Set |
| `content.addressLine4` | — | `addressLine4` | — | — |
| `content.CustomerAddressCountry` | — | `addressLine5` | — | ✓ Question Set |
| `content.CustomerAddressPostcode` | — | `postcode` | — | ✓ Question Set |
| `content.CustomerAddressCountryCode` | — | `countryCode` | — | — |
| `content.addressID` | — | `addressID` | — | — |
| `addr.PremisesAddressAddressLine1` | — | `addressLine1` | — | ✓ Question Set |
| `addr.PremisesAddressAddressLine2` | — | `addressLine2` | — | ✓ Question Set |
| `addr.PremisesAddressCity` | — | `addressLine3` | — | ✓ Question Set |
| `addr.addressLine4` | — | `addressLine4` | — | — |
| `addr.PremisesAddressCountry` | — | `addressLine5` | — | ✓ Question Set |
| `addr.PremisesAddressPostcode` | — | `postcode` | — | ✓ Question Set |
| `addr.countryCode` | — | `countryCode` | — | — |
| `addr.addressType` | — | `addressType` | — | — |
| `addr.addressID` | — | `addressID` | — | — |

</details>

## lexisnexis-cc-riskdata-transform-subject-P.liquid

**R1** · unknown · 23 mappings · 11 in dictionary

```mermaid
flowchart LR
  subgraph SRC["Source — Instanda"]
    s0["content.subjectType"]
    s1["content.name_CustomerTitle"]
    s2["content.name_CustomerFirstName"]
    s3["content.name_middleNames"]
    s4["content.dateOfBirth"]
    s5["content.CompanyRegNumber"]
    s6["content.CustomerAddressLine1"]
    s7["content.CustomerAddressLine2"]
    s8["content.CustomerAddressCity"]
    s9["content.addressLine4"]
    s10["content.CustomerAddressCountry"]
    s11["content.CustomerAddressPostcode"]
    s12["content.CustomerAddressCountryCode"]
    s13["content.addressID"]
    s14["addr.PremisesAddressAddressLine1"]
    s15["addr.PremisesAddressAddressLine2"]
    s16["addr.PremisesAddressCity"]
    s17["addr.addressLine4"]
    s18["addr.PremisesAddressCountry"]
    s19["addr.PremisesAddressPostcode"]
    s20["addr.countryCode"]
    s21["addr.addressType"]
  end
  subgraph TGT["Target — LexisNexis"]
    t0["subject"]
    t1["title"]
    t2["forename"]
    t3["middleNames"]
    t4["dateOfBirth"]
    t5["companyRegistrationNumber"]
    t6["addressLine1"]
    t7["addressLine2"]
    t8["addressLine3"]
    t9["addressLine4"]
    t10["addressLine5"]
    t11["postcode"]
    t12["countryCode"]
    t13["addressID"]
    t14["addressType"]
  end
  s0 --> t0
  s1 --> t1
  s2 --> t2
  s3 --> t3
  s4 --> t4
  s5 --> t5
  s6 --> t6
  s7 --> t7
  s8 --> t8
  s9 --> t9
  s10 --> t10
  s11 --> t11
  s12 --> t12
  s13 --> t13
  s14 --> t6
  s15 --> t7
  s16 --> t8
  s17 --> t9
  s18 --> t10
  s19 --> t11
  s20 --> t12
  s21 --> t14
```

> Diagram shows the first 22 of 23 mappings for readability. Full detail in the table below and the interactive viewer.

<details><summary>Full mapping table</summary>

| Source variable | ƒ transform | Target key | Type | In dictionary |
| --- | --- | --- | --- | --- |
| `content.subjectType` | — | `subject` | — | — |
| `content.name_CustomerTitle` | — | `title` | — | — |
| `content.name_CustomerFirstName` | — | `forename` | — | — |
| `content.name_middleNames` | — | `middleNames` | — | — |
| `content.dateOfBirth` | — | `dateOfBirth` | — | — |
| `content.CompanyRegNumber` | — | `companyRegistrationNumber` | — | ✓ Main Calculations |
| `content.CustomerAddressLine1` | — | `addressLine1` | — | ✓ Question Set |
| `content.CustomerAddressLine2` | — | `addressLine2` | — | ✓ Question Set |
| `content.CustomerAddressCity` | — | `addressLine3` | — | ✓ Question Set |
| `content.addressLine4` | — | `addressLine4` | — | — |
| `content.CustomerAddressCountry` | — | `addressLine5` | — | ✓ Question Set |
| `content.CustomerAddressPostcode` | — | `postcode` | — | ✓ Question Set |
| `content.CustomerAddressCountryCode` | — | `countryCode` | — | — |
| `content.addressID` | — | `addressID` | — | — |
| `addr.PremisesAddressAddressLine1` | — | `addressLine1` | — | ✓ Question Set |
| `addr.PremisesAddressAddressLine2` | — | `addressLine2` | — | ✓ Question Set |
| `addr.PremisesAddressCity` | — | `addressLine3` | — | ✓ Question Set |
| `addr.addressLine4` | — | `addressLine4` | — | — |
| `addr.PremisesAddressCountry` | — | `addressLine5` | — | ✓ Question Set |
| `addr.PremisesAddressPostcode` | — | `postcode` | — | ✓ Question Set |
| `addr.countryCode` | — | `countryCode` | — | — |
| `addr.addressType` | — | `addressType` | — | — |
| `addr.addressID` | — | `addressID` | — | — |

</details>
