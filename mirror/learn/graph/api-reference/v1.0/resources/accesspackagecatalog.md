---
title: accessPackageCatalog resource type - Microsoft Graph v1.0 | Microsoft Learn
description: An access package catalog is a container for access packages.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/accesspackagecatalog?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 7213bd97-c40c-32d4-b230-ca53d654c4d7
---

# accessPackageCatalog resource type - Microsoft Graph v1.0

Namespace: microsoft.graph

In [Microsoft Entra entitlement management](entitlementmanagement-overview), an access package catalog is a container for zero or more access packages. Microsoft Entra entitlement management includes a built-in catalog named **General**.

An access package catalog might also have linked resources that are used in those access packages to provide access. To view or change the membership of catalog-scoped roles, use the [role assignments](unifiedroleassignment) API with the entitlement management RBAC provider.

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [List](../entitlementmanagement-list-catalogs) | [accessPackageCatalog](accesspackagecatalog) collection | Retrieve a list of accessPackageCatalog objects. |
| [Create](../entitlementmanagement-post-catalogs) | [accessPackageCatalog](accesspackagecatalog) | Create a new accessPackageCatalog object. |
| [Get](../accesspackagecatalog-get) | [accessPackageCatalog](accesspackagecatalog) | Read properties and relationships of an accessPackageCatalog object. |
| [Update](../accesspackagecatalog-update) | None | Update the properties of an accessPackageCatalog object. |
| [Delete](../accesspackagecatalog-delete) | None | Delete accessPackageCatalog. |
| **Access package catalog resources** |  |  |
| [List](../accesspackagecatalog-list-resources) | [accessPackageResource](accesspackageresource) collection | Retrieve a list of accessPackageResource objects in a catalog. |
| **Access package catalog resource roles** |  |  |
| [List](../accesspackagecatalog-list-resourceroles) | [accessPackageResourceRole](accesspackageresourcerole) collection | Retrieve a list of accessPackageResourceRole objects in a catalog. |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| catalogType | accessPackageCatalogType | Whether the catalog is created by a user or entitlement management. The possible values are: `userManaged`, `serviceDefault`, `serviceManaged`, `unknownFutureValue`. |
| createdDateTime | DateTimeOffset | The Timestamp type represents date and time information using ISO 8601 format and is always in UTC time. For example, midnight UTC on Jan 1, 2014 is `2014-01-01T00:00:00Z`. Read-only. |
| description | String | The description of the access package catalog. |
| displayName | String | The display name of the access package catalog. |
| id | String | Read-only. |
| isExternallyVisible | Boolean | Whether the access packages in this catalog can be requested by users outside of the tenant. |
| modifiedDateTime | DateTimeOffset | The Timestamp type represents date and time information using ISO 8601 format and is always in UTC time. For example, midnight UTC on Jan 1, 2014 is `2014-01-01T00:00:00Z`. Read-only. |
| state | accessPackageCatalogState | Has the value `published` if the access packages are available for management. The possible values are: `unpublished`, `published`, `unknownFutureValue`. |

## Relationships

| Relationship | Type | Description |
| --- | --- | --- |
| accessPackages | [accessPackage](accesspackage) collection | The access packages in this catalog. Read-only. Nullable. |
| resources | [accessPackageResource](accesspackageresource) collection | Access package resources in this catalog. |

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.accessPackageCatalog",
  "catalogType": "String",
  "createdDateTime": "String (timestamp)",
  "description": "String",
  "displayName": "String",
  "id": "String (identifier)",
  "isExternallyVisible": "Boolean",
  "modifiedDateTime": "String (timestamp)",
  "state": "String",
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/accesspackagecatalog?view=graph-rest-beta&accept=text/markdown)
