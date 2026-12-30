---
title: What is Windows 365 Flex? | Microsoft Learn
description: Learn about Windows 365 Flex.
canonicalUrl: https://learn.microsoft.com/en-us/windows-365/enterprise/introduction-windows-365-flex
platformId: 05d3b13a-6130-03f4-ebe8-d190fb86c32a
---

# What is Windows 365 Flex?

Windows 365 Flex is a version of [Windows 365](../overview) that helps organizations save costs by letting them provision a Cloud PC that can be used by multiple users with a single [license](windows-365-flex-license). Windows 365 Flex has two different modes: Dedicated mode and Shared mode. Windows 365 Flex licenses can be applied to either mode.

## Windows 365 Flex in Dedicated mode

A single license:

- Lets you provision up to three Cloud PCs that can be used nonconcurrently, each assigned to a single user.
- Provides one concurrent session.

Windows 365 Flex Dedicated mode is designed specifically for workers who need a dedicated Cloud PC but don't need 24/7 access. This system better supports organizations that are more elastic and distributed, working across various devices. Windows 365 Flex Cloud PCs in Dedicated mode can be helpful for users who are:

- On a rotation schedule.
- Working across time zones and regions.
- Part-time workers.
- Contingent staff.

For each Cloud PC size, your purchased Windows 365 Flex licenses determine the concurrency limit (the maximum number of user connections allowed at the same time). Licenses allocated to Shared-mode Cloud PCs aren't available for Dedicated mode. You can reserve concurrent sessions for a Dedicated group assignment through Concurrency management.

For example, if you purchase 10 licenses of the same size, all 10 are available for Dedicated mode, and you haven't reserved sessions for any assignments, you can provision up to 30 Dedicated Cloud PCs, with up to 10 connected users at a time. When a user signs out, another user sharing the same concurrency limit can connect. The [Concurrency buffer](concurrency-buffer) can temporarily allow additional connections.

For monitoring guidance, see [Monitor the concurrency buffer](concurrency-buffer#monitor-the-concurrency-buffer).

Note

Windows 365 Flex Cloud PCs in Dedicated mode automatically powers off after the user signs off from the Cloud PC, and is powered on when the user attempts to connect. It may take more time for the user to connect when the Cloud PC is being powered on. This connection time doesn't include executing logon scripts set by organizations. After the user signs off, the Cloud PC remains powered on for two hours. If the user attempts to reconnect while the Cloud PC is powered on, the connection time is the same as Windows 365 Enterprise Cloud PCs.

### Concurrency management

Reserve concurrent sessions for a group to keep those sessions available for its users instead of other groups. You can configure this when you [create assignments](create-provisioning-policy#create-assignments) in a Dedicated provisioning policy.

When a user connects, Windows 365 checks the capacity for that Cloud PC's assignment:

- **Assignments with reserved sessions:** Cloud PCs in the assignment share its reserved number of connections. They can't borrow unused connections from other assignments or the remaining unallocated concurrency limit.
- **Assignments without reserved sessions:** Cloud PCs in these Dedicated assignments all share the unallocated concurrency limit. This shared limit is based on purchased licenses of the same Cloud PC size, minus Dedicated reservations and Shared-mode allocations. These assignments can't use another assignment's reserved concurrency.

Reserving connections divides your purchased capacity; it doesn't change the entitlement to provision up to three Dedicated Cloud PCs per flex license.

For example, you purchase 100 Flex licenses of the same size and reserve 30 sessions for one Dedicated assignment, with no other reservations. Excluding the temporary [concurrency buffer](concurrency-buffer):

| Dedicated assignments | Concurrent sessions available |
| --- | --- |
| The assignment with 30 reserved sessions | 30 |
| All assignments without reserved sessions, combined | 70 |

If the reserved assignment uses only 10 connections, the other assignments are still limited to 70, not 90. Users might therefore be unable to connect even when another assignment has unused connections.

Licenses not yet used to provision Cloud PCs still contribute to the unallocated concurrent-connection capacity. Purchasing more licenses doesn't automatically change an assignment's existing reservation.

### Intelligent prestart

Windows 365 Flex Cloud PCs in Dedicated mode can predict when a user connects and prestart their Cloud PC before they sign in every day. This prediction improves startup times for such users' Cloud PCs. For instance, if a user connects to their Cloud PC every day at 9 AM, then the system recognizes that after a few days and will start up that user's Cloud PC around 30 minutes before 9 AM each day and keep it powered on for two hours waiting for the user to connect. Thus, when the user connects at 9 AM, their Cloud PC is already started and they can connect quickly. If the user connects outside their regular startup time, the user must wait for the Cloud PC to start up.

For the prediction to work appropriately, users must connect to their Cloud PCs for at least three days in the past 30 days. If the user doesn't have a pattern of connecting, then the prediction might not be accurate, and the prestart does not behave as expected.

Prestarted Cloud PCs don’t consume the license for session connection until the user connection is complete. If the user doesn’t connect within two hours, the Cloud PC automatically shuts down.

### Session state retention

Session State Retention enhances Intelligent prestart by preserving the session state of Flex dedicated Cloud PCs, allowing users to reconnect and resume their applications and work from where they left off.

#### How it works

When a user disconnects, an eligible Cloud PC hibernates after a set idle period instead of powering off. On the next connection, it resumes from the saved state with apps and windows intact. Cloud PCs that aren't hibernation-eligible continue to power off.

#### Considerations and limitations

- Cloud PCs with 2vCPU / 4GB Memory configurations are not eligible.
- Custom Images must be configured with Windows 11 25H2 or newer version. If using older versions of Windows [reupload your Custom Image to Windows 365](create-custom-image-languages).
- [Power Policies](/en-us/windows/client-management/mdm/policy-csp-power) must be removed from the Cloud PC. Use command `Powercfg /query SCHEME_CURRENT SUB_SLEEP HIBERNATEIDLE` and confirm Current AC Power Setting Index: is set to **0x0000000**.
- [Hiberfil.sys](/en-us/troubleshoot/windows-client/setup-upgrade-and-drivers/disable-and-re-enable-hibernation) must not be removed from Cloud PC. Hiberfil.sys is located in the root of Windows system drive, typically at `C:\hiberfil.sys`, but hidden as protected system file.
- Events, such as Windows Updates that require a reboot will cause the state to be not preserved.

Note

Session state retention is under active phased rollout and may not be available for all tenants. 

## Windows 365 Flex in Shared mode

A single license:

- Lets you provision one Cloud PC that can be shared nonconcurrently among a group of users.
- Provides one concurrent session.
- Is required for publishing Cloud Apps

Windows 365 Flex in Shared mode is designed for workers who need occasional or task-focused access to a Cloud PC, rather than their own dedicated Cloud PC. Common scenarios include:

- **Specialized tasks:** Workers use a small set of apps to complete specific activities.
- **Retail and customer-facing work:** Employees need brief access for tasks such as inventory management.
- **Shared desks and shift workstations:** Rotating employees take turns using the same workstation.
- **External workers:** Contractors, franchise workers, vendors, affiliates, and partners need access to work resources.

In Shared mode, you select a Cloud PC size and a **Cloud PC number** when you create the provisioning policy assignment. Each Cloud PC requires one Windows 365 Flex license and supports one connected user at a time. The assignment determines who can access the Cloud PCs provisioned through that policy.

The number of users who can connect at the same time depends on how many Cloud PCs are fully provisioned and available in a policy they have access to. Cloud PCs in another provisioning policy that the user doesn't have access to can't be used, even if they're idle.

For example, you provision five Shared-mode Cloud PCs through provisioning policy A and five through provisioning policy B. If all five Cloud PCs in policy A are in use, another user with access only to policy A must wait for one to become available—even if policy B has idle Cloud PCs.

Plan the number of provisioned Cloud PCs in each policy for peak usage. Buying more licenses alone doesn't make more Cloud PCs available: increase the configured **Cloud PC number** and allow provisioning to complete.

When a user signs out from the Cloud PC, all user data is deleted and the Cloud PC is released for another user to start using. Concurrency buffer does not apply to Windows 365 Flex Cloud PC in Shared mode.

With Windows 365 Flex Cloud PCs in Shared mode, you can also provide [Cloud Apps](cloud-apps) to users instead of the full Cloud PC desktop experience. Each connected user can access multiple Cloud Apps published to the same Cloud PC; opening additional apps doesn't count as additional concurrent user connections.

Note

Windows 365 Flex Cloud PCs in Dedicated mode are prioritized over Shared mode in the case where you already have provisioning policies created and later add licenses.

## Microsoft Purview Customer Key

Supported for Windows 365 Flex Cloud PCs in both **Dedicated** and **Shared** modes. Newly provisioned Cloud PCs are encrypted using Customer Key once the capability is enabled in Microsoft Purview.

Learn more about [Microsoft Purview Customer Key](purview-customer-key) support in Windows 365.

## Compare planning factors for dedicated and Shared modes

Use the following table to compare key planning factors for dedicated and Shared modes when sizing a Windows 365 Flex deployment.

| Planning factor | Dedicated mode | Shared mode |
| --- | --- | --- |
| License provisions | Up to three Cloud PCs, each dedicated to a specific user | One Cloud PC shared non-concurrently by a group of users |
| Cloud PCs per license | Up to 3 | 1 |
| Active (concurrent) sessions per license | 1 | 1 |
| User assignment | Each Cloud PC is assigned to a single user through a Microsoft Entra ID user group | Any user in the assigned Microsoft Entra ID user groups can use the shared Cloud PC. Up to 10 user groups can be assigned to a provisioning policy. The user groups can be added or updated as needed after the provisioning policy is created |
| Data persistence | User data persists between sessions | User data is deleted after each session. When UES (User Experience Sync) is enabled, user-specific app data and Windows settings are stored in the cloud. |
| Maximum active connections are limited by | The assignment's reserved concurrency, or the remaining concurrency for that Cloud PC size if no reservation is configured. | The number of fully provisioned Cloud PCs available through a policy the user has access to, with one connected user per Cloud PC. |
| Concurrency across provisioning policies | Assignments without reserved connections share the remaining capacity for that Cloud PC size; reserved connections aren't available to other assignments. | Users can't use idle Cloud PCs in another provisioning policy that they don't have access to. |

## Considerations when planning

- If the Microsoft Entra ID user group assigned to a Dedicated mode provisioning policy has more users than available Cloud PCs for the selected size, some users might not receive a Cloud PC.
- When a tenant has both Dedicated mode and Shared mode provisioning policies and additional licenses are added, Dedicated mode Cloud PCs are provisioned first.
- The concurrency buffer is available for Dedicated mode only. Shared mode does not include a concurrency buffer. GPU-enabled Cloud PCs are also excluded from the concurrency buffer.

## Features not yet supported Windows 365 Flex

The following features aren't yet supported for Windows 365 Flex.

- Resize a Cloud PC remote action
- Cross region disaster recovery

Windows 365 Flex in Shared mode is currently only available for Azure Global Cloud.

[Learn more](/en-us/windows-365/enterprise/requirements?tabs=enterprise%2Cent#supported-azure-regions-for-cloud-pc-provisioning) about which regions support provisioning Windows 365 Flex in Shared mode.