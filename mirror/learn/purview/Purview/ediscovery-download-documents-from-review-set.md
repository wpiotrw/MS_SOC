---
title: Download documents from a review set | Microsoft Learn
description: Learn how to select and download content from a review set in eDiscovery (Premium) for presentations or external reviews.
canonicalUrl: https://learn.microsoft.com/en-us/purview/ediscovery-download-documents-from-review-set
platformId: cbc32d4d-8145-49f8-143c-b8eaa77e2739
---

# Download documents from a review set

Caution

Microsoft retired all classic eDiscovery experiences on August 31, 2025. This retirement includes classic [Content Search](ediscovery-content-search-overview), classic [eDiscovery (Standard)](ediscovery-standard-get-started), and classic [eDiscovery (Premium)](ediscovery-overview).

The guidance in this article only applies to organizations hosted in Microsoft 365 operated by 21Vianet (China). If your organization isn't hosted by 21Vianet, use the guidance for the [new eDiscovery experience](edisc) in the [Microsoft Purview portal](https://purview.microsoft.com).

Download offers a simple way to download content from a review set in native format. The download tool in eDiscovery (Premium) uses the browser's data transfer features. A browser prompt appears when a download is ready.

Files downloaded using this method are zipped in a container file, and this file contains item-level files. It means that if you select to download an attachment, you receive the email message with the attachment included. Similarly, if you export an Excel spreadsheet that is embedded in a Word document, the Word document and the embedded Excel spreadsheet are included in the download.

When you download items, the *Last Modified Data* property is preserved and can be viewed as a file property.

Important

Downloading an item from a review set does not preserve the item metadata. Item metadata is only preserved when exporting items from a review set.

To download a review set item from a review set in an eDiscovery (Premium) case, start by selecting the item you want to download and select **Download original** from the item menu.

Important

To download original items from a review set, you must be assigned the *Export* role or be assigned to a role group that includes the *Export* role. For more information about eDiscovery permissions, see [Assign eDiscovery permissions in the Microsoft Purview portal](ediscovery-assign-permissions#rbac-roles-related-to-ediscovery).

To download multiple items from a review set at the same time, select the items you want to download then export the selected documents from the review set.