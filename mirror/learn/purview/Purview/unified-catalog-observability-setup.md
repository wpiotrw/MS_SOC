---
title: Observability Setup in Microsoft Purview Unified Catalog (preview) | Microsoft Learn
description: Learn how to configure settings for observability (preview) in Microsoft Purview Unified Catalog.
canonicalUrl: https://learn.microsoft.com/en-us/purview/unified-catalog-observability-setup
platformId: 45109820-19dd-09b2-86c0-b31dd03f0586
---

# Observability Setup in Microsoft Purview Unified Catalog (preview)

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

To start generating visualizations in Microsoft Purview Unified Catalog, complete the following setup steps. This setup enables two snapshot jobs that collect metadata needed to render the diagrams.

## Prerequisites

1. Assign the Data Governance Administrator role in the [Data Governance role group](data-governance-roles-permissions#tenant-level-role-groups).
2. Create assets in Microsoft Purview Data Map, and create governance domains and concepts in the Unified Catalog.

## Setup steps

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com) using credentials for a *Data Governance Administrator* role.
2. Go to **Settings**, then select **Unified Catalog**.
3. Select **Data Observability**.
4. Select **Enable** next to the **Catalog Snapshot Job** heading.
5. Select **Enable** next to the **Data Quality Snapshot Job** heading.

The snapshot jobs take a few minutes to run before the visualizations are enabled. The catalog snapshot job refreshes the view of metadata and lineage every 1440 minutes. The data quality snapshot job refreshes the view of data quality scores every 10 minutes.

Important

There's a known limitation in browser performance that prevents rendering a large snapshot of more than 500 MB.

Tip

You don't have to enable the data quality snapshot job if you're not working on data quality. You can turn on this job later.