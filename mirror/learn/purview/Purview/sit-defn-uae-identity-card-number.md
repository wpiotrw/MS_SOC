---
title: UAE identity card number entity definition | Microsoft Learn
description: U.A.E identity card number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-uae-identity-card-number
platformId: 5c2c5e8a-4e56-18f8-4b7f-9ac7caa3020f
---

# UAE identity card number entity definition

## Format

Fifteen digits with optional hyphens and must pass the Luhn check

## Pattern

Fifteen digits pattern

- three digits
- optional hyphen
- four digits
- optional hyphen
- seven digits
- optional hyphen
- one digit

## Checksum

Luhn check

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_uae_id_card_number` finds content that matches the pattern.
- A keyword from Keyword\_uae\_id\_card\_number is found.

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_uae_id_card_number` finds content that matches the pattern.

```xml
     <!-- UAE Identity Card Number -->
      <Entity id="853a8051-ad90-417c-9345-c73ac0adc1c3" patternsProximity="300" recommendedConfidence="85">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Regex_uae_id_card_number" />
          <Match idRef="Keyword_uae_id_card_number" />
        </Pattern>
        <Pattern confidenceLevel="75">
          <IdMatch idRef="Regex_uae_id_card_number" />
        </Pattern>
      </Entity>
```

## Keywords

**Keyword\_uae\_id\_card\_number**

- Emirates id
- ID number
- id no
- id #
- id#
- identification number
- identification no
- identification #
- identification#
- emirates identity card
- Insurance Number
- insurance no
- insurance#
- insurance #
- التأمين رقم
- التأمينرقم#
- رقم الهوية
- رقم الهوية#