---
title: Integrate Microsoft Defender for Endpoint - Microsoft Defender for Cloud Apps | Microsoft Learn
description: This article describes how to integrate Microsoft Defender for Endpoint with Defender for Cloud Apps for enhanced visibility into Shadow IT and risk management.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration
platformId: 84d00c5d-c79e-73f7-30a1-702d0afdd91b
---

# Integrate Microsoft Defender for Endpoint - Microsoft Defender for Cloud Apps

Microsoft Defender provides [endpoint security capabilities](/en-us/microsoft-365/security/defender-endpoint/microsoft-defender-endpoint) for protection, detection, investigation, and response. These capabilities help protect endpoints from cyber threats, detect advanced attacks and data breaches, automate security incidents, and improve security posture.

The out-of-the-box integration between endpoint security and SaaS security capabilities in Defender simplifies cloud discovery and enables device-based investigation.

Important

This article focuses on shadow IT discovery capabilities from Defender for Endpoint logs. For more information on shadow IT governing capabilities via Defender for Endpoint, see [Govern discovered apps using Microsoft Defender for Endpoint](mde-govern).

## Prerequisites

Before you configure the integration, make sure you meet the following prerequisites:

- Microsoft Defender for Cloud Apps license
- Devices must be onboarded to [Microsoft Defender for Endpoint](/en-us/defender-endpoint/onboard-client)
- One of the following:

    - Microsoft Defender for Endpoint with Plan 2
    - Microsoft Defender for Business (standalone or as part of Microsoft 365 Business Premium)

    For more information, see [Compare Microsoft endpoint security plans](/en-us/microsoft-365/security/defender-endpoint/defender-endpoint-plan-1-2).
- Apps using one of the following operating systems:

    - Windows 10 version 1709 (OS Build 16299.1085 with KB4493441)
    - Windows 10 version 1803 (OS Build 17134.704 with KB4493464)
    - Windows 10 version 1809 (OS Build 17763.379 with KB4489899), or later Windows 10 and Windows 11 versions
    - macOS, on devices with [Defender for Endpoint version 20.123072.25.0](/en-us/defender-endpoint/mac-whatsnew) or higher
- To support integrations for macOS apps, you must turn on network protection capabilities in Microsoft Defender for Endpoint. Since network protection only audits TCP connection close events, UDP protocols aren't covered for macOS support. For more information, see [Turn on network protection](/en-us/defender-endpoint/enable-network-protection)
- (Recommended) Enable Microsoft Defender Antivirus:

    - **[Real-time protection enabled](/en-us/microsoft-365/security/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)**
    - **[Cloud-delivered protection enabled](/en-us/defender-endpoint/cloud-protection-configure)**
    - **[Network protection enabled and configured to block mode](/en-us/microsoft-365/security/defender-endpoint/enable-network-protection)**

Note

While Microsoft Defender Antivirus is highly recommended for discovery, it's not mandatory. Some discovery data is still available when Defender Antivirus is disabled.

## How it works

For cloud discovery, Defender collects logs from your endpoints using either [logs you upload](create-snapshot-cloud-discovery-reports) or by [configuring automatic log upload](discovery-docker). The out-of-the-box integration enables you to take advantage of the logs Defender for Endpoint's agent creates when it runs on Windows and monitors network transactions. Use these Defender for Endpoint network transaction logs for Shadow IT discovery across the Windows devices on your network.

The integration doesn't require extra deployment steps or routing or mirroring traffic from your endpoints. It provides the following capabilities:

- **Logs from your endpoints that are sent to SaaS security in Defender provide user and device information for traffic activities**. Pairing device context with the username provides a full picture across your network enabling you to determine which user did which activity from which device.
- **When you identify a risky user, check the devices that the user accessed to detect potential risks**. If you identify a risky device, check all the users who used it to detect further potential risks.
- **Once traffic information is collected, you're ready to [deep dive into cloud app use](discovered-apps#deep-dive-into-discovered-apps) in your organization**. Defender takes advantage of Defender for Endpoint Network Protection capabilities to block endpoint device access to cloud apps. For more information about governing the discovered apps, see [Govern discovered apps using Microsoft Defender for Endpoint](mde-govern).

Customers integrating with macOS devices may observe a spike in CPU consumption.

Tip

Watch these videos showing the benefits of connecting endpoint security and SaaS security capabilities in Defender: [Discover and block Shadow IT using Defender for Endpoint](https://www.youtube.com/watch?v=MsHkTOoqSQo) and [Shadow IT discovery beyond the corporate network](https://www.youtube.com/watch?v=f8hbvbY1Hnc).

## Enable the integration

Use the [Microsoft Defender portal](https://security.microsoft.com), the central management portal for Microsoft Defender services, to configure the integration.

To enable the integration between endpoint security and SaaS security:

1. In the Microsoft Defender portal, from the navigation pane, select **Settings** &gt; **Endpoints** &gt; **General** &gt; **Advanced features**.
2. Toggle the **Microsoft Defender for Cloud Apps** to **On**.
3. Select **Save preferences**.

Note

It takes up to two hours after you enable the integration for the data to show up in Defender.

![Screenshot of the Defender for Endpoint Advanced features settings page with the Microsoft Defender for Cloud Apps toggle enabled.](media/turn-on-advanced-features-for-microsoft-defender-for-cloud-apps.png)

To configure the severity for alerts sent to Microsoft Defender for Endpoint:

1. In the Microsoft Defender portal, select **Settings** &gt; **SaaS security** &gt; **SaaS discovery** &gt; **Endpoint security**.
2. Under **Alert Severity**, select the global severity level for alerts.
3. Select **Save**.

    [![Screenshot of endpoint security integration and alert severity settings under SaaS security.](media/mde-alert-severity-settings.png)](media/mde-alert-severity-settings.png#lightbox)