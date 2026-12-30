---
title: Microsoft Edge Browser Policy Documentation MAMWithDeviceDLPEnabled | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Allow MAM enrollment when managed device has Purview DLP policy configured'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/mamwithdevicedlpenabled
platformId: cfb0ce7c-2d8b-9286-dbbe-f095ccaa096f
---

# Microsoft Edge Browser Policy Documentation MAMWithDeviceDLPEnabled

## Allow MAM enrollment when managed device has Purview DLP policy configured

## Supported versions

- Windows: ≥ 147
- macOS: Not supported
- Android: Not supported
- iOS: Not supported

## Description

Controls whether Microsoft Edge allows Mobile Application Management (MAM) enrollment on managed devices when Microsoft Purview Data Loss Prevention (DLP) is configured.

If you enable this policy, MAM enrollment is allowed even when Purview DLP is detected on the device.

If you disable or don't configure this policy, MAM enrollment is blocked when Purview DLP is detected on the device.

## Supported features

- Can be mandatory: Yes
- Can be recommended: No
- Dynamic Policy Refresh: No - Requires browser restart
- Per Profile: No
- Applies to a profile that is signed in with a Microsoft account: Yes

## Data type

- Boolean

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: MAMWithDeviceDLPEnabled
- GP name: Allow MAM enrollment when managed device has Purview DLP policy configured
- GP path (Mandatory): Administrative Templates/Microsoft Edge/Manageability
- GP path (Recommended): N/A
- GP ADMX file name: MSEdge.admx

#### Example value

```
Disabled
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge
- Path (Recommended): N/A
- Value name: MAMWithDeviceDLPEnabled
- Value type: REG\_DWORD

#### Example registry value

```
0x00000000
```