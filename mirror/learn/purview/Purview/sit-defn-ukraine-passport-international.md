---
title: Ukraine Passport Number (International) entity definition | Microsoft Learn
description: Ukraine Passport Number (International) sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-ukraine-passport-international
platformId: 492d1302-1ad1-894c-1de2-07ef98b346ae
---

# Ukraine Passport Number (International) entity definition

## Format

eight-character alphanumeric pattern

## Pattern

eight-character alphanumeric pattern:

- two letters or digits
- six digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_Ukraine_Passport_International` finds content that matches the pattern.
- A keyword from `Keyword_Ukraine_Passport_International` is found.

```xml
      <!-- Ukraine Passport International -->
      <Entity id="cfbe032d-22e0-4f28-ab68-d66e9641f1e2" patternsProximity="300" recommendedConfidence="75">
        <Pattern confidenceLevel="75">
          <IdMatch idRef="Regex_Ukraine_Passport_International"/>
          <Match idRef="Keyword_Ukraine_Passport_International"/>
        </Pattern>
      </Entity>
```

## Keywords

### Keyword\_ukraine\_passport\_international

- ukraine passport
- passport number
- passport no
- паспорт України
- номер паспорта