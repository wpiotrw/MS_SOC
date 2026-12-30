---
title: France national ID card (CNI) entity definition | Microsoft Learn
description: France national ID card (CNI) sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-france-national-id-card
platformId: cd742919-6df9-242d-6056-7d8a9841a1fc
---

# France national ID card (CNI) entity definition

## Format

Twelve digits

or

Twelve letters and digits

or

Nine letters and digits

## Pattern

Twelve digits

or

Combination of twelve digits and letters

or

Combination of nine digits and letters

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_france_cni` finds content that matches the pattern.
- A keyword from `Keywords_france_eu_national_id_card` is found.

```xml
    <!-- France CNI -->
    <Entity id="f741ac74-1bc0-4665-b69b-f0c7f927c0c4" patternsProximity="300" recommendedConfidence="65">
      <Pattern confidenceLevel="65">
        <IdMatch idRef="Regex_france_cni" />
        <Match idRef="Keywords_france_eu_national_id_card" />
      </Pattern>
    </Entity>
```

## Keywords

### Keywords\_france\_eu\_national\_id\_card

- card number
- carte nationale d'identité
- carte nationale d'idenite no
- cni#
- cni
- compte bancaire
- national identification number
- national identity
- nationalidno#
- numéro d'assurance maladie
- numéro de carte vitale