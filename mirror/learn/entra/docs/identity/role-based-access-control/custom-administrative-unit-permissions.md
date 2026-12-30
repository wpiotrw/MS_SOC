---
title: Administrative unit permissions for Microsoft Entra custom roles - Microsoft Entra ID | Microsoft Learn
description: Learn which permissions you can use in Microsoft Entra custom roles to create administrative units, read and update their properties, and manage membership.
canonicalUrl: https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/custom-administrative-unit-permissions
platformId: 7b0b6a64-089d-f652-e530-ce17a80e3dea
---

# Administrative unit permissions for Microsoft Entra custom roles - Microsoft Entra ID

You can use custom roles in Microsoft Entra ID to delegate administrative unit creation, property management, and membership management. This article describes the available permissions and how the membership update permission applies to restricted management administrative units.

For information about how to create custom roles, see [Create a custom role in Microsoft Entra ID](custom-create).

## License requirements

Using this feature requires Microsoft Entra ID P1 licenses. To find the right license for your requirements, see [Compare generally available features of Microsoft Entra ID](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing).

## Create administrative units

The following permission is available to create administrative units.

| Permission | Description |
| --- | --- |
| `microsoft.directory/administrativeUnits/create` | Create administrative units. |

## Read administrative unit information

The following permissions are available to read basic properties and members of administrative units.

| Permission | Description |
| --- | --- |
| `microsoft.directory/administrativeUnits/standard/read` | Read basic properties of administrative units. |
| `microsoft.directory/administrativeUnits/members/read` | Read members of administrative units. |

## Update administrative unit properties

The following permission is available to update basic properties of administrative units.

| Permission | Description |
| --- | --- |
| `microsoft.directory/administrativeUnits/basic/update` | Update basic properties of administrative units. |

## Update administrative unit membership

The following permission is available for custom role definitions.

| Permission | Description |
| --- | --- |
| `microsoft.directory/administrativeUnits/members/update` | Add members to or remove members from administrative units, including restricted management administrative units. |

When you assign a custom role containing this permission to a user at tenant scope, the user can add members to or remove members from administrative units in the tenant, including restricted management administrative units.

## Restricted management administrative units

Restricted management administrative units protect the Microsoft Entra properties of their member objects from changes by administrators who don't have the required role assignment at the restricted management administrative unit scope. Managing the membership of the administrative unit itself is a separate operation.

For example, a Global Administrator can create a custom role containing `microsoft.directory/administrativeUnits/members/update` and assign it to a user at tenant scope. That user can then add members to or remove members from restricted management administrative units.

Important

The membership update permission doesn't, by itself, grant permission to modify the protected properties of member objects or assign roles at the restricted management administrative unit scope. It grants permission to change which objects are members of the administrative unit.

For more information, see [Who can manage restricted management administrative units?](admin-units-restricted-management#who-can-manage-restricted-management-administrative-units).