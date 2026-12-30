---
title: Ukraine Passport Number (Domestic) entity definition | Microsoft Learn
description: Ukraine Passport Number (Domestic) sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-ukraine-passport-domestic
platformId: 56a99570-e0cc-3f89-344f-25b77450e6e6
---

# Ukraine Passport Number (Domestic) entity definition

## Format

nine digits

## Pattern

nine digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_Ukraine_Passport_Domestic` finds content that matches the pattern.
- A keyword from `Keyword_Ukraine_Passport_Domestic` is found.

```xml
      <!-- Ukraine Passport Domestic -->
      <Entity id="1817a540-221f-4459-9202-3bd78b81d803" patternsProximity="300" recommendedConfidence="75">
        <Pattern confidenceLevel="75">
        <IdMatch idRef="Regex_Ukraine_Passport_Domestic"/>
          <Match idRef="Keyword_Ukraine_Passport_Domestic"/>
        </Pattern>
      </Entity>
```

## Keywords

### Keyword\_ukraine\_passport\_domestic

- ukraine passport
- passport number
- passport no
- паспорт України
- номер паспорта
- персональний