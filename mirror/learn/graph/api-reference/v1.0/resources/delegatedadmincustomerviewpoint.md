---
title: delegatedAdminCustomerViewpoint resource type - Microsoft Graph beta | Microsoft Learn
description: Represents the signed-in user's assigned GDAP roles for a delegated admin customer.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/delegatedadmincustomerviewpoint?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: 585b3d0a-8c10-8b60-bca7-a40e332258bf
---

# delegatedAdminCustomerViewpoint resource type - Microsoft Graph beta

Namespace: microsoft.graph

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Represents the signed-in user's assigned Granular Delegated Admin Privileges (GDAP) roles for a customer through the **viewpoint** property of a [delegatedAdminCustomer](delegatedadmincustomer).

The [filterByCurrentUser](../delegatedadmincustomer-filterbycurrentuser) function populates this property only when **viewpoint** is explicitly selected. On ordinary customer list and get requests, **viewpoint** is `null` when selected. The viewpoint has no independent identity or route.

The roles are distinct across the user's qualifying active, unexpired GDAP relationships and active security-group assignments for the customer. Each [unifiedRole](unifiedrole) contains an assigned **roleDefinitionId**, not a complete role definition or the relationship-wide grant set. Results are eventually consistent discovery, not proof of authorization for a downstream customer operation.

## Methods

None.

## Properties

| Property | Type | Description |
| --- | --- | --- |
| unifiedRoles | [unifiedRole](unifiedrole) collection | The distinct role definition IDs assigned to the signed-in user through qualifying GDAP security-group assignments for this customer. Read-only. Not nullable. Supports `$filter` (`any` with `eq` on **roleDefinitionId**) only through **filterByCurrentUser**. Filtering customers by a role doesn't reduce this collection; it retains all qualifying assigned roles. |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.delegatedAdminCustomerViewpoint",
  "unifiedRoles": [
    {
      "@odata.type": "microsoft.graph.unifiedRole",
      "roleDefinitionId": "String"
    }
  ]
}
```