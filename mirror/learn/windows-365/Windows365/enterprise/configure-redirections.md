---
title: Redirections | Microsoft Learn
description: Learn how to configure clipboard, drive and storage, printer, and USB redirection for Windows 365 Cloud PCs using Remote Connection Experience policies.
canonicalUrl: https://learn.microsoft.com/en-us/windows-365/enterprise/configure-redirections
platformId: 9ba67220-ef5d-cddc-31e4-447e240d07d2
---

# Redirections

Redirections let you control which local resources are available in a Cloud PC session. Configure these options under **Device redirections** in a **Remote Connection Experience** policy.

The clipboard, drive and storage, printer, and USB redirection settings described in this article are in preview.

| Setting | What you can configure | Configuration guide |
| --- | --- | --- |
| **Clipboard redirection** | Allow or block clipboard redirection between the local device and the Cloud PC. | [Configure clipboard redirection](/en-us/azure/virtual-desktop/redirection-configure-clipboard?pivots=windows-365#configure-clipboard-redirection-using-windows-365-settings-preview). |
| **Drive & storage redirection** | Block drive redirection, allow all drives, allow drives connected later, or specify drives manually. | [Configure drive redirection](/en-us/azure/virtual-desktop/redirection-configure-drives-storage?pivots=windows-365#configure-drive-redirection-using-windows-365-settings-preview). |
| **Printer redirection** | Allow or block redirection of printers available on the local device. | [Configure printer redirection](/en-us/azure/virtual-desktop/redirection-configure-printers?pivots=windows-365#configure-printer-redirection-using-windows-365-settings-preview). |
| **USB redirection** | Block opaque low-level USB redirection, allow supported USB devices not redirected by a high-level method, or specify device setup classes or device instance IDs. | [Configure USB redirection](/en-us/azure/virtual-desktop/redirection-configure-usb?pivots=windows-365#configure-usb-redirection-using-windows-365-settings-preview). |

Before you configure redirections, you need an existing Cloud PC, permission to manage Remote Connection Experience policies, and access to the preview settings in your tenant. The app, local device, and Cloud PC must also meet the prerequisites in the configuration guide for each redirection type. An available setting doesn't add redirection support to an app or platform that doesn't support it.

Important

These connection settings don't override a restriction on the Cloud PC or local device. For example, allowing clipboard redirection here doesn't enable it if a Cloud PC policy blocks clipboard redirection. USB redirection also requires Cloud PC and local Windows device configuration.

Select **Not configured (Default)** when you don't want to specify a redirection choice in this policy. This option isn't an explicit allow or block setting. Review other applicable policies and the redirection guide before relying on the resulting behavior.

These settings are separate from [context-based redirection](context-based-redirections). Use context-based redirection when access must depend on an authentication context and its associated Conditional Access requirements.