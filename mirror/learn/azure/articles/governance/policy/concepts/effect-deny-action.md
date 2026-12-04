---
layout: Conceptual
title: Azure Policy definitions denyAction effect - Azure Policy | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/governance/policy/concepts/effect-deny-action
breadcrumb_path: /azure/bread/toc.json
feedback_help_link_url: https://learn.microsoft.com/answers/tags/228/azure-policy
feedback_help_link_type: get-help-at-qna
feedback_product_url: https://feedback.azure.com/d365community/forum/675ae472-f324-ec11-b6e6-000d3a4f0da0
feedback_system: Standard
permissioned-type: public
recommendations: true
recommendation_types:
- Training
- Certification
uhfHeaderId: azure
ms.suite: office
adobe-target: true
author: kgremban
learn_banner_products:
- azure
ms.author: kgremban
ms.service: azure-policy
ms.reviewer: kgremban
description: Azure Policy definitions denyAction effect determines how compliance is managed and reported.
ms.date: 2025-03-04T00:00:00.0000000Z
ms.topic: reference
locale: en-us
document_id: 0c2b40f7-86d3-c1e1-7707-7dcf3c62965b
document_version_independent_id: 5980894b-32ac-cfe0-eec5-de6109e09f30
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/governance/policy/concepts/effect-deny-action.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: governance/policy/concepts/effect-deny-action
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/governance/policy/concepts/effect-deny-action.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/eea02214-631d-404a-92d1-5a3357c32a26
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/f42c31d7-eed9-43b7-9757-54caffb53cdc
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
platformId: 67177630-cedd-adfd-3b56-89d5aa15d110
---

# Azure Policy definitions denyAction effect - Azure Policy | Microsoft Learn

The `denyAction` effect is used to block requests based on intended action to resources at scale. The only supported action today is `DELETE`. This effect and action name helps prevent any accidental deletion of critical resources.

## DenyAction evaluation

When a request call with an applicable action name and targeted scope is submitted, `denyAction` prevents the request from succeeding. The request is returned as a `403 (Forbidden)`. In the portal, the `Forbidden` can be viewed as a deployment status that was prevented by the policy assignment.

`Microsoft.Authorization/policyAssignments`, `Microsoft.Authorization/denyAssignments`, `Microsoft.Blueprint/blueprintAssignments`, `Microsoft.Resources/deploymentStacks`, `Microsoft.Resources/subscriptions`, and `Microsoft.Authorization/locks` are all exempt from `denyAction` enforcement to prevent lockout scenarios.

### Subscription deletion

Policy doesn't block removal of resources that happens during a subscription deletion.

### Resource group deletion

Policy evaluates resources that support location and tags against `denyAction` policies during a resource group deletion. Only policies that have the `cascadeBehaviors` set to `deny` in the policy rule block a resource group deletion. Policy doesn't block removal of resources that don't support location and tags nor any policy with `mode:all`.

### Cascade deletion

Cascade deletion occurs when deleting of a parent resource is implicitly deletes all its child and extension resources. Policy doesn't block removal of child and extension resources when a delete action targets the parent resources. For example, `Microsoft.Insights/diagnosticSettings` is an extension resource of `Microsoft.Storage/storageaccounts`. If a `denyAction` policy targets `Microsoft.Insights/diagnosticSettings`, a delete call to the diagnostic setting (child) fails, but a delete to the storage account (parent) implicitly deletes the diagnostic setting (extension).

This table describes if a resource is protected from deletion given the resource applicable to the assigned `denyAction` policy and the targeted scope of the `DELETE` call. In the context of this table, an indexed resource is one that supports tags and locations and a non-indexed resource is one that doesn't support tags or locations. For more information on indexed and non-indexed resources, go to [definition mode](definition-structure-basics#mode). Child resources are resources that exist only within the context of another resource. For example, a virtual machines extension resource is a child of the virtual machine, which is the parent resource.

| Entity being deleted | Entity applicable to policy conditions | Action taken |
| --- | --- | --- |
| Resource | Resource | Protected |
| Subscription | Resource | Deleted |
| Resource group | Indexed resource | Depends on `cascadeBehaviors` |
| Resource group | Non indexed resource | Deleted |
| Child resource | Parent resource | Parent is protected; child is deleted |
| Parent resource | Child resource | Deleted |

## DenyAction properties

The `details` property of the `denyAction` effect has all the subproperties that define the action and behaviors.

- `actionNames`(required)
    - An *array* that specifies what actions to prevent from being executed.
    - Supported action names are: `delete`.
- `cascadeBehaviors`(optional)
    - An *object* that defines which behavior is followed when a resource is implicitly deleted when a resource group is removed.
    - Only supported in policy definitions with [mode](definition-structure-basics#resource-manager-modes) set to `indexed`.
    - Allowed values are `allow` or `deny`.
    - Default value is `deny`.

## DenyAction example

Example: Deny any delete calls targeting database accounts that have a tag environment that equals prod. Since cascade behavior is set to deny, block any `DELETE` call that targets a resource group with an applicable database account.

```json
{
  "if": {
    "allOf": [
      {
        "field": "type",
        "equals": "Microsoft.DocumentDb/accounts"
      },
      {
        "field": "tags.environment",
        "equals": "prod"
      }
    ]
  },
  "then": {
    "effect": "denyAction",
    "details": {
      "actionNames": [
        "delete"
      ],
      "cascadeBehaviors": {
        "resourceGroup": "deny"
      }
    }
  }
}
```

## AuditAction

The `auditAction` effect is the audit form of `denyAction`. It uses the same `details` properties as `denyAction`, but it doesn't block the request. Use it to see which requests a `denyAction` policy would block before you turn on enforcement.

A policy definition can let the assignment choose between the two effects with a parameter. For example, the built-in definition [Users must authenticate with multi-factor authentication to delete resources](https://github.com/Azure/azure-policy/blob/master/built-in-policies/policyDefinitions/General/MFA_DenyAction.json) allows `AuditAction`, `DenyAction`, and `Disabled`, and defaults to `AuditAction`.

When a request matches an `auditAction` policy, the request succeeds and Azure Policy adds a `Microsoft.Authorization/policies/audit/action` operation to the activity log. Because the effect evaluates requests and not resources, the compliance view for the assignment shows no resources. To find the events, query the activity log. For an example, see [Apply MFA self-enforcement through Azure Policy](../tutorials/mfa-enforcement#audit-mode).

### AuditAction example

Example: Log any delete call that targets a database account with a tag environment that equals prod, without blocking it.

```json
{
  "if": {
    "allOf": [
      {
        "field": "type",
        "equals": "Microsoft.DocumentDb/accounts"
      },
      {
        "field": "tags.environment",
        "equals": "prod"
      }
    ]
  },
  "then": {
    "effect": "auditAction",
    "details": {
      "actionNames": [
        "delete"
      ]
    }
  }
}
```