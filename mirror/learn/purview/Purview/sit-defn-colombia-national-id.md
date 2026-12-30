---
title: Colombia national ID entity definition | Microsoft Learn
description: Colombia national ID sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-colombia-national-id
platformId: b5a7c636-bba2-c7ae-bda4-1a8771643889
---

# Colombia national ID entity definition

## Format

Eight to 10 digits with optional separators (dots or commas).

## Pattern

Eight to 10 digits:

- Two digits followed by six digits (with optional dot or comma separators between groups of three), or
- The digit 1 followed by nine digits (with optional dot or comma separators between groups of three)

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Checksum

No

## Definition

A data loss prevention (DLP) policy has medium confidence that it detects this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_colombia_national_id_number` finds content that matches the pattern.
- A keyword from `Keywords_colombia_national_id_number` is found.

```xml
    <!-- Colombia National ID -->
    <Entity id="00aa00aa-bb11-cc22-dd33-44ee44ee44ee" patternsProximity="300" recommendedConfidence="75">
      <Pattern confidenceLevel="75">
        <IdMatch idRef="Regex_colombia_national_id_number" />
        <Match idRef="Keywords_colombia_national_id_number" />
      </Pattern>
    </Entity>
```

## Keywords

### Keywords\_colombia\_national\_id\_number

- Cedula
- Cédula
- documento de identificacion
- documento de identificación
- NUIP
- Número Único de Identificación