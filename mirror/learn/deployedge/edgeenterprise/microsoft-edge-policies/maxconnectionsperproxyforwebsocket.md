---
title: Microsoft Edge Browser Policy Documentation MaxConnectionsPerProxyForWebSocket | Microsoft Learn
description: 'Windows and Mac documentation for supported Microsoft Edge Browser policy: Maximum number of concurrent connections to the proxy server for WebSocket requests'
canonicalUrl: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies/maxconnectionsperproxyforwebsocket
platformId: 847aa692-7127-2fc5-248f-a79520222bd6
---

# Microsoft Edge Browser Policy Documentation MaxConnectionsPerProxyForWebSocket

## Maximum number of concurrent connections to the proxy server for WebSocket requests

## Supported versions

- Windows: ≥ 148
- macOS: ≥ 148
- Android: ≥ 148
- iOS: Not supported

## Description

Specifies the maximum number of simultaneous connections to a proxy server for WebSocket requests.

To configure limits for non-WebSocket requests, see the [MaxConnectionsPerProxy](maxconnectionsperproxy) policy.

If you don't configure this policy, the default value of 128 is used.

Some web applications maintain multiple concurrent connections, such as long-lived or hanging requests. Setting a value lower than the default can cause networking delays when many of these applications are open.

Some proxy servers can't handle a high number of concurrent connections per client. In these cases, reducing this value might improve reliability.

The supported range is 6 to 256:

- Values less than 6 are treated as 6.
- Values greater than 256 are treated as 256.

When the [AllowSocketPoolSizeRandomizationForProxies](allowsocketpoolsizerandomizationforproxies) policy is enabled, which is the default, the effective upper limit can be randomized up to 2x the value specified by this policy as a security mechanism.

We recommend modifying this value only if required by your proxy server configuration or network environment.

## Supported features

- Can be mandatory: Yes
- Can be recommended: No
- Dynamic Policy Refresh: No - Requires browser restart
- Per Profile: No
- Applies to a profile that is signed in with a Microsoft account: Yes

## Data type

- Integer

## Windows information and settings

### Group Policy (ADMX) info

- GP unique name: MaxConnectionsPerProxyForWebSocket
- GP name: Maximum number of concurrent connections to the proxy server for WebSocket requests
- GP path (Mandatory): Administrative Templates/Microsoft Edge
- GP path (Recommended): N/A
- GP ADMX file name: MSEdge.admx

#### Example value

```
32
```

### Registry settings

- Path (Mandatory): SOFTWARE\Policies\Microsoft\Edge
- Path (Recommended): N/A
- Value name: MaxConnectionsPerProxyForWebSocket
- Value type: REG\_DWORD

#### Example registry value

```
0x00000020
```

## Mac information and settings

- Preference Key name: MaxConnectionsPerProxyForWebSocket
- Example value:

```xml
<integer>32</integer>
```

## Android information and settings

- Preference Key name: MaxConnectionsPerProxyForWebSocket
- Example value:

```
32
```