---
title: Create notifications for exact data match activities | Microsoft Learn
description: Learn how to create notifications for exact data match activities.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-edm-notifications-activities
platformId: 4e4008cc-c688-74a8-fb8a-4a2d88f4aeb3
---

# Create notifications for exact data match activities

When you [create custom sensitive information types with exact data match (EDM)](sit-learn-about-exact-data-match-based-sits#learn-about-exact-data-match-based-sensitive-information-types), there are a number of activities that are created in the [audit log](audit-search). You can use the [New-ProtectionAlert](/en-us/powershell/module/exchange/new-protectionalert) PowerShell cmdlet to create notifications that let you know when these activities occur:

- `CreateSchema`
- `EditSchema`
- `RemoveSchema`
- `UploadDataFailed`
- `UploadDataCompleted`

Note

The ability to create notifications for EDM activities is available for the World Wide and GCC clouds only.

## Prerequisites

Your account must have one of the following roles:

- Global administrator
- Compliance administrator
- Exchange Online administrator

Important

Microsoft recommends that you use roles with the fewest permissions. This helps improve security for your organization. Global Administrator is a highly privileged role that should only be used in scenarios where a lesser privileged role can't be used.

To learn more about DLP permissions, see [Permissions in the Microsoft Purview portal](purview-permissions).

EDM-based classification is included in these subscriptions:

- Office 365 E5
- Microsoft 365 E5
- Microsoft Purview Suite (formerly known as Microsoft 365 E5 Compliance)
- Microsoft E5/A5 Information Protection and Governance

To learn more about DLP licensing, see [Microsoft 365 licensing guidance for security & compliance](/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance#information-protection).

Before you begin, ensure you can connect to [Security & Compliance PowerShell](/en-us/powershell/exchange/connect-to-scc-powershell).

## Configure notifications for EDM activities

1. Connect to [Security & Compliance PowerShell](/en-us/powershell/exchange/connect-to-scc-powershell).
2. Run the `New-ProtectionAlert` cmdlet using the activity that you want to create the notification for. For example, if you want to be notified when the `UploadDataCompleted` action occurred, run:

    ```powershell
    New-ProtectionAlert -Name "EdmUploadCompleteAlertPolicy" -Category Others -NotifyUser <address to send notification to> -ThreatType Activity -Operation UploadDataCompleted -Description "Custom alert policy to track when EDM upload Completed" -AggregationType None
    ```

    For the `UploadDataFailed` activity, you can run:

    ```powershell
    New-ProtectionAlert -Name "EdmUploadFailAlertPolicy" -Category Others -NotifyUser <SMTP address to send notification to> -ThreatType Activity -Operation UploadDataFailed -Description "Custom alert policy to track when EDM upload Failed" -AggregationType None -Severity High
    ```