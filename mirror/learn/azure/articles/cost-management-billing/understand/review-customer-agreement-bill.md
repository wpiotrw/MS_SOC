---
layout: Conceptual
title: Review your Microsoft Customer Agreement bill - Azure - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/review-customer-agreement-bill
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
description: Learn how to review your bill and resource usage and to verify charges for your Microsoft Customer Agreement invoice.
author: diberry
ms.reviewer: jkinma
ms.service: cost-management-billing
ms.subservice: billing
ms.topic: tutorial
ms.date: 2026-04-29T00:00:00.0000000Z
ms.author: diberry
ms.custom: sfi-image-nochange
service.tree.id: 95459a4b-434c-4f83-879b-aa5f509fc7fa
locale: en-us
document_id: a92d5544-599b-ea4b-6fd5-2dec5727fde4
document_version_independent_id: 18056514-e8b9-b16b-90b2-016a0ee396b1
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/understand/review-customer-agreement-bill.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/understand/review-customer-agreement-bill
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/understand/review-customer-agreement-bill.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/970f20f1-2f12-4aa9-9c95-c00fe1f5e722
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/fcc3cd4a-59ea-47a2-9cc1-784142a5a25d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/432c4950-b799-4ed5-93d5-b9b2934edf7d
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/d7a55faf-a992-4e27-aa3a-eadc9830e778
platformId: f7199e42-45a5-e7c2-af47-a4d9a2b12f0c
---

# Review your Microsoft Customer Agreement bill - Azure - Microsoft Cost Management | Microsoft Learn

You can review the charges on your invoice by analyzing the individual transactions. In the billing account for a Microsoft Customer Agreement, an invoice is generated every month for each billing profile. The invoice includes all charges for consumption-based subscriptions from the previous month. You can view your invoices in the Azure portal and compare the charges to the usage detail file.

This tutorial applies only to Azure customers with a Microsoft Customer Agreement.

In this tutorial, you learn how to:

- Review invoiced transactions in the Azure portal
- Review pending charges to estimate your next invoice
- Analyze your Azure usage charges

## Prerequisites

You must have a billing account for a Microsoft Customer Agreement.

You must have access to a Microsoft Customer Agreement. You must be a billing profile Owner, Contributor, Reader, or Invoice manager to view billing and usage information. To learn more about billing roles for Microsoft Customer Agreements, see [Billing profile roles and tasks](../manage/understand-mca-roles#billing-profile-roles-and-tasks).

It must be more than 30 days from the day that you subscribed to Azure. Azure bills you at the end of your invoice period.

## Sign in to Azure

- Sign in to the [Azure portal](https://portal.azure.com).

## Check access to a Microsoft Customer Agreement

To determine whether you have access to a billing account for a Microsoft Customer Agreement, check the agreement type:

1. Go to the Azure portal. Search for and select **Cost Management + Billing**.

    [![Screenshot that shows a search for Cost Management + Billing.](../../includes/media/billing-check-mca/billing-search-cost-management-billing.png)](../../includes/media/billing-check-mca/billing-search-cost-management-billing.png#lightbox)
2. If you have access to just one billing scope, select **Settings** &gt; **Properties**. You have access to a billing account for a Microsoft Customer Agreement if the billing account type is **Microsoft Customer Agreement**.

    [![Screenshot of the Azure portal that shows a billing account type of Microsoft Customer Agreement for a single billing scope.](../../includes/media/billing-check-mca/billing-mca-property.png)](../../includes/media/billing-check-mca/billing-mca-property.png#lightbox)

    If you have access to multiple billing scopes, check the type in the **Billing account type** column. You have access to a billing account for a Microsoft Customer Agreement if the billing account type for any of the scopes is **Microsoft Customer Agreement**.

    [![Screenshot of the Azure portal that shows a billing account type of Microsoft Customer Agreement for multiple billing scopes.](../../includes/media/billing-check-mca/billing-mca-in-the-list.png)](../../includes/media/billing-check-mca/billing-mca-in-the-list.png#lightbox)

## Review invoiced transactions in the Azure portal

In the Azure portal, select **All transactions** from the left side of the page. Depending on your access, you might have to select a billing account, billing profile, or an invoice section and then select **All transactions**.

The All transactions page displays the following information:

![Screenshot that shows the billed transactions list.](media/review-customer-agreement-bill/mca-billed-transactions-list.png)

| Column | Definition |
| --- | --- |
| Date | The date of transaction |
| Invoice ID | The identifier for the invoice on which the transaction got billed. If you submit a support request, share the ID with Azure support to expedite your support request |
| Transaction type | The type of transaction like purchase, cancel, and usage charges |
| Product family | The category of product like compute for Virtual machines or database for Azure SQL database |
| Product sku | A unique code identifying the instance of your product |
| Amount | The amount of transaction |
| Invoice section | The transaction shows up on this section of billing profile's invoice |
| Billing profile | The transaction shows up on this billing profile's invoice |

Search for an invoice ID to filter the transactions for the invoice.

### View transactions by invoice sections

Invoice sections help you organize the costs for a billing profile's invoice. For more information. When an invoice is generated, charges for all the sections in the billing profile are shown on the invoice.

The following image shows charges for the Accounting Dept invoice section on a sample invoice.

![Screenshot showing the details by invoice section information.](media/review-customer-agreement-bill/invoicesection-details.png)

When you identify the charges for an invoice section, you can view the transactions in the Azure portal to understand the charges.

To view transactions for an invoice, go to the All transactions page in the Azure portal.

Filter by the invoice section name to view transactions.

## Review pending charges to estimate your next invoice

In the billing account for a Microsoft Customer Agreement, charges are estimated and considered pending until they're invoiced. You can view pending charges in the Azure portal to estimate your next invoice. Pending charges are estimated and they don't include tax. The actual charges on your next invoice will vary from the pending charges.

### View summary of pending charges

Sign in to the [Azure portal](https://portal.azure.com).

Select a billing profile. Depending on your access, you might have to select a billing account. From the billing account, select **Billing profiles** then select a billing profile.

Select the **Summary** tab from the top of the screen.

The charges section display the month-to-date and last month's charges.

![Screenshot showing a billing profile summary.](media/review-customer-agreement-bill/mca-billing-profile-summary.png)

The month-to-date charges are the pending charges for the current month and are billed when the invoice is generated for the month. If the invoice for last month is still not generated, then last month's charges are also pending and will appear on your next invoice.

### View pending transactions

When you identify pending charges, you can understand the charges by analyzing the individual transactions that contributed to the charges. At this point, pending usage charges aren't displayed on the All transaction page. You can view the pending usage charges on the Azure subscriptions page.

Sign in to the [Azure portal](https://portal.azure.com).

In the Azure portal, type *cost management + billing* in the search box and then select **Cost Management + Billing**.

Select a billing profile. Depending on your access, you might have to select a billing account. From the billing account, select **Billing profiles** then select a billing profile.

Select **All transactions** from the left side of the page.

Search for *pending*. Use the **Timespan** filter to view pending charges for current or last month.

![Screenshot showing the pending transactions list.](media/review-customer-agreement-bill/mca-pending-transactions-list.png)

### View pending usage charges

Sign in to the [Azure portal](https://portal.azure.com).

In the Azure portal, type *cost management + billing* in the search box and then select **Cost Management + Billing**.

Select a billing profile. Depending on your access, you might have to select a billing account. From the billing account, select **Billing profiles** then select a billing profile.

Select **All subscriptions** on the left side of the page.

The Azure subscriptions page displays the current and last month's charges for each subscription in the billing profile. The month-to-date charges are the pending charges for the current month and are billed when the invoice is generated for the month. If the invoice for last month is still not generated, then last month's charges are also pending.

![Screenshot showing subscriptions with month-to-date charges and last month's charges.](media/review-customer-agreement-bill/mca-billing-profile-subscriptions-list.png)

## Analyze your Azure usage charges

Use the Azure usage and charges CSV file to analyze your usage-based charges. You can download the file for an invoice or for pending charges.

### Download your invoice and usage details

Depending on your access, you might need to select the billing account or billing profile in Cost Management + Billing. In the left menu, select **Invoices** under **Billing**. In the invoice grid, find the row of the invoice you want to download. Select the download symbol or ellipsis (**...**) at the end of the row. In the Download box, download the usage details file and invoice.

Typically, the usage file is ready within 72 hrs after the invoice is issued. It then takes a few minutes to prepare the CSV file for download.

### View detailed usage by invoice section

You can filter the Azure usage and charges file to reconcile the usage charges for your invoice sections.

The following information walks you through reconciling compute charges for the Accounting Dept invoice section:

![Screenshot showing the details by invoice section.](media/review-customer-agreement-bill/invoicesection-details.png)

| Invoice PDF | Azure usage and charges CSV |
| --- | --- |
| Accounting Dept | invoiceSectionName |
| Usage Charges - Microsoft Azure Plan | productOrderName |
| Compute | serviceFamily |

Filter the **invoiceSectionName** column in the CSV file to **Accounting Dept**. Filter the **productOrderName** column in the CSV file to **Microsoft Azure Plan**. Next, filter the **serviceFamily** column in the CSV file to **Microsoft.Compute**.

![Screenshot showing the usage and charges file filtered by invoice section.](media/review-customer-agreement-bill/billing-usage-file-filtered-by-invoice-section.png)

### View detailed usage by subscription

You can filter the Azure usage and charges CSV file to reconcile usage charges for your subscriptions. When you identify charges for a subscription, use the Azure usage and charges CSV file to analyze the charges.

The following image shows the list of subscriptions in the Azure portal.

![Screenshot showing the list of subscriptions in the Azure portal with one subscription called out.](media/review-customer-agreement-bill/mca-billing-profile-subscriptions-list-highlighted.png)

Filter the **subscriptionName** column in the Azure usage and charges CSV file to **WA\_Subscription** to view the detailed usage charges for WA\_Subscription.

![Screenshot that shows the usage and charges file filtered by subscription.](media/review-customer-agreement-bill/billing-usage-file-filtered-by-subscription.png)

## Pay your bill

Instructions for paying your bill are shown at the bottom of the invoice. [Learn how to pay](mca-understand-your-invoice#how-to-pay).

If you already paid your bill, you can check the status of the payment on the Invoices page in the Azure portal.