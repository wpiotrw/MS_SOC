---
title: Enrich cloud discovery data with Microsoft Entra usernames - Microsoft Defender for Cloud Apps | Microsoft Learn
description: This article provides information about how to enrich Defender for Cloud Apps Discovery data with Microsoft Entra usernames.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/cloud-discovery-aad-enrichment
platformId: d6c5469f-8d36-e0e5-544c-bd89c5290cfe
---

# Enrich cloud discovery data with Microsoft Entra usernames - Microsoft Defender for Cloud Apps

Cloud discovery, a SaaS security capability in Microsoft Defender, can enrich traffic logs with Microsoft Entra username data. When you enable cloud discovery user enrichment, the username received in discovery traffic logs is matched and replaced by the Microsoft Entra username. Cloud discovery enrichment enables the following features:

- You can investigate Shadow IT usage by Microsoft Entra user. The user will be shown with its UPN.
- You can correlate the Discovered cloud app use with the API collected activities.
- You can then create custom reports based on Microsoft Entra user groups. For example, a Shadow IT report for a specific Marketing department.

Note

As Microsoft Defender moves toward a fully unified identity platform, some SaaS security data pipelines remain separate. Cloud discovery user enrichment uses a separate data pipeline that isn't yet integrated with the [Identity inventory](/en-us/defender-for-identity/identity-inventory). Correlations defined in the Identity inventory don't affect cloud discovery user enrichment. For a full list of affected features, see [Enable Identity inventory integration](/en-us/defender-cloud-apps/general-setup#enable-identity-inventory-integration).

## Prerequisites

Before you enable user data enrichment, make sure the following prerequisites are met:

- Data source must provide username information
- [Microsoft 365 app connector](connect-office-365) connected

## Enable user data enrichment

1. In the Microsoft Defender Portal, select **Settings**. Then choose **Cloud Apps**.
2. Under **Cloud Discovery**, select **User enrichment**.
3. In the **User enrichment** tab, select **Enrich discovered user identifiers with Microsoft Entra ID usernames**. This option enables Defender for Cloud Apps to use Microsoft Entra ID data to enrich usernames by default.

    Tip

    The **Enrich discovered user identifiers with Microsoft Entra ID usernames** option enriches discovery traffic log usernames with Microsoft Entra ID data.

    ![Screenshot of the User enrichment tab with the option to enrich discovered user identifiers with Microsoft Entra ID usernames.](media/discovery-enrichment.png)