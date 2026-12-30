---
title: Indonesia identity card (KTP) number entity definition | Microsoft Learn
description: Indonesia identity card (KTP) number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-indonesia-identity-card-number
platformId: 2e6ab8bd-a4d4-cbe6-858f-e99315af62a4
---

# Indonesia identity card (KTP) number entity definition

## Format

Sixteen digits

## Pattern

Sixteen digits:

- Two-digit province code
- Four digits
- Six digits in the format DDMMYY, which are the date of birth
- Four digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_indonesia_id_card` finds content that matches the pattern.
- A keyword from `Keyword_indonesia_id_card` is found.

```xml
<!-- Indonesia Identity Card (KTP) Number -->
<Entity id="da68fdb0-f383-4981-8c86-82689d3b7d55" recommendedConfidence="85" patternsProximity="300">
  <Pattern confidenceLevel="85">
     <IdMatch idRef="Regex_indonesia_id_card"/>
     <Match idRef="Keyword_indonesia_id_card"/>
</Entity>
```

## Keywords

### Keyword\_indonesia\_id\_card

- KTP
- Kartu Tanda Penduduk
- Nomor Induk Kependudukan