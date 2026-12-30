---
title: Use the Microsoft Graph security automation integrations API (preview) - Microsoft Graph beta | Microsoft Learn
description: Connect security automation to external services by configuring custom integrations.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/security-automation-integrations-overview?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: 3d27894d-50b8-adb4-193a-e98df447b312
---

# Use the Microsoft Graph security automation integrations API (preview) - Microsoft Graph beta

Namespace: microsoft.graph.security.automation

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Configure how security automation connects to an external service, such as a ticketing system. A custom [integration](security-automation-integration) stores the service URL, the authentication method, and any credentials that method requires.

## Configure a ticketing service

Suppose your ticketing service requires HTTP Basic authentication. Set `authenticationType` to `basic` and supply the matching credential type in `credentials`. Replace the example URL, username, and password with the values for your service.

```http
POST https://graph.microsoft.com/beta/security/automation/integrations
Content-Type: application/json

{
  "displayName": "Support ticket service",
  "baseUrl": "https://support.contoso.com/api",
  "authenticationType": "basic",
  "credentials": {
    "@odata.type": "#microsoft.graph.security.automation.integrationBasicCredentials",
    "username": "automation-reader",
    "password": "{password}"
  }
}
```

`201 Created` confirms that Microsoft Graph saved the configuration. The response includes the integration ID and omits the password. Use that ID to check the saved configuration:

```http
GET https://graph.microsoft.com/beta/security/automation/integrations/{integrationId}?$select=displayName,baseUrl,authenticationType,credentials
```

The response includes the ID, display name, service URL, authentication type, and nonsecret credential details such as the username. It doesn't show whether the ticketing service accepted the credentials or whether a ticket was created. See [Create an integration](../security-automationroot-post-integrations) and [Get an integration](../security-automation-integration-get) for the full requests and responses.

## Choose an authentication method

Use the method the external service requires, not the method you use to authenticate to Microsoft Graph.

| If the external service requires... | Set`authenticationType`to... |
| --- | --- |
| An API key | `apiKey` |
| A static bearer token | `bearer` |
| A username and password for HTTP Basic authentication | `basic` |
| OAuth 2.0 client credentials | `oauth2ClientCredentials` |
| An OAuth 2.0 access token from an authorization-code flow | `oauth2AuthorizationCode` |
| No authentication | `none` |

See [integration credential types](security-automation-integrationcredentials) for the matching `@odata.type` values and other methods. For `oauth2AuthorizationCode`, supply a token you obtained separately; this API doesn't perform the authorization-code flow.

## Manage integrations

- [List integrations](../security-automationroot-list-integrations) to discover or count custom integrations.
- [Create or update an integration](../security-automation-integration-update) to edit the configuration, replace credentials, or create an integration with a GUID you choose.
- [Delete an integration](../security-automation-integration-delete) when you no longer need its configuration.

## Protect credentials when updating an integration

Omit `credentials` from an update to keep the current credentials. To replace them, send the complete replacement object and set the matching `authenticationType`. Responses never return passwords, tokens, private keys, or other secret fields.

If you change the external service URL, explicitly choose the authentication method and provide replacement credentials, or explicitly choose no authentication. This prevents sending existing credentials to a different destination.