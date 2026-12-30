---
title: List security automation rules - Microsoft Graph beta | Microsoft Learn
description: Get the security automation rules defined for a tenant.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/security-automationroot-list-rules?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: cd2cc530-8d10-03b9-895f-fe972648d816
---

# List security automation rules - Microsoft Graph beta

Namespace: microsoft.graph.security.automation

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Find the [security automation rules](resources/security-automation-rule) defined for a tenant.

## API availability

This API is available in the following [national cloud deployments](/en-us/graph/deployments).

| Global service | US Government L4 | US Government L5 (DOD) | China operated by 21Vianet |
| --- | --- | --- | --- |
| ✅ | ❌ | ❌ | ❌ |

## Permissions

Choose the permission or permissions marked as least privileged for this API. Use a higher privileged permission or permissions [only if your app requires it](/en-us/graph/permissions-overview#best-practices-for-using-microsoft-graph-permissions). For details about delegated and application permissions, see [Permission types](/en-us/graph/permissions-overview#permission-types). To learn more about these permissions, see the [permissions reference](/en-us/graph/permissions-reference).

| Permission type | Least privileged permissions | Higher privileged permissions |
| --- | --- | --- |
| Delegated (work or school account) | AutomationRules.Read.All | AutomationRules.ReadWrite.All |
| Delegated (personal Microsoft account) | Not supported. | Not supported. |
| Application | AutomationRules.Read.All | AutomationRules.ReadWrite.All |

## HTTP request

```http
GET /security/automation/rules
```

## Optional query parameters

This method supports the following [OData query parameters](/en-us/graph/query-parameters):

| Parameter | Description |
| --- | --- |
| `$filter` | Filters by public rule properties, including nested scalar properties such as `trigger/isEnabled`. Supports `eq`, `ne`, `lt`, `le`, `gt`, and `ge` as appropriate for the property type. Ordered comparisons aren't available for Boolean, GUID, or enum values. Also supports `and`, `or`, `not`, null checks, string functions (`contains`, `startswith`, `endswith`), and collection `any` and `all`. To filter on a derived condition or action-payload property, use its fully qualified type cast. |
| `$orderby` | Sorts by up to five scalar property paths. Use `asc` (the default) or `desc` for each path. The rule ID breaks ties. You can't sort by a collection or an entire complex value. |
| `$count` | Use `$count=true` to include `@odata.count`, the number of rules that match the filter and that the caller can read, before applying `$skip` or `$top`. Combine it with `$top=0` to get only the count. |
| `$skip` | Skips up to 10,000 matching rules that the caller can read, in the result order. |
| `$select` | Returns only the specified top-level properties. Nested selections aren't supported. |
| `$top` | Limits the total number of results across all pages, not the size of each page. |

For example, to list enabled rules in display-name order and include the count, append `?$filter=trigger/isEnabled%20eq%20true&$orderby=displayName&$count=true`.

Use the entire `@odata.nextLink` URL unchanged to get the next page, and resend the same `Prefer: odata.maxpagesize` header if you used one. Don't construct a `$skiptoken` or combine it with `$filter`, `$orderby`, `$count`, or `$skip`. Paging doesn't provide a snapshot if rules change between requests. This method doesn't support `$expand` or `$search`.

## Request headers

| Name | Description |
| --- | --- |
| Authorization | Bearer {token}. Required. Learn more about [authentication and authorization](/en-us/graph/auth/auth-concepts). |
| Prefer | Optional. Use `odata.maxpagesize={n}` to request a page size. The maximum applied page size is 100. |

## Request body

Don't supply a request body for this method.

## Response

If successful, this method returns a `200 OK` response code and a collection of [rule](resources/security-automation-rule) objects in the response body. When **Prefer** is applied, the response includes a `Preference-Applied` header.

If an advanced query exceeds its evaluation limits, the method returns `400 Bad Request` with `queryLimitExceeded`. If the query times out, the method returns `504 Gateway Timeout`. Neither error includes partial results.

## Examples

### Request

List up to two rules, one per page.

```http
GET https://graph.microsoft.com/beta/security/automation/rules?$top=2
Prefer: odata.maxpagesize=1
```

### Response

Use the rule ID to inspect a definition. If the response includes `@odata.nextLink`, follow it unchanged for the next page.

> 
> **Note:** The response object shown here is shortened for readability.

```http
HTTP/1.1 200 OK
Content-Type: application/json
Preference-Applied: odata.maxpagesize=1

{
  "@odata.context": "https://graph.microsoft.com/beta/$metadata#security/automation/rules",
  "@odata.nextLink": "https://graph.microsoft.com/beta/security/automation/rules?$top=1&$skiptoken=...",
  "value": [
    {
      "id": "a1b2c3d400054f009abc000000000005",
      "displayName": "Run triage playbook on high-severity alerts",
      "trigger": {
        "isEnabled": true,
        "triggersOn": "alert",
        "triggersWhen": "created"
      }
    }
  ]
}
```