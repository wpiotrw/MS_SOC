---
layout: Conceptual
title: How Azure applies centrally assigned SQL licenses to hourly usage - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/scope-level/manage-licenses-centrally
breadcrumb_path: /azure/bread/toc.json
feedback_help_link_url: https://learn.microsoft.com/answers/tags/118/azure-cost-management/
feedback_help_link_type: get-help-at-qna
feedback_product_url: https://feedback.azure.com/d365community/forum/748a4eaa-0e25-ec11-b6e6-000d3a4f07b8
feedback_system: Standard
permissioned-type: public
recommendations: true
recommendation_types:
- Training
- Certification
uhfHeaderId: azure
ms.suite: office
adobe-target: true
learn_banner_products:
- azure
description: This article provides a detailed explanation about how Azure applies centrally assigned SQL licenses to hourly usage with Azure Hybrid Benefit.
author: pri-mittal
ms.author: primittal
ms.date: 2026-12-02T00:00:00.0000000Z
ms.topic: concept-article
ms.service: cost-management-billing
ms.subservice: azure-hybrid-benefit
ms.reviewer: primittal
locale: en-us
document_id: 7b4fc5f5-e818-de02-0ea8-60e9d16938ec
document_version_independent_id: c35b9c51-cb07-15e9-964a-10bb53b2a67e
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/scope-level/manage-licenses-centrally.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/scope-level/manage-licenses-centrally
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/scope-level/manage-licenses-centrally.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/cbe4ca68-43ac-4375-aba5-5945a6394c20
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/ced846cc-6a3c-4c8f-9dfb-3de0e90e2742
platformId: b3dcd7fb-dd0e-3992-7d59-9a978c36c247
---

# How Azure applies centrally assigned SQL licenses to hourly usage - Microsoft Cost Management | Microsoft Learn

This article provides details about how centrally managing Azure Hybrid Benefit for SQL Server works. The process starts with an administrator assigning licenses to subscription or a billing account scope.

Each resource reports its usage once an hour using the appropriate full price or pay-as-you-go meters. Internally in Azure, the Usage Application engine evaluates the available normalized cores (NCs) and applies them for that hour. For a given hour of vCore resource consumption, the pay-as-you-go meters are switched to the corresponding Azure Hybrid Benefit meter with a zero ($0) price if there's enough unutilized NCs in the selected scope.

## Scope changes and resource-level Azure Hybrid Benefit

If a subscription selected as the scope of a SQL Server license assignment is deleted or moved to another billing scope, the license assignment automatically changes to **Shared** scope. The assigned licenses can then apply to eligible SQL usage across all subscriptions in the billing account.

Important

Centrally managed Azure Hybrid Benefit overrides resource-level Azure Hybrid Benefit settings for eligible SQL resources in the selected scope. When a license assignment uses shared scope, this override applies across all subscriptions in the billing account. Resource-level settings don't provide additional coverage on top of centrally assigned licenses.

Assign enough qualifying SQL Server licenses centrally for the total eligible SQL usage you want to cover across all subscriptions in the scope, including resources that previously used resource-level Azure Hybrid Benefit. Any usage beyond the centrally assigned license quantity is billed at the appropriate pay-as-you-go rate.

For help determining license quantities, see [Check how many SQL licenses you use before transition](transition-existing#check-how-many-sql-licenses-you-use-before-transition).

## License discount

The following diagram shows the discounting process when there's enough unutilized NCs to discount the entire vCore consumption by all the SQL resources for the hour.

Note

Although the Hyperscale service tier is shown in the diagram, it's no longer available to receive the Azure Hybrid Benefit discount for new Hyperscale databases. Existing Hyperscale single databases with provisioned compute can continue to use Azure Hybrid Benefits to save on compute costs.

Prices shown in the following image are only examples.

[![Diagram showing fully discounted vCore consumption.](media/manage-licenses-centrally/fully-discounted-consumption.svg)](media/manage-licenses-centrally/fully-discounted-consumption.svg#lightbox)

When the vCore consumption by the SQL resources in the scope exceeds the number of unutilized NCs, the excess vCore consumption is billed using the appropriate pay-as-you-go meter. The following diagram shows the discounting process when the vCore consumption exceeds the number of unutilized NCs.

Prices shown in the following image are only examples.

[![Diagram showing partially discounted consumption.](media/manage-licenses-centrally/partially-discounted-consumption.svg)](media/manage-licenses-centrally/partially-discounted-consumption.svg#lightbox)

The Azure SQL resources covered by the assigned Core licenses can vary from hour to hour. The variance depends on what resources run and in what order the automated system processes their usage. However, the system ensures the maximum usage of the assigned SQL licenses in the selected scope. You can monitor the usage using Cost Management. For more information, see [How to track assigned license usage](create-sql-license-assignments#track-assigned-license-use).

The following diagram shows how the assigned SQL Server licenses apply over time to get the maximum Azure Hybrid Benefit allocation.

[![Diagram showing NC use over time.](media/manage-licenses-centrally/ncl-utilization-over-time.png)](media/manage-licenses-centrally/ncl-utilization-over-time.png#lightbox)