---
title: Configure printer redirection over Direct Stream - Azure Virtual Desktop | Microsoft Learn
description: Learn how to redirect printers from a local device to a remote session over Direct Stream. It applies to Azure Virtual Desktop, Windows 365, and Microsoft Dev Box.
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-desktop/redirection-configure-printers
platformId: 1185aed1-3f4a-bace-9b74-b97f11e48ccd
---

# Configure printer redirection over Direct Stream - Azure Virtual Desktop

Important

The streaming stack powering Windows 365 and Azure Virtual Desktop is now branded as Direct Stream. This article retains RDP terminology where it still appears in the Microsoft Intune admin center and Azure portal during the transition. For more information, see [Windows 365 at Ignite 2026: Introducing new Cloud PC capabilities for people, agents and IT](https://aka.ms/W365Ignite26Blog).

Tip

This article is shared for services and products that use Direct Stream (DS) to provide remote access to Windows desktops and apps.

Select a product using the buttons at the top of this article to show the relevant content.

You can configure the redirection behavior of printers from a local device to a remote session over Direct Stream (DS). Printer redirection supports locally attached and network printers. When you enable printer redirection, all printers available on the local device are redirected; you can't select specific printers to redirect. The default printer on the local device is automatically set as the default printer in the remote session.

::: zone pivot="azure-virtual-desktop"

Printer redirection uses high-level redirection and doesn't require drivers to be installed on session hosts. The **Remote Desktop Easy Print** driver is used automatically on session hosts. The driver for the printer must be installed on the local device for redirection to work correctly.

For Azure Virtual Desktop, we recommend you enable printer redirection on your session hosts using Microsoft Intune or Group Policy, then control redirection using the host pool DS properties.

::: zone-end

::: zone pivot="windows-365"

Printer redirection uses high-level redirection and doesn't require drivers to be installed on a Cloud PC. The **Remote Desktop Easy Print** driver is used automatically on a Cloud PC. The driver for the printer must be installed on the local device for redirection to work correctly.

For Windows 365, you can configure printer redirection using Windows 365 settings (preview). Cloud PC policies configured using the Microsoft Intune settings catalog or Group Policy also apply.

::: zone-end

::: zone pivot="dev-box"

Printer redirection uses high-level redirection and doesn't require drivers to be installed on a dev box. The **Remote Desktop Easy Print** driver is used automatically on a dev box. The driver for the printer must be installed on the local device for redirection to work correctly.

For Microsoft Dev Box, you can configure your dev boxes using Microsoft Intune or Group Policy.

::: zone-end

This article provides information about the supported redirection methods and how to configure the redirection behavior for printers. To learn more about how redirection works, see [Redirection over Direct Stream](redirection-remote-desktop-protocol).

Tip

Universal Print is an alternative solution to redirecting printers from a local device to a remote session. For more information, see [Discover Universal Print](/en-us/universal-print/discover-universal-print) and to learn about using it with Azure Virtual Desktop, see [Printing on Azure Virtual Desktop using Universal Print](/en-us/universal-print/fundamentals/universal-print-avd).

## Prerequisites

Before you can configure printer redirection, you need:

::: zone pivot="azure-virtual-desktop"

- An existing host pool with session hosts.
- A Microsoft Entra ID account that is assigned the [Desktop Virtualization Host Pool Contributor](rbac#desktop-virtualization-host-pool-contributor) built-in role-based access control (RBAC) roles on the host pool as a minimum.

::: zone-end

::: zone pivot="windows-365"

- An existing Cloud PC.
- To use Windows 365 settings, access to the preview and permission to manage Remote Connection Experience policies. See [Redirections](/en-us/windows-365/enterprise/configure-redirections).

::: zone-end

::: zone pivot="dev-box"

- An existing dev box.

::: zone-end

- A printer available on the local device. You need to make sure local device has the printer driver is installed correctly. No driver is needed in the remote session as redirected printers use the **Remote Desktop Easy Print** driver.
- To configure Microsoft Intune, you need:

    - Microsoft Entra ID account that is assigned the [Policy and Profile manager](/en-us/mem/intune/fundamentals/role-based-access-control-reference#policy-and-profile-manager) built-in RBAC role.
    - A group containing the devices you want to configure.
- To configure Group Policy, you need:

    - A domain account that has permission to create or edit Group Policy objects.
    - A security group or organizational unit (OU) containing the devices you want to configure.
- You need to connect to a remote session from a supported app and platform. To view redirection support in Windows App and the Remote Desktop app, see [Compare Windows App features across platforms and devices](/en-us/windows-app/compare-platforms-features#redirection) and [Compare Remote Desktop app features across platforms and devices](/en-us/previous-versions/remote-desktop-client/compare-remote-desktop-clients#redirection).

## Printer redirection

::: zone pivot="azure-virtual-desktop"

Configuration of a session host using Microsoft Intune or Group Policy, or setting a DS property on a host pool governs the ability to redirect printers from a local device to a remote session, which is subject to a priority order.

The default configuration is:

- **Windows operating system**: Printer redirection isn't blocked.
- **Azure Virtual Desktop host pool DS properties**: Printer redirection is disabled from the local device to a remote session for newly created host pools.
- **Resultant default behavior**: Printer redirection is disabled from the local device to a remote session for newly created host pools.

Important

Take care when configuring redirection settings as the most restrictive setting is the resultant behavior. For example, if you disable printer redirection on a session host with Microsoft Intune or Group Policy, but enable it with the host pool DS property, redirection is disabled.

::: zone-end

::: zone pivot="windows-365"

Windows 365 settings and Cloud PC policies govern printer redirection from the local device to the remote session. You can configure a connection-level choice in a Remote Connection Experience policy and configure Cloud PC restrictions using the Microsoft Intune settings catalog or Group Policy.

The default configuration is:

- **Windows operating system**: Printer redirection isn't blocked.
- **Windows 365**: Printer redirection is disabled from the local device to a remote session for newly provisioned and reprovisioned Cloud PCs.
- **Resultant default behavior**: Printer redirection is disabled from the local device to a remote session for newly provisioned and reprovisioned Cloud PCs.

Important

Allowing printer redirection in Windows 365 settings doesn't override a Cloud PC or local-device policy that blocks it. If **Do not allow client printer redirection** is enabled on the Cloud PC, printer redirection remains blocked.

::: zone-end

::: zone pivot="dev-box"

Configuration of a dev box governs the ability to redirect printers from a local device to a remote session, and is set using Microsoft Intune or Group Policy.

The default configuration is:

- **Windows operating system**: Printer redirection isn't blocked.
- **Microsoft Dev Box**: All printers are redirected from the local device to a remote session and the default printer on the local device is the default printer in the remote session.
- **Resultant default behavior**: All printers are redirected from the local device to a remote session and the default printer on the local device is the default printer in the remote session.

::: zone-end

::: zone pivot="windows-365"

### Configure printer redirection using Windows 365 settings (preview)

Use the **Printer redirection** setting in a Remote Connection Experience policy to control whether locally available printers are redirected to the Cloud PC.

1. In the [Microsoft Intune admin center](https://go.microsoft.com/fwlink/?linkid=2109431), go to **Devices** &gt; **Cloud PC Settings**.
2. Create a **Remote Connection Experience** policy, or edit the settings of an existing policy. For the complete policy creation and assignment procedure, see [Remote Connection Experience](/en-us/windows-365/enterprise/remote-connection-experience#add-a-new-setting).
3. On **Configuration settings**, expand **Device redirections**. For **Printer redirection**, select an option:

    | Option | Behavior |
    | --- | --- |
    | **Printers on local computer are not available in remote session** | Block printer redirection. |
    | **Printers on local computer are available in remote session** | Allow redirection of printers available on the local device, subject to client support and other applicable restrictions. |
    | **Not configured (Default)** | Don't specify a printer redirection choice in this policy. This option isn't an explicit allow or block setting. |
4. Complete the policy configuration, assign it to the intended Cloud PC devices, and save it.
5. After the policy applies, disconnect and reconnect to the Cloud PC. Follow Test printer redirection to verify that redirected printers are available and can print. If you block redirection, verify that local printers aren't redirected.

This setting doesn't select individual printers. Keep the local printer drivers installed; normal high-level printer redirection uses **Remote Desktop Easy Print** in the Cloud PC. For authentication-context options, use the separate [context-based redirection](/en-us/windows-365/enterprise/context-based-redirections) guidance.

::: zone-end

::: zone pivot="azure-virtual-desktop"

### Configure printer redirection using host pool DS properties

The Azure Virtual Desktop host pool setting *printer redirection* controls whether to redirect printers from a local device to a remote session. The corresponding DS property is `redirectprinters:i:<value>`. For more information, see [Supported DS properties](rdp-properties#device-redirection).

To configure printer redirection using host pool DS properties:

1. Sign in to the [Azure portal](https://portal.azure.com/).
2. In the search bar, type *Azure Virtual Desktop* and select the matching service entry.
3. Select **Host pools**, then select the host pool you want to configure.
4. Select **RDP Properties**, then select **Device redirection**.

    [![A screenshot showing the host pool device redirection tab in the Azure portal.](media/redirection-remote-desktop-protocol/redirection-configuration-host-pool.png)](media/redirection-remote-desktop-protocol/redirection-configuration-host-pool.png#lightbox)
5. For **Printer redirection**, select the drop-down list, then select one of the following options:

    - **The printers on the local computer are not available in remote session** (*default*)
    - **The printers on the local computer are available in remote session**
    - **Not configured**
6. Select **Save**.

::: zone-end

::: zone pivot="azure-virtual-desktop"

### Configure printer redirection using Microsoft Intune or Group Policy

::: zone-end

::: zone pivot="windows-365,dev-box"

### Configure printer redirection using Microsoft Intune or Group Policy

::: zone-end

Select the relevant tab for your scenario.

# [Microsoft Intune](#tab/intune)
To allow or disable printer redirection using Microsoft Intune:

1. Sign in to the [Microsoft Intune admin center](https://endpoint.microsoft.com/).
2. [Create or edit a configuration profile](/en-us/mem/intune/configuration/administrative-templates-windows) for **Windows 10 and later** devices, with the **Settings catalog** profile type.
3. In the settings picker, browse to **Administrative templates** &gt; **Windows Components** &gt; **Remote Desktop Services** &gt; **Remote Desktop Session Host** &gt; **Printer Redirection**.

    [![A screenshot showing the printer redirection options in the Microsoft Intune portal.](media/redirection-remote-desktop-protocol/redirection-configuration-printers-intune.png)](media/redirection-remote-desktop-protocol/redirection-configuration-printers-intune.png#lightbox)
4. Check the box for **Do not allow client printer redirection**, then close the settings picker.
5. Expand the **Administrative templates** category, then toggle the switch for **Do not allow client printer redirection** to **Enabled** or **Disabled**, depending on your requirements:

    - To allow printer redirection, toggle the switch to **Disabled**.
    - To disable printer redirection, toggle the switch to **Enabled**.
6. Select **Next**.
7. *Optional*: On the **Scope tags** tab, select a scope tag to filter the profile. For more information about scope tags, see [Use role-based access control (RBAC) and scope tags for distributed IT](/en-us/mem/intune/fundamentals/scope-tags).
8. On the **Assignments** tab, select the group containing the computers providing a remote session you want to configure, then select **Next**.
9. On the **Review + create** tab, review the settings, then select **Create**.
10. Once the policy applies to the computers providing a remote session, restart them for the settings to take effect.

# [Group Policy](#tab/group-policy)
To allow or disable printer redirection using Group Policy:

1. Open the **Group Policy Management** console on a device you use to manage the Active Directory domain.
2. Create or edit a policy that targets the computers providing a remote session you want to configure.
3. Navigate to **Computer Configuration** &gt; **Policies** &gt; **Administrative Templates** &gt; **Windows Components** &gt; **Remote Desktop Services** &gt; **Remote Desktop Session Host** &gt; **Printer Redirection**.

    [![A screenshot showing the printer redirection options in the Group Policy editor.](media/redirection-remote-desktop-protocol/redirection-configuration-printers-group-policy.png)](media/redirection-remote-desktop-protocol/redirection-configuration-printers-group-policy.png#lightbox)
4. Double-click the policy setting **Do not allow client printer redirection** to open it.

    - To allow printer redirection, select **Disabled** or **Not configured**, then select **OK**.
    - To disable printer redirection, select **Enabled**, then select **OK**.
5. Ensure the policy is applied to the computers providing a remote session, then restart them for the settings to take effect.

---

::: zone pivot="azure-virtual-desktop"

## RAW print support

RAW print support helps improve compatibility for printers that use RAW text files instead of XPS for print jobs. Configure the host pool DS property `SmartRawPrinters:s:<value>` to control which redirected printers can use raw printing.

Note

Printer redirection must be enabled for RAW printing to work.

Use one of the following values:

- `*`: Enable RAW print support for all redirected printers.
- `<printer_driver_name_prefix>`: Enable RAW print support only for redirected printers whose driver name starts with the prefix you specify.

To determine the printer driver name prefix:

1. Connect the printer to a local Windows device.
2. Open **Device Manager**.
3. Expand **Printers**, then select your printer.
4. Press and hold (or right-click) the printer, then select **Properties**.
5. On the **General** tab, use the value shown in **Model** as the driver name prefix.

For more information about this DS property, see [Supported DS properties](rdp-properties#smartrawprinters).

::: zone-end

## Test printer redirection

Printer redirection uses high-level redirection; the printer is available locally and in the remote session concurrently, and requires the relevant driver installed locally. The driver for the printer doesn't need to be installed in the remote session as redirected printers use the **Remote Desktop Easy Print** driver.

To test printer redirection:

1. Make sure a printer is available on the local device that's functioning.
2. Connect to a remote session using Window App or the Remote Desktop app on a platform that supports printer redirection. For more information, see [Compare Windows App features across platforms and devices](/en-us/windows-app/compare-platforms-features#redirection) and [Compare Remote Desktop app features across platforms and devices](/en-us/previous-versions/remote-desktop-client/compare-remote-desktop-clients#redirection).
3. Check the printers available in the remote session. Here are some ways to check:

    1. Open **Printers & scanners** in the remote session from the start menu. Check the redirected printers appear in the list of printers. Redirected printers are identified where the name of the printer is appended with **(redirected *n*)**, where *n* is the user's session ID. The session ID is appended to make sure redirected printers are unique to the user's session.

        [![A screenshot showing the available printers and scanners in the remote session.](media/redirection-remote-desktop-protocol/redirection-printers.png)](media/redirection-remote-desktop-protocol/redirection-printers.png#lightbox)
    2. Open a PowerShell prompt in the remote session and run the following command:

        ```powershell
        Get-Printer | ? DriverName -eq "Remote Desktop Easy Print" | Sort-Object | FT -AutoSize
        ```

        The output is similar to the following example:

        ```output
        Name                                         ComputerName Type  DriverName                PortName Shared Published DeviceType
        ----                                         ------------ ----  ----------                -------- ------ --------- ----------
        HP Color LaserJet MFP M281fdw (redirected 2)              Local Remote Desktop Easy Print TS001    False  False     Print
        Microsoft Print to PDF (redirected 2)                     Local Remote Desktop Easy Print TS002    False  False     Print
        OneNote (Desktop) (redirected 2)                          Local Remote Desktop Easy Print TS003    False  False     Print
        ```
4. Open an application and print a test page to verify the printer is functioning correctly.

### Optional: Disable printer redirection on a local Windows device

You can disable printer redirection on a local Windows device to prevent printers from being redirected to a remote session. This method is useful if you want to enable printer redirection for most users, but disable it for specific Windows devices.

1. As an Administrator on a local Windows device, open the Registry Editor app from the start menu, or run `regedit.exe` from the command line.
2. Configure the following registry key and value. You don't need to restart the local device for the settings to take effect.

    - **Key**: `HKEY_LOCAL_MACHINE\Software\Microsoft\Terminal Server Client`
    - **Type**: `REG_DWORD`
    - **Value name**: `DisablePrinterRedirection`
    - **Value data**: `1`