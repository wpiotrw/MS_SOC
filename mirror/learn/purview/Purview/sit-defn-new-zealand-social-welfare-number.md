---
title: New Zealand social welfare number entity definition | Microsoft Learn
description: New Zealand social welfare number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-new-zealand-social-welfare-number
platformId: b2385c63-1f7b-3883-5291-e6b9c7a22b43
---

# New Zealand social welfare number entity definition

## Format

nine digits

## Pattern

nine digits

- three digits
- an optional hyphen
- three digits
- an optional hyphen
- three digits

## Checksum

Yes

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_newzealand_social_welfare_number` finds content that matches the pattern.
- A keyword from `Keywords_newzealand_social_welfare_number` is found.

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_newzealand_social_welfare_number` finds content that matches the pattern.

```xml
      <!-- Newzealand Social Welfare Number -->
      <Entity id="20f3c48d-4ac1-4cd2-86bd-34ecc1826e9d" patternsProximity="300" recommendedConfidence="85">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Func_newzealand_social_welfare_number" />
          <Match idRef="Keywords_newzealand_social_welfare_number" />
        </Pattern>
        <Pattern confidenceLevel="65">
          <IdMatch idRef="Func_newzealand_social_welfare_number" />
        </Pattern>
      </Entity>
    </Version>
```

## Keywords

### Keyword\_new\_zealand\_social\_welfare\_number

- social welfare #
- social welfare#
- social welfare No.
- social welfare number
- swn#