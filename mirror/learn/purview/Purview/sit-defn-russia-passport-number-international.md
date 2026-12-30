---
title: Russian Passport Number (International) entity definition | Microsoft Learn
description: Russian Passport Number (International) sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-russia-passport-number-international
platformId: 0b3d1b1e-547e-523d-cb97-2affafa3188f
---

# Russian Passport Number (International) entity definition

## Format

nine-digit number

## Pattern

nine-digit number:

- two digits
- an optional space or hyphen
- seven digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_Russian_Passport_Number_International` finds content that matches the pattern.
- A keyword from `Keyword_Russian_Passport_Number` is found.

```xml
      <!-- Russian Passport Number International -->
      <Entity id="ac5f4878-75e4-4b82-af2d-02e13ea9f411" patternsProximity="300" recommendedConfidence="75">
        <Pattern confidenceLevel="75">
          <IdMatch idRef="Regex_Russian_Passport_Number_International" />
          <Match idRef="Keyword_Russian_Passport_Number" />
        </Pattern>
      </Entity>
```

## Keywords

### Keywords\_russia\_passport\_number\_international

- passport number
- passport no
- passport #
- passport id
- passportno#
- passportnumber#
- паспорт нет
- паспорт id
- pоссийской паспорт
- pусский номер паспорта
- паспорт#
- паспортid#
- номер паспорта
- номерпаспорта#