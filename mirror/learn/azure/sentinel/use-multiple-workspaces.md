---
title: Set up multiple workspaces and tenants in Microsoft Sentinel | Microsoft Learn
description: If you've defined that your environment needs multiple workspaces, you now set up your multiple workspace architecture in Microsoft Sentinel.
canonicalUrl: https://learn.microsoft.com/en-us/azure/sentinel/use-multiple-workspaces
platformId: d26791b7-9a5e-360f-2b1b-90efac3bc1df
---

# Set up multiple workspaces and tenants in Microsoft Sentinel

If your environment requires a multiple workspace architecture, you can set it up as part of your Microsoft Sentinel deployment. For more information on planning considerations, see [Prepare for multiple workspaces and tenants in Microsoft Sentinel](prepare-multiple-workspaces).

In this article, you learn how to set up Microsoft Sentinel to extend across multiple workspaces and tenants. This article is part of the [Deployment guide for Microsoft Sentinel](deploy-overview).

## Options for using multiple workspaces

After **March 31, 2027**, Microsoft Sentinel will no longer be supported in the Azure portal and will be available only in the Microsoft Defender portal. All customers using Microsoft Sentinel in the Azure portal will be [redirected to the Defender portal and will use Microsoft Sentinel in the Defender portal only](overview#microsoft-sentinel-in-the-azure-portal-retirement-timeline). Starting in **July 2025**, many new customers are [automatically onboarded and redirected to the Defender portal](overview#changes-for-new-customers-starting-july-2025).

If you're still using Microsoft Sentinel in the Azure portal, we recommend that you start planning your [transition to the Defender portal](move-to-defender) to ensure a smooth transition and take full advantage of the [unified security operations experience offered by Microsoft Defender](/en-us/defender-xdr/isoc-overview). For more information, see [It’s Time to Move: Retiring Microsoft Sentinel’s Azure portal for greater security](https://techcommunity.microsoft.com/blog/microsoft-security-blog/planning-your-move-to-microsoft-defender-portal-for-all-microsoft-sentinel-custo/4428613).

After you set up your environment to extend across workspaces, you can:

- **Manage and monitor your cross-workspace architecture**: Query and analyze your data across workspaces and tenants.

    - If you're onboarding to the Microsoft Defender portal, see [Multiple Microsoft Sentinel workspaces in the Defender portal](workspaces-defender-portal) and [Microsoft Defender multitenant management](/en-us/defender-xdr/mto-overview).
    - To work in the Azure portal, see [Extend Microsoft Sentinel across workspaces and tenants](extend-sentinel-across-workspaces-tenants).
- **Manage multiple workspaces**: Centrally manage multiple workspaces within one or more tenants.

    - For the Defender portal, see [Multiple Microsoft Sentinel workspaces in the Defender portal](workspaces-defender-portal) and [Microsoft Defender multitenant management](/en-us/defender-xdr/mto-overview).
    - To work in the Azure portal, see [Centrally manage multiple Microsoft Sentinel workspaces with workspace manager](workspace-manager) within one or more Azure tenants.

For each tenant, the Defender portal allows you to connect to one primary workspace and multiple secondary workspaces for Microsoft Sentinel (preview). For more information, see [Microsoft Defender multitenant management](/en-us/defender-xdr/mto-overview).