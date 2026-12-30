---
title: granularRestoreArtifactBase resource type - Microsoft Graph v1.0 | Microsoft Learn
description: An abstract type that represents granular restore artifacts associated with a restore session.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/granularrestoreartifactbase?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 14e5b748-ebd5-a593-fd3c-563397897ccf
---

# granularRestoreArtifactBase resource type - Microsoft Graph v1.0

Namespace: microsoft.graph

An abstract type that represents granular restore artifacts associated with a restore session.

Base type for [granularDriveRestoreArtifact](granulardriverestoreartifact) and [granularSiteRestoreArtifact](granularsiterestoreartifact)

Inherits from [entity](entity).

## Properties

| Property | Type | Description |
| --- | --- | --- |
| browseSessionId | String | The unique identifier of the [browseSession](browsesessionbase) |
| completionDateTime | DateTimeOffset | Date time when the artifact's restoration completes. |
| destinationType | [destinationType](driverestoreartifact#destinationtype-values) | The restoration destination. The possible values are: `new`, `inPlace`, `unknownFutureValue`. Nullable. Use `inPlace` to restore to the original location. |
| error | [publicError](publicerror) | Contains error details if the restoration fails or completes with an error. |
| id | String | The unique identifier for the artifact. Inherited from [entity](entity). |
| restoredItemKey | String | The unique identifier for the restored artifact. |
| restoredItemPath | String | The path of the restored artifact. It's the path of the folder where all the artifacts are restored within a granular restore session. |
| restoredItemWebUrl | String | The web url of the restored artifact. |
| restorePointDateTime | DateTimeOffset | The restore point date time to which the artifact is restored. |
| startDateTime | DateTimeOffset | The start time of the restoration. |
| status | artifactRestoreStatus | Status of the artifact restoration. The possible values are: `added`, `scheduling`, `scheduled`, `inProgress`, `succeeded`, `failed`, `unknownFutureValue`. |
| webUrl | String | The original web url of the artifact being restored. |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.granularRestoreArtifactBase",
  "id": "String (identifier)",
  "browseSessionId": "String",
  "status": "String",
  "webUrl": "String",
  "restoredItemKey": "String",
  "restoredItemPath": "String",
  "restoredItemWebUrl": "String",
  "restorePointDateTime": "String (timestamp)",
  "startDateTime": "String (timestamp)",
  "error": {
    "@odata.type": "microsoft.graph.publicError"
  },
  "completionDateTime": "String (timestamp)",
  "destinationType": "String"
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/granularrestoreartifactbase?view=graph-rest-beta&accept=text/markdown)
