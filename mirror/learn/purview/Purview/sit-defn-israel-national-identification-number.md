---
title: Israel National ID entity definition | Microsoft Learn
description: Israel National ID sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-israel-national-identification-number
platformId: 99285688-de9b-3fd7-6938-4c38f96999fe
---

# Israel National ID entity definition

## Format

nine digits

## Pattern

nine consecutive digits

## Checksum

Yes

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_israeli_national_id_number` finds content that matches the pattern.
- A keyword from `Keyword_Israel_National_ID` is found.
- The checksum passes.

```xml
<!-- Israel National ID Number -->
<Entity id="e05881f5-1db1-418c-89aa-a3ac5c5277ee" patternsProximity="300" recommendedConfidence="75">
    <Pattern confidenceLevel="75">
        <IdMatch idRef="Func_israeli_national_id_number" />
        <Any minMatches="1">
          <Match idRef="Keyword_Israel_National_ID" />
        </Any>
    </Pattern>
</Entity>
```

## Keywords

### Keyword\_Israel\_National\_ID

- תעודת זהות
- .ת.ז
- מספר זיהוי
- מספר זהות
- זהותישר אלית
- מספר הזהות
- هوية إسرائ يلية
- رقم الهوية
- بطاقة تعريف
- idnumber#
- id number
- identity no
- identitynumber#
- identity number
- israeliidentitynumber
- personal id
- unique id