---
layout: Conceptual
title: View tax documents for your Azure invoice - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/mca-download-tax-document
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
description: Learn how to view and download tax receipts for your billing profile.
author: diberry
ms.reviewer: jkinma
ms.service: cost-management-billing
ms.topic: concept-article
ms.date: 2026-04-29T00:00:00.0000000Z
ms.subservice: billing
ms.author: diberry
service.tree.id: 95459a4b-434c-4f83-879b-aa5f509fc7fa
locale: en-us
document_id: adae70b6-e430-10fc-7903-6048e1d99229
document_version_independent_id: b1fe3a8e-6086-eee5-814e-036fe32801b2
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/understand/mca-download-tax-document.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/understand/mca-download-tax-document
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/understand/mca-download-tax-document.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/1d9b4802-f23d-41f1-9e27-65deeceacb8d
- https://authoring-docs-microsoft.poolparty.biz/devrel/fcc3cd4a-59ea-47a2-9cc1-784142a5a25d
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/820483fb-3aa1-4b86-bc99-9a906a24f579
- https://authoring-docs-microsoft.poolparty.biz/devrel/d7a55faf-a992-4e27-aa3a-eadc9830e778
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
platformId: 0d4c5df6-dff5-b479-8b2d-558baffdf907
---

# View tax documents for your Azure invoice - Microsoft Cost Management | Microsoft Learn

You can download tax documents for your Azure invoice if you have access to invoices in the Azure portal. Only certain roles have access to invoices, such as the Account Administrator. If you have a Microsoft Customer Agreement, you must be a Billing profile Owner, Contributor, Reader, or Invoice manager to download invoices and tax documents. If you have Microsoft Partner Agreement, you must have the Admin Agent or [billing admin](/en-us/partner-center/account-settings/permissions-overview#billing-admin-role) role in the partner organization. Check your billing account type to see what permissions you need to download tax documents.

## View and download tax documents

1. Sign-in to the [Azure portal](https://portal.azure.com).
2. Search for *Cost Management + Billing*.
3. Depending on your access, you might need to select a Billing account or Billing profile.
4. In the left menu, select **Invoices** under **Billing**.
5. In the invoice grid, find the row of the invoice corresponding to the tax document you want to download.
6. Select the download icon or the ellipsis (`...`) at the end of the row.
7. Select **Tax document** in the download menu. Depending on the country/region of your billing profile, you might see more than one tax document per invoice.

## Check billing account type

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for and select **Cost Management + Billing**.

    [![Screenshot that shows an Azure portal search for Cost Management and Billing.](../../includes/media/billing-check-account-type/billing-search-cost-management-billing.png)](../../includes/media/billing-check-account-type/billing-search-cost-management-billing.png#lightbox)
3. If you have access to just one billing scope, select **Properties** from the left menu.

    The **Type** value on the **Properties** pane determines the type of your account. It can be Microsoft Online Subscription Program, Enterprise Agreement, Microsoft Customer Agreement, or Microsoft Partner Agreement. To learn more about the types of billing accounts, see [View your billing accounts in the Azure portal](../manage/view-all-accounts).

    [![Screenshot that shows Microsoft Customer Agreement on the Properties pane.](../../includes/media/billing-check-account-type/billing-mca-property.png)](../../includes/media/billing-check-account-type/billing-mca-property.png#lightbox)

    If you have access to multiple billing scopes, select **Billing scopes** from the left menu, and then check the type in the **Billing account type** column.

    [![Screenshot that shows billing account types for multiple billing scopes.](../../includes/media/billing-check-account-type/billing-account-type-in-the-list.png)](../../includes/media/billing-check-account-type/billing-account-type-in-the-list.png#lightbox)