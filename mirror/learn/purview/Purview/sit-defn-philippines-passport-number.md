---
title: Philippines passport number entity definition | Microsoft Learn
description: Philippines passport number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-philippines-passport-number
platformId: 4db886fb-1488-acac-961a-69f0028f896a
---

# Philippines passport number entity definition

## Format

seven or eight or nine alphanumeric characters

## Pattern

Seven or eight or nine alphanumeric characters:

- one letter followed by six digits or
- two letters followed by six digits or
- two letters followed by seven digits or
- one letter followed by seven digits followed by one letter.

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression Regex\_philippines\_passport\_number finds content that matches the pattern.
- A keyword from Keyword\_philippines\_passport\_number is found.

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regular expression Regex\_philippines\_passport\_number finds content that matches the pattern.

```xml
     <!-- Philippines Passport Number -->
     <Entity id="6fa57f91-314a-4561-8248-7ab921957448" patternsProximity="300" recommendedConfidence="85" relaxProximity="true" filters="philippines_passport_filter">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Regex_philippines_passport_number" />
          <Match idRef="Keyword_philippines_passport_number" />
        </Pattern>
        <Pattern confidenceLevel="65">
          <IdMatch idRef="Regex_philippines_passport_number" />
        </Pattern>
     </Entity>
```

## Keywords

### Keyword\_philippines\_passport\_number

- passport
- passport no
- passport number
- passport#
- passportno
- passport no.
- passportno#
- passport book
- passportbook#
- pasaporte
- numero ng pasaporte
- libro ng pasaporte