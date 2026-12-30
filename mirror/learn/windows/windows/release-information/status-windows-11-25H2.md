---
title: Windows 11, version 25H2 known issues and notifications | Microsoft Learn
description: View announcements and review known issues and fixes for Windows 11, version 25H2
canonicalUrl: https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-25h2
platformId: a266b635-a4c6-9c45-d46b-83459037ab56
---

# Windows 11, version 25H2 known issues and notifications

Find information on known issues and the status of the Windows 11, version 25H2 rollout. For immediate help with Windows update issues, [click here](ms-contact-support://smc-to-emerald/knownissues/) if you are using a Windows device to open the Get Help app or go to [support.microsoft.com](https://support.microsoft.com/). Follow [@WindowsUpdate](https://twitter.com/windowsupdate) on X for Windows release health updates. If you are an IT administrator and want to programmatically get information from this page, use the [Windows Updates API in Microsoft Graph](/en-us/graph/api/resources/windowsupdates-product?view=graph-rest-beta).

**Current status as of October 28, 2026** 

[Windows 11, version 26H2](https://aka.ms/how-to-get-26H2) is now available for all eligible devices. We recommend updating to version 26H2 to stay up to date, secure, and productive. 

You can check for the update by going to **Settings** &gt; **Windows Update** and selecting [**Check for Windows updates**](https://support.microsoft.com/windows/deployment/updates-lifecycle/install-windows-updates). If Windows 11, version 26H2 is available for your device, select **Download & install**. If you want updates to be installed as soon as they’re available, turn on [**Get the latest updates as soon as they’re available**](https://support.microsoft.com/windows/get-windows-updates-as-soon-as-they-re-available-for-your-device-cad7b32b-001e-435b-9110-f18309b54168).

For more details on how to install Windows 11, version 26H2, [watch this video](https://aka.ms/video/W11/how-to-get-26H2).

- ![device desktop download blue](/en-us/office/media/icons/device-desktop-download-blue.png)

[How to get the Windows 11 2026 Update](https://aka.ms/how-to-get-26H2)
- ![whats new megaphone blue](/en-us/office/media/icons/whats-new-megaphone-blue.png)

[An IT pro’s guide to Windows 11, version 26H2](https://aka.ms/26H2-for-IT-pros)

[See all messages >](/en-us/windows/release-information/windows-message-center)

## Known issues

See open issues, content updated in the last 30 days, and information on [safeguard holds](https://support.microsoft.com/topic/kb5006965-how-to-check-information-about-safeguard-holds-affecting-your-device-265cf311-6c98-4413-956b-75b3044dfde9). To find a specific issue, use the search function on your browser (CTRL + F for Microsoft Edge).

| Summary | Originating update | Status | Last updated |
| --- | --- | --- | --- |
| **December 2026 security update might fail with error 0x800f081f**Devices encountering this error will initiate an automatic repair, allowing updates to install successfully. | OS Build 26200.10248[KB5135566](https://support.microsoft.com/help/5135566)2026-12-08 | Mitigated | 2026-12-18 15:24 PT |
| **Bluetooth hands-free calling might fail after installing Windows updates**Bluetooth pairing succeeds, but hands-free audio endpoints might be missing or unavailable | OS Build 26200.10248[KB5135566](https://support.microsoft.com/help/5135566)2026-12-08 | Resolved[KB5143899](https://support.microsoft.com/help/5143899) | 2026-12-11 16:47 PT |
| **Windows might not start on devices with old versions of the PxHlpa64.sys driver**Affected devices might restart repeatedly or open the Windows recovery screen. | OS Build 26200.9818[KB5127936](https://support.microsoft.com/help/5127936)2026-10-28 | Resolved[KB5135566](https://support.microsoft.com/help/5135566) | 2026-12-08 14:33 PT |
| **SQL Server linked server connections might remain open**Connections to external databases such as Oracle and PostgreSQL can accumulate over time | OS Build 26200.9711[KB5127648](https://support.microsoft.com/help/5127648)2026-10-13 | Resolved[KB5135566](https://support.microsoft.com/help/5135566) | 2026-12-08 10:16 PT |
| **Task Manager might display incorrect CPU speed after Windows updates**The displayed CPU speed might remain at the processor's base frequency instead of reflecting its actual operating speed. | OS Build 26200.10075[KB5132057](https://support.microsoft.com/help/5132057)2026-11-19 | Confirmed | 2026-12-11 18:10 PT |

## Issue details

### December 2026

#### December 2026 security update might fail with error 0x800f081f

| **Status** | **Originating update** | **History** |
| --- | --- | --- |
 Mitigated | OS Build 26200.10248[KB5135566](https://support.microsoft.com/help/5135566)2026-12-08 | Last updated: 2026-12-18, 15:24 PTOpened: 2026-12-11, 17:35 PT |

Some Windows devices might repeatedly fail to install the December 2026 security update ([KB5135566](https://support.microsoft.com/help/5135566)) and later updates. Affected devices might successfully download the December update but encounter error 0x800f081f during installation. In some cases, installation might progress to 99% before failing. These devices had previously successfully installed the October 2026 preview update ([KB5127936](https://support.microsoft.com/help/5127936)).

**Workaround:** Devices that encounter this issue now initiate an automatic repair through Windows Update, allowing updates to be installed successfully.

If your device is not repaired automatically, you can use a built-in Windows Update recovery option to repair Windows without removing your apps, personal files, or settings. Windows will download and apply a repair update for your current version*.* To do this, select **Start** &gt; **Settings** &gt; **System** &gt; **Recovery**. Under **Fix problems using Windows Update**, select **Reinstall now.**

If this option is not available, see [Fix issues by reinstalling the current version of Windows](https://support.microsoft.com/windows/deployment/install-upgrade/fix-issues-by-reinstalling-the-current-version-of-windows) for more details.

**Next steps**: Microsoft plans to resolve the problem that is triggering the installation error in a future Windows update. More information will be provided when it becomes available.

**Affected platforms:**

- ​Client: Windows 11, version 26H2; Windows 11, version 25H2; Windows 11, version 24H2
- ​Server: None

Back to top

#### Bluetooth hands-free calling might fail after installing Windows updates

| **Status** | **Originating update** | **History** |
| --- | --- | --- |
 Resolved [KB5143899](https://support.microsoft.com/help/5143899) | OS Build 26200.10248[KB5135566](https://support.microsoft.com/help/5135566)2026-12-08 | Resolved: 2026-12-11, 14:00 PTOpened: 2026-12-09, 21:20 PT |

After installing the December 2026 Windows security update ([KB5135566](https://support.microsoft.com/help/5135566)), some Windows devices might experience issues with Bluetooth Hands-Free Profile (HFP) functionality, preventing users from making or receiving calls through applications that rely on Bluetooth hands-free connectivity. Affected devices might successfully pair and connect to Bluetooth phones, but hands-free calling functionality might remain unavailable. Bluetooth audio devices like speakers and headphones are not impacted.

This issue affects applications that rely on Bluetooth hands-free calling, including Microsoft Phone Link. When using Phone Link with Android phones or iPhones, users might encounter an error message similar to "We couldn't connect to your mobile device" in the Calls tab, or find that the dial pad is unavailable. Other Phone Link features, such as messaging and notifications, are expected to function normally.

**Resolution**: This issue was resolved by Windows updates released December 11, 2026 ([KB5143899](https://support.microsoft.com/help/5143899)), and later. We recommend you install the latest security update for your device as it contains important improvements and issue resolutions, including this one. 

If you install an update released December 11, 2026 or later, you do not need to use a workaround for this issue. If you are using an update released before this date, and have this issue, a temporary mitigation is available for IT administrators. To apply this mitigation in your organization, please contact [Microsoft Support for business](https://support.serviceshub.microsoft.com/supportforbusiness/onboarding).

**Affected platforms:**

- ​Client: Windows 11, version 26H2; Windows 11, version 26H1; Windows 11, version 25H2; Windows 11, version 24H2
- ​Server: None

Back to top

#### Windows might not start on devices with old versions of the PxHlpa64.sys driver

| **Status** | **Originating update** | **History** |
| --- | --- | --- |
 Resolved [KB5135566](https://support.microsoft.com/help/5135566) | OS Build 26200.9818[KB5127936](https://support.microsoft.com/help/5127936)2026-10-28 | Resolved: 2026-12-08, 10:00 PTOpened: 2026-12-02, 19:09 PT |

After installing Windows updates released on or after October 28, 2026 ([KB5127936](https://support.microsoft.com/help/5127936)) and restarting the device, some Windows devices with Adobe Photoshop Elements 9 or older versions of Roxio or Corel disc-burning software might not start. Affected devices might restart repeatedly, stop responding at the Windows logo, or open Automatic Repair or the Windows recovery screen.

This issue occurs on devices with version 3.1.16 or earlier of the PxHlpa64.sys driver. This driver is installed by Adobe Photoshop Elements 9 and older versions of Roxio, Corel, or Sonic disc-burning software. When virtualization-based security (VBS) is enabled, Windows cannot load the affected driver during startup. Driver version 3.1.17 and later versions are not affected.

Before installing Windows updates released on or after October 28, 2026 ([KB5127936](https://support.microsoft.com/help/5127936)), check the version of PxHlpa64.sys in **C:\Windows\System32\drivers**. To see the version, right-click the file, select **Properties**, and then select the **Details** tab. If the driver version is 3.1.16 or earlier, install the latest version of the driver. Updating the associated software to the latest version should install a compatible driver version. If you no longer use the software that installed the driver, uninstall the software from **Settings &gt; Apps &gt; Installed apps**, and then restart the device. 

After updating or removing the driver, go to **Settings &gt; Windows Update**, select **Check for updates**, and install the available updates. 

**Resolution:**

This issue is resolved in the December 2026 Windows security update ([KB5135566](https://support.microsoft.com/help/5135566)), and later updates, which prevent additional devices from experiencing this problem.

Devices that experienced this issue and are unable to start Windows can be recovered by installing the[Quick machine recovery](https://support.microsoft.com/windows/experience/backup-recovery/quick-machine-recovery-in-windows) update, [KB5143112](https://support.microsoft.com/help/5143112).

After Windows fails to start correctly multiple times, it should automatically start into the [Windows Recovery Environment](https://support.microsoft.com/windows/experience/backup-recovery/windows-recovery-environment). If your device has been configured to receive Quick machine recovery updates, the update will be downloaded and installed automatically once it enters the Windows Recovery Environment and connects to the Internet, recovering your device.

If Quick machine recovery has not been enabled on your device, you can manually enter the Quick machine recovery mode from within the Windows Recovery Environment by selecting **Troubleshoot** &gt; **Advanced options** &gt; **Quick machine recovery,** where it will then search for and install the update, recovering your device.For additional guidance, see [Quick Machine Recovery in Windows](https://support.microsoft.com/windows/experience/backup-recovery/quick-machine-recovery-in-windows).

**Note**: If you’ve encrypted your device, you might need to enter your [BitLocker recovery key](https://support.microsoft.com/topic/fd2b3501-a4b9-61e9-f5e6-2a545ad77b3e) when entering the Windows Recovery Environment.

**Affected platforms:**

- ​Client: Windows 11, version 26H2; Windows 11, version 26H1; Windows 11, version 25H2; Windows 11, version 24H2
- ​Server: None

Back to top

#### SQL Server linked server connections might remain open

| **Status** | **Originating update** | **History** |
| --- | --- | --- |
 Resolved [KB5135566](https://support.microsoft.com/help/5135566) | OS Build 26200.9711[KB5127648](https://support.microsoft.com/help/5127648)2026-10-13 | Resolved: 2026-12-08, 10:00 PTOpened: 2026-12-04, 19:36 PT |

After Windows updates released October 13, 2026 ([KB5127648](https://support.microsoft.com/help/5127648)), and later are installed on server devices, connections created by SQL Server linked server queries might remain open after the queries complete. As additional queries are performed, connections to external databases can accumulate instead of closing as expected. This can slow or degrade server performance after prolonged run time.

This issue affects SQL Server linked server queries that use OLE DB providers to connect to external databases. Oracle and PostgreSQL connections are among those known to be affected. In affected environments, administrators might observe an increasing number of open connections to external databases, even when the associated SQL Server linked server queries are no longer running.

If idle connections can be identified, it is possible to manually close them in order to temporarily relieve server load. It is also possible to temporarily restore system stability by restarting the SQL service. However, these steps can also interrupt active queries or transactions, and the problem can resurface again after sufficient operation time.

**Resolution**: This issue was resolved by Windows updates released December 8, 2026 ([KB5135566](https://support.microsoft.com/help/5135566)), and later. We recommend you install the latest security update for your device as it contains important improvements and issue resolutions, including this one. 

If you install an update released December 8, 2026 ([KB5135566](https://support.microsoft.com/help/5135566)), or later, you do not need to use a workaround for this issue. If you are using an update released before this date, and have this issue, a mitigation is available for affected enterprise devices. To apply this mitigation in your organization, contact [Microsoft Support for business](https://support.microsoft.com/contactus).

**Affected platforms:**

- ​Client: Windows 11, version 26H2; Windows 11, version 26H1; Windows 11, version 25H2; Windows 11, version 24H2; Windows 11, version 23H2; Windows 10, version 1809; Windows 10 Enterprise LTSC 2019
- ​Server: Windows Server 2025; Windows Server 2022; Windows Server, version 1809; Windows Server 2016; Windows Server 2012 R2; Windows Server 2012

Back to top

#### Task Manager might display incorrect CPU speed after Windows updates

| **Status** | **Originating update** | **History** |
| --- | --- | --- |
 Confirmed | OS Build 26200.10075[KB5132057](https://support.microsoft.com/help/5132057)2026-11-19 | Last updated: 2026-12-11, 18:10 PTOpened: 2026-12-11, 17:53 PT |

After installing the November 2026 non-security preview update ([KB5132057](https://support.microsoft.com/help/5132057)) and later updates, some Windows devices might display an incorrect CPU speed in Task Manager.

Affected devices might show the CPU speed remaining at its base frequency or displaying a fixed low value instead of reflecting normal changes in processor frequency. Other system monitoring tools might continue to report CPU frequency changes correctly.

Please note this issue is strictly with the Task Manager reading and reporting of processor speed. It does not affect actual device or CPU performance. 

**Next steps**: Microsoft is working on a resolution for this issue, which is planned for a future Windows update. Additional information will be shared as soon as it becomes available.

Affected platforms:

- ​Client: Windows 11, version 26H2; Windows 11, version 26H1; Windows 11, version 25H2; Windows 11, version 24H2
- ​Server: None

Back to top

## Report a problem with Windows updates

To report an issue to Microsoft at any time, use the [Feedback Hub](feedback-hub:) app. To learn more, see [Send feedback to Microsoft with the Feedback Hub app](https://support.microsoft.com/windows/send-feedback-to-microsoft-with-the-feedback-hub-app-f59187f8-8739-22d6-ba93-f66612949332). 

## Need help with Windows updates?

Search, browse, or ask a question on the [Microsoft Support Community](https://answers.microsoft.com/). If you are an IT pro supporting an organization, visit Windows release health on the [Microsoft 365 admin center](/en-us/windows/deployment/update/check-release-health) for additional details. 

For direct help with your home PC, use the Get Help app in Windows or contact [Microsoft Support](https://support.microsoft.com/). Organizations can request immediate support through [Support for business](https://support.serviceshub.microsoft.com/supportforbusiness/onboarding). 

## View this site in your language

This site is available in [11 languages](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/windows-release-health-now-localized-in-10-languages/ba-p/2530167): English, Chinese Traditional, Chinese Simplified, French (France), German, Italian, Japanese, Korean, Portuguese (Brazil), Russian, and Spanish (Spain). All text will appear in English if your browser default language is not one of the 11 supported languages. To manually change the display language, scroll down to the bottom of this page, click on the current language displayed on the bottom left of the page, and select one of the 11 supported languages from the list.