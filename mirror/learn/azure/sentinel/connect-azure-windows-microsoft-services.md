---
title: Connect Microsoft Sentinel to Azure, Windows, and Microsoft services | Microsoft Learn
description: Learn how to connect Microsoft Sentinel to Azure and Microsoft 365 cloud services and to Windows Server event logs.
canonicalUrl: https://learn.microsoft.com/en-us/azure/sentinel/connect-azure-windows-microsoft-services
platformId: 01cf59a1-947d-6baf-8584-2f49494b3a89
---

# Connect Microsoft Sentinel to Azure, Windows, and Microsoft services

Microsoft Sentinel uses the Azure foundation to provide built-in, service-to-service support for data ingestion from many Azure and Microsoft 365 services, Amazon Web Services, and various Windows Server services. There are a few different methods through which these connections are made.

Note

For information about feature availability in US Government clouds, see the Microsoft Sentinel tables in [Cloud feature availability for US Government customers](/en-us/azure/security/fundamentals/feature-availability).

## Types of connections

Data connectors for Microsoft Sentinel are grouped into the following types of connectors:

- **API-based** connections
- **Diagnostic settings** connections, some of which are managed by Azure Policy
- **Windows agent**-based connections

See the [data connector reference](data-connectors-reference) to find available data connectors and their related information page. You'll find information that's unique to each connector like Log Analytics tables for data storage and a link to the installation instructions.

The following articles present information that is common to each group of connectors for Microsoft services.

- [API-based data connections](connect-services-api-based)
- [Diagnostic settings-based data connections](connect-services-diagnostic-setting-based)
- [Windows agent-based connections](connect-services-windows-based)

The following integrations are both more unique and popular, and are treated individually, with their own articles:

- [Amazon Web Services (AWS) CloudTrail](connect-aws)
- [Microsoft Entra ID](connect-azure-active-directory)
- [Azure Virtual Desktop](connect-azure-virtual-desktop)
- [Microsoft Defender XDR](connect-microsoft-365-defender)
- [Microsoft Defender for Cloud](connect-defender-for-cloud)
- [Microsoft Purview Information Protection](connect-microsoft-purview)
- [Windows DNS](connect-dns-ama)
- [Windows Security Events](connect-windows-security-events)