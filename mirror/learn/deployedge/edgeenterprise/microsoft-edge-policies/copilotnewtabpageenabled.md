---
title: Microsoft Edge Browser Policy Documentation CopilotNewTabPageEnabled | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Enable the Copilot new tab page'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/copilotnewtabpageenabled
platformId: d7e345a1-48df-64b5-084c-18e64d8d080b
---

# Microsoft Edge Browser Policy Documentation CopilotNewTabPageEnabled

## Enable the Copilot new tab page

## Supported versions

- Windows: ≥ 148
- macOS: ≥ 148
- Android: ≥ 148
- iOS: ≥ 148

## Description

This policy configures the availability of the Copilot new tab page in Microsoft Edge for Business.

The Copilot new tab page combines search and chat into a single input box and includes personalized cards that provide quick access to relevant files, calendar events, and suggested Copilot prompts. Users who do not have a Microsoft 365 Copilot license might experience limited relevance in Copilot prompt card content.

Most policies that customize the New Tab Page are supported on the Copilot new tab page. For a complete list of supported and unsupported policies, see https://go.microsoft.com/fwlink/?linkid=2330462.

This policy applies only to Microsoft Entra ID profiles and controls the Copilot new tab page experience in Microsoft Edge for Business. This policy does not apply to the Copilot new tab page on MSA profiles.

If you enable this policy, the Copilot new tab page is turned on.

If you disable or don't configure this policy, the Copilot new tab page is turned off. When the policy is not configured, users can turn it on via user settings.

## Supported features

- Can be mandatory: Yes
- Can be recommended: Yes
- Dynamic Policy Refresh: Yes
- Per Profile: Yes
- Applies to a profile that is signed in with a Microsoft account: No

## Data type

- Boolean

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: CopilotNewTabPageEnabled
- GP name: Enable the Copilot new tab page
- GP path (Mandatory): Administrative Templates/Microsoft Edge
- GP path (Recommended): Administrative Templates/Microsoft Edge - Default Settings (users can override)
- GP ADMX file name: MSEdge.admx

#### Example value

```
Enabled
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge
- Path (Recommended): SOFTWARE\Policies\Microsoft\Edge\Recommended
- Value name: CopilotNewTabPageEnabled
- Value type: REG\_DWORD

#### Example registry value

```
0x00000001
```

## Mac information and settings

- Preference Key name: CopilotNewTabPageEnabled
- Example value:

```xml
<true/>
```

## Android information and settings

- Preference Key name: CopilotNewTabPageEnabled
- Example value:

```
true
```

## iOS information and settings

- Preference Key name: CopilotNewTabPageEnabled
- Example value:

```xml
<true/>
```