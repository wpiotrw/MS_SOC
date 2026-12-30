---
title: Singapore passport number entity definition | Microsoft Learn
description: Singapore passport number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-singapore-passport-number
platformId: 27e94777-8d71-4a70-4468-dc9588310e25
---

# Singapore passport number entity definition

## Format

Nine alphanumeric characters with only specific values for letters.

## Pattern

- a letter e/E or k/K followed by
- seven digits followed by
- a letter

## Checksum

Not applicable

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A Data Loss Protection (DLP) policy has high confidence of detection for this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_singapore_passport_number` finds content that matches the pattern.
- A keyword from `Keyword_singapore_passport_number` is found.

A DLP policy has low confidence of detection for this type of sensitive information if, within a proximity of 300 characters:

- The regular expression Regex\_singapore\_passport\_number finds content that matches the pattern.

```xml
      <!-- Singapore Passport Number -->
      <Entity id="4081ae73-c4ec-405d-932c-8b36ae35b20c" patternsProximity="300" recommendedConfidence="85" relaxProximity="true">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Regex_singapore_passport_number" />
          <Match idRef="Keyword_singapore_passport_number" />
        </Pattern>
        <Pattern confidenceLevel="65">
          <IdMatch idRef="Regex_singapore_passport_number" />
        </Pattern>
      </Entity>
```

## Keywords

**Keyword\_singapore\_passport\_number**

- passport#
- passport #
- passportno
- passport no
- passportnumber
- passport number
- passportnumbers
- passport numbers
- pasport#
- pasport #
- pasportno
- pasport no
- pasportnumber
- pasport number
- pasportnumbers
- pasport numbers
- no. pasport
- nombor pasport
- nomborpasport