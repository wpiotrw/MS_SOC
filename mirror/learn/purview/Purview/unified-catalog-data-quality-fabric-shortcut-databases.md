---
title: Set Up Data Quality for Fabric Shortcut Databases in Unified Catalog | Microsoft Learn
description: Get step-by-step guidance on how to configure a data quality scan for a Microsoft Fabric shortcut data asset in Microsoft Purview Unified Catalog.
canonicalUrl: https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-fabric-shortcut-databases
platformId: d2e909f2-fc12-1235-04c0-1de696cc4132
---

# Set Up Data Quality for Fabric Shortcut Databases in Unified Catalog

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Shortcuts are objects in Microsoft OneLake that point to other storage locations. The location can be internal or external to OneLake. The shortcut target path is the location the shortcut points to. The shortcut path is where the shortcut appears. Shortcuts appear as folders in OneLake, and any workload or service with access to OneLake can use them.

This article explains how to create Fabric shortcuts for external data sources and configure data quality scans for the shortcut-based assets in Microsoft Purview Unified Catalog.

With OneLake shortcuts, you can unify your data across domains, clouds, and accounts in a single virtual data lake. All Microsoft Fabric analytical engines connect directly to data sources like Azure, Amazon Web Services (AWS), and OneLake through a unified namespace. OneLake manages permissions and credentials, so you don't need to configure each Fabric workload separately.

For more information about Fabric shortcuts, see the [OneLake shortcuts documentation](/en-us/fabric/onelake/onelake-shortcuts).

## Prerequisites

Before you can run data quality scans on shortcut databases, create a shortcut for your external data source. After you create the shortcut, run a Data Map scan to register the asset in Unified Catalog, then run a data quality scan.

Important

- Use a service principal or managed identity for Data Map scans, and managed identity for data quality scans.
- Any data sourced through a shortcut is processed in the same region as the Fabric workspace.
- The Fabric team needs to differentiate shortcut items from native items in the Microsoft OneLake SDK for Lakehouse subartifacts. For now, all shortcut items (tables and files) are considered as native items during Data Map scanning.

Sign in to your [Microsoft Fabric workspace](/en-us/fabric/get-started/workspaces). Select the ellipsis button under **Tables**, and select **New Shortcut**. On the **New shortcut** page, you can create shortcuts for several external sources. This article covers the following:

- Azure Data Lake Gen2 shortcuts
- Amazon S3 shortcuts
- Google Cloud Storage shortcuts

[![Screenshot of the Fabric workspace, with the new shortcut button highlighted.](media/data-quality-self-help/shortcut-create-new.png)](media/data-quality-self-help/shortcut-create-new.png#lightbox)

## Set up an Azure Data Lake Gen2 shortcut

To create an Azure Data Lake Gen2 shortcut and scan it for data quality, complete the following steps:

1. Select **Azure Data Lake Storage Gen2** on the Fabric workspace **New shortcut** page.

    [![Screenshot of the Fabric  new shortcut page with ADLS Gen2 highlighted.](media/data-quality-self-help/shortcut-new-shortcut-page.png)](media/data-quality-self-help/shortcut-new-shortcut-page.png#lightbox)
2. Select ADLS Gen2 SAS authentication.

    [![Screenshot of  the new shortcut window with the SAS token authentication selected.](media/data-quality-self-help/shortcut-sas-token.png)](media/data-quality-self-help/shortcut-sas-token.png#lightbox)
3. In the Azure portal, [generate a shared access signature (SAS)](/en-us/azure/storage/common/storage-sas-overview) and connection string for your ADLS Gen2 resource.
4. **Copy** the endpoint of the data lake.

    ![Screenshot of copying the data lake end point in the Azure portal.](media/data-quality-self-help/shortcut-copy-end-point.png)
5. Add storage details for the shortcut storage.

    [![Screenshot to add storage details to the Fabric shortcut in the new shortcut window.](media/data-quality-self-help/shortcut-add-storage-detail.png)](media/data-quality-self-help/shortcut-add-storage-detail.png#lightbox)
6. Navigate to and choose the correct delta folder.

    [![Screenshot to choose correct delta folder in the new shortcut window.](media/data-quality-self-help/shortcut-choose-correct-delta-folder.png)](media/data-quality-self-help/shortcut-choose-correct-delta-folder.png#lightbox)
7. Preview the shortcut delta table in your Fabric workspace.

    [![Screenshot of the OneLake delta table preview.](media/data-quality-self-help/shortcut-preview-delta-table.png)](media/data-quality-self-help/shortcut-preview-delta-table.png#lightbox)
8. [Start a Data Map scan](data-map-scan-data-sources) of your Azure Data Lake Gen2 resource. Use service principal or managed identity authentication.

    ![Screenshot of the data map scan for ADLS Gen2.](media/data-quality-self-help/datamap-servicepriciple.png)
9. When the Data Map scan finishes, your asset appears in Unified Catalog as a Fabric Lakehouse table.
10. [Associate the asset with a data product](unified-catalog-data-products-create-manage#add-and-remove-data-assets) for curation and data quality assessment.
11. In Unified Catalog, [configure and run a data quality scan](unified-catalog-data-quality-scan) or [run data profiling](unified-catalog-data-quality-profiling) as usual.

## Set up an Amazon S3 shortcut

To create an Amazon S3 shortcut and scan it for data quality, you need the S3 bucket URL, access key ID, and secret access key. Complete the following steps:

1. Select **New shortcut** in the Microsoft Fabric workspace.
2. Select **Amazon S3** and add the URL, access key ID, and secret access key.

    [![Screenshot of the Amazon S3 new shortcut page with added details.](media/data-quality-self-help/shortcut-amazon-s3-access-key.png)](media/data-quality-self-help/shortcut-amazon-s3-access-key.png#lightbox)
3. Add the connection URL and storage details.

    [![Screenshot of the Amazon S3 new shortcut page with added connection URL and storage details.](media/data-quality-self-help/shortcut-amazon-s3-connection-url.png)](media/data-quality-self-help/shortcut-amazon-s3-connection-url.png#lightbox)
4. Preview the shortcut in your Fabric workspace.
5. [Start a Data Map scan](data-map-scan-data-sources) of your Amazon S3 resource. Use service principal or managed identity authentication.
6. When the Data Map scan finishes, your data asset appears in Unified Catalog.
7. [Associate the asset with a data product](unified-catalog-data-products-create-manage#add-and-remove-data-assets) for curation and data quality assessment.
8. In Unified Catalog, [configure and run a data quality scan](unified-catalog-data-quality-scan) or [run data profiling](unified-catalog-data-quality-profiling) as usual.

## Set up a Google Cloud Storage (GCS) shortcut

To create a Google Cloud Storage shortcut and scan it for data quality, you need the storage URL and HMAC access key credentials. Complete the following steps:

1. Select **New shortcut** in the Fabric workspace.
2. Select **Google Cloud Storage** and add the URL, access key ID, and access key shortcut.

    [![Screenshot of GCS shortcut HMAC key.](media/data-quality-self-help/shortcut-gcs-connection-settings.png)](media/data-quality-self-help/shortcut-gcs-connection-settings.png#lightbox)
3. Add the connection URL and storage details.

    [![Screenshot of GCS connection url.](media/data-quality-self-help/shortcut-gcs-connection-url.png)](media/data-quality-self-help/shortcut-gcs-connection-url.png#lightbox)
4. Preview the shortcut in your Fabric workspace.
5. [Start a Data Map scan](data-map-scan-data-sources) of your Google Cloud Storage resource. Use service principal or managed identity authentication.
6. When the Data Map scan finishes, your data asset appears in Unified Catalog.
7. [Associate the asset with a data product](unified-catalog-data-products-create-manage#add-and-remove-data-assets) for curation and data quality assessment.
8. In Unified Catalog, [configure and run a data quality scan](unified-catalog-data-quality-scan) or [run data profiling](unified-catalog-data-quality-profiling) as usual.