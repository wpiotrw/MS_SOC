---
title: huntingQueryResults resource type - Microsoft Graph v1.0 | Microsoft Learn
description: The results of the hunting query API
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/security-huntingqueryresults?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 4feab80d-4ba1-dfd4-e968-be8ebccf406d
---

# huntingQueryResults resource type - Microsoft Graph v1.0

Namespace: microsoft.graph.security

The results of running a [query for advanced hunting](../security-security-runhuntingquery).

## Properties

| Property | Type | Description |
| --- | --- | --- |
| schema | [microsoft.graph.security.singlePropertySchema](security-singlepropertyschema) collection | The schema for the response. |
| results | [microsoft.graph.security.huntingRowResult](security-huntingrowresult) collection | The results of the hunting query. |

## JSON representation

The following JSON representation shows the resource type. Use the `schema` collection to interpret the columns in each row of `results`.

```json
{
    "schema": [{"@odata.type": "microsoft.graph.security.singlePropertySchema"}],
    "results": [{"@odata.type": "microsoft.graph.security.huntingRowResult"}]
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/security-huntingqueryresults?view=graph-rest-beta&accept=text/markdown)
