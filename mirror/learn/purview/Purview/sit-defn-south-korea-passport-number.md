---
title: South Korea passport number entity definition | Microsoft Learn
description: South Korea passport number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-south-korea-passport-number
platformId: f50fe478-45c3-cbf2-98e9-57ab771ab684
---

# South Korea passport number entity definition

## Format

Nine alphanumeric characters; only specific values are allowed.

## Pattern

- a letter (M|S|R|O|D) followed by
- eight digits

Or

- a letter (M|S|R|O|D) followed by
- three digits followed by
- one letter followed by
- four digits

## Checksum

Not applicable

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_south_korea_passport_number` finds content that matches the pattern.
- A keyword from `Keyword_south_korea_passport_number` is found.

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression Regex\_south\_korea\_passport\_number finds content that matches the pattern.

```xml
      <!-- South Korea Passport Number -->
      <Entity id="cb725748-0f69-4282-8a03-e9b222a10a18" patternsProximity="300" recommendedConfidence="85">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Regex_south_korea_passport_number" />
          <Match idRef="Keyword_south_korea_passport_number" />
        </Pattern>
        <Pattern confidenceLevel="65">
          <IdMatch idRef="Regex_south_korea_passport_number" />
        </Pattern>
      </Entity>
```

## Keywords

**Keyword\_south\_korea\_passport\_number**

- passport#
- passport #
- passportno
- passport no
- passportnumber
- passport number
- passportnumbers
- passport numbers
- 여권 번호
- 한국어 여권
- 여권 번호
- 여권번호
- 한국 여권
- 한국여권
- 한국 여권 번호