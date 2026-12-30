---
title: Govern cloud users that are provisioned from on-premises to Microsoft Entra ID with Microsoft Identity Manager | Microsoft Learn
description: This article a tutorial on how to provision users and groups from on-premises to cloud using MIM.
canonicalUrl: https://learn.microsoft.com/en-us/entra/id-governance/scenarios/provision-microsoft-identity-manager-to-entra
platformId: 18cfb981-8e66-885b-0856-2050d4af5193
---

# Govern cloud users that are provisioned from on-premises to Microsoft Entra ID with Microsoft Identity Manager

**Scenario:** Manage cloud users that are provisioned from on-premises to Microsoft Entra ID with Microsoft Identity Manager.

[![Conceptual drawing showing MIM provisioning.](media/provision-microsoft-identity-manager-to-entra/provision-microsoft-identity-manager-to-entra.png)](media/provision-microsoft-identity-manager-to-entra/provision-microsoft-identity-manager-to-entra.png#lightbox)

If you have integration scenarios, for users and groups, that aren't in scope for Microsoft Entra Connect cloud sync or Microsoft Entra Connect Sync, then you should consider using the [Microsoft Identity Manager](/en-us/microsoft-identity-manager/microsoft-identity-manager-2016) and the [Microsoft Identity Manager connector for Microsoft Graph](/en-us/microsoft-identity-manager/microsoft-identity-manager-2016-connector-graph). This connector communicates with Microsoft Entra ID via the [Microsoft Graph API v1.0](/en-us/graph/overview) and beta. The end of [support](/en-us/microsoft-identity-manager/microsoft-identity-manager-2016#support-update-for-microsoft-entra-id-p1-or-p2-customers) for Microsoft Identity Manager 2016 is January 9, 2029.