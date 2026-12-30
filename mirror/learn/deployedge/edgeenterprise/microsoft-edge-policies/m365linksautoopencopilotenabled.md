---
title: Microsoft Edge Browser Policy Documentation M365LinksAutoOpenCopilotEnabled | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Automatically open Copilot side pane with contextual insights for links opened from Outlook'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/m365linksautoopencopilotenabled
platformId: 295d4386-57a0-6830-2d69-ec1d237a9a44
---

# Microsoft Edge Browser Policy Documentation M365LinksAutoOpenCopilotEnabled

## Automatically open Copilot side pane with contextual insights for links opened from Outlook

## Supported versions

- Windows: ≥ 148
- macOS: ≥ 148
- Android: Not supported
- iOS: Not supported

## Description

This policy controls whether Microsoft Edge automatically opens the Microsoft Copilot side pane when users open eligible web links from Outlook emails sent from the same tenant.

Starting in Microsoft Edge version 148, eligible links from Outlook emails sent from the same tenant can open with the Copilot side pane. Copilot can use the originating Outlook email as context to surface relevant insights and suggested next steps alongside the web content.

If you enable this policy or don't configure it, the Copilot side pane opens automatically when users open eligible links from Outlook emails sent from the same tenant.

If you disable this policy, the Copilot side pane doesn't open automatically for those links.

This policy is not yet supported. When support becomes available, eligible links from Outlook emails sent from the same tenant can open with the Copilot side pane.

## Supported features

- Can be mandatory: Yes
- Can be recommended: No
- Dynamic Policy Refresh: Yes
- Per Profile: Yes
- Applies to a profile that is signed in with a Microsoft account: No

## Data type

- Boolean

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: M365LinksAutoOpenCopilotEnabled
- GP name: Automatically open Copilot side pane with contextual insights for links opened from Outlook
- GP path (Mandatory): Administrative Templates/Microsoft Edge
- GP path (Recommended): N/A
- GP ADMX file name: MSEdge.admx

#### Example value

```
Enabled
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge
- Path (Recommended): N/A
- Value name: M365LinksAutoOpenCopilotEnabled
- Value type: REG\_DWORD

#### Example registry value

```
0x00000001
```

## Mac information and settings

- Preference Key name: M365LinksAutoOpenCopilotEnabled
- Example value:

```xml
<true/>
```