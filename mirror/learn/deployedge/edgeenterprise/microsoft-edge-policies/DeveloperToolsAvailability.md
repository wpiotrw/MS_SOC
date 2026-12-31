---
title: Microsoft Edge Browser Policy Documentation DeveloperToolsAvailability | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Control where developer tools can be used'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/developertoolsavailability
platformId: da7a8ad2-e4d3-e406-b996-036fd56616fa
---

# Microsoft Edge Browser Policy Documentation DeveloperToolsAvailability

## Control where developer tools can be used

## Supported versions

- Windows: ≥ 77
- macOS: ≥ 77
- Android: ≥ 156
- iOS: ≥ 161

## Description

Controls whether users can access developer tools in Microsoft Edge.

This policy also applies to direct Chrome DevTools Protocol (CDP) connections (for example, connections that use --remote-debugging-port or --remote-debugging-pipe) and CDP connections through the chrome.debugger extension API. The [RemoteDebuggingAllowed](remotedebuggingallowed) policy controls whether users can use remote debugging. When remote debugging is allowed, this policy still controls which targets can be inspected.

If you set this policy to 'DeveloperToolsDisallowedForForceInstalledExtensions' (default), users can access developer tools and the JavaScript console, except in the context of extensions installed by enterprise policy.

If you set this policy to 'DeveloperToolsAllowed', users can access developer tools and the JavaScript console in all contexts, including extensions installed by enterprise policy.

If you set this policy to 'DeveloperToolsDisallowed', users cannot access developer tools or inspect website elements. Keyboard shortcuts, menu options, and context menu entries that open developer tools or the JavaScript console are disabled.

As of version 99, this policy also controls access to the 'View page source' feature. If you set this policy to 'DeveloperToolsDisallowed', users cannot view page source through keyboard shortcuts or the context menu. To fully block source viewing, add 'view-source:\*' to the [URLBlocklist](urlblocklist) policy.

As of version 119, this policy also controls whether developer mode for Isolated Web Apps can be enabled.

As of version 128, this policy does not control developer mode on the extensions page if the [ExtensionDeveloperModeSettings](extensiondevelopermodesettings) policy is configured.

The [DeveloperToolsAvailabilityAllowlist](developertoolsavailabilityallowlist) and [DeveloperToolsAvailabilityBlocklist](developertoolsavailabilityblocklist) policies take precedence over this policy. Developer tools availability is determined by the first applicable rule below:

1. If a URL matches a pattern in [DeveloperToolsAvailabilityAllowlist](developertoolsavailabilityallowlist), developer tools are allowed.
2. If the allowlist is configured and the blocklist is not, URLs not on the allowlist are blocked.
3. If a URL matches a pattern in [DeveloperToolsAvailabilityBlocklist](developertoolsavailabilityblocklist), developer tools are blocked.
4. Otherwise, if neither URL-list policy is configured, or if a URL matches neither list, this policy ([DeveloperToolsAvailability](developertoolsavailability)) applies as the fallback.

On Android, this policy controls inspection of targets through remote debugging. It does not enable on-device developer tools.

On iOS, this policy controls the Web Inspector setting in Site settings. If you set this policy to 'DeveloperToolsDisallowed' (2), Web Inspector is turned off and users can't inspect web pages from a connected computer. If you set this policy to 0 or 1 or leave it unconfigured, users can control the setting, which is off by default, unless another policy disables it. The URL allowlist and blocklist don't apply on iOS. Policy changes apply to new tabs; open tabs keep their current Web Inspector state until the tab is reopened or the browser restarts.

Policy options mapping:

- DeveloperToolsDisallowedForForceInstalledExtensions (0) = Block Edge DevTools on extensions installed by enterprise policy, allow in other contexts
- DeveloperToolsAllowed (1) = Allow using Edge DevTools
- DeveloperToolsDisallowed (2) = Don't allow using Edge DevTools

Use the preceding information when configuring this policy.

## Policy options mapping:

> 
> Use this information when configuring this policy.

- DeveloperToolsDisallowedForForceInstalledExtensions (0) = Block Edge DevTools on extensions installed by enterprise policy, allow in other contexts
- DeveloperToolsAllowed (1) = Allow using Edge DevTools
- DeveloperToolsDisallowed (2) = Don't allow using Edge DevTools

## Supported features

- Can be mandatory: Yes
- Can be recommended: No
- Dynamic Policy Refresh: Yes
- Per Profile: Yes
- Applies to a profile that is signed in with a Microsoft account: No

## Data type

- Integer

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: DeveloperToolsAvailability
- GP name: Control where developer tools can be used
- GP path (Mandatory): Administrative Templates/Microsoft Edge
- GP path (Recommended): N/A
- GP ADMX file name: MSEdge.admx

#### Example value

```
Don't allow using Edge DevTools
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge
- Path (Recommended): N/A
- Value name: DeveloperToolsAvailability
- Value type: REG\_DWORD

#### Example registry value

```
0x00000002
```

## Mac information and settings

- Preference Key name: DeveloperToolsAvailability
- Example value:

```xml
<integer>2</integer>
```

## Android information and settings

- Preference Key name: DeveloperToolsAvailability
- Example value:

```
2
```

## iOS information and settings

- Preference Key name: DeveloperToolsAvailability
- Example value:

```xml
<integer>2</integer>
```