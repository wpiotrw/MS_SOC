---
title: Slovakia personal number entity definition | Microsoft Learn
description: Slovakia personal number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-slovakia-personal-number
platformId: b8fab939-94e7-a089-209d-69f8b69a8da3
---

# Slovakia personal number entity definition

## Format

Nine or 10 digits containing optional backslash

## Pattern

- six digits representing date of birth
- optional slash (/)
- three digits
- one optional check digit

## Checksum

Yes

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it detected this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_slovakia_eu_national_id_card` finds content that matches the pattern.
- A keyword from `Keywords_slovakia_eu_national_id_card` is found.

A DLP policy has low confidence that it detected this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_slovakia_eu_national_id_card` finds content that matches the pattern.

```xml
 <!-- Slovakia Personal Number -->
      <Entity id="951c26b7-3b35-4f73-924b-15dd599cb9ab" patternsProximity="300" recommendedConfidence="85" relaxProximity="true">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Func_slovakia_eu_national_id_card" />
          <Match idRef="Keywords_slovakia_eu_national_id_card" />
        </Pattern>
        <Pattern confidenceLevel="65">
          <IdMatch idRef="Func_slovakia_eu_national_id_card" />
        </Pattern>
      </Entity>
    </Version>
```

## Keywords

### Keywords\_slovakia\_eu\_national\_id\_card

- azonosító szám
- birth number
- číslo národnej identifikačnej karty
- číslo občianského preukazu
- daňové číslo
- id number
- identification no
- identification number
- identifikačná karta č
- identifikačné číslo
- identity card no
- identity card number
- národná identifikačná značka č
- national number
- nationalnumber#
- nemzeti személyazonosító igazolvány
- personalidnumber#
- rč
- rodne cislo
- rodné číslo
- social security number
- ssn#
- ssn
- személyi igazolvány szám
- személyi igazolvány száma
- személyigazolvány szám
- tax file no
- tax file number
- tax id
- tax identification no
- tax identification number
- tax no#
- tax no
- tax number
- tax registration number
- taxid#
- taxidno#
- taxidnumber#
- taxno#
- taxnumber#
- taxnumber
- tin id
- tin no
- tin#