---
layout: Conceptual
title: Get started with your Microsoft Partner Agreement billing account - Azure CSP - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/mpa-overview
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
description: Understand your Microsoft Partner Agreement billing account (CSP)
author: diberry
ms.reviewer: jkinma
ms.service: cost-management-billing
ms.subservice: billing
ms.topic: concept-article
ms.date: 2026-03-30T00:00:00.0000000Z
ms.author: diberry
service.tree.id: 95459a4b-434c-4f83-879b-aa5f509fc7fa
locale: en-us
document_id: 5ccc6ede-f1df-1c54-5b14-8dcfdd65011a
document_version_independent_id: 0ba01e76-4b60-def0-9dd6-14069e1a7647
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/understand/mpa-overview.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/understand/mpa-overview
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/understand/mpa-overview.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/fcc3cd4a-59ea-47a2-9cc1-784142a5a25d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/d7a55faf-a992-4e27-aa3a-eadc9830e778
platformId: a41cde4d-14e0-64b2-6a93-8954535ab952
---

# Get started with your Microsoft Partner Agreement billing account - Azure CSP - Microsoft Cost Management | Microsoft Learn

A billing account is created when you sign up to use Azure. You use your billing account to manage invoices, payments, and track costs. You can have access to multiple billing accounts. For example, if you signed up for Azure for your personal projects. You could also have access to Azure through your organization's Enterprise Agreement, Microsoft Customer Agreement, or Microsoft Partner Agreement. For each of these scenarios, you would have a separate billing account.

This article applies to billing accounts for Microsoft Partner Agreements. These accounts are created for Cloud Solution Providers (CSPs) to manage billing for their customers in the new commerce experience. The new experience is only available for partners, who have at least one customer that accepted a Microsoft Customer Agreement and has an Azure Plan. Check if you have access to a Microsoft Partner Agreement. An [Azure plan](https://azure.microsoft.com/pricing/purchase-options/microsoft-customer-agreement/) gives customers access to Azure services at pay-as-you-go rates under a Microsoft Customer Agreement.

## Your billing account

Your billing account for the Microsoft Partner Agreement contains a billing profile for each currency that you do business in. The billing profile lets you manage your invoices for its currency. When you establish relationships with customers, depending on their currencies, Azure subscriptions, and other purchases are billed to the respective billing profiles.

The following diagram shows the relationship between a billing account, billing profiles, customers, and resellers.

![Diagram showing the Microsoft Partner Agreement billing hierarchy.](media/mpa-overview/mpa-hierarchy.svg)

Users with the **Admin Agent** or [billing admin](/en-us/partner-center/account-settings/permissions-overview#billing-admin-role) role in your organization can manage billing accounts, billing profiles and customers. To learn more, see [Partner Center - Assign users roles and permissions](/en-us/partner-center/permissions-overview).

## Billing profiles

Use a billing profile to manage your invoices for a currency. A monthly invoice is generated at the beginning of the month for each billing profile in your account. The invoice contains charges in the billing profile's currency for all Azure subscriptions and other purchases from the previous month.

You can view the invoice and download the related documents like usage file and price sheet in the Azure portal. For more information, see [Download invoices for a Microsoft Partner Agreement](download-azure-invoice).

Important

The invoices for billing profiles contain charges for customers with Azure Plans as well as SaaS, Azure marketplace, and reservation purchases for customers who haven't accepted Microsoft Customer Agreement and don't have Azure plans.

## Customers

You can view and manage customers that accepted a Microsoft Customer Agreement and have an Azure Plan in the Azure portal. You can view charges and transactions as well as create and manage Azure subscriptions for these customers.

### Enable policy to give visibility into cost

Apply policy to control whether users in a customer's organization can view and analyze cost at pay-as-you-go rates for their Azure consumption. By default, the policy is turned off and users can't view the cost. Once enabled, the users who have appropriate [Azure RBAC](../../role-based-access-control/overview) access on a subscription can view and analyze the cost for the subscription.

To turn on the policy:

1. Sign in to the [Azure portal](https://portal.azure.com) with your partner credentials and search for **Cost Management + Billing**. [![Screenshot showing Azure portal search for Cost Management + Billing.](media/mpa-overview/search-cost-management.png)](media/mpa-overview/search-cost-management.png#lightbox)
2. Select the billing account that you use to manage customers.[![Screenshot showing select billing account.](media/mpa-overview/select-billing-account.png)](media/mpa-overview/select-billing-account.png#lightbox)
3. In the left navigation menu under Billing, select **Customers**.[![Screenshot that shows selecting a customer.](media/mpa-overview/mpa-customers.png)](media/mpa-overview/mpa-customers.png#lightbox)
4. In the list of Customers, select the one that you want to allow cost visibility to.[![Screenshot that shows the customer list.](media/mpa-overview/customer-list.png)](media/mpa-overview/customer-list.png#lightbox)
5. Select **Policies** in the left menu.[![Screenshot that shows policies.](media/mpa-overview/mpa-change-policy.png)](media/mpa-overview/mpa-change-policy.png#lightbox)
6. Select **Yes** and then select **Save**.

## Resellers

Indirect providers in the CSP [two-tier model](/en-us/partner-center) can select a reseller while creating subscriptions for customers in the Azure portal. Post creation, they can view the list of subscriptions, filtered by a reseller and analyze cost for a customer by resellers in the Azure cost analysis.

## Check access to a Microsoft Partner Agreement

Check the agreement type to determine whether you have access to a billing account for a Microsoft Partner Agreement.

1. Sign in to the Azure portal.
2. Search on **Cost Management + Billing**.

    ![Screenshot that shows an Azure portal search for Cost Management + Billing.](../../includes/media/billing-check-mpa/search-cmb.png)
3. If you have access to just one billing scope, select **Properties** from the left-hand side. You have access to a billing account for a Microsoft Partner Agreement if the billing account type is **Microsoft Partner Agreement**.

    ![Screenshot that shows microsoft partner agreement in properties page](../../includes/media/billing-check-mpa/mpa-property.png)
4. If you have access to multiple billing scopes, check the type in the billing account column. You have access to a billing account for a Microsoft Partner Agreement if the billing account type for any of the scopes is **Microsoft Partner Agreement**.

    ![Screenshot that shows microsoft partner agreement in billing account list page](../../includes/media/billing-check-mpa/mpa-in-the-list.png)

## Need help? Contact support

If you need help, [contact support](https://portal.azure.com/?#blade/Microsoft_Azure_Support/HelpAndSupportBlade) to get your issue resolved quickly.