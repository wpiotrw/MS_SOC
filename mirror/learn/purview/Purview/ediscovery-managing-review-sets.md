---
title: Manage review sets in eDiscovery (Premium) | Microsoft Learn
description: Learn how to manage review sets so you can analyze, query, view, tag, and export data in an eDiscovery (Premium) case.
canonicalUrl: https://learn.microsoft.com/en-us/purview/ediscovery-managing-review-sets
platformId: a60e7118-c45a-cfcc-e092-0cebda0b6be7
---

# Manage review sets in eDiscovery (Premium)

Caution

Microsoft retired all classic eDiscovery experiences on August 31, 2025. This retirement includes classic [Content Search](ediscovery-content-search-overview), classic [eDiscovery (Standard)](ediscovery-standard-get-started), and classic [eDiscovery (Premium)](ediscovery-overview).

The guidance in this article only applies to organizations hosted in Microsoft 365 operated by 21Vianet (China). If your organization isn't hosted by 21Vianet, use the guidance for the [new eDiscovery experience](edisc) in the [Microsoft Purview portal](https://purview.microsoft.com).

Review sets are a static set of documents where you can analyze, query, view, tag, and export data in a case. For more information about performing these tasks, see:

- [Analyze data in a review set](ediscovery-analyzing-data-in-review-set)
- [Query the data in a review set](ediscovery-review-set-search)
- [View documents in a review set](ediscovery-view-documents-in-review-set)
- [Tag documents in a review set](ediscovery-tagging-documents)
- [Export case data](ediscovery-exporting-data)

## Create a review set

Review sets can be created on the **Review sets** tab by selecting **+ Add review set**.

![Add review set.](media/f45c51d9-585d-47d1-b7fb-0288715e0b6a.png)

On the **Add review set** flyout page, type a name for the review set and then select **Save**. The new review set is displayed in the list on the **Review sets** tab.

![New review set listed on Review set tab.](media/aednewreviewset.png)

There are three different ways to add data to a review set in an eDiscovery (Premium) case.

![Three ways to add to a review sets.](media/1f1f4efd-c03b-4255-bc3d-df358e56549c.png)

1. [Add search results to a review set](ediscovery-add-data-to-review-set)
2. [Load non-Microsoft 365 data into a review set](ediscovery-load-non-office-365-data-into-a-review-set)
3. [Add data to a review set from another review set](ediscovery-add-data-to-review-set-from-another-review-set)

Note

You can't delete items from a review set and you can't delete review sets from a case. To delete a review set (and delete the data in it), you have to delete the eDiscovery (Premium) case the review set is located in. For more information, see [Close or delete an eDiscovery (Premium) case](ediscovery-close-or-delete-case).