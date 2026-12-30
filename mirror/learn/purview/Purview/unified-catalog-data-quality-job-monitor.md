---
title: Monitor Data Quality Jobs in Unified Catalog | Microsoft Learn
description: Learn how data quality stewards can monitor data quality profiling and scanning jobs in Microsoft Purview Unified Catalog.
canonicalUrl: https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-job-monitor
platformId: b86fdfdd-f2e2-194b-3072-d4cd3b27e3f9
---

# Monitor Data Quality Jobs in Unified Catalog

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Data quality job monitoring enables [data quality stewards](data-gov-classic-permissions#roles) to see the progress of [data profiling](unified-catalog-data-quality-profiling), [data quality rule generation](unified-catalog-data-quality-rules), and [data quality scanning jobs](unified-catalog-data-quality-scan). You can view the progress of both manually configured and scheduled jobs from the data quality monitoring page.

## Browse data quality job status

1. In Microsoft Purview Unified Catalog, select **Health Management**, then select **Data quality**.
2. Select a **governance domain**.
3. From the **Manage** dropdown menu, select **Monitoring**.
4. The **Activities** tab shows a summary of all activities. Use the filters to scope your view by submit time, status, activity type, scan type, or scan name. Select the activity for more details.
5. You can switch between governance domains from this menu, using the governance domain tab next to the page title.
6. Select the **Scan** tab to see the progress of scheduled scans.
7. Select and open a completed job for a data asset. Under **Scan details**, you can view the processing units consumed at **PU consumed**. To calculate the cost of the data quality job, multiply the **PU consumed** with SKU cost.