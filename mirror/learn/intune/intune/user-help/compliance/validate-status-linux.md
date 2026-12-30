---
title: Check Device Status in Microsoft Intune App for Linux - Microsoft Intune | Microsoft Learn
description: Check device status in the Intune app for Linux to verify work access. Learn how to view compliance issues, refresh status, and resolve problems quickly.
canonicalUrl: https://learn.microsoft.com/en-us/intune/user-help/compliance/validate-status-linux
platformId: ece02765-9c6b-5ead-a580-22f1b431037c
---

# Check Device Status in Microsoft Intune App for Linux - Microsoft Intune

You can use the Microsoft Intune app for Linux to resolve access and compliance issues for enrolled devices. This article describes how to:

- View the status of a device
- View and resolve compliance issues with your device settings
- Refresh device status

## View device status

The Intune app routinely checks in with your device to verify that it complies with setting requirements. Check-ins occur at the time of enrollment, and thereafter whenever you use your device for work. The status reveals the result of the last check-in. To view the status of a device, sign in to the Intune app and select the device.

There are three statuses in the Intune app:

- **Compliant**. Your device meets your organization's requirements. It should have access to work or school resources.
- **Checking status**. Intune is checking the device settings.
- **Not compliant**. Your device doesn't meet your organization's requirements. It might be restricted from accessing work or school resources. Action is needed from you to update your settings.

## View compliance issues

To view compliance issues:

1. Sign in to the Intune app.
2. Select a device.
3. On the device details page, select **View Issues**. This option is only available when issues are present.

The app shows you the following information:

- The action required, such as *Upgrade your operating system*.
- The reason for noncompliance, such as *This device's operating system is not supported*.
- The **How to resolve this** link that, when available, points to a help article on learn.microsoft.com.

### Operating system and version

When operating system and version requirements are enforced, devices that run Linux flavors or versions that aren't supported are marked as noncompliant. To resolve this issue, upgrade to or install a version that's supported by your organization.

Contact your support person for more information about your organization's requirements.

### Password complexity

When password complexity requirements are enforced, devices with weak passwords are marked as noncompliant. To resolve this issue, update your device password so that it meets your organization's requirements for length and quality.

### Device encryption

When encryption requirements are enforced, devices that aren't encrypted are marked as noncompliant. To resolve this issue, encrypt the local data on your device in accordance with your organization's encryption policies.

Not all filesystem partitions need to be encrypted:

- Read-only partitions are ignored.
- Pseudo-filesystems, such as */proc* or *tmpfs*, are ignored.
- The */boot* or */boot/efi* partitions are ignored.

Intune supports all encryption systems that use the [*dm-crypt* subsystem](https://gitlab.com/cryptsetup/cryptsetup/-/wikis/DMCrypt), the standard underlying infrastructure for Linux systems. We recommend setting up dm-crypt by using the *LUKS format* with the *cryptsetup tool*.