---
title: France health insurance number entity definition | Microsoft Learn
description: France health insurance number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-france-health-insurance-number
platformId: 1efe8e25-565d-6464-a691-3d284b94129a
---

# France health insurance number entity definition

## Format

21-digit number

## Pattern

21-digit number:

- 10 digits
- an optional space
- 10 digits
- an optional space
- a digit

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- the regex `Regex_France_Health_Insurance_Number` finds content that matches the pattern.
- a keyword from `Keyword_France_Health_Insurance_Number` is found.

```xml
      <!-- France Health Insurance Number -->
      <Entity id="9bc2069e-76df-4ff9-ac02-2f519469e236" patternsProximity="300" recommendedConfidence="75">
        <Pattern confidenceLevel="75">
          <IdMatch idRef="Regex_France_Health_Insurance_Number"/>
          <Match idRef="Keyword_France_Health_Insurance_Number"/>
        </Pattern>
      </Entity>
```

## Keywords

### Keyword\_France\_health\_insurance\_number

- insurance card
- carte vitale
- carte d'assuré social