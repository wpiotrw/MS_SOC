---
title: resourcePolicyRoot resource type - Microsoft Graph beta | Microsoft Learn
description: Provides access to resource policy definitions, assignments, tenant-wide configuration, deleted items, and policy evaluation under /admin/resourcePolicy.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/resourcepolicyroot?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: f9655621-2fa9-fe35-e44e-3437652b82a6
---

# resourcePolicyRoot resource type - Microsoft Graph beta

Namespace: microsoft.graph

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Provides access to resource policy definitions, assignments, tenant-wide configuration, deleted items, and policy evaluation under `/admin/resourcePolicy`.

Resource policies use policy-as-code to evaluate Microsoft Graph resource changes. Define rules in Rego, assign a definition version at tenant scope, and evaluate requests before enabling enforcement. Evaluation and enforcement are distinct: `doNotEnforce` records outcomes without applying the effect; `enforce` applies the effect.

Access this container through the **resourcePolicy** relationship of [admin](admin).

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [List definitions](../resourcepolicyroot-list-definitions) | [resourcePolicyDefinition](resourcepolicydefinition) collection | List customer-authored definitions. |
| [List built-in definitions](../resourcepolicyroot-list-builtindefinitions) | [resourcePolicyDefinition](resourcepolicydefinition) collection | List read-only Microsoft-authored definitions. |
| [List assignments](../resourcepolicyroot-list-assignments) | [resourcePolicyAssignment](resourcepolicyassignment) collection | List assignments. |
| [Evaluate assigned policies](../resourcepolicyroot-evaluateassignedpolicies) | [policiesEvaluationResult](policiesevaluationresult) | Evaluate the applicable assignments for an API request. |
| [Evaluate policy](../resourcepolicyroot-evaluatepolicy) | [policiesEvaluationResult](policiesevaluationresult) | Evaluate an inline Rego policy for an API request. |

## Properties

None.

## Relationships

| Relationship | Type | Description |
| --- | --- | --- |
| assignments | [resourcePolicyAssignment](resourcepolicyassignment) collection | The policy assignments in the tenant. |
| builtInDefinitions | [resourcePolicyDefinition](resourcepolicydefinition) collection | The read-only Microsoft-authored policy definitions available to the tenant. Built-in definitions and their previous versions can't be created, updated, or deleted by callers. |
| configuration | [resourcePolicyConfiguration](resourcepolicyconfiguration) | The tenant-wide resource policy configuration singleton. |
| definitions | [resourcePolicyDefinition](resourcepolicydefinition) collection | The customer-authored policy definitions. |
| deletedItems | [resourcePolicyDeletableRoot](resourcepolicydeletableroot) | The container for deleted definitions and assignments. |

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.resourcePolicyRoot"
}
```