---
title: Microsoft Edge Browser Policy Documentation SetNTPDefaultFeedTab | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Set the default Copilot new tab page feed tab to Work or Discover'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/setntpdefaultfeedtab
platformId: ff1f0491-fa5a-0b91-54e7-c2bfdb38c43d
---

# Microsoft Edge Browser Policy Documentation SetNTPDefaultFeedTab

## Set the default Copilot new tab page feed tab to Work or Discover

## Supported versions

- Windows: ≥ 148
- macOS: ≥ 148
- Android: Not supported
- iOS: Not supported

## Description

This policy sets the default feed tab on the Copilot new tab page to Work or Discover.

If you set this policy to 'Work' (0) or don't configure this policy, Microsoft Edge sets the default feed tab to Work.

If you set this policy to 'Discover' (1), Microsoft Edge sets the default feed tab to Discover.

This policy only takes effect when [ConfigureNTPFeedTabVisibility](configurentpfeedtabvisibility) is set to 'EnableBothWorkDiscover' (0) or isn't configured. If only one feed tab is visible, this policy has no effect.

Policy options mapping:

- NTPDefaultFeedTabWork (0) = Work
- NTPDefaultFeedTabDiscover (1) = Discover

Use the preceding information when configuring this policy.

## Policy options mapping:

> 
> Use this information when configuring this policy.

- NTPDefaultFeedTabWork (0) = Work
- NTPDefaultFeedTabDiscover (1) = Discover

## Supported features

- Can be mandatory: Yes
- Can be recommended: Yes
- Dynamic Policy Refresh: No - Requires browser restart
- Per Profile: Yes
- Applies to a profile that is signed in with a Microsoft account: No

## Data type

- Integer

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: SetNTPDefaultFeedTab
- GP name: Set the default Copilot new tab page feed tab to Work or Discover
- GP path (Mandatory): Administrative Templates/Microsoft Edge/Startup, home page and new tab page
- GP path (Recommended): Administrative Templates/Microsoft Edge - Default Settings (users can override)/Startup, home page and new tab page
- GP ADMX file name: MSEdge.admx

#### Example value

```
Work
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge
- Path (Recommended): SOFTWARE\Policies\Microsoft\Edge\Recommended
- Value name: SetNTPDefaultFeedTab
- Value type: REG\_DWORD

#### Example registry value

```
0x00000000
```

## Mac information and settings

- Preference Key name: SetNTPDefaultFeedTab
- Example value:

```xml
<integer>0</integer>
```