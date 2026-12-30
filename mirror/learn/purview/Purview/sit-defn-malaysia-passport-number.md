---
title: Malaysia passport number entity definition | Microsoft Learn
description: Malaysia passport number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-malaysia-passport-number
platformId: ca41d9a0-eb1a-acaf-7f6d-7a5423aaf413
---

# Malaysia passport number entity definition

## Format

Nine alphanumeric characters with only specific values for letters

## Pattern

- a letter (A/H/K/a/h/k) followed by
- eight digits

## Checksum

Not applicable

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A Data Loss Protection (DLP) policy has high confidence of detection for this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_malaysia_passport_number` finds content that matches the pattern.
- A keyword from `Keyword_malaysia_passport_number` is found.

A DLP policy has low confidence of detection for this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_malaysia_passport_number` finds content that matches the pattern.

```xml
        <!-- Malaysia Passport Number -->
      <Entity id="00aa00aa-bb11-cc22-dd33-44ee44ee44ee" patternsProximity="300" recommendedConfidence="85" relaxProximity="true">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Regex_malaysia_passport_number" />
          <Match idRef="Keyword_malaysia_passport_number" />
        </Pattern>
        <Pattern confidenceLevel="65">
          <IdMatch idRef="Regex_malaysia_passport_number" />
        </Pattern>
      </Entity>
```

## Keywords

**Keyword\_malaysia\_passport\_number**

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