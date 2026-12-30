---
title: Http authorization header entity definition | Microsoft Learn
description: Http authorization header sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-http-authorization-header
platformId: ca4a64fa-2076-4cf9-8e7c-767a15972944
---

# Http authorization header entity definition

This SIT is also included in the [All credentials](sit-defn-all-creds) bundled SIT.

Important

You must enable [Advanced classification scanning and protection](dlp-configure-endpoint-settings#advanced-classification-scanning-and-protection) if you want to use a credential scanning SIT in an endpoint DLP policy. This requirement is specific to the combination of credential scanning SITS and endpoint DLP policies. The advanced classification article gives you information about enabling advanced classification, and about configuring endpoints and the supported file types.

## Format

An authorization header used in HTTP request.

## Pattern

Various authentication header formats for example:

`authorization: basic ********``authorization: bearer ********``authorization: digest ********``authorization: negotiate ********`

## Credential example

`<sample credential removed by the MS_SOC mirror (GitHub push protection) - see the live Learn page>`

## Checksum

No

SITs that have checksums use a unique calculation to check if the information is valid. This means when the **Checksum** value is **Yes**, the service can make a positive detection based on the sensitive data alone. When the **Checksum** value is **No** additional (secondary) elements must also be detected for the service to make a positive detection.

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

This SIT is designed to match the security information that's used in the header of an [HTTP request for authentication and authorization.](/en-us/dotnet/api/system.net.http.headers.httprequestheaders.authorization?view=netframework-4.8&amp;preserve-view=true)

It uses several primary resources:

- Patterns of Http authorization header.
- Patterns of CredentialName, CredentialFeatures, ResourceType.
- Patterns of mockup values, redactions, and placeholders.

The patterns are designed to match actual credentials with reasonable confidence. The patterns don't match credentials formatted as examples. Mockup values, redacted values, and placeholders, like credential type or usage descriptions, in the position where an actual secret value should present won't be matched.

## Keywords

### Keyword\_HttpAuthorizationHeader:

- authorization