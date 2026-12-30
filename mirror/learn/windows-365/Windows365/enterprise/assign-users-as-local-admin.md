---
title: User settings in Windows 365 | Microsoft Learn
description: Learn about user settings in Windows 365.
canonicalUrl: https://learn.microsoft.com/en-us/windows-365/enterprise/assign-users-as-local-admin
platformId: ff7ce36c-ceef-b6e5-23cb-ddd2809105ce
---

# User settings in Windows 365

Note

**User** **settings (legacy)** policies can no longer be created or edited. Existing policies will continue to apply and can still be viewed or deleted. To make changes, recreate the settings using the appropriate settings object. Use [Cloud PC configurations](/en-us/windows-365/enterprise/cloud-pc-configurations) for Enable local admin, Point-in-time restore, Cross-Region Disaster Recovery, and Disaster Recovery Plus. Use [Windows App settings](/en-us/windows-365/enterprise/windows-app-settings) for Enable users to reset their Cloud PC and Allow users to initiate a Restore.

**User settings (legacy)** policies can include the following settings:

- **Enable local admin**: If enabled, each user in the assigned groups is elevated to a local administrator of each of their own Cloud PCs. These permissions apply at the user level.
- **Enable users to reset their Cloud PCs**: If enabled, a **Reset** option is shown in the Windows App and portal for users in the assigned groups. Resetting wipes and reprovisions the Cloud PC, deleting all user data and apps.
- **Allow user to initiate restore service**: If enabled, each user in the assigned groups can restore their own Cloud PCs to any available backup version.
- **Cross region disaster recovery configuration (optional)**: Lets you protect Cloud PCs during regional outages. For more information, see [Cross region disaster recovery](cross-region-disaster-recovery).

For **User settings (legacy)** policies, keep the following points in mind:

- The settings can be applied before or after a Cloud PC is assigned.
- User settings don't apply to Windows 365 Flex Cloud PCs in Shared mode.

## Delete a user setting

1. Sign in to the [Microsoft Intune admin center](https://go.microsoft.com/fwlink/?linkid=2109431), select **Devices** &gt; **Cloud PC Settings** (under **Manage Windows 365 Cloud PCs**).
2. On the **Cloud PC settings** page, you can view the created settings.
3. Select the ellipses (**…**) in the row of the setting you want to delete &gt; **Delete**.
4. Select **Yes** on the confirmation pop up to delete the setting permanently.

## Conflict Resolution for Local Admin

Since User settings (legacy) policies are assigned to user groups, there’s a possibility of overlap for groups/users. If a user is assigned to more than one user setting policy, user settings from the most-recently created policy are used and all others are ignored. The last time a policy was updated doesn't affect this priority. To make sure user settings are consistent and clear, avoid any policy targeting overlaps. If **Enable Local admin** isn't checked, local admin rights are removed from users in these user groups. This can affect custom solutions/scripts that add users to the local administrator group.