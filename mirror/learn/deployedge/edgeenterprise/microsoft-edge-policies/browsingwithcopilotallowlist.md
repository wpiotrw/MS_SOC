---
title: Microsoft Edge Browser Policy Documentation BrowsingWithCopilotAllowList | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Browsing with Copilot Allowed URLs (obsolete)'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/browsingwithcopilotallowlist
platformId: dc7b8ca2-1eac-ca46-5399-e0a8d9795e6b
---

# Microsoft Edge Browser Policy Documentation BrowsingWithCopilotAllowList

## Browsing with Copilot Allowed URLs (obsolete)

> 
> OBSOLETE: This policy is obsolete and doesn't work after Microsoft Edge version 157.

## Supported versions

- Windows: 148-157
- macOS: 148-157
- Android: Not supported
- iOS: Not supported

## Description

This policy is obsolete and has no effect starting with Microsoft Edge version 158.

Use the [CopilotBrowserUseAllowList](copilotbrowseruseallowlist) policy to control the URLs where Copilot browser use is allowed.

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

- GP unique name: BrowsingWithCopilotAllowList
- GP name: Browsing with Copilot Allowed URLs (obsolete)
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

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotAllowList
- Path (Recommended): N/A
- Value name: 1, 2, 3, ...
- Value type: List of REG\_SZ

#### Example registry value

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotAllowList\1 =

```
https://www.contoso.com
```

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotAllowList\2 =

```
[*.]contoso.edu
```

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotAllowList\3 =

```
contoso.net
```

SOFTWARE\Policies\Microsoft\Edge\BrowsingWithCopilotAllowList\4 =

```
login.contoso.us
```

## Mac information and settings

- Preference Key name: BrowsingWithCopilotAllowList
- Example value:

```xml
<array>
  <string>https://www.contoso.com</string>
  <string>[*.]contoso.edu</string>
  <string>contoso.net</string>
  <string>login.contoso.us</string>
</array>
```