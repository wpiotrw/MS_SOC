---
title: Cyprus identity card entity definition | Microsoft Learn
description: Cyprus identity card sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-cyprus-identity-card
platformId: 8110c33c-9b17-5086-2723-9d0e2374cdc4
---

# Cyprus identity card entity definition

## Format

10 digits without spaces and delimiters

## Pattern

10 digits

## Checksum

Not applicable

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_cyprus_eu_national_id_card` finds content that matches the pattern.
- A keyword from `Keywords_cyprus_eu_national_id_card` is found.

```xml
      <!-- Cyprus Identity Card -->
      <Entity id="3ba8afe5-7a6c-4929-8247-0001b6878438" patternsProximity="300" recommendedConfidence="75">
        <Pattern confidenceLevel="75">
          <IdMatch idRef="Regex_cyprus_eu_national_id_card" />
          <Match idRef="Keywords_cyprus_eu_national_id_card" />
        </Pattern>
      </Entity>
```

## Keywords

### Keywords\_cyprus\_eu\_national\_id\_card

- id card number
- identity card number
- kimlik karti
- national identification number
- personal id number
- ταυτοτητασ