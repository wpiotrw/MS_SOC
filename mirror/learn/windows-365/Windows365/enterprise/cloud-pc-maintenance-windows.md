---
title: Cloud PC scheduled bulk actions (preview) | Microsoft Learn
description: Learn how to create Cloud PC scheduled bulk actions in Windows 365.
canonicalUrl: https://learn.microsoft.com/en-us/windows-365/enterprise/cloud-pc-maintenance-windows
platformId: 4639aa75-c303-9e8f-5e0f-fdc8ad9c6904
---

# Cloud PC scheduled bulk actions (preview)

Note

Maintenance windows have been renamed to Scheduled bulk actions. Already-set maintenance windows and Graph APIs are unaffected and will continue to function the same as before the rename.

Admins can use Cloud PC scheduled bulk actions to schedule specific times to run bulk resize actions on Cloud PCs. For maximum flexibility, these windows can be scheduled:

- Daily.
- Weekly.
- Weekends.
- Specific hours within the day (Cloud PC local time).
- With two or more hours per window.
- For specific Microsoft Entra groups.
- With notifications to users of the upcoming window.
- For bulk resize actions only.

These windows help you efficiently plan and manage Cloud PC maintenance activities, reduce disruption to user productivity, and comply with organizational policies.

## Create a scheduled bulk action

To create a scheduled bulk action, follow these steps:

1. Sign in to the [Microsoft Intune admin center](https://go.microsoft.com/fwlink/?linkid=2109431).
2. Select **Tenant administration** &gt; **Scheduled bulk actions** &gt; **Create**.
3. On the **Basics** page, type a **Name** and **Description**.
4. On the **Configuration** page, under **Weekday schedule** and/or **Weekend schedule**, select the Cloud PC local time **Start** and **End** times. Each window must be at least two hours in duration.
5. Under **User notification**, for **Upcoming change**, select the lead time you’d like to use for notifying the user of the impending disruption. The user is notified in-session and can’t override or postpone the scheduled bulk action.
6. Select **Next**.
7. On the **Assignments** page, select **Add groups**.
8. In the **Select groups to include** pane, select the user groups that you want included in this scheduled bulk action window &gt; **Select**.
9. Select **Next**.
10. On the **Review + create** page, select **Create**.
11. Follow the steps to [Bulk resize Cloud PCs](resize-cloud-pc-bulk) and make sure to select the **Use Cloud PC scheduled bulk actions** box on the **Basics** page.

## Urgent or critical changes for Cloud PCs

When you must resolve an issue immediately and not wait for the scheduled bulk action window, don’t select the **Use Cloud PC scheduled bulk actions** option. When you don’t select this option, the remote action runs immediately.

## Limitations

Scheduled bulk actions aren’t responsible for the success or failure of the remote actions. They don’t cover service maintenance, Windows updates, Intune payload, OS updates, or other activities.