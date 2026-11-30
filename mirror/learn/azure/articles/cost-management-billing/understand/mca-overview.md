---
layout: Conceptual
title: Get started with Microsoft Customer Agreement billing account - Azure - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/mca-overview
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
description: Learn about your Microsoft Customer Agreement billing account, including billing profiles and invoice payment methods.
author: diberry
ms.reviewer: jkinma
ms.service: cost-management-billing
ms.subservice: billing
ms.topic: get-started
ms.date: 2026-08-24T00:00:00.0000000Z
ms.author: diberry
service.tree.id: 95459a4b-434c-4f83-879b-aa5f509fc7fa
locale: en-us
document_id: d8cfd49f-e3d2-7442-ee90-390e4f35b065
document_version_independent_id: 86f6e45c-fea3-a09c-687e-ce99d078a45b
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/understand/mca-overview.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/understand/mca-overview
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/understand/mca-overview.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/fcc3cd4a-59ea-47a2-9cc1-784142a5a25d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/d7a55faf-a992-4e27-aa3a-eadc9830e778
platformId: e33ed4e3-c3d4-498e-1ee5-0c9c1105ee0c
---

# Get started with Microsoft Customer Agreement billing account - Azure - Microsoft Cost Management | Microsoft Learn

A billing account is created when you sign up to use Azure. You use your billing account to manage invoices, payments, and track costs. You can have access to multiple billing accounts. For example, you signed up for Azure for your personal projects. You could also have access to Azure through your organization's Enterprise Agreement or Microsoft Customer Agreement. For each of these scenarios, you would have a separate billing account.

This article applies to a billing account for a Microsoft Customer Agreement. Check if you have access to a Microsoft Customer Agreement.

## Your billing account

Your billing account for the Microsoft Customer Agreement contains one or more billing profiles that let you manage your invoices and payment methods. Each billing profile contains one or more invoice sections that let you organize costs on the billing profile's invoice.

The following diagram shows the relationship between a billing account, billing profiles, and invoice sections.

![Diagram showing the Microsoft Customer Agreement billing hierarchy.](media/mca-overview/mca-billing-hierarchy.png)

Roles on the billing account have the highest level of permissions. By default, only the user who signed up for Azure gets access to the billing account. These roles should be assigned to users that need to view invoices, and track costs for your entire organization like finance or IT managers. For more information, see [billing account roles and tasks](../manage/understand-mca-roles#billing-account-roles-and-tasks).

## Billing profiles

Use a billing profile to manage your invoice and payment methods. This billing profile inherits the country/region and currency of the billing account and cannot be changed. A monthly invoice is generated at the beginning of the month for each billing profile in your account. The invoice contains respective charges for all Azure subscriptions from the previous month.

A billing profile is automatically created for your billing account. It contains one invoice section by default. You can create more sections to easily track and organize costs based on your needs whether is it per project, department, or development environment. The sections are shown on the billing profile's invoice reflecting the usage of each subscription and purchases you assigned to it.

Roles on the billing profiles have permissions to view and manage invoices and payment methods. Assign these roles to users who pay invoices like members of the accounting team in your organization. For more information, see [billing profile roles and tasks](../manage/understand-mca-roles#billing-profile-roles-and-tasks).

Note

If you bought Azure through a Cloud Solution Provider (CSP), you might see a billing profile with a tooltip showing that it's a billing profile for purchases made through your partner. Contact your partner for questions about the billing profile.

### Each billing profile gets a monthly invoice

A monthly invoice is generated at the beginning of the month for each billing profile. The invoice contains all usage charges from the previous month. User-based subscriptions will be billed separately.

You can view the invoice, download documents, and the change setting to get future invoices by email, in the Azure portal. For more information, see [download invoices for a Microsoft Customer Agreement](../manage/download-azure-invoice-daily-usage-date#download-invoices-for-a-microsoft-customer-agreement).

If an invoice becomes overdue, past-due email notifications are only sent to users with role assignments on the overdue billing profile. Ensure that users who should receive overdue notifications have one of the following roles:

- Billing profile owner
- Billing profile contributor
- Invoice manager

If your billing profile uses wire transfer as the default payment method, past-due notifications are sent to the Accounts Payable contacts on the billing profile instead of the roles listed above.

### Invoice payment methods

Each billing profile has its own payment methods that are used to pay its invoices. The following payment methods are supported:

| Type | Definition |
| --- | --- |
| Azure credits | Credits are automatically applied to the eligible charges on your invoice, reducing the amount that you need to pay. For more information, see [track Azure credit balance for your billing profile](../benefits/credits/mca-check-azure-credits-balance). |
| Wire transfer | If your account is approved for payment through wire transfer, you can pay the amount due for your invoice with a wire transfer. The instructions for payment are given on the invoice. |
| Credit card | Customers who sign up for Azure through the Azure website can pay through a credit card. |

### Apply policies to control purchases

Apply policies to control Azure Marketplace and Reservation purchases using a billing profile. You can set policies to disable purchase of Azure Reservations and Marketplace products. When the policies are applied, subscriptions that are billed to the billing profile can't be used to make these purchases.

### Azure plans determine pricing and service level agreement for subscriptions

Azure plans determine the pricing and service level agreements for Azure subscriptions. They automatically get enabled when you create a billing profile. All invoice sections that are associated with the billing profile can use these plans. Users with access to the invoice section use the plans to create Azure subscriptions. The following Azure plans are supported in billing accounts for Microsoft Customer Agreement:

| Plan | Definition |
| --- | --- |
| Microsoft Azure Plan | Allow users to create subscriptions that can run any workloads. |
| Microsoft Azure Plan for Dev/Test | Allow Visual Studio subscribers to create subscriptions that are restricted for development or testing workloads. These subscriptions get benefits such as lower rates and access to exclusive virtual machine images in the Azure portal. Azure Plan for DevTest is only available for Microsoft Customer Agreement customers who purchase through a Microsoft Sales representative. |

## Invoice sections

Create invoice sections to organize the costs on your invoice. For example, you might need a single invoice for your organization but want to organize costs by department, team, or project. For this scenario, you have a single billing profile where you create an invoice section for each department, team, or project.

When an invoice section is created, you can give others permission to create Azure subscriptions that are billed to the section. Any usage charges and purchases for the subscriptions are then billed to the section.

Roles on the invoice section have permissions to control who creates Azure subscriptions. Assign these roles to users who set up Azure environment for teams in our organization like engineering leads and technical architects. For more information, see [invoice section roles and tasks](../manage/understand-mca-roles#invoice-section-roles-and-tasks).

## Check access to a Microsoft Customer Agreement

To determine whether you have access to a billing account for a Microsoft Customer Agreement, check the agreement type:

1. Go to the Azure portal. Search for and select **Cost Management + Billing**.

    [![Screenshot that shows a search for Cost Management + Billing.](../../includes/media/billing-check-mca/billing-search-cost-management-billing.png)](../../includes/media/billing-check-mca/billing-search-cost-management-billing.png#lightbox)
2. If you have access to just one billing scope, select **Settings** &gt; **Properties**. You have access to a billing account for a Microsoft Customer Agreement if the billing account type is **Microsoft Customer Agreement**.

    [![Screenshot of the Azure portal that shows a billing account type of Microsoft Customer Agreement for a single billing scope.](../../includes/media/billing-check-mca/billing-mca-property.png)](../../includes/media/billing-check-mca/billing-mca-property.png#lightbox)

    If you have access to multiple billing scopes, check the type in the **Billing account type** column. You have access to a billing account for a Microsoft Customer Agreement if the billing account type for any of the scopes is **Microsoft Customer Agreement**.

    [![Screenshot of the Azure portal that shows a billing account type of Microsoft Customer Agreement for multiple billing scopes.](../../includes/media/billing-check-mca/billing-mca-in-the-list.png)](../../includes/media/billing-check-mca/billing-mca-in-the-list.png#lightbox)

## Need help? Contact support.

If you need help, [contact support](https://portal.azure.com/?#blade/Microsoft_Azure_Support/HelpAndSupportBlade) to get your issue resolved quickly.