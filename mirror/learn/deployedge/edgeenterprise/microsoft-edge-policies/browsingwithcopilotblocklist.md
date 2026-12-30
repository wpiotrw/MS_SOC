---
title: Microsoft Edge Browser Policy Documentation BrowsingWithCopilotBlockList | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Browsing with Copilot Blocked URLs (obsolete)'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/browsingwithcopilotblocklist
platformId: 2c8e1feb-9609-e09d-8beb-5de024c005e7
---

# Microsoft Edge Browser Policy Documentation BrowsingWithCopilotBlockList

## Browsing with Copilot Blocked URLs (obsolete)

> 
> OBSOLETE: This policy is obsolete and doesn't work after Microsoft Edge version 157.

## Supported versions

- Windows: 148-157
- macOS: 148-157
- Android: Not supported
- iOS: Not supported

## Description

This policy is obsolete and has no effect starting with Microsoft Edge version 158.

Use the [CopilotBrowserUseBlockList](copilotbrowseruseblocklist) policy to control the URLs where Copilot browser use is blocked.

## Supported features

- Can be mandatory: Yes
- Can be recommended: No
- Dynamic Policy Refresh: Yes
- Per Profile: Yes
- Applies to a profile that is signed in with a Microsoft account: No

## Data type

- List of strings

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: BrowsingWithCopilotBlockList
- GP name: Browsing with Copilot Blocked URLs (obsolete)
- GP path (Mandatory): Administrative Templates/Microsoft Edge
- GP path (Recommended): N/A
- GP ADMX file name: MSEdge.admx

#### Example value

```
https://www.contoso.com
```

```
[*.]contoso.edu
```

```
contoso.net
```

```
login.contoso.us
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotBlockList
- Path (Recommended): N/A
- Value name: 1, 2, 3, ...
- Value type: List of REG\_SZ

#### Example registry value

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotBlockList\1 =

```
https://www.contoso.com
```

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotBlockList\2 =

```
[*.]contoso.edu
```

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotBlockList\3 =

```
contoso.net
```

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotBlockList\4 =

```
login.contoso.us
```

## Mac information and settings

- Preference Key name: BrowsingWithCopilotBlockList
- Example value:

```xml
<array>
  <string>https://www.contoso.com</string>
  <string>[*.]contoso.edu</string>
  <string>contoso.net</string>
  <string>login.contoso.us</string>
</array>
```