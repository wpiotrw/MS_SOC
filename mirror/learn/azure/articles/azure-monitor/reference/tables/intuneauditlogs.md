---
title: Azure Monitor Logs reference - IntuneAuditLogs - Azure Monitor | Microsoft Learn
description: Reference for IntuneAuditLogs table in Azure Monitor Logs.
canonicalUrl: https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/intuneauditlogs
platformId: fd7da154-3870-8e2a-efc1-84a222d9e076
---

# Azure Monitor Logs reference - IntuneAuditLogs - Azure Monitor

## Table attributes

| Attribute | Value |
| --- | --- |
| **Resource types** | - |
| **Categories** | IT & Management Tools |
| **Solutions** | LogManagement |
| **Basic** table support | No |
| **Auxiliary / Lake** table support | Yes |
| **DCR workspace transformation** support | Yes |
| **Ingestion API** support | No |
| **Sample Queries** | - |

## Columns

| Column | Type | Description |
| --- | --- | --- |
| \_BilledSize | real | The record size in bytes |
| Category | string |  |
| CorrelationId | string |  |
| Identity | string |  |
| \_IsBillable | string | Specifies whether ingesting the data is billable. When \_IsBillable is `false` ingestion isn't billed to your Azure account |
| OperationName | string |  |
| Properties | string |  |
| ResultDescription | string |  |
| ResultType | string |  |
| SourceSystem | string | The type of agent the event was collected by. For example, `OpsManager` for Windows agent, either direct connect or Operations Manager, `Linux` for all Linux agents, or `Azure` for Azure Diagnostics |
| TimeGenerated | datetime |  |
| Type | string | The name of the table |