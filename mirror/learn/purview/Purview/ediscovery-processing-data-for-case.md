---
title: Work with processing errors in eDiscovery (Premium) | Microsoft Learn
description: Overview about processing various forms of data in eDiscovery (Premium).
canonicalUrl: https://learn.microsoft.com/en-us/purview/ediscovery-processing-data-for-case
platformId: 4b2ff18a-ab15-65be-d2af-6a0742dace89
---

# Work with processing errors in eDiscovery (Premium)

Caution

Microsoft retired all classic eDiscovery experiences on August 31, 2025. This retirement includes classic [Content Search](ediscovery-content-search-overview), classic [eDiscovery (Standard)](ediscovery-standard-get-started), and classic [eDiscovery (Premium)](ediscovery-overview).

The guidance in this article only applies to organizations hosted in Microsoft 365 operated by 21Vianet (China). If your organization isn't hosted by 21Vianet, use the guidance for the [new eDiscovery experience](edisc) in the [Microsoft Purview portal](https://purview.microsoft.com).

*Processing* is the process of file identification, expansion of embedded documents and attachments, text extraction, and Optical Character Recognition (OCR) of image files and the subsequent indexing of that content.

When you add custodians and non-custodian data sources to a case on the **Sources** tab, all partially indexed items from Microsoft 365 are processed to make them fully searchable. Likewise, when content is added to a review set from both Microsoft 365 and non-Microsoft 365 data sources, this content is also processed.

The **Processing** tab in eDiscovery (Premium) provides insight into the status of Advanced indexing for different processing scenarios.

For more information, see the following articles:

- [Advanced indexing of custodian data](ediscovery-indexing-custodian-data)
- [Error remediation when processing data](ediscovery-error-remediation-when-processing-data)
- [Single item error remediation](ediscovery-single-item-error-remediation)