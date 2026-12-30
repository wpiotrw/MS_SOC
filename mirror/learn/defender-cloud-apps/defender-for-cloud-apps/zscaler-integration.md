---
title: Integrate with Zscaler - Microsoft Defender for Cloud Apps | Microsoft Learn
description: This article describes how to integrate Microsoft Defender for Cloud Apps with Zscaler for seamless cloud discovery and automated block of unsanctioned apps.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/zscaler-integration
platformId: 07aafdce-808f-b724-13e8-caf27f12f4ea
---

# Integrate with Zscaler - Microsoft Defender for Cloud Apps

This article explains how to configure the integration between Microsoft Defender and Zscaler, including prerequisites and setup steps. If you work with both Defender and [Zscaler](https://www.zscaler.com/), integrate the two to enhance your cloud discovery experience. Zscaler, as a standalone cloud proxy, monitors your organization's traffic and enables you set policies for blocking transactions. Together, Defender and Zscaler provide the following capabilities:

- **Seamless cloud discovery**: Use Zscaler to proxy your traffic and send it to Defender. Integrating the two services means that you don't need to install log collectors on your network endpoints to enable cloud discovery.
- **Automatic blocking**: After configuring the integration, Zscaler's block capabilities are automatically applied on any apps you set as *unsanctioned* in Defender.
- **Enhanced Zscalar data**: Enhance your Zscaler portal with the Defender risk assessment for leading cloud apps, which can be viewed directly in the Zscaler portal.

## Prerequisites

Before you deploy the Zscaler integration, make sure you have the following prerequisites:

- A valid license for Microsoft Defender for Cloud Apps, or a valid license for Microsoft Entra ID P1
- A valid license for Zscaler Cloud 5.6
- An active Zscaler NSS subscription

## Deploy the Zscaler integration

Perform the following steps to deploy and complete the Zscaler integration:

1. In the Zscalar portal, configure the Zscaler integration for Defender for Cloud Apps. For more information, see the [Zscaler documentation](https://help.zscaler.com/zia/configuring-mcas-integration).
2. In [Microsoft Defender XDR](https://security.microsoft.com/), complete the integration with the following steps:

    1. Select **Settings** &gt; **Cloud apps** &gt; **Cloud discovery** &gt; **Automatic log upload** &gt; **+Add data source**.
    2. In the **Add data source** page, enter the following settings:

        - **Name** = NSS
        - **Source** = Zscaler QRadar LEEF
        - **Receiver type** = Syslog - UDP

        For example:

        [![Screenshot of adding the Zscaler data source.](media/data-source-zscaler.png)](media/data-source-zscaler.png#lightbox)

        Note

        Make sure the name of the data source is **NSS.** For more information about setting up NSS feeds, see [Adding Defender for Cloud Apps NSS Feeds](https://help.zscaler.com/zia/adding-mcas-nss-feeds).
    3. To view a sample discovery log, select **View sample of expected log file** &gt; **Download sample log**. Make sure that the downloaded sample log matches your log files.

After completing the integration steps, any app that you set as *unsanctioned* in Defender is pinged by Zscaler every two hours, and then blocked according to the blocking settings configured in your Zscaler portal. For more information, see [Sanctioning/unsanctioning an app](governance-discovery#sanctioningunsanctioning-an-app).

Continue by investigating cloud apps discovered on your network. For more information and investigation steps, see [Working with cloud discovery](working-with-cloud-discovery-data).