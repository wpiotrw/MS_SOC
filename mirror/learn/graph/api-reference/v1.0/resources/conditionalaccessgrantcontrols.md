---
layout: Conceptual
monikers:
- graph-rest-1.0
defaultMoniker: graph-rest-1.0
versioningType: Ranged
title: conditionalAccessGrantControls resource type - Microsoft Graph v1.0 | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/conditionalaccessgrantcontrols?view=graph-rest-1.0
config_moniker_range: '>= graph-rest-1.0'
feedback_system: Standard
feedback_product_url: https://developer.microsoft.com/graph/support
author: lisaychuang
ms.author: MSGraphDocsVteam
ms.suite: microsoft-graph
ms.subservice: entra-sign-in
uhfHeaderId: MSDocsHeader-MSGraph
toc_preview: true
recommendations: false
breadcrumb_path: /graph/ref-breadcrumb/toc.json
ms.service: microsoft-graph
ms.topic: reference
description: Represents grant controls that must be fulfilled to pass the policy.
ms.localizationpriority: medium
ms.reviewer: conditionalaccesspm
doc_type: resourcePageType
ms.date: 2026-04-06T00:00:00.0000000Z
locale: en-us
document_id: 9901a783-a847-37d1-8978-c1d3b01a5c72
document_version_independent_id: 6ebed2da-1870-55ed-269c-d4e49735d96c
original_content_git_url: https://github.com/microsoftgraph/microsoft-graph-docs/blob/live/api-reference/v1.0/resources/conditionalaccessgrantcontrols.md
default_moniker: graph-rest-1.0
site_name: Docs
depot_name: MSDN.microsoft-graph-ref
page_type: conceptual
toc_rel: ../toc.json
feedback_help_link_type: ''
feedback_help_link_url: ''
asset_id: api/resources/conditionalaccessgrantcontrols
moniker_range_name: 107bf06837724705de50667b407c0197
monikers:
- graph-rest-1.0
item_type: Content
source_path: api-reference/v1.0/resources/conditionalaccessgrantcontrols.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/5fc61396-d075-4560-aece-fdbda73d243f
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/ad9437c1-8cda-4537-ad69-b4b263652e13
platformId: fbd1d024-85c2-ad47-434f-91e2ae2acada
---

# conditionalAccessGrantControls resource type - Microsoft Graph v1.0 | Microsoft Learn

Namespace: microsoft.graph

Represents grant controls that must be fulfilled to pass the policy.

## Properties

| Property | Type | Description |
| --- | --- | --- |
| builtInControls | conditionalAccessGrantControl collection | List of values of built-in controls required by the policy. Possible values: `block`, `mfa`, `compliantDevice`, `domainJoinedDevice`, `approvedApplication`, `compliantApplication`, `passwordChange`, `unknownFutureValue`, `riskRemediation`. Use the `Prefer: include-unknown-enum-members` request header to get the following value in this evolvable enum: `riskRemediation`. |
| customAuthenticationFactors | String collection | List of custom controls IDs required by the policy. For more information, see [Custom controls](/en-us/entra/identity/conditional-access/controls). |
| operator | String | Defines the relationship of the grant controls. Possible values: `AND`, `OR`. |
| termsOfUse | String collection | List of [terms of use](/en-us/graph/api/resources/agreement) IDs required by the policy. |

### Special considerations when using `passwordChange` as a control

Consider the following when you use the `passwordChange` and `riskRemediation` controls:

- `passwordChange` and `riskRemediation` must be used separately, not in combination.
- `passwordChange` must be accompanied by `mfa` using an `AND` operator. This combination ensures that the password is updated in a secure way.
- `riskRemediation` must be accompanied by `authenticationStrength` using an `AND` operator. This combination ensures that the authentication strength for the user is enforced during the remediation flow.
- `passwordChange` and `riskRemediation` must each be used in a policy containing `userRiskLevels`. This is designed to enable scenarios where users can self-remediate their user risk.
- The policy should target `all` applications, and not exclude any applications.
- The policy can't contain any other condition except `users`, `applications`, and `userRiskLevels`.

## Relationships

| Relationship | Type | Description |
| --- | --- | --- |
| authenticationStrength | [authenticationStrengthPolicy](authenticationstrengthpolicy) | The authentication strength required by the conditional access policy. Optional. |

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "builtInControls": ["String"],
  "customAuthenticationFactors": ["String"],
  "operator": "String",
  "termsOfUse": ["String"]
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/conditionalaccessgrantcontrols?view=graph-rest-beta&accept=text/markdown)
