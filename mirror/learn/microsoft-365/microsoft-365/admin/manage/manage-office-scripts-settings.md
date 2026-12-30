---
title: Manage Office Scripts settings - Microsoft 365 admin | Microsoft Learn
description: Learn how to manage Office Scripts settings for users in your organization.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-office-scripts-settings?view=o365-worldwide
monikers:
- o365-21vianet
- o365-worldwide
platformId: 3a8b0640-ad81-d192-7363-1f20f76c51dd
---

# Manage Office Scripts settings - Microsoft 365 admin

[Office Scripts](/en-us/office/dev/scripts) allows users to automate tasks by recording, editing, and running scripts in Excel. Office Scripts works with Power Automate, and users run scripts on workbooks by using the Excel Online (Business) connector. Microsoft 365 admins can manage Office Scripts settings from the Microsoft 365 admin center.

Important

We're moving the management of Office Scripts admin controls from the Microsoft 365 admin center to the Microsoft 365 Cloud Policy service. For more information, see Office Scripts admin controls transition.

Note

To manage Office Scripts settings, you must be at least an Office Apps admin. For more information, see [About admin roles](/en-us/microsoft-365/admin-center/about-admin-roles).

## Manage availability of Office Scripts and sharing of scripts

1. In the Microsoft 365 admin center, go to the **Settings** &gt; **Org settings** &gt; **[Services](https://go.microsoft.com/fwlink/p/?linkid=2053743)** tab.
2. Select **Office Scripts**.
3. Office Scripts is turned on by default, and everyone in your organization can access and use the feature and share scripts. To turn off Office Scripts for your organization, clear the **Let users automate their tasks in Excel** checkbox.
4. If you previously turned off Office Scripts for your organization and you want to turn it back on, select **Let users automate their tasks in Excel**, and then specify who can access and use the feature:

    - To allow all users in your organization to access and use Office Scripts, leave **Everyone** (the default) selected.
    - To allow only members of a specific group to access and use Office Scripts, select **Specific group**, and then enter the name or email alias of the group to add it to the allowlist. You may add only one group to the allowlist, and it must be one of the following types:

        - Microsoft 365 group
        - Distribution group
        - Security group
        - Mail-enabled security group

        To learn more about the different types of groups, see [Compare groups](/en-us/microsoft-365/identity/compare-groups).
5. To allow users with access to Office Scripts to share their scripts with others in your organization, select **Let users with access to Office Scripts share their scripts with others in the organization**. Sharing scripts outside of an organization isn't allowed.

    Note

    If you later turn off script sharing for your organization, users will still be able to run previously-shared scripts.
6. Specify which users with access to Office Scripts can share their scripts:

    - To allow all users with access to Office Scripts to share their scripts, leave **Everyone** (the default) selected.
    - To allow only members of a specific group with access to Office Scripts to share their scripts, select **Specific group**, and then enter the name or email alias of the group to add it to the allowlist. You may add only one group to the allowlist, and it must be one of the following types:

        - Microsoft 365 group
        - Distribution group
        - Security group
        - Mail-enabled security group

        To learn more about the different types of groups, see [Compare groups](/en-us/microsoft-365/identity/compare-groups).
7. To allow users to run their Office Scripts inside Power Automate flows, select **Let users with access to Office Scripts run their scripts with Power Automate**. This allows users to add flow steps with the [Excel Online (Business) connector](/en-us/connectors/excelonlinebusiness)**Run script** option.

    - To allow all users with access to Office Scripts to use their scripts in flows, leave **Everyone** (the default) selected.
    - To allow only members of a specific group with access to Office Scripts to use their scripts in flows, select **Specific group**, and then enter the name or email alias of the group to add it to the allowlist. You may add only one group to the allowlist, and it must be one of the following types:

        - Microsoft 365 group
        - Distribution group
        - Security group
        - Mail-enabled security group

        To learn more about the different types of groups, see [Compare groups](/en-us/microsoft-365/identity/compare-groups).
    - To learn more about using Office Scripts with Power Automate, see [Run Office Scripts with Power Automate](/en-us/office/dev/scripts/develop/power-automate-integration).
8. Select **Save**.

    It can take up to 48 hours for changes to Office Scripts settings to take effect.

## Manage the availability of Office Scripts in Excel desktop by using Group Policy

Group Policy has a setting to control whether Office Scripts (including the relevant commands on the **Automate** tab) are available for use.

If you enable this policy setting, Office Scripts won't be available for use in the installed Excel app on a desktop. You'll find Office Scripts settings under User Configuration\Administrative Templates\Microsoft Excel 2016\Miscellaneous in the Group Policy Management Console.

After applying this policy setting, users will still see the **Automate** tab, but the **Office Scripts** and **Automate** options will be greyed out. They can select the **Record Actions** button, but if they do, they'll see the following message: "You don't have access to Office Scripts. Your organization's admin may have turned off this feature, or you don't meet the requirements."

To learn more, see [Use Group Policy to configure update settings for Microsoft 365 Apps](/en-us/deployoffice/configure-update-settings-microsoft-365-apps#use-group-policy-to-configure-update-settings-for-microsoft-365-apps).

## Office Scripts admin controls transition

The management of Office Scripts admin controls is moving from the Microsoft 365 admin center to the Microsoft 365 Cloud Policy service. After October 27, 2025, admins will no longer be able to make changes to their old settings in the Microsoft 365 admin center. Any existing settings need to be moved to the Cloud Policy service by this date to ensure that they are honored. If you don't configure the settings by then, then all three will be set to the default value of enabled.

The three settings moving to the Cloud Policy service are:

- Let users automate their tasks in Excel
- Let users with access to Office Scripts share their scripts with others in the organization
- Let users with access to Office Scripts run their scripts with Power Automate

You only need to take action if you've changed these settings from their default value of enabled. If you haven't changed the settings, then no action is required. If you've customized any of the settings, then you need to configure their equivalent in the Microsoft 365 Cloud Policy service before October 20, 2025. For an overview of how to manage policies using the Cloud Policy service, see [Overview of Cloud Policy service for Microsoft 365](/en-us/microsoft-365-apps/admin-center/overview-cloud-policy).