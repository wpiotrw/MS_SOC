---
layout: Conceptual
title: Understand your Microsoft Partner Agreement invoice in Azure - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/mpa-invoice-terms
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
description: Learn how to read and understand your Microsoft Partner Agreement bill in Azure
author: diberry
ms.reviewer: jkinma
ms.service: cost-management-billing
ms.subservice: billing
ms.topic: reference
ms.date: 2026-01-20T00:00:00.0000000Z
ms.author: diberry
service.tree.id: 95459a4b-434c-4f83-879b-aa5f509fc7fa
locale: en-us
document_id: 48b2d2b3-48f4-20f1-35e7-8f7cf811c685
document_version_independent_id: 38a86a91-0194-73b0-c662-4c0d092100c4
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/understand/mpa-invoice-terms.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/understand/mpa-invoice-terms
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/understand/mpa-invoice-terms.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/1d9b4802-f23d-41f1-9e27-65deeceacb8d
- https://authoring-docs-microsoft.poolparty.biz/devrel/fcc3cd4a-59ea-47a2-9cc1-784142a5a25d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/820483fb-3aa1-4b86-bc99-9a906a24f579
- https://authoring-docs-microsoft.poolparty.biz/devrel/d7a55faf-a992-4e27-aa3a-eadc9830e778
platformId: 0614209d-f0da-67b1-98a8-3adc1ce68752
---

# Understand your Microsoft Partner Agreement invoice in Azure - Microsoft Cost Management | Microsoft Learn

This article applies to an Azure billing account for a Microsoft Partner Agreement. Check if you have access to a Microsoft Partner Agreement.

Your invoice provides a summary of your charges and instructions for payment. It’s available for download in the Portable Document Format (.pdf) from the [Azure portal](https://portal.azure.com/) or can be sent via email. For more information, see [View and download your Microsoft Azure invoice](download-azure-invoice).

The following sections list important terms that you see on your invoice and provide descriptions for each term.

## Billing period

You are invoiced on a monthly basis. Charges that occur between the end of the billing period and the invoice date are included in the next month's invoice, since they are in the next billing period. The billing period start and end dates for each invoice are listed in the invoice PDF above **Billing Summary**.

## Invoice summary

The **Invoice Summary** is at the top of the first page and shows information about your billing profile and how you pay.

| Term | Description |
| --- | --- |
| Sold to | Address of your legal entity, found in billing account properties |
| Bill to | Billing address of the billing profile receiving the invoice, found in billing profile properties |
| Billing Profile | The name of the billing profile receiving the invoice |
| P.O. number | An optional purchase order number, assigned by you for tracking |
| Invoice number | A unique, Microsoft-generated invoice number used for tracking purposes |
| Invoice date | Date that the invoice is generated, typically five to 12 days after end of the Billing cycle. You can check your invoice date in billing profile properties. |
| Payment terms | How you pay for your Microsoft bill. *Net 60 days* means you pay within 60 days of the invoice date. |

## Billing summary

The **Billing Summary** shows the charges against the billing profile since the previous billing period, any credits that were applied, tax, and the total amount due.

| Term | Description |
| --- | --- |
| Charges | Total number of Microsoft charges for this billing profile since the last billing period |
| Credits | Credits you received from returns |
| Azure credits applied | Azure credits that are automatically applied to Azure charges each billing period |
| Subtotal | The pre-tax amount due |
| Tax | The type and amount of tax that you pay, depending on the country/region of your billing profile. If you don't have to pay tax, then you won't see tax on your invoice. |
| Estimated total savings | The estimated total amount you saved from effective discounts. If applicable, effective discount rates are listed beneath the purchase line items in Details by Invoice Section. |

## Billing details by product

The **Billing details by product** section lists the total charges for each product associated with this billing profile. You can view a daily breakdown of each product's charges in the Azure usage and charges CSV. To learn about reconciling the invoice pdf with the Azure usage and charges CSV, see [understand your Microsoft Partner Agreement bill](review-partner-agreement-bill).

## How to pay

At the bottom of the invoice, there are instructions for paying your bill. You can pay by wire within 60 days of your invoice date.

## Publisher information

If you have third-party services in your bill, the name and address of each publisher is listed at the bottom of your invoice.

## Check access to a Microsoft Partner Agreement

Check the agreement type to determine whether you have access to a billing account for a Microsoft Partner Agreement.

1. Sign in to the Azure portal.
2. Search on **Cost Management + Billing**.

    ![Screenshot that shows an Azure portal search for Cost Management + Billing.](../../includes/media/billing-check-mpa/search-cmb.png)
3. If you have access to just one billing scope, select **Properties** from the left-hand side. You have access to a billing account for a Microsoft Partner Agreement if the billing account type is **Microsoft Partner Agreement**.

    ![Screenshot that shows microsoft partner agreement in properties page](../../includes/media/billing-check-mpa/mpa-property.png)
4. If you have access to multiple billing scopes, check the type in the billing account column. You have access to a billing account for a Microsoft Partner Agreement if the billing account type for any of the scopes is **Microsoft Partner Agreement**.

    ![Screenshot that shows microsoft partner agreement in billing account list page](../../includes/media/billing-check-mpa/mpa-in-the-list.png)

## Need help? Contact us.

If you have questions or need help, [create a support request](https://go.microsoft.com/fwlink/?linkid=2083458).