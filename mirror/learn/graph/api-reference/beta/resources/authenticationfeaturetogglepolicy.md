---
layout: Conceptual
monikers:
- graph-rest-beta
defaultMoniker: graph-rest-beta
versioningType: Ranged
title: authenticationFeatureTogglePolicy resource type - Microsoft Graph beta | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/authenticationfeaturetogglepolicy?view=graph-rest-beta
config_moniker_range: graph-rest-beta
feedback_system: Standard
feedback_product_url: https://developer.microsoft.com/graph/support
author: aygulsalahli
ms.author: MSGraphDocsVteam
ms.suite: microsoft-graph
ms.subservice: entra-sign-in
uhfHeaderId: MSDocsHeader-MSGraph
toc_preview: true
recommendations: false
breadcrumb_path: /graph/ref-breadcrumb/toc.json
ms.service: microsoft-graph
ms.topic: reference
description: Represents the tenant-wide policy for authentication feature settings, including Kerberos channel-binding enforcement.
ms.localizationpriority: medium
doc_type: resourcePageType
ms.date: 2026-11-19T00:00:00.0000000Z
locale: en-us
document_id: a29582ea-868a-c953-1235-cae77f69a6d0
document_version_independent_id: d9a42b60-2ef2-2991-2d1e-6f7a8728bf19
original_content_git_url: https://github.com/microsoftgraph/microsoft-graph-docs/blob/live/api-reference/beta/resources/authenticationfeaturetogglepolicy.md
default_moniker: graph-rest-beta
site_name: Docs
depot_name: MSDN.microsoft-graph-ref
page_type: conceptual
toc_rel: ../toc.json
feedback_help_link_type: ''
feedback_help_link_url: ''
asset_id: api/resources/authenticationfeaturetogglepolicy
moniker_range_name: e91460ef4e2d3d4ee85e2756c1c65925
monikers:
- graph-rest-beta
item_type: Content
source_path: api-reference/beta/resources/authenticationfeaturetogglepolicy.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/5fc61396-d075-4560-aece-fdbda73d243f
- https://authoring-docs-microsoft.poolparty.biz/devrel/fcc3cd4a-59ea-47a2-9cc1-784142a5a25d
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/57eae307-c3a1-4cac-b645-1a899934bac8
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/ad9437c1-8cda-4537-ad69-b4b263652e13
- https://authoring-docs-microsoft.poolparty.biz/devrel/d7a55faf-a992-4e27-aa3a-eadc9830e778
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/ee561821-1ac7-45a8-9409-6ba5eb7a5b97
platformId: e8f958a8-4d20-9b6e-a255-f76c8ad07e6a
---

# authenticationFeatureTogglePolicy resource type - Microsoft Graph beta | Microsoft Learn

Namespace: microsoft.graph

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Represents the tenant-wide policy for authentication feature settings.

This server-owned singleton is accessed through `/policies/authenticationFeatureTogglePolicy`. It currently exposes only the **kerberosChannelBinding** setting, which controls Kerberos channel-binding enforcement for Desktop SSO. This setting doesn't create channel-binding tokens or enable channel-binding evaluation.

The policy supports GET and PATCH only. You can't create or delete the policy, address it by ID, or access settings through child routes. To reset a setting to the Microsoft Entra service baseline, update its value to `notConfigured`.

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [Get](../authenticationfeaturetogglepolicy-get) | [authenticationFeatureTogglePolicy](authenticationfeaturetogglepolicy) | Read the tenant's authentication feature settings. |
| [Update](../authenticationfeaturetogglepolicy-update) | None. | Update the tenant's authentication feature settings. |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| id | String | The server-owned policy identifier, fixed to `034bbe5e-0fd2-4d4a-bff2-583ccc349251`. Not nullable. Read-only. |
| kerberosChannelBinding | featureToggleState | The tenant-wide Kerberos channel-binding enforcement state. Returned by default. When no tenant override exists, the value is `notConfigured`. Setting this property to `notConfigured` resets the override to the Microsoft Entra service baseline. Not nullable. |

### featureToggleState values

The following table lists the members of an [evolvable enumeration](/en-us/graph/best-practices-concept#handling-future-members-in-evolvable-enumerations).

| Member | Description |
| --- | --- |
| enabled | The tenant has enabled enforcement. When enforcement is effective, Desktop SSO requires channel binding. |
| disabled | Enforcement is off, even if the Microsoft Entra service baseline would enforce it. |
| reportOnly | Authentication continues without enforcement, and the would-be enforcement result is recorded in sign-in logs. |
| notConfigured | No tenant override. The Microsoft Entra service-managed baseline applies. Use this value to reset the setting. |
| unknownFutureValue | Evolvable enumeration sentinel value. Do not use. This value is response-only and isn't accepted in PATCH requests. |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.authenticationFeatureTogglePolicy",
  "id": "String (identifier)",
  "kerberosChannelBinding": "String"
}
```