---
title: Philippines National ID entity definition | Microsoft Learn
description: Philippines National ID sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-philippines-national-identification-number
platformId: c7959f3c-2c30-ba34-3cb2-bb885a2998ba
---

# Philippines National ID entity definition

## Format

Twelve digits plus optional delimiters

## Pattern

- four digits
- followed by hyphen (optional)
- four digits
- followed by hyphen (optional)
- four digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regx `Regex_phillipines_national_id` finds content that matches the pattern.
- A keyword from `Keyword_phillipines_national_id` is found.

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regx `Regex_phillipines_national_id` finds content that matches the pattern.

```xml
<!-- Philippines National ID -->
    <Entity id="3257da62-3d98-44ca-a923-6f8b0cd94b7f" patternsProximity="300" recommendedConfidence="75" relaxProximity="true">
      <Pattern confidenceLevel="75">
        <IdMatch idRef="Regex_phillipines_national_id" />
        <Match idRef="Keyword_phillipines_national_id" />
      </Pattern>
      <Pattern confidenceLevel="65">
        <IdMatch idRef="Regex_phillipines_national_id" />
      </Pattern>
    </Entity>
```

## Keywords

### Keyword\_phillipines\_national\_id

- PhilSys
- Phil ID
- National ID
- PSN
- PhilSys Number
- ID number
- National identification number