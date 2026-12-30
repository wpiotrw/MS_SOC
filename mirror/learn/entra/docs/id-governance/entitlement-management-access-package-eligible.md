---
title: Assign eligible group membership and ownership in access packages via Privileged Identity Management for Groups - Microsoft Entra ID Governance | Microsoft Learn
description: This how-to article describes how to assign eligible membership and ownership to a group via Privileged Identity Management in an access package.
canonicalUrl: https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-access-package-eligible
platformId: b86c3d22-9fa9-f7ab-582c-68e94da20be1
---

# Assign eligible group membership and ownership in access packages via Privileged Identity Management for Groups - Microsoft Entra ID Governance

You can use access packages to provide identities with eligible membership and ownership in groups through [Privileged Identity Management (PIM) for Groups](privileged-identity-management/concept-pim-for-groups). Eligible group members and owners can activate their membership or ownership when needed. This article describes how to create a group, enable PIM for the group, and add eligible group membership and ownership as resource roles in an access package.

## Prerequisites

Using this feature requires Microsoft Entra ID Governance or Microsoft Entra Suite licenses. To find the right license for your requirements, see [Microsoft Entra ID Governance licensing fundamentals](licensing-fundamentals).

## Create a group

This section walks you through creating a group to use with PIM. If you've already created the group, skip to Make group PIM-enabled.

To create a group, you'd do the following steps:

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least an [User Administrator](../identity/role-based-access-control/permissions-reference#user-administrator).
2. Browse to **Entra ID** &gt; **Groups** &gt; **All groups**.
3. Select **New group**.
4. Give the group a name and description and then complete the other required options:

    - **Group Type:** Security
    - **Membership type:** Select *Assigned*. [![Picture of creating the group for the access package.](media/entitlement-management-access-package-eligible/create-group-eligible.png)](media/entitlement-management-access-package-eligible/create-group-eligible.png#lightbox)
5. Select **Create**.

## Make group PIM-enabled

Before you add eligible group membership or ownership to an access package, enable the group in PIM by doing either of the following:

- Add the group's first eligible member or owner directly through PIM interfaces. Follow the steps in [Assign an owner or member of a group](privileged-identity-management/groups-assign-member-owner#assign-an-owner-or-member-of-a-group).
- Change the group's PIM policy. Follow the steps in [Update role settings](privileged-identity-management/groups-role-settings#update-role-settings).

Either action automatically enables the group in PIM. For more information, see [Groups enabled in Privileged Identity Management](privileged-identity-management/concept-pim-for-groups#groups-enabled-in-privileged-identity-management).

## Add the resource to an access package

To add eligible group membership and ownership as resource roles in an access package, follow these steps:

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least an [Identity Governance Administrator](../identity/role-based-access-control/permissions-reference#identity-governance-administrator).

    Tip

    Other least privileged roles that can complete this task include the Catalog owner and the Access package manager.
2. Browse to **ID Governance** &gt; **Entitlement management** &gt; **Access package**.
3. On the **Access packages** page, open the access package you want to add resource roles to.
4. In the left menu, select **Resource roles**.
5. Select **Add resource roles** to open the Add resource roles to access package page.
6. On the resource roles page, select **Groups and Teams**.
7. Select the group you want to add, and choose an eligible membership or ownership role. Select **Next**. [![Screenshot of eligible roles list for a group.](media/entitlement-management-access-package-eligible/eligible-roles-list.png)](media/entitlement-management-access-package-eligible/eligible-roles-list.png#lightbox)
8. When you're finished filling in required **Requests** information, go to **Lifecycle**.
9. Ensure the Access Package expiration period doesn't exceed the **Expire eligible assignments after** setting in the group's PIM policy.

Note

If an Access Package expiration period exceeds the "*Expire eligible assignments after*" setting in the group's PIM policy, it can cause discrepancies between Entitlement Management and Privileged Identity Management, leading to identities losing access while EM shows they're still assigned. For more information, see: [Using eligible group memberships/ownerships with Privileged Identity Management in access packages](entitlement-management-access-package-pim-reference).