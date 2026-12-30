---
title: Connect to Azure Data Share | Microsoft Learn
description: This article describes how to connect an Azure Data Share account with Microsoft Purview to search assets and track data lineage.
canonicalUrl: https://learn.microsoft.com/en-us/purview/legacy/how-to-link-azure-data-share
platformId: 6033a107-7b6b-5ef5-3118-aabda7691fe2
---

# Connect to Azure Data Share

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Note

Microsoft Purview Data Catalog (classic), Data Health Insights (classic), and Purview Workflow (classic) are no longer taking on new customers and these services, previously Azure Purview, are now in customer support mode.

This article discusses how to connect your [Azure Data Share](/en-us/azure/data-share/overview) account with Microsoft Purview and govern the shared datasets (both outgoing and incoming) in your data estate. Various data governance personas can discover and track lineage of data across boundaries like organizations, departments and even data centers.

Important

- This article is about lineage for the [Azure Data Share service](/en-us/azure/data-share/overview). If you are using data sharing in Microsoft Purview, use this article for lineage: [Microsoft Purview Data Sharing lineage](../how-to-lineage-purview-data-sharing).
- Data sharing is accessed through the [classic Microsoft Purview governance portal](../use-microsoft-purview-governance-portal): https://web.purview.azure.com

## Common scenarios

Data Share Lineage is aimed to provide detailed information for root cause analysis and impact analysis.

### Scenario 1: 360 view of datasets shared in/out for a partner organization or internal department

Data officers can see a list of all datasets that are bi-directionally shared with their partner organizations. They can search and discover the datasets by organization name and see a complete view of all outgoing and incoming shares.

### Scenario 2: Root cause analysis - upstream dependency on datasets coming into organization (consumer view of incoming shares)

A report has incorrect information because of upstream data issues from an external Data Share account. The data engineers can understand upstream failures, be informed about the reasons, and further contact the owner of the share to fix the issues causing their data discrepancy.

### Scenario 3: Impact analysis on datasets going outside organization (provider view of outgoing shares)

Data producers want to know who will be impacted upon making a change to their dataset. Using lineage, a data producer can easily understand the impact of the downstream internal or external partners who are consuming data using Azure Data Share.

## Azure Data Share and Microsoft Purview connected experience

To connect your Azure Data Share and Microsoft Purview account, do the following:

1. Create a Microsoft Purview account. All the Data Share lineage information will be collected by a Microsoft Purview account. You can use an existing one or create a new Microsoft Purview account.
2. Connect your Azure Data Share to your Microsoft Purview account.

    1. In the Microsoft Purview governance portal, you can go to **Management Center** and connect your Azure Data Share under the **External connections** section.
    2. Select **+ New** on the top bar, find your Azure Data Share in the pop-up side bar and add the Data Share account. Run a snapshot job after connecting your Data Share to Microsoft Purview account, so that the Data Share assets and lineage information is visible in Microsoft Purview.

        ![Screenshot of the management center to link Azure Data Share.](../media/how-to-link-azure-data-share/connect-to-data-share.png)
3. Execute your snapshot in Azure Data Share.

    - Once the Azure Data share connection is established with Microsoft Purview, you can execute a snapshot for your existing shares.
    - If you don’t have any existing shares, go to the Azure Data Share portal to [share your data](/en-us/azure/data-share/share-your-data)[and subscribe to a data share](/en-us/azure/data-share/subscribe-to-data-share).
    - Once the share snapshot is complete, you can view associated Data Share assets and lineage in Microsoft Purview.
4. Discover Data Share accounts and share information in your Microsoft Purview account.

    - In the home page of Microsoft Purview account, select **Browse by asset type** and select the **Azure Data Share** tile. You can search for an account name, share name, share snapshot, or partner organization. Otherwise apply filters on the Search result page for account name, share type (sent vs received shares).

        ![Screenshot of Azure Data share in the search result page.](../media/how-to-link-azure-data-share/azure-data-share-search-result-page.png)

    Important

    For Data Share assets to show in Microsoft Purview, a snapshot job must be run after you connect your Data Share to Microsoft Purview.
5. Track lineage of datasets shared with Azure Data Share.

    - From the Microsoft Purview search result page, choose the Data share snapshot (received/sent) and select the **Lineage** tab, to see a lineage graph with upstream and downstream dependencies.

    ![Screenshot of the lineage of datasets shared using Azure Data Share.](../media/how-to-link-azure-data-share/azure-data-share-lineage.png)