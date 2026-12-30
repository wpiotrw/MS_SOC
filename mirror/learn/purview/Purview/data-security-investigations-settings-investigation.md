---
title: Investigation settings in Data Security Investigations | Microsoft Learn
description: Configure and manage investigation settings in Data Security Investigations. Learn how to update details, delete investigations, and maintain data security.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-security-investigations-settings-investigation
platformId: f8ecfb24-e2e0-fb63-cd5c-8367227d1a43
---

# Investigation settings in Data Security Investigations

Investigation details let you view and update investigation information. You can take action on specific investigations.

## Investigation details

The investigation settings display the following information for the selected investigation:

- **ID**: Shows the investigation ID number. You can review this ID but can't change it after the investigation is created.
- **Investigation name**: Shows the investigation name. This field is required. To change the investigation name, enter the new investigation name and select **Actions** &gt; **Save**.
- **Investigation description**: Shows an optional description to help others understand this investigation. To change the investigation description, enter the new investigation description and select **Actions** &gt; **Save**.
- **Investigation status**: Shows the current investigation status.
- **Investigation created**: Shows the date and time when the investigation was created.

## Delete an investigation

Delete investigations when they're no longer needed for your organization. When you delete an investigation, you also delete all components associated with the investigation, such as searches, investigation scopes, and mitigation plans. You can't recover a deleted investigation.

To delete an investigation, complete the following steps:

1. Go to [Data Security Investigations](https://purview.microsoft.com/dsi) in the Microsoft Purview portal and sign in with the credentials for a user account assigned [Data Security Investigations permissions](data-security-investigations-permissions).
2. Select **Investigations** in the left navigation.
3. Select an investigation, then select **Investigation settings**.
4. On the **Investigation settings** page, select **Actions**, then select **Delete investigations**.