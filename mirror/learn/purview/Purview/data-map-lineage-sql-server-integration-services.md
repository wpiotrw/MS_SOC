---
title: Lineage from SQL Server Integration Services into Microsoft Purview | Microsoft Learn
description: This article describes the data lineage extraction from SQL Server Integration Services into Microsoft Purview.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-map-lineage-sql-server-integration-services
platformId: 8f1bffe3-706f-83b4-829d-3593f38100fc
---

# Lineage from SQL Server Integration Services into Microsoft Purview

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

This article elaborates on the data lineage aspects of SQL Server Integration Services (SSIS) in Microsoft Purview.

## Prerequisites

- [Lift and shift SQL Server Integration Services workloads to the cloud](/en-us/sql/integration-services/lift-shift/ssis-azure-lift-shift-ssis-packages-overview)

## Supported scenarios

The current scope of support includes the lineage extraction from SSIS packages executed by Azure Data Factory SSIS integration runtime.

On premises SSIS lineage extraction is not supported yet.

Only source and destination are supported for Microsoft Purview SSIS lineage running from Data Factory’s SSIS Execute Package activity. Transformations under SSIS are not yet supported.

### Supported data stores

| Data store | Supported |
| --- | --- |
| Azure Blob Storage | Yes |
| Azure Data Lake Storage Gen1 | Yes |
| Azure Data Lake Storage Gen2 | Yes |
| Azure Files | Yes |
| Azure SQL Database \* | Yes |
| Azure SQL Managed Instance \* | Yes |
| Azure Synapse Analytics \* | Yes |
| SQL Server \* | Yes |

*\* Microsoft Purview currently doesn't support query or stored procedure for lineage or scanning. Lineage is limited to table and view sources only.*

## How to bring SSIS lineage into Microsoft Purview

### Step 1: [Connect a Data Factory to Microsoft Purview](data-map-lineage-azure-data-factory)

### Step 2: Trigger SSIS activity execution in Azure Data Factory

You can [run SSIS package with Execute SSIS Package activity](/en-us/azure/data-factory/how-to-invoke-ssis-package-ssis-activity) or [run SSIS package with Transact-SQL in ADF SSIS Integration Runtime](/en-us/azure/data-factory/how-to-invoke-ssis-package-stored-procedure-activity).

Once Execute SSIS Package activity finishes the execution, you can check lineage report status from the activity output in [Data Factory activity monitor](/en-us/azure/data-factory/monitor-visually#monitor-activity-runs). ![ssis-status](media/how-to-lineage-sql-server-integration-services/activity-report-lineage-status.png)

### Step 3: Browse lineage Information in your Microsoft Purview account

- You can browse Unified Catalog by choosing asset type “SQL Server Integration Services”.

[![Browser assets](media/how-to-lineage-sql-server-integration-services/browse-assets-1.png)](media/how-to-lineage-sql-server-integration-services/browse-assets-1.png#lightbox)![browser-assets-ssis](media/how-to-lineage-sql-server-integration-services/browse-assets-2.png)![browse-assets-ssis-package](media/how-to-lineage-sql-server-integration-services/browse-assets-3.png)

- You can also search Unified Catalog using keywords.

[![search-ssis](media/how-to-lineage-sql-server-integration-services/search-assets.png)](media/how-to-lineage-sql-server-integration-services/search-assets.png#lightbox)

- You can view lineage information for an SSIS Execute Package activity and open in Data Factory to view/edit the activity settings.

[![show-ssis-lineage](media/how-to-lineage-sql-server-integration-services/lineage.png)](media/how-to-lineage-sql-server-integration-services/lineage.png#lightbox)

- You can choose one data source to drill into how the columns in the source are mapped to the columns in the destination.

[![show-ssis-lineage-drill-in](media/how-to-lineage-sql-server-integration-services/lineage-drill-in.png)](media/how-to-lineage-sql-server-integration-services/lineage-drill-in.png#lightbox)