---
title: Salesforce connector setup for Microsoft Purview Compliance Manager | Microsoft Learn
description: Configure settings in your Salesforce accounts in order to activate connectors for Microsoft Purview Compliance Manager.
canonicalUrl: https://learn.microsoft.com/en-us/purview/compliance-manager-connectors-salesforce
platformId: c5d969a6-5d28-f57d-b5dd-062d209b16c3
---

# Salesforce connector setup for Microsoft Purview Compliance Manager

Follow the instructions on this page to enable the connection between your Salesforce account and the Compliance Manager connector for Salesforce.

This process involves obtaining a token for a given Salesforce account. Therefore, if you activate multiple connectors for multiple Salesforce accounts, you'll need to repeat this process for each account in order to get the token.

## Setup steps

1. Sign in to your Salesforce account with your credentials.
2. Go to your account **Settings** and select **Reset My Security Token**. This can be done by any user.
3. Select **Reset Security** to get a new security token sent to your email.

    Important

    If the security token for your account is used anywhere else, resetting the token may cause issues in those locations.
4. Activate connector in Compliance Manager. When you activate a Salesforce connector in Compliance Manager, you'll provide your **Username**, **Password**, and **Security token**. Once you validate the connection during the connector activation process, you're all set up and ready to begin using the connector. Get details at [Working with connectors in Compliance Manager](compliance-manager-connectors).