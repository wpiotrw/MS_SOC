---
title: Learn about review set settings in eDiscovery cases | Microsoft Learn
description: Learn about review set settings in eDiscovery cases.
canonicalUrl: https://learn.microsoft.com/en-us/purview/edisc-settings-review-sets
platformId: ad01e3d0-14e4-3c90-2808-281fa959e2d9
---

# Learn about review set settings in eDiscovery cases

You can configure grouping settings for each Microsoft Purview eDiscovery case to control how the data in a review set is grouped and displayed. You can turn on the **Enable group** setting only for review sets in cases created in your organization after March 15, 2023.

Depending on when the case is created, items in a review set can be grouped in two ways:

- **Group review set items by Group ID and Thread ID**: When enabled, review set items are grouped by *Group ID* and *Thread ID*. This setting is the default for all cases created after March 15, 2023.
- **Group review set items by Family ID and Conversation ID**: When disabled, review set items are grouped by *Family ID* and *Conversation ID*. This setting is the default for all cases created before March 15, 2023.

For more information about review set grouping, see [Group and view documents in a review set](edisc-review-set-view).

Tip

Get started with Microsoft Security Copilot to explore new ways to work smarter and faster using the power of AI. Learn more about [Microsoft Security Copilot in Microsoft Purview](copilot-in-purview-overview).

## Enable review set grouping settings for a case

To enable review set grouping settings for a case:

1. Go to the [Microsoft Purview portal](https://purview.microsoft.com) and sign in with the credentials for a user account assigned eDiscovery permissions.
2. Select the **eDiscovery** solution card, then select **Cases** in the left navigation.
3. Select a case, then select **Case settings**.
4. On **Case settings**, select **Review sets**.
5. Select the **Enable group** toggle to enable grouping review set items by *Group ID* and *Thread ID*.

Note

For cases created before March 15, 2023, the **Enable group** toggle is disabled. Item grouping in review sets for these cases is based on *Family ID* and *Conversation ID*.

## Disable review set grouping settings for a case

To disable review set grouping settings for a case:

1. Go to the [Microsoft Purview portal](https://purview.microsoft.com) and sign in with the credentials for a user account assigned eDiscovery permissions.
2. Select the **eDiscovery** solution card, then select **Cases** in the left navigation.
3. Select a case, then select **Case settings**.
4. On **Case settings**, select **Review sets**.
5. Select the **Enable group** toggle to disable grouping review set items by *Group ID* and *Thread ID*. Item grouping in review sets for cases is now based on *Family ID* and *Conversation ID*.