---
title: Qatari ID Card Number entity definition | Microsoft Learn
description: Qatari ID Card Number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-qatari-id-card-number
platformId: ebafc4ed-b75e-33d1-9e2b-c66aa0acb5f7
---

# Qatari ID Card Number entity definition

## Format

11 digits

## Pattern

11 digits:

- a digit, either 2 or 3
- two digits representing the last two numbers of year of birth
- three digits representing ISO country code
- five digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A data loss prevention (DLP) policy has high confidence that it detects this type of sensitive information if, within a proximity of 300 characters:

- The regular expression Regex\_qatari\_id\_card finds content that matches the pattern.
- A keyword from Keyword\_qatari\_id\_card is found.

A DLP policy has medium confidence that it detects this type of sensitive information if, within a proximity of 300 characters:

- The regular expression Regex\_qatari\_id\_card finds content that matches the pattern.

```xml
     <!-- Qatari ID Card Number-->
        <Entity id="52b1b60e-a4be-4b5a-a67b-6f9bbb7811da" patternsProximity="300" recommendedConfidence="85" relaxProximity="true">
          <Pattern confidenceLevel="85">
            <IdMatch idRef="Regex_qatari_id_card" />
            <Match idRef="Keyword_qatari_id_card" />
          </Pattern>
          <Pattern confidenceLevel="75">
          <IdMatch idRef="Regex_qatari_id_card" />
          </Pattern>
        </Entity>
```

## Keywords

### Keyword\_qatari\_id\_card

- GP
- DOB
- D.O.B
- Date of Birth
- Birth Date
- date of issue
- date of expiry