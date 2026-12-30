---
title: delegatedAdminCustomer resource type - Microsoft Graph v1.0 | Microsoft Learn
description: Represents a customer who has a delegated admin relationship with a Microsoft partner.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/delegatedadmincustomer?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 0e8f0ad6-4b28-4795-e6d1-064d1150271a
---

# delegatedAdminCustomer resource type - Microsoft Graph v1.0

Namespace: microsoft.graph

Represents a Microsoft Entra organization that is a customer of a Microsoft partner and has a delegated admin relationship with the Microsoft partner. This object is automatically created by the system when at least one delegated admin relationship exists between the partner and customer and is deleted when no more active relationships exist.

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [List](../tenantrelationship-list-delegatedadmincustomers) | [delegatedAdminCustomer](delegatedadmincustomer) collection | Get a list of the **delegatedAdminCustomer** objects and their properties. |
| [Get](../delegatedadmincustomer-get) | [delegatedAdminCustomer](delegatedadmincustomer) | Read the properties and relationships of a **delegatedAdminCustomer** object. |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| displayName | String | The Microsoft Entra ID display name of the customer tenant. Read-only. Supports `$orderby`. |
| id | String | The Microsoft Entra ID-assigned unique identifier of the customer. Read-only. Inherited from [entity](entity). |
| tenantId | String | The Microsoft Entra ID-assigned tenant ID of the customer. Read-only. |

## Relationships

| Relationship | Type | Description |
| --- | --- | --- |
| serviceManagementDetails | [delegatedAdminServiceManagementDetail](delegatedadminservicemanagementdetail) collection | Contains the management details of a service in the customer tenant that's managed by delegated administration. |

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.delegatedAdminCustomer",
  "id": "String (identifier)",
  "tenantId": "String",
  "displayName": "String"
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/delegatedadmincustomer?view=graph-rest-beta&accept=text/markdown)
