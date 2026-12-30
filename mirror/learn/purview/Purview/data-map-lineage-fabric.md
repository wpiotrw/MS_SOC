---
title: Metadata and Lineage from Fabric into Microsoft Purview | Microsoft Learn
description: Learn the data lineage extraction from Microsoft Fabric as a source into Microsoft Purview.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-map-lineage-fabric
platformId: 8ae9ced3-4970-ef40-c6cb-14d9d476980f
---

# Metadata and Lineage from Fabric into Microsoft Purview

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

This article explains data lineage for Microsoft Fabric items in Microsoft Purview.

## Prerequisites

To see data lineage in Microsoft Purview for Fabric items, you must first [register and scan your Fabric tenant](register-scan-fabric-tenant).

## Supported capabilities

Scanning a Microsoft Fabric tenant will automatically bring in metadata and lineage from Fabric items including Power BI into Microsoft Purview Unified Catalog.

- For all Fabric items besides Power BI, only item level metadata and lineage can be scanned.
- For Lakehouse tables and files, sub-item level metadata scanning is now available in preview but sub-item level lineage is still not supported.

## Lineage of Fabric items in Microsoft Purview

Once the [scan of your Fabric tenant](register-scan-fabric-tenant) is complete, following Fabric items are inventoried in Microsoft Purview:

| Experiences | Fabric items | Available in scan | Available in[live view](data-gov-live-view)(same tenant only) |
| --- | --- | --- | --- |
| Real-Time Analytics | Kusto Query Language (KQL) Database | Yes | Yes |
|  | KQL Queryset | Yes | Yes |
| Data Science | Experiment | Yes | Yes |
|  | ML model | Yes | Yes |
| Data Factory | Data pipeline | Yes | Yes |
|  | Dataflow Gen2 | Yes | Yes |
| Data Engineering | Lakehouse | Yes | Yes |
|  | Notebook | Yes | Yes |
|  | Spark Job Definition | Yes | Yes |
|  | SQL analytics endpoint | Yes | Yes |
| Data Warehouse | Warehouse | Yes | Yes |
| Power BI | Dashboard | Yes | Yes |
|  | Dataflow | Yes | Yes |
|  | Datamart | Yes | Yes |
|  | Semantic model (Dataset) | Yes | Yes |
|  | Report | Yes | Yes |
|  | Paginated report | Yes |  |

To see lineage for Fabric items in Microsoft Purview:

1. Select Unified Catalog -&gt; Browse -&gt; Source Types -&gt; Microsoft Fabric -&gt; Fabric Workspaces
2. Select the particular Fabric workspace, select the experience, and then the Fabric item of interest

    [![Screenshot showing the Fabric workspaces button in the Unified Catalog.](media/how-to-lineage-fabric/fabric-workspaces.png)](media/how-to-lineage-fabric/fabric-workspaces.png#lightbox)

    [![Screenshot showing a Fabric source with its full list of experiences.](media/how-to-lineage-fabric/extended-artifacts.png)](media/how-to-lineage-fabric/extended-artifacts.png#lightbox)

    Alternatively, users can search for a Fabric item by name, description, or other details to see relevant results.
3. Select the Lineage tab. Asset relationships are shown with the upstream and downstream dependencies.

    [![Screenshot showing lineage from one lakehouse to another.](media/how-to-lineage-fabric/lakehouse-to-lakehouse.png)](media/how-to-lineage-fabric/lakehouse-to-lakehouse.png#lightbox)

### Lineage of Power BI artifacts in Microsoft Purview

Refer to [Power BI lineage](data-map-lineage-power-bi) for key details and limitations around Power BI lineage in Fabric.

### Known limitations

- For non-Power BI Fabric items, external data sources as upstream sources in lineage aren't yet supported.
- Cross workspace lineage for non-Power BI items isn't supported.
- Notebook -&gt; Pipeline lineage isn't supported.