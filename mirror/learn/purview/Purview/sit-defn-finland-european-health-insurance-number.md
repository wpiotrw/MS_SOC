---
title: Finland european health insurance number entity definition | Microsoft Learn
description: Finland european health insurance number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-finland-european-health-insurance-number
platformId: 9acd83eb-7677-b07f-ea00-d940ce3c85ac
---

# Finland european health insurance number entity definition

## Format

20-digit number

## Pattern

20-digit number:

- 10 digits - 8024680246
- an optional space or hyphen
- 10 digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_Finland_European_Health_Insurance_Number` finds content that matches the pattern.
- A keyword from `Keyword_Finland_European_Health_Insurance_Number` is found.

```xml
      <!-- Finland European Health Insurance Number -->
      <Entity id="60f75aed-81bf-4625-89b0-0846b9248ee7" patternsProximity="300" recommendedConfidence="75">
        <Pattern confidenceLevel="75">
          <IdMatch idRef="Regex_Finland_European_Health_Insurance_Number"/>
          <Match idRef="Keyword_Finland_European_Health_Insurance_Number"/>
        </Pattern>
      </Entity>
```

## Keywords

### Keyword\_finland\_european\_health\_insurance\_number

- ehic#
- ehic
- finlandehicnumber#
- finska sjukförsäkringskort
- health card
- health insurance card
- health insurance number
- hälsokort
- sairaanhoitokortin
- sairausvakuutuskortti
- sairausvakuutusnumero
- sjukförsäkring nummer
- sjukförsäkringskort
- suomen sairausvakuutuskortti
- terveyskortti