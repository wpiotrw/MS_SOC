---
title: Use Microsoft Sentinel workbooks in multitenant management - Microsoft Defender XDR | Microsoft Learn
description: Find and open Microsoft Sentinel workbooks across multiple tenants from a combined list in Microsoft Defender multitenant management.
canonicalUrl: https://learn.microsoft.com/en-us/defender-xdr/mto-workbooks
platformId: b4adb025-8f12-c723-8279-fc73b765914d
---

# Use Microsoft Sentinel workbooks in multitenant management - Microsoft Defender XDR

Microsoft Sentinel lets you manage and view workbooks across multiple tenants from one page. This article shows how to find a workbook in the combined list and open it in the Microsoft Defender portal for the corresponding tenant. Before you begin, review the prerequisites for tenant access and workbook availability.

## Prerequisites

Before using Workbooks in multitenant management, ensure you have the following prerequisites:

- Access to Microsoft Sentinel on the Defender portal. ​
- Access to more than one tenant using B2B/GDAP.
- For the workbook aggregated view, at least one workbook must be available on one or more target tenants.

## Access a workbook​

Follow these steps to open the Workbooks page in the multitenant portal.

1. In the left-hand navigation pane, select **Microsoft Sentinel** &gt; **Workbooks**. This page shows a combined list of all workbooks across your tenants.

    ![Screenshot of Workbooks homepage.](media/mto-workbooks/access-workbook.png)
2. Use the search bar to find specific workbooks. Filter or browse through multiple pages of workbooks as needed.
3. Select the desired workbook from the list.
4. Select **View saved workbook** to open it in the Defender portal for the corresponding tenant.

    ![Screenshot of View saved workbook option.](media/mto-workbooks/view-workbook.png)

## Workbook limitations in multitenant management

Note the following limits for Workbooks in multitenant management:

- You can't edit or create workbooks from the Workbooks page. ​
- Workbook templates don't appear in the combined view.