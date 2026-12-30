---
title: UAE passport number entity definition | Microsoft Learn
description: U.A.E passport number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-uae-passport-number
platformId: 876cbe1d-2ecc-33e4-6549-9729e2dfaf8a
---

# UAE passport number entity definition

## Format

Nine alphanumeric characters that must include letters of specific values

## Pattern

Nine alphanumeric characters from numerals 0–9 and letters C, F, G, H, J, K, L, M, N, P, R, T, V, W, X, Y, Z

## Checksum

All nine characters shouldn't be digits.

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_uae_passport_number` finds content that matches the pattern.
- A keyword from `Keyword_uae_passport_number` is found.

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

The regular expression `Regex_uae_passport_number` finds content that matches the pattern.

```xml
  <!-- UAE Passport Number -->
      <Entity id="111b5e63-6f4e-47c6-99bc-dd95625a5acf" patternsProximity="300" recommendedConfidence="85">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Regex_uae_passport_number" />
          <Match idRef="Keyword_uae_passport_number" />
        </Pattern>
        <Pattern confidenceLevel="65">
          <IdMatch idRef="Regex_uae_passport_number" />
        </Pattern>
      </Entity>
```

## Keywords

**Keyword\_uae\_passport\_number**

- جواز سفر
- جواز سفر#
- passport#
- passport #
- passportno
- passport no
- passportnumber
- passport number
- passportnumbers
- passport numbers