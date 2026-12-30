---
title: Indonesia passport number entity definition | Microsoft Learn
description: Indonesia passport number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-indonesia-passport-number
platformId: 936470ab-3720-ee0c-a0ff-edab422b6a21
---

# Indonesia passport number entity definition

## Format

Seven to Nine alphanumeric characters

## Pattern

- one or two letters
- followed by six or seven digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_indonesia_passport_number` finds content that matches the pattern.
- A keyword from `Keyword_indonesia_passport_numbe` is found.

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_indonesia_passport_number` finds content that matches the pattern.

```xml
    <!-- Indonesia Passport Number -->
    <Entity id="d0001c83-e72f-4360-98d3-f5a41dc5a380" patternsProximity="300" recommendedConfidence="75" relaxProximity="true">
      <Pattern confidenceLevel="75">
        <IdMatch idRef="Regex_indonesia_passport_number" />
        <Match idRef="Keyword_indonesia_passport_number" />
      </Pattern>
      <Pattern confidenceLevel="65">
        <IdMatch idRef="Regex_indonesia_passport_number" />
      </Pattern>
    </Entity>
```

## Keywords

### Keyword\_indonesia\_passport\_number

- passport#
- passport #
- passportno
- passport no
- passportnumber
- passport number
- passportnumbers
- passport numbers
- passport
- passport no.
- passportno#
- passport book
- passportbook#
- paspor
- nomor paspor
- paspornomor
- paspor no
- no. paspor.