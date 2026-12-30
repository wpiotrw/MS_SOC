---
title: pullPrintPrinter resource type - Microsoft Graph v1.0 | Microsoft Learn
description: Represents a virtual printer to which users send print jobs for later release at any member printer.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/pullprintprinter?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 00e1735f-4ed8-725c-53de-3509c42394e3
---

# pullPrintPrinter resource type - Microsoft Graph v1.0

Namespace: microsoft.graph

Represents a virtual [printer](printer) to which users send print jobs for later release at any member printer.

Inherits from [printerBase](printerbase).

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [List](../print-list-pullprintprinters) | [pullPrintPrinter](pullprintprinter) collection | Get a list of the [pullPrintPrinter](pullprintprinter) objects and their properties in the tenant. |
| [Create](../print-post-pullprintprinters) | None | Create a new [pullPrintPrinter](pullprintprinter) object asynchronously. |
| [Get](../pullprintprinter-get) | [pullPrintPrinter](pullprintprinter) | Read the properties and relationships of a [pullPrintPrinter](pullprintprinter) object. |
| [Update](../pullprintprinter-update) | [pullPrintPrinter](pullprintprinter) | Update the properties of a [pullPrintPrinter](pullprintprinter) object. |
| [Delete](../pullprintprinter-delete) | None | Delete a [pullPrintPrinter](pullprintprinter). |
| [Add printer](../pullprintprinter-post-printers) | None | Add an existing [printer](printer) to the **printers** relationship of a [pullPrintPrinter](pullprintprinter). |
| [Remove printer](../pullprintprinter-delete-printers) | None | Remove a [printer](printer) from the **printers** relationship of a [pullPrintPrinter](pullprintprinter). This operation removes only the membership; it doesn't delete the **printer** or the **pullPrintPrinter**. |
| [Restore factory defaults](../pullprintprinter-restorefactorydefaults) | None | Restore the default settings of a [pullPrintPrinter](pullprintprinter) to the values specified by the manufacturer. |
| [Member suggestions](../pullprintprinter-membersuggestions) | [printer](printer) collection | Get a list of [printer](printer) objects that are eligible candidates to become member printers of a [pullPrintPrinter](pullprintprinter). |
| [List jobs](../pullprintprinter-list-jobs) | [printJob](printjob) collection | Get a list of the [print jobs](printjob) that are queued for a [pullPrintPrinter](pullprintprinter). |
| [Get job](../printjob-get) | [printJob](printjob) | Read the properties and relationships of a [print job](printjob) that's submitted to a [pullPrintPrinter](pullprintprinter). |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| capabilities | [printerCapabilities](printercapabilities) | The capabilities of the pull print printer. Read-only. Inherited from [printerBase](printerbase). |
| defaults | [printerDefaults](printerdefaults) | The default print settings of the pull print printer. Inherited from [printerBase](printerbase). |
| displayName | String | The name of the pull print printer. Set when you create the pull print printer; read-only after creation. Inherited from [printerBase](printerbase). |
| id | String | The identifier of the pull print printer. Read-only. Inherited from [printerBase](printerbase). |
| includeAllPrinters | Boolean | Indicates whether every printer in the tenant is automatically a member of this pull print printer. When `true`, the **printers** collection doesn't need to be managed explicitly. |
| isAcceptingJobs | Boolean | Specifies whether the pull print printer currently acceptes new print jobs. Read-only. Inherited from [printerBase](printerbase). |
| location | [printerLocation](printerlocation) | The organizational location of the pull print printer. Inherited from [printerBase](printerbase). |
| manufacturer | String | The manufacturer of the pull print printer. Read-only. Inherited from [printerBase](printerbase). |
| model | String | The model name of the pull print printer. Read-only. Inherited from [printerBase](printerbase). |
| registeredDateTime | DateTimeOffset | The date and time when the pull print printer was registered. Read-only. The timestamp type represents date and time information using ISO 8601 format and is always in UTC. For example, midnight UTC on Jan 1, 2024, is `2024-01-01T00:00:00Z`. |
| status | [printerStatus](printerstatus) | The processing status of the pull print printer, including any errors. Read-only. Inherited from [printerBase](printerbase). |

## Relationships

| Relationship | Type | Description |
| --- | --- | --- |
| jobs | [printJob](printjob) collection | The list of jobs that are queued in the pull print printer. Inherited from [printerBase](printerbase). |
| printers | [printer](printer) collection | The member printers at which print jobs sent to this pull print printer can be released. Use [Add printer](../pullprintprinter-post-printers) and [Remove printer](../pullprintprinter-delete-printers) to manage explicit membership. |
| shares | [printerShare](printershare) collection | The printer shares that are associated with this pull print printer. |

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.pullPrintPrinter",
  "id": "String (identifier)",
  "displayName": "String",
  "manufacturer": "String",
  "model": "String",
  "isAcceptingJobs": "Boolean",
  "defaults": {
    "@odata.type": "microsoft.graph.printerDefaults"
  },
  "location": {
    "@odata.type": "microsoft.graph.printerLocation"
  },
  "capabilities": {
    "@odata.type": "microsoft.graph.printerCapabilities"
  },
  "status": {
    "@odata.type": "microsoft.graph.printerStatus"
  },
  "registeredDateTime": "String (timestamp)",
  "includeAllPrinters": "Boolean"
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/pullprintprinter?view=graph-rest-beta&accept=text/markdown)
