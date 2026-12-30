---
title: Colombia tax identification number entity definition | Microsoft Learn
description: Colombia tax identification number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-colombia-tax-identification-number
platformId: 4b8cff0d-b4bd-f949-02ff-6fabf73a5729
---

# Colombia tax identification number entity definition

## Format

Ten digits with a verification digit, validated by a checksum function.

## Pattern

Ten digits:

- Nine digits followed by
- One check digit (verification digit)

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Checksum

Yes

## Definition

A data loss prevention (DLP) policy has high confidence that it detects this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_Colombian_Tax_Identification_Number` finds content that matches the pattern.
- A keyword from `Keyword_Colombian_Tax_Identification_Number` is found.

A DLP policy has medium confidence that it detects this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_Colombian_Tax_Identification_Number` finds content that matches the pattern.

```xml
    <!-- Colombian Tax Identification Number-->
    <Entity id="00aa00aa-bb11-cc22-dd33-44ee44ee44ee" patternsProximity="300" recommendedConfidence="85" filters="colombian_tax_id_filter">
      <Pattern confidenceLevel="85">
        <IdMatch idRef="Func_Colombian_Tax_Identification_Number" />
        <Match idRef="Keyword_Colombian_Tax_Identification_Number" />
      </Pattern>
      <Pattern confidenceLevel="75">
        <IdMatch idRef="Func_Colombian_Tax_Identification_Number" />
      </Pattern>
    </Entity>
```

## Keywords

### Keyword\_Colombian\_Tax\_Identification\_Number

- NIT.
- NIT
- nit.
- nit
- Nit.
- tax ID
- taxID#
- taxId
- taxidnumber
- tax number
- tax no
- tax #
- tax#
- taxpayer ID
- taxpayer number
- taxpayer no
- taxpayer #
- taxpayer#
- tax identity
- tax identification
- tin id
- tin no
- tin#