---
title: Enable developers to use app analytics in the Developer Portal for Teams - Microsoft 365 admin | Microsoft Learn
description: Enable developers to view and use app analytics for company apps in the Developer Portal using the Developer Portal for Teams setting.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/enable-dev-analytics?view=o365-worldwide
monikers:
- o365-21vianet
- o365-worldwide
platformId: 41bed80c-26ee-b2bd-3cc6-c25092cac3a9
---

# Enable developers to use app analytics in the Developer Portal for Teams - Microsoft 365 admin

In the Microsoft 365 admin center, the **App usage for custom app** setting allows enterprise app developers to view and use app analytics for company apps in the Developer Portal. Developer Portal is a tool for managing apps and agents built for Copilot and Microsoft 365 apps. By viewing custom app usage, enterprise developers can see the number of active users and get other insights. Admins can allow app usage for your custom apps to be shown in the Developer Portal.

[![Image of the UI for enabling dev analytics.](../../media/enable-dev-analytics/enable-dev-analytics.png)](../../media/enable-dev-analytics/enable-dev-analytics.png#lightbox)

To enable the setting, in the Microsoft 365 Admin Center, sign in with the **Teams admin** role or **Global admin** role, and under **Org settings**, select **Developer Portal for Teams** and then enable the setting in the flyout pane as shown in the following image:

![Image of the flyout pane where you can enable the setting.](../../media/enable-dev-analytics/enable-dev-analytics-flyout.png)

Important

Microsoft recommends that you use roles with the fewest permissions. Using roles with the fewest permissions helps improve security for your organization. Global Administrator is a highly privileged role that should be limited to emergency scenarios when you can't use an existing role. For more information, see [About administrator roles in the Microsoft 365 admin center](/en-us/microsoft-365/admin-center/about-admin-roles).

## How will this setting affect admins and their organization?

By default, the **App usage for custom apps** setting is disabled. When you enable this setting, enterprise developers are provided with better insights into the performance and user engagement of custom apps, helping them make informed decisions about app improvements. If this setting is disabled, developers may be prevented from understanding app usage and other insights, causing disruptive change to their workflow.

## What actions are needed from admins?

To enable enterprise developers to view app usage, enable the setting in **Microsoft 365 admin center -&gt; Settings -&gt; Org settings -&gt; Services -&gt; Developer Portal for Teams**. Developers should be able to take advantage of the new experience right away.

## What do developers need to do?

Developers can configure access to analytics for company apps by following the guidance in [Analyze app usage in Developer Portal](/en-us/microsoftteams/platform/concepts/build-and-test/analyze-your-apps-usage-in-developer-portal?tabs=custom-apps-built-for-your-org#tabpanel_1_custom-apps-built-for-your-org).