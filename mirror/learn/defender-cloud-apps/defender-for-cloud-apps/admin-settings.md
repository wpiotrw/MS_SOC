---
title: Configure admin notifications - Microsoft Defender for Cloud Apps | Microsoft Learn
description: Configure admin notification settings in Defender for Cloud Apps to control whether administrators receive email alerts for policy violations.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/admin-settings
platformId: f4e6f39d-978e-82db-d7f8-40c6d7b66d14
---

# Configure admin notifications - Microsoft Defender for Cloud Apps

Microsoft Defender allows you to customize admin email notification settings. As an administrator, you can configure which policy violation alerts trigger email notifications and set the minimum severity level for those notifications. Email notifications are sent to the email alias associated with your administrator account. Notifications aren't sent for Microsoft Entra IPC events.

## Customize admin email notification settings

Use the following steps to customize your admin email notification settings in the Microsoft Defender Portal:

1. In the Microsoft Defender portal, select **Settings**. Then choose **SaaS security**.
2. Under **My account**, select **My email notifications**.
3. In the **My email notifications** page, set the email notification preferences for emails you receive from the system. You can set the severity that determines which alerts and violations you want to receive emails. The severity is set per policy. When violations are triggered, you receive email notification depending on the setting here and the Severity setting in the policy that was violated. Emails are sent to the alias associated with the administrator user account you used to sign in to Defender for Cloud Apps.

    Note

    - Notifications are not sent for Microsoft Entra IPC events.

    ![Screenshot of SaaS security email notification settings showing severity and notification preference options.](media/notification-settings.png)
4. When you're done, select **Save**.