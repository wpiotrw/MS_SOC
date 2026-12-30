---
title: Data Observability in Microsoft Purview Unified Catalog (preview) | Microsoft Learn
description: Learn about data observability (preview) in Microsoft Purview Unified Catalog.
canonicalUrl: https://learn.microsoft.com/en-us/purview/unified-catalog-observability
platformId: 2de10a18-45bb-c4a3-8e68-235f02e55e51
---

# Data Observability in Microsoft Purview Unified Catalog (preview)

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Data observability in Microsoft Purview Unified Catalog provides a bird's eye view into the health of the data estate as data flows between sources. Data stewards, experts, and those accountable for data health can view their data estate in a single screen, providing the ability to view the lineage of data assets all the way up to the structure of the governance domains. This single view helps users understand where data starts and ends, what the issues are, and where there's an effect on reporting obligations.

## How data observability works

The visualizations in data observability bring together all of the metadata from Microsoft Purview Unfiied Catalog for things like technical data lineage and data quality. Data observability provides contextual views and on-demand custom views in a single diagram.

Having the right view of the metadata in a single place allows you to dig into questions about how data quality is changing across your data estate, and how your data's being used and by whom. Viewing the entire data estate at one time enables the central data team or federated data teams to quickly identify improvements in metadata, ownership, data quality, or data architecture.

Note

Data observability doesn't create any of the lineage or metadata used in the visualization. If you haven't added lineage, or haven't yet created governance domains and business concepts, the screen shows a limited amount of the data estate to view.

## Where observability shows up in Unified Catalog

You see an **Observability** tab when you look at a details page for a governance domain, a data product, and a glossary term. Also, the **Data observability (preview)** page under **Health management** in the left navigation provides a custom view of your entire data estate. See [Observability views](unified-catalog-observability-views) for details.

Note

You need certain roles to see and work with data observability. See [Unified Catalog roles](data-governance-roles-permissions#unified-catalog-roles) for details.