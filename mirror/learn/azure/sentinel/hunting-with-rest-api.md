---
title: Manage hunting queries in Microsoft Sentinel using REST API | Microsoft Learn
description: This article describes how Microsoft Sentinel hunting features enable you to take advantage Log Analytics’ REST API to manage hunting queries.
canonicalUrl: https://learn.microsoft.com/en-us/azure/sentinel/hunting-with-rest-api
platformId: e9accdc9-7f37-88be-6127-ecb309c35501
---

# Manage hunting queries in Microsoft Sentinel using REST API

Microsoft Sentinel, being built in part on Azure Monitor Log Analytics, lets you use Log Analytics’ REST API to manage hunting queries. This document shows you how to create and manage hunting queries using the REST API. Queries created in this way are displayed in the Microsoft Sentinel UI. For more information on the [saved searches API](/en-us/rest/api/loganalytics/savedsearches), see the definitive REST API reference.

## API examples

In the following examples, replace these placeholders with the replacement prescribed in the following table:

| Placeholder | Replace with |
| --- | --- |
| **{subscriptionId}** | the name of the subscription to which you're applying the hunting query. |
| **{resourceGroupName}** | the name of the resource group to which you're applying the hunting query. |
| **{savedSearchId}** | a unique ID (GUID) for each hunting query. |
| **{WorkspaceName}** | the name of the Log Analytics workspace that is the target of the query. |
| **{DisplayName}** | a display name of your choice for the query. |
| **{Description}** | a description of the hunting query. |
| **{Tactics}** | the relevant MITRE ATT&CK tactics that apply to the query. |
| **{Query}** | the query expression for your query. |

### Example 1

This example shows you how to create or update a hunting query for a given Microsoft Sentinel workspace.

#### Request header

```http
PUT https://management.azure.com/subscriptions/{subscriptionId} _
    /resourcegroups/{resourceGroupName} _
    /providers/Microsoft.OperationalInsights/workspaces/{workspaceName} _
    /savedSearches/{savedSearchId}?api-version=2020-03-01-preview
```

#### Request body

```json
{
"properties": {
    “Category”: “Hunting Queries”,
    "DisplayName": "HuntingRule02",
    "Query": "SecurityEvent | where EventID == \"4688\" | where CommandLine contains \"-noni -ep bypass $\"",
    “Tags”: [
        { 
        “Name”: “Description”,
        “Value”: “Test Hunting Query”
        },
        { 
        “Name”: “Tactics”,
        “Value”: “Execution, Discovery”
        }
        ]        
    }
}
```

### Example 2

This example shows you how to delete a hunting query for a given Microsoft Sentinel workspace:

```http
DELETE https://management.azure.com/subscriptions/{subscriptionId} _
       /resourcegroups/{resourceGroupName} _
       /providers/Microsoft.OperationalInsights/workspaces/{workspaceName} _
       /savedSearches/{savedSearchId}?api-version=2020-03-01-preview
```

### Example 3

This example shows you how to retrieve a hunting query for a given workspace:

```http
GET https://management.azure.com/subscriptions/{subscriptionId} _
    /resourcegroups/{resourceGroupName} _
    /providers/Microsoft.OperationalInsights/workspaces/{workspaceName} _
    /savedSearches/{savedSearchId}?api-version=2020-03-01-preview
```