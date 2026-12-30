---
title: organizationalScope resource type - Microsoft Graph v1.0 | Microsoft Learn
description: Represents a scope that specifies which devices are covered by a custom detection rule's detection action.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/security-organizationalscope?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 1f2b6e0b-e942-cb95-3c3f-e05441bcda9d
---

# organizationalScope resource type - Microsoft Graph v1.0

Namespace: microsoft.graph.security

Represents a scope that specifies which devices are covered by a [custom detection rule's](security-detectionrule)[detection action](security-detectionaction).

## Properties

| Property | Type | Description |
| --- | --- | --- |
| deviceGroups | String collection | List of device groups to which the custom detection rule applies. |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.security.organizationalScope",
  "deviceGroups": [
    "String"
  ]
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/security-organizationalscope?view=graph-rest-beta&accept=text/markdown)
