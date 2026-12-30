---
title: Russia taxpayer identification number entity definition | Microsoft Learn
description: Russia taxpayer identification number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-russia-taxpayer-identification-number
platformId: a1ba5db2-775e-bff1-1e9c-85c8b74416ab
---

# Russia taxpayer identification number entity definition

## Format

10 or 12 digits, validated by a checksum function.

## Pattern

10 digits (organizations) or 12 digits (individuals):

- Four digits (tax authority code)
- Five or six digits (serial number)
- One or two check digits

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Checksum

Yes

## Definition

A data loss prevention (DLP) policy has high confidence that it detects this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_Russian_Taxpayer_Identification_Number` finds content that matches the pattern.
- A keyword from `Keyword_Russian_Taxpayer_Identification_Number` is found.

A DLP policy has medium confidence that it detects this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_Russian_Taxpayer_Identification_Number` finds content that matches the pattern.

```xml
    <!-- Russian Taxpayer Identification Number -->
    <Entity id="00aa00aa-bb11-cc22-dd33-44ee44ee44ee" patternsProximity="300" recommendedConfidence="85" filters="russian_taxpayer_id_filter">
      <Pattern confidenceLevel="85">
        <IdMatch idRef="Func_Russian_Taxpayer_Identification_Number" />
        <Match idRef="Keyword_Russian_Taxpayer_Identification_Number" />
      </Pattern>
      <Pattern confidenceLevel="75">
        <IdMatch idRef="Func_Russian_Taxpayer_Identification_Number" />
      </Pattern>
    </Entity>
```

## Keywords

The following keywords are used for detection. These include Taxpayer Identification Number (TIN) variations and Russian-language equivalents.

### Keyword\_Russian\_Taxpayer\_Identification\_Number

- `TIN`
- `taxpayer number`
- `taxpayer ID`
- `taxpayer no`
- `tax ID`
- `Tin`
- `tinno#`
- `Inn`
- `inn#`
- `taxpayerno#`
- `taxid#`
- `taxpayeridno#`
- `taxpayerid#`
- `taxpayer`
- `tax identification`
- `tax payer`
- `taxid`
- `НДС`
- `номер налогоплательщика`
- `Налогоплательщика ИД`
- `налог число`
- `налогчисло#`
- `ИНН`
- `НДС#`