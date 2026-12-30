---
title: accessPackage resource type - Microsoft Graph v1.0 | Microsoft Learn
description: An access package defines the collections of resource roles and the policies for how one or more users can get access to those resources.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/accesspackage?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 314a70f0-06ff-e869-52ad-292456832865
---

# accessPackage resource type - Microsoft Graph v1.0

Namespace: microsoft.graph

In [Microsoft Entra Entitlement Management](entitlementmanagement-overview), an access package defines the collections of resource roles and the policies for how one or more users can get access to those resources.

Each access package is referenced by a single access package catalog, and has links to the resources from that catalog via the resource-specific role scopes that define the access the package provides. An access package also links to the access package assignment policies, each of which define who can request or be assigned an access package assignment.

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [List](../entitlementmanagement-list-accesspackages) | [accessPackage](accesspackage) collection | Retrieve a list of **accesspackage** objects. |
| [Create](../entitlementmanagement-post-accesspackages) | [accessPackage](accesspackage) | Create a new **accesspackage** object. |
| [Get](../accesspackage-get) | [accessPackage](accesspackage) | Read properties and relationships of an **accesspackage** object. |
| [Update](../accesspackage-update) | None | Update the properties of an **accesspackage** object. |
| [Delete](../accesspackage-delete) | None | Delete an **accesspackage**. |
| [Filter by current user](../accesspackage-filterbycurrentuser) | [accessPackage](accesspackage) collection | Retrieve the list of **accessPackage** objects filtered on the signed-in user. |
| [Get applicable policy requirements](../accesspackage-getapplicablepolicyrequirements) | [accessPackageAssignmentRequestRequirements](accesspackageassignmentrequestrequirements) collection | Retrieve a list of **accessPackageAssignmentRequestRequirement** objects with request requirements. |
| **Incompatible access packages** |  |  |
| [List](../accesspackage-list-incompatibleaccesspackages) | [accessPackage](accesspackage) collection | Retrieve a list of the incompatible **accesspackage** objects for this access package. |
| [Add to](../accesspackage-post-incompatibleaccesspackage) | None | Add a link to indicate another **accesspackage** is incompatible with a specified access package. |
| [Remove from](../accesspackage-delete-incompatibleaccesspackage) | None | Remove a link that indicated an **accesspackage** was incompatible. |
| [List incompatible with](../accesspackage-list-accesspackagesincompatiblewith) | [accessPackage](accesspackage) collection | Retrieve a list of the **accesspackage** objects that list this access package as incompatible. |
| **Incompatible groups** |  |  |
| [List](../accesspackage-list-incompatiblegroups) | [group](group) collection | Retrieve a list of the incompatible **group** objects for this access package. |
| [Add group to](../accesspackage-post-incompatiblegroup) | None | Add a link to indicate membership of a **group** is incompatible with a specified access package. |
| [Remove group from](../accesspackage-delete-incompatiblegroup) | None | Remove a link that indicated a **group** membership was incompatible. |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| createdDateTime | DateTimeOffset | The Timestamp type represents date and time information using ISO 8601 format and is always in UTC time. For example, midnight UTC on Jan 1, 2014 is `2014-01-01T00:00:00Z`. Read-only. |
| description | String | The description of the access package. |
| displayName | String | Required. The display name of the access package. Supports $filter (`eq`, `contains`). |
| id | String | Read-only. |
| isHidden | Boolean | Indicates whether the access package is hidden from the requestor. |
| modifiedDateTime | DateTimeOffset | The Timestamp type represents date and time information using ISO 8601 format and is always in UTC time. For example, midnight UTC on Jan 1, 2014 is `2014-01-01T00:00:00Z`. Read-only. |

## Relationships

| Relationship | Type | Description |
| --- | --- | --- |
| accessPackagesIncompatibleWith | [accessPackage](accesspackage) collection | The access packages that are incompatible with this package. Read-only. |
| assignmentPolicies | [accessPackageAssignmentPolicy](accesspackageassignmentpolicy) collection | Read-only. Nullable. Supports `$expand`. |
| catalog | [accessPackageCatalog](accesspackagecatalog) | Required when creating the access package. Read-only. Nullable. |
| incompatibleAccessPackages | [accessPackage](accesspackage) collection | The access packages whose assigned users are ineligible to be assigned this access package. |
| incompatibleGroups | [group](group) collection | The groups whose members are ineligible to be assigned this access package. |
| resourceRoleScopes | [accessPackageResourceRoleScope](accesspackageresourcerolescope) collection | The resource roles and scopes in this access package. |

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.accessPackage",
  "createdDateTime": "String (timestamp)",
  "description": "String",
  "displayName": "String", 
  "id": "String (identifier)",
  "isHidden": "Boolean",
  "modifiedDateTime": "String (timestamp)"
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/accesspackage?view=graph-rest-beta&accept=text/markdown)
