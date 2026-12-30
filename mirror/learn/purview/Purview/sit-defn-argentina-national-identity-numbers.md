---
title: Argentina national identity (DNI) number entity definition | Microsoft Learn
description: Argentina national identity (DNI) number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-argentina-national-identity-numbers
platformId: b45cf636-91d0-d01e-ee0d-5e0e42c6c31c
---

# Argentina national identity (DNI) number entity definition

## Format

Eight digits with or without periods

## Pattern

Eight digits:

- two digits
- an optional period
- three digits
- an optional period
- three digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression Regex\_argentina\_national\_id finds content that matches the pattern.
- A keyword from Keyword\_argentina\_national\_id is found.

```xml
<!-- Argentina National Identity (DNI) Number -->
<Entity id="eefbb00e-8282-433c-8620-8f1da3bffdb2" recommendedConfidence="75" patternsProximity="300">
   <Pattern confidenceLevel="75">
      <IdMatch idRef="Regex_argentina_national_id"/>
      <Match idRef="Keyword_argentina_national_id"/>
  </Pattern>
</Entity>
```

## Keywords

### Keyword\_argentina\_national\_id

- Argentina National Identity number
- cedula
- cédula
- dni
- documento nacional de identidad
- documento número
- documento numero
- registro nacional de las personas
- rnp