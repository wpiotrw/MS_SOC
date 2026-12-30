---
title: Search for Data Products in Unified Catalog | Microsoft Learn
description: Learn how to search for data products and view data assets in Microsoft Purview Unified Catalog.
canonicalUrl: https://learn.microsoft.com/en-us/purview/unified-catalog-data-products-search
platformId: 381cdd53-6f66-25e2-3a00-4bce39d781a5
---

# Search for Data Products in Unified Catalog

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

This article outlines how to search and browse Microsoft Purview Unified Catalog to find data products.

## Prerequisites

To search for data products, you need a [Catalog Reader role](data-governance-roles-permissions#unified-catalog-roles).

## How to search

You can search for data products by using keywords or natural language (preview). To find data products that best fit your business needs, use **Search with natural language (preview)**. Searching with natural language supports data products created in English, French, and Spanish languages, and search terms in the corresponding languages.

The data product search is based on these attributes:

- Data product name, description, and business use.
- Name and description of associated governance domain, glossary terms, CDEs, and OKRs.
- Name and description of contained data assets.

To search for data products in Unified Catalog, select **Discovery**, then select **Data products**.

In the search bar, search by keywords, partial keywords, or natural language search:

- **Partial keyword match**: Enter a partial keyword, and the search returns results that match the partial term. For example, entering *cust* returns results that match *customer*.
- **Exact match with double quotes**: Use double quotes to search for an exact phrase. For example, *"customer profile"* searches for the phrase as a single unit, rather than matching *customer* and *profile* separately.
- **Natural language (preview)**: Select the magnifying glass icon at the end of the search bar, then enter a description of the data you need to find, then press **Enter**. Examples:

    - *I need three years of North American revenue data from finance department to analyze sales trends.*
    - *Find certified master data for customer accounts, which includes customer ID, name, and address.*
    - *I'm working on improving customer satisfaction. Show me Power BI reports of customer rating and feedback.*

A list of search results appears. Select a data product to view its details page. Hover over a search result to see why it was returned. The highlight shows which attributes matched your search query, such as name, description, or term.

You can filter search results by governance domain, data product type, owner, glossary terms, or critical data elements.

Note

Search isn't case sensitive, but spaces within search terms matter. Underscores and other non-space characters are treated as part of the keyword.

## Explore data products by governance domain

You can browse data products in Unified Catalog by governance domain.

1. In the [Microsoft Purview portal](https://purview.microsoft.com/), go to **Discovery** &gt; **Data products**.
2. Select a governed domain under **Explore data products by governance domain**, or select **Explore all** to navigate to a governance domain.
3. When you select a governance domain, a list of its data products appears. Select a data product name from the list to view that product's details page.

## Explore data products by filtering on custom attributes

When you explore data products by governance domains, you can filter your view by [business concept attributes](unified-catalog-attributes-business-concept).

1. In Unified Catalog, go to **Discovery** &gt; **Data products**.
2. Select **Explore all**. You arrive at the **Explore data products by governance domain** page.
3. Select **Add filter**.
4. At **Filter**, select an attribute name from the dropdown list.
5. At **Operator**, select a condition, such as **Equals** or **Starts with**, which varies based on the kinds of values allowed by the attribute.
6. At **Value**, enter your value.
7. Select **Apply**.

## View data product details

A data product details page contains a description, use case, terms of use, and contacts. The page lists the glossary terms, critical data elements (CDE), and data assets that are associated to the data product. Select an asset, term, or CDE to display a flyout with a **View details** button for further details.

## View data asset details

Select a data asset from the data product details page to view a flyout pane with more information. Select **View details** on the flyout pane to open the details page for the data asset.

The data asset details page includes a description and owner, lists the data asset columns, and displays lineage information. The page also lists other data products that contain the data asset.