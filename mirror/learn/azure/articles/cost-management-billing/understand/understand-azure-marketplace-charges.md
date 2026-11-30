---
layout: Conceptual
title: Understand your Azure external service charges - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/understand-azure-marketplace-charges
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
description: Learn about billing of external services, formerly known as Marketplace, charges in Azure.
author: diberry
ms.author: diberry
ms.reviewer: jkinma
ms.service: cost-management-billing
ms.subservice: billing
ms.topic: concept-article
ms.date: 2026-04-29T00:00:00.0000000Z
ms.custom:
- build-2025
- sfi-image-nochange
service.tree.id: 95459a4b-434c-4f83-879b-aa5f509fc7fa
locale: en-us
document_id: 199035cc-dc5e-416f-bce2-31e135e970cd
document_version_independent_id: 03942194-fb02-17d2-1fcd-51934df5f79e
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/understand/understand-azure-marketplace-charges.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/understand/understand-azure-marketplace-charges
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/understand/understand-azure-marketplace-charges.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/5e44decf-e201-4396-9baa-d26b1372789f
- https://authoring-docs-microsoft.poolparty.biz/devrel/970f20f1-2f12-4aa9-9c95-c00fe1f5e722
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/66922d0c-a09e-47eb-8764-2aa2d787014d
- https://authoring-docs-microsoft.poolparty.biz/devrel/432c4950-b799-4ed5-93d5-b9b2934edf7d
platformId: 68b06902-a548-abb3-76b5-e1891d28891a
---

# Understand your Azure external service charges - Microsoft Cost Management | Microsoft Learn

Third-party software vendors in the Azure Marketplace publish external services. For example, SendGrid is an external service that you can purchase in Azure, but Microsoft doesn't publish it. Some Microsoft products are sold through Azure Marketplace, too.

## How external services are billed

- If you have a Microsoft Customer Agreement (MCA), your third-party services are billed similar to your first-party services. Usage-based services are billed with the rest of your Azure services. Seat-based subscriptions are billed the day after purchase. Check your billing account type to see if you have access to an MCA or MPA.
- If you have a Microsoft Partner Agreement (MPA), your third-party services are billed with the rest of your Azure services. Check your billing account type to see if you have access to an MCA or MPA.
- If you don't have an MCA or MPA, your external services are billed separately from your Azure services. You receive two invoices each billing period: one invoice for Azure services and another for Marketplaces purchases.
- Each external service has a different billing model. Some services are billed in a pay-as-you-go fashion while others have monthly charges that are fixed.
- You can't use monthly free credits for external services. If you're using an Azure subscription that includes [free credits](https://azure.microsoft.com/pricing/spending-limits/), they can't be applied to charges from external services. When you provision a new external service or resource, a warning is shown. You can choose to continue with the provisioning or cancel it.

## External spending for EA customers

EA customers can see external service spending in the [Azure portal](https://portal.azure.com). To view and download Azure Marketplace charges, navigate to the **Usage + charges** menu.

## View and download invoices for external services

If you have a Microsoft Customer Agreement (MCA) or Microsoft Partner Agreement (MPA), your third-party services are billed same as the rest of your first-party services. Check your billing account type to see if you have access to an MCA or MPA. If you do, see [View and download invoices in the Azure portal](download-azure-invoice) to see your third-party charges.

If you don't have an MCA or MPA, you have separate invoices for third-party charges.

Azure Marketplace charges are shown in your local currency.

You can view and download your Azure Marketplace invoices from the Azure portal by following these steps:

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for **Cost Management + Billing**.
3. In the left menu, select **Invoices**.
4. In the subscription drop-down, select the subscription associated with your Marketplace services.
5. Review the **Type** column in the list of invoices. If an invoice is for a Marketplace service, the type is **Azure Marketplace and Reservations**.

    ![Screenshot showing billing invoices with Azure Marketplace and Reservations highlighted.](media/understand-azure-marketplace-charges/marketplace-type-twd.png)
6. To filter by type so that you're only looking at invoices for Azure Marketplace and Reservations, select the **Type** filter. Then select **Azure Marketplace and Reservations** in the drop-down.

    ![Screenshot showing the Azure Marketplace and Reservation selected in the drop-down.](media/understand-azure-marketplace-charges/type-filter.png)
7. Select the download symbol for the invoice that you want to download.

    ![Screenshot showing the download symbol selected for invoice.](media/understand-azure-marketplace-charges/download-icon-marketplace.png)
8. Under **Invoice**, select the blue **Download** button.

    ![Screenshot showing where to select Download.](media/understand-azure-marketplace-charges/invoice-download-marketplace.png)

## Pay for external services in the Azure portal

If you have a Microsoft Customer Agreement (MCA) or Microsoft Partner Agreement (MPA), your third-party services are billed with the rest of your first-party services. Check your billing account type to see if you have access to an MCA or MPA. If you do, you can pay for your entire invoice in the Azure portal by following the steps in [Pay your bill for Microsoft Azure](pay-bill).

If you don't have an MCA or MPA, you can pay for your Marketplace invoices in the Azure portal by following these steps:

1. Follow the steps in the previous section, View and download invoices for external services, to find your Marketplace invoices.
2. Select the blue **Pay now** link for the invoice you want to pay.

    ![Screenshot showing Pay now link selected in invoices grid.](media/understand-azure-marketplace-charges/pay-now-twd.png)

    Note

    You will only see the **Pay now** link if the type of your invoice is **Azure Marketplace and Reservations** and the invoice payment status is due or past due.
3. In the new page, select the blue **Select payment method** link.

    ![Screenshot showing the Select payment method option on the Pay now page.](media/understand-azure-marketplace-charges/select-payment-method-pay-now-twd.png)
4. After selecting a payment method, select the blue **Pay now** button in the bottom left of the page. ![Screenshot showing Pay now selected.](media/understand-azure-marketplace-charges/pay-now-button-twd.png)

## Change default payment for external services

When purchasing an external service, you choose an Azure subscription for the resource. The payment method of the selected Azure subscription becomes the payment method for the external service. To change the payment method for an external service, you must [change the payment method of the Azure subscription](../manage/change-credit-card) tied to that external service. You can figure out which subscription your external service order is tied to by following these steps:

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Select **All Resources** in the left navigation menu. ![Screenshot showing the All resources page.](media/understand-azure-marketplace-charges/all-resources.png)
3. Search for your external service.
4. Look for the name of the subscription in the **Subscription** column. ![Screenshot showing the subscription name for resource.](media/understand-azure-marketplace-charges/sub-selected.png)
5. Select the subscription name and [update the active payment method](../manage/change-credit-card).

## Cancel an external service order

If you want to cancel your external service order, delete the resource in the [Azure portal](https://portal.azure.com).

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Select **All Resources** in the left navigation menu. ![Screenshot showing the All resource page with an external service order.](media/understand-azure-marketplace-charges/all-resources.png)
3. Search for your external service.
4. Check the box next to the resource you want to delete.
5. Select **Delete** in the command bar. ![Screenshot showing the All resources page where you select Delete.](media/understand-azure-marketplace-charges/delete-button.png)
6. Type *'Yes'* in the confirmation windows. ![Screenshot showing the Delete resources page where you type Yes to delete the resource.](media/understand-azure-marketplace-charges/delete-resource.png)
7. Select **Delete**.

## Check billing account type

To determine whether you have access to a billing account for a Microsoft Customer Agreement, check the agreement type:

1. Go to the Azure portal. Search for and select **Cost Management + Billing**.

    [![Screenshot that shows a search for Cost Management + Billing.](../../includes/media/billing-check-mca/billing-search-cost-management-billing.png)](../../includes/media/billing-check-mca/billing-search-cost-management-billing.png#lightbox)
2. If you have access to just one billing scope, select **Settings** &gt; **Properties**. You have access to a billing account for a Microsoft Customer Agreement if the billing account type is **Microsoft Customer Agreement**.

    [![Screenshot of the Azure portal that shows a billing account type of Microsoft Customer Agreement for a single billing scope.](../../includes/media/billing-check-mca/billing-mca-property.png)](../../includes/media/billing-check-mca/billing-mca-property.png#lightbox)

    If you have access to multiple billing scopes, check the type in the **Billing account type** column. You have access to a billing account for a Microsoft Customer Agreement if the billing account type for any of the scopes is **Microsoft Customer Agreement**.

    [![Screenshot of the Azure portal that shows a billing account type of Microsoft Customer Agreement for multiple billing scopes.](../../includes/media/billing-check-mca/billing-mca-in-the-list.png)](../../includes/media/billing-check-mca/billing-mca-in-the-list.png#lightbox)

## Need help? Contact us.

If you have questions or need help, [create a support request](https://go.microsoft.com/fwlink/?linkid=2083458).