---
title: Microsoft Clipchamp usage report - Microsoft 365 admin | Microsoft Learn
description: The Microsoft Clipchamp usage report gives you a clear view of Clipchamp activity across your organization and by individual user.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/clipchamp-activity?view=o365-worldwide
monikers:
- o365-21vianet
- o365-worldwide
platformId: 14aa9d4c-e29a-9880-7b14-019a119c52ac
---

# Microsoft Clipchamp usage report - Microsoft 365 admin

Important

The Clipchamp usage report isn't generally available yet. Some features and details might change before release.

The Microsoft Clipchamp usage report gives you a clear view of Clipchamp activity across your organization and by individual user. It shows organization-level trends in active usage, along with each user's player and editor activity and active days for a selected timeframe. Use these insights to understand usage trends and make informed decisions about how to drive further Clipchamp adoption within your organization.

**View the Clipchamp usage report in the Microsoft 365 admin center**

For information about the roles needed to view usage reports, see "Before you begin" in [Microsoft 365 admin center usage reports overview.](activity-reports)

1. Go to the [Microsoft 365 admin center](https://go.microsoft.com/fwlink/p/?linkid=2024339).
2. In the navigation menu, select **Reports**. If you don't see **Reports**, select **Show all**, and then select **Reports**.
3. Select [Usage](https://go.microsoft.com/fwlink/p/?linkid=2074756).
4. On the **Usage** page, under **Reports**, select **Clipchamp**.

**Interpret the Clipchamp usage report**

At the top, filter by different timeframes. You can view the Clipchamp usage report over the last 7, 28, 90, or 180 days.

You can view several metrics for Clipchamp usage:

![Screenshot showing Clipchamp usage metrics in the Microsoft 365 admin center.](media/clipchamp-activity/clipchamp-usage.png)

The following table lists the features included for active users of Clipchamp.

| **App** | **Features** | **What counts as active usage** |
| --- | --- | --- |
| Microsoft Clipchamp | Player | User who performs at least one intentional in-app or Copilot interaction within the Player, such as watch time &gt; 0 seconds, interacting with playback controls, captions, transcripts, chapters, comments, reactions, video management tools, or Copilot features, excluding passive page loads and background system activities. |
|  | Editor | User who performs at least one meaningful in-app or Copilot interaction within the Editor, such as importing media, interacting with editing tools, modifying the timeline, recording, previewing, sharing, exporting, or using AI-powered video creation features, excluding passive page loads and background system activities. |

**Summary metrics**

| **Metrics** | **Description** |
| --- | --- |
| **Active users** | The number of distinct users who performed at least one intentional Clipchamp activity action during the selected period. |
| **Active editor users** | The number of distinct users who performed at least one qualifying editor activity in the selected window. |
| **Active player users** | The number of distinct users who performed at least one qualifying player activity in the selected window. |
| **Active users (Trend Chart)** | Trend view shows the daily usage trend of Microsoft Clipchamp of the selected time frame. |

You see the following trend view charts in this report as default view:

![Screenshot showing daily trends for active Clipchamp editor and player users.](media/clipchamp-activity/clipchamp-active-users-trend.png)

**Active users trend view** shows you the daily trend view of active usage of Microsoft Clipchamp over the selected timeframe. When you hover over a specific day on this chart, you can see the total number of active users who used Clipchamp on that day by categories such as Editor and Player. This interactive feature helps you quickly understand daily usage patterns with Microsoft Clipchamp across your organization.

**User activity table**

| **Item** | **Definition** |
| --- | --- |
| Username | The user's principal name. |
| Display name | The full name of the user. |
| Offering | Indicates whether the user’s activity in Clipchamp is as an editor or a player. |
| Active days | The total number of days the user had an intentional activity in Microsoft Clipchamp within the selected timeframe. |
| Last activity date (UTC) | The most recent date the user had an activity in Microsoft Clipchamp. |

The User activity table includes user-level details about each active Clipchamp user, including their respective usage as an Editor or as a Player.

To export the report data into an Excel .csv file, select **Export**. This action exports the usage data of all users and enables you to do simple sorting, filtering, and searching for further analysis.