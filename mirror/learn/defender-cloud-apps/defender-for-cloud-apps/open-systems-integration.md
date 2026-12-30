---
title: Integrate with Open Systems - Microsoft Defender for Cloud Apps | Microsoft Learn
description: This article describes how to integrate Microsoft Defender for Cloud Apps with Open Systems for seamless cloud discovery and automated block of unsanctioned apps.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/open-systems-integration
platformId: b1d2be73-79c7-e558-6258-fd7434e50540
---

# Integrate with Open Systems - Microsoft Defender for Cloud Apps

If you work with both Microsoft Defender and Open Systems, you can integrate the two products to enhance your security cloud discovery experience. Open Systems, as a standalone Secure Web Gateway, monitors your organization's traffic enabling you to set policies for blocking transactions. Together, Defender and Open Systems provide the following capabilities:

- Seamless deployment of cloud discovery - Use Open Systems to proxy your traffic and send it to Defender. This eliminates the need for installation of log collectors on your network endpoints to enable cloud discovery.
- Open Systems' block capabilities are automatically applied on apps you set as unsanctioned in Defender.

## Prerequisites

Before you begin, make sure you have the following licenses:

- A valid license for Microsoft Defender for Cloud Apps
- A valid license for Open Systems Secure Web Gateway

## Deployment

To deploy the integration between Defender and Open Systems, follow these steps:

1. Contact your Technical Account Manager in Open Systems to get the *Microsoft Cloud App Security with Secure Web Gateway Configuration Guide* to integrate the products.
2. Investigate cloud apps discovered on your network. For more information and investigation steps, see [Working with cloud discovery](working-with-cloud-discovery-data).
3. Any app that you set as unsanctioned in Defender for Cloud Apps will be retrieved by Open Systems, and then automatically blocked. It can take up to one hour for the app to be blocked on the Open Systems Secure Web Gateway. If you need the app to be blocked immediately after tagging it as **Unsanctioned**, contact Open Systems customer support. For more information about unsanctioning apps, see [Sanctioning/unsanctioning an app](governance-discovery#sanctioningunsanctioning-an-app).