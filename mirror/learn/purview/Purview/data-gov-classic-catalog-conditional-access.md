---
title: Configure Microsoft Entra Conditional Access for Microsoft Purview | Microsoft Learn
description: Learn how to configure Microsoft Entra Conditional Access for Microsoft Purview.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-gov-classic-catalog-conditional-access
platformId: 0f385918-4aae-19b6-29f9-88822fb1df35
---

# Configure Microsoft Entra Conditional Access for Microsoft Purview

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Microsoft Purview governance solutions support Microsoft Conditional Access.

The following steps show how to configure Microsoft Purview to enforce a Conditional Access policy.

## Prerequisites

- When multi-factor authentication is enabled, to sign in to the Microsoft Purview governance portal, you must perform multi-factor authentication.

## Configure conditional access

1. Sign in to the Azure portal, select **Microsoft Entra ID**.
2. Browse to **Security** &gt; **Conditional Access**. For more information, see [Microsoft Entra Conditional Access technical reference](/en-us/azure/active-directory/conditional-access/concept-conditional-access-conditions).
3. Select **Create new policy**, provide a name, and then select **Configure rules**.
4. Under **Assignments**, select **Users and groups**, check **Select users and groups**, and then select the user or group for Conditional Access. Select **Select**, and then select **Done** to accept your selection.
5. Select **Cloud apps**, select **Select apps**. You see all apps available for Conditional Access. Select **Azure Purview**, at the bottom select **Select**, and then select **Done**.
6. Select **Access controls**, select **Grant**, and then check the policy you want to apply.
7. Set **Enable policy** to **On** and select **Create**.