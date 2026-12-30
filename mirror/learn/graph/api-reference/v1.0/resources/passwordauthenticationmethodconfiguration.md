---
title: passwordAuthenticationMethodConfiguration resource type - Microsoft Graph beta | Microsoft Learn
description: Represents tenant-wide settings for password authentication, including whether users registered only for passwordless methods can change their password through My Sign-ins.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/passwordauthenticationmethodconfiguration?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: bc312920-a60e-7b42-a142-5b90e1f4e830
---

# passwordAuthenticationMethodConfiguration resource type - Microsoft Graph beta

Namespace: microsoft.graph

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Represents tenant-wide settings for password authentication in the [authentication methods policy](authenticationmethodspolicy).

Inherits from [authenticationMethodConfiguration](authenticationmethodconfiguration).

Use the **allowPasswordChangeAfterSecureSignIn** property to allow users who are registered only for passwordless authentication methods to change their password through the **My Sign-ins** portal. This setting applies tenant-wide, without group-level or password-profile-level targeting.

Support for properties on this resource varies by tenant type.

| Property | Workforce tenant | External tenant |
| --- | --- | --- |
| **allowPasswordChangeAfterSecureSignIn** | Supported | Not supported |

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [Get](../passwordauthenticationmethodconfiguration-get) | [passwordAuthenticationMethodConfiguration](passwordauthenticationmethodconfiguration) | Read the properties of the password authentication method configuration. |
| [Update](../passwordauthenticationmethodconfiguration-update) | None | Update the password authentication method configuration. |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| allowPasswordChangeAfterSecureSignIn | Boolean | Whether users who are registered only for passwordless authentication methods can change their password through the My Sign-ins portal. The default value is `false`. Not nullable. Applies tenant-wide, without group-level or password-profile-level targeting. Supported in workforce tenants only. |
| excludeTargets | [excludeTarget](excludetarget) collection | Groups of users that are excluded from a policy. Inherited from [authenticationMethodConfiguration](authenticationmethodconfiguration). Doesn't provide targeting for **allowPasswordChangeAfterSecureSignIn**. |
| id | String | The policy name. The value for this configuration is `Password`. Inherited from [authenticationMethodConfiguration](authenticationmethodconfiguration). Read-only. |
| state | authenticationMethodState | The state of the policy. The possible values are: `enabled`, `disabled`. Inherited from [authenticationMethodConfiguration](authenticationmethodconfiguration). |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.passwordAuthenticationMethodConfiguration",
  "id": "String (identifier)",
  "state": "String",
  "excludeTargets": [
    {
      "@odata.type": "microsoft.graph.excludeTarget"
    }
  ],
  "allowPasswordChangeAfterSecureSignIn": "Boolean"
}
```