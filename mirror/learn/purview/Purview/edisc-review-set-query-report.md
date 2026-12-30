---
title: Use the Query Report to create keyword reports for KeyQL queries | Microsoft Learn
description: Learn how to use the Query Report to generate keyword reports for KeyQL queries in eDiscovery.
canonicalUrl: https://learn.microsoft.com/en-us/purview/edisc-review-set-query-report
platformId: ea727f33-fc5b-0bb9-9fa3-43ab056e32c9
---

# Use the Query Report to create keyword reports for KeyQL queries

When you filter in a review set, it can be difficult to compare filtered results when using multiple saved queries. The Query Report helps you generate and download a consolidated report on multiple queries for a review set. With the consolidated query report, you can quickly see the total count and volume of filtered items on a particular keyword search or multiple compound KeyQL queries.

Select an individual query report item to review specific filtered items. You can select individual items and view the source, plain text, and metadata information for an item.

Tip

Get started with Microsoft Security Copilot to explore new ways to work smarter and faster using the power of AI. Learn more about [Microsoft Security Copilot in Microsoft Purview](copilot-in-purview-overview).

## Create a query report

To create a query report in a review set, complete the following steps:

1. Go to the [Microsoft Purview portal](https://purview.microsoft.com) and sign in with the credentials for a user account assigned eDiscovery permissions.
2. Select the **eDiscovery** solution card, then select **Cases**.
3. Select a case, then select the **Review sets** tab.
4. Select a review set, then select the **All items** tab.
5. Select **Actions** &gt; **Query Report**.
6. On the **Query Report** page, enter your search queries and separate each with a line break (pressing enter on your keyboard). A report is generated for each search query line.

    For example, if you want to filter by:

    - a keyword *confidential* in items for one query,
    - a filter for two keywords *confidential* and *Project Infinity* in items for another query,
    - and filter using a complex KeyQL statement *(((FileClass="Email") AND (InclusiveType="InclusiveMinus" OR InclusiveType="Inclusive")) OR ((FileClass="Attachment") AND (UniqueInEmailSet="true")) OR ((FileClass="Document") AND (MarkAsRepresentative="Unique")) OR (FileClass="Conversations"))* for a third query,

    You would use the following values on separate lines in the **Query Report (preview)** search query field:

    `confidential``confidential AND Project Infinity``(((FileClass="Email") AND (InclusiveType="InclusiveMinus" OR InclusiveType="Inclusive")) OR ((FileClass="Attachment") AND (UniqueInEmailSet="true")) OR ((FileClass="Document") AND (MarkAsRepresentative="Unique")) OR (FileClass="Conversations"))`
7. Select **Generate report**.

The results of the queries are summarized with the following information displayed for each query:

- **KeyQL**: The Keyword Query Language (KeyQL) statement used for the filter query.
- **Locations with hits**: The number of locations with filter query hits.
- **Count**: The number of items in the filter result.
- **Percentage**: The percentage of hits in the total count of items.
- **Size**: The file size of the items with hits.

## Use the Query Report

To view the individual items that the filter queries return, double-select the filter query line in the report. Select an individual item to view item details. The item information is read-only, so you can't annotate, modify, or export these items.

To download the report summary information for the filter queries, select **Download report** to create a .csv file containing the report summary information. When you exit the Query Report, the filter queries aren't saved.