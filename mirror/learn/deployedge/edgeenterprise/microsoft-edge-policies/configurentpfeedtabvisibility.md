---
title: Microsoft Edge Browser Policy Documentation ConfigureNTPFeedTabVisibility | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Configure whether the Discover or Work feed tabs are shown on the Copilot new tab page.'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/configurentpfeedtabvisibility
platformId: d0a1f299-7213-88de-8118-dcb8ce0e0d82
---

# Microsoft Edge Browser Policy Documentation ConfigureNTPFeedTabVisibility

## Configure whether the Discover or Work feed tabs are shown on the Copilot new tab page.

## Supported versions

- Windows: ≥ 148
- macOS: ≥ 148
- Android: Not supported
- iOS: Not supported

## Description

This policy configures whether the Discover or Work feed tabs are shown on the Copilot new tab page. By default, both Work and Discover tabs are enabled.

If you set this policy to 'EnableBothWorkDiscover' (0) or don't configure this policy, Microsoft Edge shows both the Work and Discover feed tabs on the Copilot new tab page.

If you set this policy to 'EnableOnlyWork' (1), Microsoft Edge shows only the Work feed tab on the Copilot new tab page.

If you set this policy to 'EnableOnlyDiscover' (2), Microsoft Edge shows only the Discover feed tab on the Copilot new tab page.

Policy options mapping:

- EnableBothWorkDiscover (0) = Enable both Work and Discover tabs
- EnableOnlyWork (1) = Enable only Work tab
- EnableOnlyDiscover (2) = Enable only Discover tab

Use the preceding information when configuring this policy.

## Policy options mapping:

> 
> Use this information when configuring this policy.

- EnableBothWorkDiscover (0) = Enable both Work and Discover tabs
- EnableOnlyWork (1) = Enable only Work tab
- EnableOnlyDiscover (2) = Enable only Discover tab

## Supported features

- Can be mandatory: Yes
- Can be recommended: No
- Dynamic Policy Refresh: No - Requires browser restart
- Per Profile: Yes
- Applies to a profile that is signed in with a Microsoft account: No

## Data type

- Integer

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: ConfigureNTPFeedTabVisibility
- GP name: Configure whether the Discover or Work feed tabs are shown on the Copilot new tab page.
- GP path (Mandatory): Administrative Templates/Microsoft Edge/Startup, home page and new tab page
- GP path (Recommended): N/A
- GP ADMX file name: MSEdge.admx

#### Example value

```
Enable both Work and Discover tabs
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge
- Path (Recommended): N/A
- Value name: ConfigureNTPFeedTabVisibility
- Value type: REG\_DWORD

#### Example registry value

```
0x00000000
```

## Mac information and settings

- Preference Key name: ConfigureNTPFeedTabVisibility
- Example value:

```xml
<integer>0</integer>
```