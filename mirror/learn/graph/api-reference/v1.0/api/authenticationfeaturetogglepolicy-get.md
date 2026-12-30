---
title: Get authenticationFeatureTogglePolicy - Microsoft Graph beta | Microsoft Learn
description: Read the tenant's authentication feature toggle policy.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/authenticationfeaturetogglepolicy-get?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: 8b325193-0b16-90ee-be83-51bc2cb8034b
---

# Get authenticationFeatureTogglePolicy - Microsoft Graph beta

Namespace: microsoft.graph

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Read the [authenticationFeatureTogglePolicy](resources/authenticationfeaturetogglepolicy) for the authenticated tenant.

This method returns one policy object, not a collection. The **kerberosChannelBinding** setting is returned by default. When no tenant override exists, its value is `notConfigured`.

## API availability

This API is available in the following [national cloud deployments](/en-us/graph/deployments).

| Global service | US Government L4 | US Government L5 (DOD) | China operated by 21Vianet |
| --- | --- | --- | --- |
| ✅ | ❌ | ❌ | ❌ |

## Permissions

Choose the permission or permissions marked as least privileged for this API. Use a higher privileged permission or permissions [only if your app requires it](/en-us/graph/permissions-overview#best-practices-for-using-microsoft-graph-permissions). For details about delegated and application permissions, see [Permission types](/en-us/graph/permissions-overview#permission-types). To learn more about these permissions, see the [permissions reference](/en-us/graph/permissions-reference).

| Permission type | Least privileged permissions | Higher privileged permissions |
| --- | --- | --- |
| Delegated (work or school account) | Policy.Read.AuthFeatureToggle | Policy.ReadWrite.AuthFeatureToggle |
| Delegated (personal Microsoft account) | Not supported. | Not supported. |
| Application | Policy.Read.AuthFeatureToggle | Policy.ReadWrite.AuthFeatureToggle |

Important

For delegated access using work or school accounts, the signed-in user must be assigned a supported [Microsoft Entra role](/en-us/entra/identity/role-based-access-control/permissions-reference?toc=%2Fgraph%2Ftoc.json) or a custom role that grants the permissions required for this operation. This operation supports the following built-in roles, which provide only the least privilege necessary:

- Directory Readers
- Authentication Policy Administrator

## HTTP request

```http
GET /policies/authenticationFeatureTogglePolicy
```

## Optional query parameters

This method supports the `$select` OData query parameter to customize the response, for example, `/policies/authenticationFeatureTogglePolicy?$select=kerberosChannelBinding`. Other query parameters, delta, and paging aren't supported. For general information, see [OData query parameters](/en-us/graph/query-parameters).

## Request headers

| Name | Description |
| --- | --- |
| Authorization | Bearer {token}. Required. Learn more about [authentication and authorization](/en-us/graph/auth/auth-concepts). |

## Request body

Don't supply a request body for this method.

## Response

If successful, this method returns a `200 OK` response code and an [authenticationFeatureTogglePolicy](resources/authenticationfeaturetogglepolicy) object in the response body.

This method returns `403 Forbidden` if the caller lacks the required permission or delegated role access, `404 Not Found` if the policy is unavailable to the authenticated tenant, or `503 Service Unavailable` if the policy service is unavailable.

## Examples

### Request

```http
GET https://graph.microsoft.com/beta/policies/authenticationFeatureTogglePolicy
```

### Response

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "@odata.context": "https://graph.microsoft.com/beta/$metadata#policies/authenticationFeatureTogglePolicy",
  "@odata.type": "#microsoft.graph.authenticationFeatureTogglePolicy",
  "id": "034bbe5e-0fd2-4d4a-bff2-583ccc349251",
  "kerberosChannelBinding": "enabled"
}
```