---
title: List jobs - Microsoft Graph v1.0 | Microsoft Learn
description: Get a list of the print jobs that are queued for a pullPrintPrinter.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/pullprintprinter-list-jobs?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: cb6f1655-2159-aab4-55f0-7902302bbf3c
---

# List jobs - Microsoft Graph v1.0

Namespace: microsoft.graph

Get a list of the [print jobs](resources/printjob) that are queued for a [pullPrintPrinter](resources/pullprintprinter). Jobs sent to a pull print printer are held until a user releases them at a member printer.

## API availability

This API is available in the following [national cloud deployments](/en-us/graph/deployments).

| Global service | US Government L4 | US Government L5 (DOD) | China operated by 21Vianet |
| --- | --- | --- | --- |
| ✅ | ✅ | ✅ | ❌ |

## Permissions

Choose the permission or permissions marked as least privileged for this API. Use a higher privileged permission or permissions [only if your app requires it](/en-us/graph/permissions-overview#best-practices-for-using-microsoft-graph-permissions). For details about delegated and application permissions, see [Permission types](/en-us/graph/permissions-overview#permission-types). To learn more about these permissions, see the [permissions reference](/en-us/graph/permissions-reference).

| Permission type | Least privileged permissions | Higher privileged permissions |
| --- | --- | --- |
| Delegated (work or school account) | PrintJob.ReadBasic | PrintJob.Read, PrintJob.Read.All, PrintJob.ReadBasic.All, PrintJob.ReadWrite, PrintJob.ReadWrite.All, PrintJob.ReadWriteBasic, PrintJob.ReadWriteBasic.All |
| Delegated (personal Microsoft account) | Not supported. | Not supported. |
| Application | PrintJob.ReadBasic.All | PrintJob.Read.All, PrintJob.ReadWrite.All, PrintJob.ReadWriteBasic.All |

Important

For delegated access using work or school accounts, the signed-in user must have a tenant-wide assignment to a supported [Microsoft Entra role](/en-us/entra/identity/role-based-access-control/permissions-reference?toc=%2Fgraph%2Ftoc.json). *Printer Administrator* is the least privileged role supported for this operation.

## HTTP request

```http
GET /print/pullPrintPrinters/{pullPrintPrinterId}/jobs
```

## Optional query parameters

This method supports the `$filter`, `$orderby`, `$select`, `$expand`, and `$top`[OData query parameters](/en-us/graph/query-parameters) to help customize the response. For `$expand`, only the **documents** relationship is supported.

The `$filter` query parameter supports the following expressions:

| Expression | Example |
| --- | --- |
| Filter by job ID | `$filter=id eq '5182'` |
| Filter by job state | `$filter=status/state eq microsoft.graph.printJobProcessingState'paused'` |
| Filter by job name | `$filter=contains(displayName, 'report')` |
| Filter by the user who created the job | `$filter=contains(createdBy/userPrincipalName, 'john.smith')` |

If more results are available, the response includes a **@odata.nextLink** URL that you can use to get the next page of results.

## Request headers

| Name | Description |
| --- | --- |
| Authorization | Bearer {token}. Required. Learn more about [authentication and authorization](/en-us/graph/auth/auth-concepts). |

## Request body

Don't supply a request body for this method.

## Response

If successful, this method returns a `200 OK` response code and a collection of [printJob](resources/printjob) objects in the response body.

## Examples

### Request

The following example shows a request.

```http
GET https://graph.microsoft.com/v1.0/print/pullPrintPrinters/15037699-acf2-2dbb-b20c-897053051345/jobs
```

### Response

The following example shows the response.

> 
> **Note:** The response object shown here might be shortened for readability.

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#print/pullPrintPrinters('15037699-acf2-2dbb-b20c-897053051345')/jobs",
  "value": [
    {
      "id": "5182",
      "createdDateTime": "2026-11-19T00:00:00.0000000Z",
      "createdBy": {
        "id": "87d349ed-44d7-43e1-9a83-5f2406dee5bd",
        "displayName": "John Smith",
        "userPrincipalName": "john.smith@contoso.com"
      },
      "status": {
        "state": "paused",
        "description": "The job is held until it's released at a printer.",
        "details": ["releaseWait"],
        "isAcquiredByPrinter": false
      },
      "configuration": {},
      "redirectedTo": null,
      "redirectedFrom": null,
      "isFetchable": false
    }
  ]
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/pullprintprinter-list-jobs?view=graph-rest-beta&accept=text/markdown)
