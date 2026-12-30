---
title: Azure Databricks personal access token entity definition | Microsoft Learn
description: Azure Databricks personal access token sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-azure-databricks-personal-access-token
platformId: e01195aa-998c-70c6-540c-271598fc1dc2
---

# Azure Databricks personal access token entity definition

This SIT is also included in the [All credentials](sit-defn-all-creds) bundled SIT.

Important

You must enable [Advanced classification scanning and protection](dlp-configure-endpoint-settings#advanced-classification-scanning-and-protection) if you want to use a credential scanning SIT in an endpoint DLP policy. This requirement is specific to the combination of credential scanning SITS and endpoint DLP policies. The advanced classification article gives you information about enabling advanced classification, and about configuring endpoints and the supported file types.

## Format

A combination of 32 characters consisting of letters and digits.

## Pattern

A combination of 32 characters consisting of:

- a-f or A-F (case-sensitive)
- or 0-9

format example:

`A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u`

## Credential format example

`account.azuredatabricks.net;PAT=A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u`

## Checksum

No

SITs that have checksums use a unique calculation to check if the information is valid. This means when the **Checksum** value is **Yes**, the service can make a positive detection based on the sensitive data alone. When the **Checksum** value is **No** additional (secondary) elements must also be detected for the service to make a positive detection.

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

This SIT is designed to match the security information that's used to authenticate to the [Azure Databricks REST API](/en-us/azure/databricks/administration-guide/access-control/tokens).

It uses several primary resources:

- Patterns of Hex encoded 128-bits symmetric key.
- Patterns of CredentialName, CredentialFeatures, AccountIdentityName, AccountIdentityValue, ResourceType, ResourceName.
- Patterns of mockup values, redactions, and placeholders.
- A dictionary of vocabulary.

The patterns are designed to match actual credentials with reasonable confidence. The patterns don't match credentials formatted as examples. Mockup values, redacted values, and placeholders, like credential type or usage descriptions, in the position where an actual secret value should present won't be matched.

## Keywords

### Keyword\_SymmetricKey128Hex:

dapi key secret token password pw