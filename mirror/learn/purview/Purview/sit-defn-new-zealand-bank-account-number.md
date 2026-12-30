---
title: New Zealand bank account number entity definition | Microsoft Learn
description: New Zealand bank account number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-new-zealand-bank-account-number
platformId: 76ba61e6-e864-4595-64f3-28fb458462ee
---

# New Zealand bank account number entity definition

## Format

14-digit to 16-digit pattern with optional delimiter

## Pattern

14-digit to 16-digit pattern with optional delimiter:

- two digits
- an optional hyphen or space
- three to four digits
- an optional hyphen or space
- seven digits
- an optional hyphen or space
- two to three digits
- an options hyphen or space

## Checksum

Yes

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has high confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_new_zealand_bank_account_number` finds content that matches the pattern.
- A keyword from `Keywords_new_zealand_bank_account_number` is found.

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The function `Func_new_zealand_bank_account_number` finds content that matches the pattern.

```xml
      <!-- New Zealand Bank Account Number -->
      <Entity id="1a97fc2b-dd2f-48f1-bc4e-2ddf25813956" patternsProximity="300" recommendedConfidence="85">
        <Pattern confidenceLevel="85">
          <IdMatch idRef="Func_new_zealand_bank_account_number" />
          <Match idRef="Keywords_new_zFealand_bank_account_number" />
        </Pattern>
        <Pattern confidenceLevel="75">
          <IdMatch idRef="Func_new_zealand_bank_account_number" />
        </Pattern>
      </Entity>
```

## Keywords

### Keyword\_new\_zealand\_bank\_account\_number

- account number
- bank account
- bank\_acct\_id
- bank\_acct\_branch
- bank\_acct\_nbr