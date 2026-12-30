---
title: 'delegatedAdminCustomer: filterByCurrentUser - Microsoft Graph beta | Microsoft Learn'
description: Discover the customers the signed-in user can administer through GDAP and optionally retrieve their assigned roles.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/delegatedadmincustomer-filterbycurrentuser?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: 395a8aa0-2adb-0f3b-922a-835969823b97
---

# delegatedAdminCustomer: filterByCurrentUser - Microsoft Graph beta

Namespace: microsoft.graph

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Get the [delegatedAdminCustomer](resources/delegatedadmincustomer) objects that the signed-in organizational user can administer through Granular Delegated Admin Privileges (GDAP). Optionally select **viewpoint** to retrieve the user's distinct assigned role definition IDs for each customer.

The function includes customers with qualifying active, unexpired GDAP relationships and active access assignments through the user's security-group membership. Each customer appears once, with its existing customer resource **id**, not a user-specific access ID.

Results are eventually consistent discovery, not proof of authorization for a downstream customer operation. Changes to group membership, relationships, or assignments might not be reflected immediately. Results don't provide snapshot consistency or an immediate-revocation guarantee.

## API availability

This API is available in the following [national cloud deployments](/en-us/graph/deployments).

| Global service | US Government L4 | US Government L5 (DOD) | China operated by 21Vianet |
| --- | --- | --- | --- |
| ✅ | ❌ | ❌ | ❌ |

## Permissions

Choose the permission or permissions marked as least privileged for this API. Use a higher privileged permission or permissions [only if your app requires it](/en-us/graph/permissions-overview#best-practices-for-using-microsoft-graph-permissions). For details about delegated and application permissions, see [Permission types](/en-us/graph/permissions-overview#permission-types). To learn more about these permissions, see the [permissions reference](/en-us/graph/permissions-reference).

| Permission type | Least privileged permissions | Higher privileged permissions |
| --- | --- | --- |
| Delegated (work or school account) | DelegatedAdminRelationship.Read.All | DelegatedAdminRelationship.ReadWrite.All |
| Delegated (personal Microsoft account) | Not supported. | Not supported. |
| Application | Not supported. | Not supported. |

## HTTP request

```http
GET /tenantRelationships/delegatedAdminCustomers/filterByCurrentUser
```

## Optional query parameters

This function supports the following [OData query parameters](/en-us/graph/query-parameters).

| Parameter | Description |
| --- | --- |
| `$select` | Select customer structural properties: **id**, **tenantId**, **displayName**, and **viewpoint**. The **viewpoint** property is omitted unless explicitly selected. |
| `$filter` | Filter customers by one assigned role with `viewpoint/unifiedRoles/any(r:r/roleDefinitionId eq '<guid>')`. Only a single `any` predicate with `eq` on **roleDefinitionId** is supported. Filtering occurs before paging and doesn't require selecting **viewpoint**. When selected, **viewpoint/unifiedRoles** retains all qualifying assigned roles for a matching customer, not just the role in the predicate. |
| `$top` | Specify a page size from 1 through 100. The default is 100. |

The function doesn't support `$skip`, `$orderby`, `$search`, `$count`, `$expand`, or delta queries. Unsupported query options and filter expressions are rejected. The query capabilities of ordinary customer list and get requests are unchanged.

When a response contains **@odata.nextLink**, follow the complete URL unchanged to retrieve the next page. Don't construct or modify `$skiptoken` values. Continuations are bound to the original tenant, user, and query; restart discovery if a continuation is invalid or expired.

## Request headers

| Name | Description |
| --- | --- |
| Authorization | Bearer {token}. Required. Learn more about [authentication and authorization](/en-us/graph/auth/auth-concepts). |

## Request body

Don't supply a request body for this method.

## Response

If successful, this function returns a `200 OK` response code and a [delegatedAdminCustomer](resources/delegatedadmincustomer) collection in the response body.

## Examples

The response examples show selected properties and omit OData metadata annotations for brevity.

### Example 1: Discover customers without retrieving roles

#### Request

The following request doesn't select **viewpoint**, so the response omits it.

```http
GET https://graph.microsoft.com/beta/tenantRelationships/delegatedAdminCustomers/filterByCurrentUser?$select=id,tenantId,displayName
```

#### Response

The following example shows the response.

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "value": [
    {
      "id": "87fc0275-37e1-4281-99dd-08a4fa8a41c2",
      "tenantId": "9bc8cdf0-21c9-4b0f-9142-0c1676780030",
      "displayName": "Contoso"
    }
  ]
}
```

### Example 2: Retrieve the signed-in user's assigned roles

#### Request

Select **viewpoint** to retrieve the caller's distinct assigned role definition IDs across qualifying relationships and security-group assignments. These IDs aren't complete role definitions or the relationship-wide grant set.

```http
GET https://graph.microsoft.com/beta/tenantRelationships/delegatedAdminCustomers/filterByCurrentUser?$select=id,tenantId,displayName,viewpoint
```

#### Response

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "value": [
    {
      "id": "87fc0275-37e1-4281-99dd-08a4fa8a41c2",
      "tenantId": "9bc8cdf0-21c9-4b0f-9142-0c1676780030",
      "displayName": "Contoso",
      "viewpoint": {
        "unifiedRoles": [
          {
            "roleDefinitionId": "f023fd81-a637-4b56-95fd-791ac0226033"
          },
          {
            "roleDefinitionId": "fe930be7-5e62-47db-91af-98c3a49a38b1"
          }
        ]
      }
    }
  ]
}
```

### Example 3: Filter customers by a role and request a page

#### Request

Filter customers by an assigned role and request one customer per page.

```http
GET https://graph.microsoft.com/beta/tenantRelationships/delegatedAdminCustomers/filterByCurrentUser?$select=id,tenantId,displayName,viewpoint&$filter=viewpoint/unifiedRoles/any(r:r/roleDefinitionId eq 'f023fd81-a637-4b56-95fd-791ac0226033')&$top=1
```

#### Response

The selected **viewpoint** retains both qualifying assigned roles, even though only one role was used to filter customers. The continuation value in this example is illustrative; follow the complete **@odata.nextLink** returned by the service.

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "value": [
    {
      "id": "87fc0275-37e1-4281-99dd-08a4fa8a41c2",
      "tenantId": "9bc8cdf0-21c9-4b0f-9142-0c1676780030",
      "displayName": "Contoso",
      "viewpoint": {
        "unifiedRoles": [
          {
            "roleDefinitionId": "f023fd81-a637-4b56-95fd-791ac0226033"
          },
          {
            "roleDefinitionId": "fe930be7-5e62-47db-91af-98c3a49a38b1"
          }
        ]
      }
    }
  ],
  "@odata.nextLink": "https://graph.microsoft.com/beta/tenantRelationships/delegatedAdminCustomers/filterByCurrentUser?$select=id,tenantId,displayName,viewpoint&$filter=viewpoint%2FunifiedRoles%2Fany(r%3Ar%2FroleDefinitionId%20eq%20%27f023fd81-a637-4b56-95fd-791ac0226033%27)&$top=1&$skiptoken=opaque-continuation"
}
```

### Example 4: Return an empty collection

#### Request

The function returns an empty collection when no customers qualify for the request.

```http
GET https://graph.microsoft.com/beta/tenantRelationships/delegatedAdminCustomers/filterByCurrentUser?$select=id,tenantId,displayName
```

#### Response

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "value": []
}
```