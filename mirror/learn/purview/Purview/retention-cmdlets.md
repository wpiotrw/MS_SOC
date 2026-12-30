---
title: Identify the available PowerShell cmdlets for retention | Microsoft Learn
description: Identify the PowerShell cmdlets for Microsoft 365 retention that support configuration at-scale, automation, or might be needed for advanced configuration scenarios.
canonicalUrl: https://learn.microsoft.com/en-us/purview/retention-cmdlets
platformId: acd69775-af67-6f5d-ea5e-74d9c5edfeb3
---

# Identify the available PowerShell cmdlets for retention

> 
> *[Microsoft Purview service description](/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description)*

Use the following sections to identify the main PowerShell cmdlets that are available for retention policies and retention labels that you might need for configuration at-scale, automated scripts, or advanced configuration scenarios. For the full list of cmdlets, see the [policy-and-compliance-retention list](/en-us/powershell/module/exchange#policy-and-compliance-retention) from the PowerShell documentation.

Before you use these cmdlets, you must first [connect to Security & Compliance PowerShell](/en-us/powershell/exchange/connect-to-scc-powershell).

Note

If you plan on running retention cmdlets, the connection must meet the following requirements:

- Version 3.9.0 (August 2025) or later of the Exchange Online PowerShell module.
- The connect command must include the *EnableSearchOnlySession* switch.

If your Security & Compliance PowerShell connection doesn't meet these requirements, you receive the following error when you try to run retention cmdlets:

`Please close the current PowerShell session and open a new session using Connect-IPPSSession with the -EnableSearchOnlySession flag. This requires using ExchangeOnlineManagement v3.9.0 or higher.`

The minimum module version 3.9.0 described in this section applies to connections that use interactive sign-in. App-only authentication for retention cmdlets is unsupported. For existing app-only automations that continue to use this configuration, use module version 3.10.1 or later and include the *EnableSearchOnlySession* switch.

In the descriptions that follow, a policy for retention can refer to a retention policy (no labels), or a retention label policy. Each policy defines whether it's static or adaptive and the locations for the policy to be applied.

When you use retention policies, the policy requires one rule to complete the configuration, for example, a rule that defines the retention settings, such as retain for five years and then delete.

When you use retention labels, these labels contain the retention settings and their policies need different rules:

- A retention label policy that you publish needs a rule that defines which labels should be displayed in apps.
- An auto-apply retention label policy needs a rule that defines the label to apply and the conditions for applying the label.

## Retention cmdlets for older locations

Use the cmdlets in the following table when the locations are **Exchange mailboxes**, **SharePoint sites** or **SharePoint classic and communication sites**, **OneDrive accounts**, **Microsoft 365 Group mailboxes & sites**, **Skype for Business**, **Exchange public folders**, **Teams chats and Copilot interactions**, or **Teams channel messages**.

Don't use these cmdlets when the locations are for Teams private channel messages (applicable [premigration](retention-policies-teams#migration-of-private-channel-messages-in-2025) only), Viva Engage user messages, Viva Engage community messages, Teams chats (without Copilot interactions), Microsoft Copilot experiences, Enterprise AI apps, or Other AI apps. These locations have alternative cmdlets that are identified in the next section.

| Cmdlet | Description | Applicable locations |
| --- | --- | --- |
| [Enable-ComplianceTagStorage](/en-us/powershell/module/exchange/enable-compliancetagstorage)[Get-ComplianceTagStorage](/en-us/powershell/module/exchange/get-compliancetagstorage) | A one-time operation to create storage, or view that storage for retention labels | Exchange mailboxes SharePoint sites (or SharePoint classic and communication sites)  OneDrive accounts  Microsoft 365 Group mailboxes & sites |
| [Get-ComplianceTag](/en-us/powershell/module/exchange/get-compliancetag)[New-ComplianceTag](/en-us/powershell/module/exchange/new-compliancetag)[Remove-ComplianceTag](/en-us/powershell/module/exchange/remove-compliancetag)[Set-ComplianceTag](/en-us/powershell/module/exchange/set-compliancetag) | View, create, delete, configure retention labels | Exchange mailboxes  SharePoint sites (or SharePoint classic and communication sites)  OneDrive accounts  Microsoft 365 Group mailboxes & sites |
| [Get-RecordReviewNotificationTemplateConfig](/en-us/powershell/module/exchange/get-recordreviewnotificationtemplateconfig)[Set-RecordReviewNotificationTemplateConfig](/en-us/powershell/module/exchange/set-recordreviewnotificationtemplateconfig) | View or configure the disposition review notification and reminder settings | Exchange mailboxes  SharePoint sites (or SharePoint classic and communication sites)  OneDrive accounts  Microsoft 365 Group mailboxes & sites |
| [Get-RetentionCompliancePolicy](/en-us/powershell/module/exchange/get-retentioncompliancepolicy)[New-RetentionCompliancePolicy](/en-us/powershell/module/exchange/new-retentioncompliancepolicy)[Remove-RetentionCompliancePolicy](/en-us/powershell/module/exchange/remove-retentioncompliancepolicy)[Set-RetentionCompliancePolicy](/en-us/powershell/module/exchange/set-retentioncompliancepolicy) | View, create, delete, configure retention policies and retention label policies | Exchange email  SharePoint sites (or SharePoint classic and communication sites)  OneDrive accounts Microsoft 365 Group mailboxes & sites  Skype for Business  Exchange public folders  Teams chats and Copilot interactions  Teams channel messages |
| [Get-RetentionComplianceRule](/en-us/powershell/module/exchange/get-retentioncompliancerule)[New-RetentionComplianceRule](/en-us/powershell/module/exchange/new-retentioncompliancerule)[Set-RetentionComplianceRule](/en-us/powershell/module/exchange/set-retentioncompliancerule)[Remove-RetentionComplianceRule](/en-us/powershell/module/exchange/remove-retentioncompliancerule) | View, create, configure, delete settings (rules) for retention policies and retention labels | Exchange email  SharePoint sites (or SharePoint classic and communication sites)  OneDrive accounts  Microsoft 365 Group mailboxes & sites  Skype for Business  Exchange public folders  Teams chats and Copilot interactions  Teams channel messages |

## Retention cmdlets for newer locations

Use the following cmdlets when the locations are for **Teams private channel messages** (applicable [premigration](retention-policies-teams#migration-of-private-channel-messages-in-2025) only), **Viva Engage user messages**, **Viva Engage community messages**, **Teams chats**, **Microsoft Copilot experiences**, **Enterprise AI apps**, **Other AI apps**, and for Teams call logs.

When the locations are for Teams chats and Copilot interactions, Teams channel messages, Exchange email, SharePoint sites (or SharePoint classic and communication sites), OneDrive accounts, Microsoft 365 Group mailboxes & sites, Skype for Business, or Exchange public folders, use the cmdlets listed in the previous section.

| Cmdlet | Description | Applicable locations |
| --- | --- | --- |
| [Get-AppRetentionCompliancePolicy](/en-us/powershell/module/exchange/get-appretentioncompliancepolicy)[New-AppRetentionCompliancePolicy](/en-us/powershell/module/exchange/new-appretentioncompliancepolicy)[Remove-AppRetentionCompliancePolicy](/en-us/powershell/module/exchange/remove-appretentioncompliancepolicy)[Set-AppRetentionCompliancePolicy](/en-us/powershell/module/exchange/set-appretentioncompliancepolicy) | View, create, delete, configure retention policies | Teams private channel messages  Viva Engage user messages  Viva Engage community messages  Teams chats  Teams call logs  Microsoft Copilot experiences  Enterprise AI apps  Other AI apps |
| [Get-AppRetentionComplianceRule](/en-us/powershell/module/exchange/get-appretentioncompliancerule)[New-AppRetentionComplianceRule](/en-us/powershell/module/exchange/new-appretentioncompliancerule)[Remove-AppRetentionComplianceRule](/en-us/powershell/module/exchange/remove-appretentioncompliancerule)[Set-AppRetentionComplianceRule](/en-us/powershell/module/exchange/set-appretentioncompliancerule) | View, create, configure, delete settings (rules) for retention policies | Teams private channel messages  Viva Engage user messages  Viva Engage community messages  Teams chats  Teams call logs  Microsoft Copilot experiences  Enterprise AI apps  Other AI apps |

## Configuration guidance

Use the help pages associated with each cmdlet for detailed information and examples.

For guided help to create and then publish retention labels, see [Create and publish retention labels by using PowerShell](bulk-create-publish-labels-using-powershell).