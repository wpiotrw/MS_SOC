---
title: U.K. electoral roll number entity definition | Microsoft Learn
description: U.K. electoral roll number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-uk-electoral-roll-number
platformId: b1d47c57-4154-de0f-2a58-7af4ae6e6dec
---

# U.K. electoral roll number entity definition

## Format

two letters followed by 1-4 digits

## Pattern

two letters (not case-sensitive) followed by 1-4 numbers

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression `Regex_uk_electoral` finds content that matches the pattern.
- A keyword from `Keyword_uk_electoral` is found.

```xml
<!-- U.K. Electoral Number -->
<Entity id="a3eea206-dc0c-4f06-9e22-aa1be3059963" patternsProximity="300" recommendedConfidence="75">
    <Pattern confidenceLevel="75">
        <IdMatch idRef="Regex_uk_electoral" />
        <Any minMatches="1">
          <Match idRef="Keyword_uk_electoral" />
        </Any>
    </Pattern>
</Entity>
```

## Keywords

### Keyword\_uk\_electoral

- council nomination
- nomination form
- electoral register
- electoral roll