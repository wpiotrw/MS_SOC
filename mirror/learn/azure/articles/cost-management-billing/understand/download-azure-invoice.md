---
layout: Conceptual
title: View and download your Azure invoice - Microsoft Cost Management | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/understand/download-azure-invoice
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
description: Learn how to view and download your Azure invoice. You can download your invoice in the Azure portal or get it sent in an email.
keywords: billing invoice,invoice download,azure invoice,azure usage
author: diberry
ms.reviewer: jkinma
ms.service: cost-management-billing
ms.subservice: billing
ms.topic: how-to
ms.date: 2026-04-01T00:00:00.0000000Z
ms.author: diberry
ms.custom: sfi-image-nochange
service.tree.id: 95459a4b-434c-4f83-879b-aa5f509fc7fa
locale: en-us
document_id: f50540b4-83ae-289a-e3ae-7ed2d66194b3
document_version_independent_id: f7554732-27f1-37cb-ff36-74d4ad3b9087
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/cost-management-billing/understand/download-azure-invoice.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: cost-management-billing/understand/download-azure-invoice
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/cost-management-billing/understand/download-azure-invoice.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/970f20f1-2f12-4aa9-9c95-c00fe1f5e722
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/432c4950-b799-4ed5-93d5-b9b2934edf7d
platformId: 8955678d-1efd-bef2-00ca-72302e001440
---

# View and download your Azure invoice - Microsoft Cost Management | Microsoft Learn

You can download your invoice in the [Azure portal](https://portal.azure.com/) or get it sent in email. Invoices are sent to the person set to receive invoices for the enrollment.

If you're an Azure customer with an Enterprise Agreement (EA customer), only an EA administrator can download and view your organization's invoice. Direct EA administrators can [Download or view their Azure billing invoice](../manage/direct-ea-azure-usage-charges-invoices#download-or-view-your-azure-billing-invoice). Indirect EA administrators can use the information at [Azure Enterprise enrollment invoices](../manage/direct-ea-billing-invoice-documents) to download their invoice.

## Where invoices are generated

An invoice is generated based on your billing account type. Invoices are created for Microsoft Online Service Program (MOSP) also called pay-as-you-go, Microsoft Customer Agreement (MCA), and Microsoft Partner Agreement (MPA) billing accounts. Invoices are also generated for Enterprise Agreement (EA) billing accounts.

To learn more about billing accounts and identify your billing account type, see [View billing accounts in Azure portal](../manage/view-all-accounts).

### Invoice status

When you review your invoice status in the Azure portal, each invoice has one of the following status symbols.

| Status symbol | Description |
| --- | --- |
| ![Screenshot showing the Due status symbol.](media/download-azure-invoice/due.svg) | *Due* is displayed when an invoice is generated, but not yet paid. |
| ![Screenshot showing the Past due status symbol.](media/download-azure-invoice/past-due.svg) | *Past due* is displayed when Azure tried to charge your payment method, but the payment was declined. |
| ![Screenshot showing the Paid status symbol.](media/download-azure-invoice/paid.svg) | *Paid* status is displayed when Azure successfully charged your payment method. |

When an invoice is created, it appears in the Azure portal with *Due* status. Due status is normal and expected.

When an invoice wasn't paid, its status is shown as *Past due*. A past due subscription gets disabled if the invoice isn't paid.

## Invoices for MOSP billing accounts

An MOSP billing account is created when you sign up for Azure through the Azure website. For example, when you sign up for an [Azure Free Account](https://azure.microsoft.com/pricing/offers/ms-azr-0044p?cid=msft_learn), [account with pay-as-you-go rates](https://azure.microsoft.com/pricing/offers/ms-azr-0003p?cid=msft_learn) or as a [Visual Studio subscriber](https://azure.microsoft.com/pricing/member-offers/credit-for-visual-studio-subscribers/).

Customers in select regions, who sign up through the Azure website for an [account with pay-as-you-go rates](https://azure.microsoft.com/pricing/offers/ms-azr-0003p?cid=msft_learn) or an [Azure Free Account](https://azure.microsoft.com/pricing/offers/ms-azr-0044p?cid=msft_learn) can have a billing account for an MCA.

If you're unsure of your billing account type, see [Check your billing account type](../manage/view-all-accounts#check-the-type-of-your-account) before following the instructions in this article.

An MOSP billing account can have the following invoices:

**Azure service charges** - An invoice is generated for each Azure subscription that contains Azure resources used by the subscription. The invoice contains charges for a billing period. The billing period gets determined by the day of the month when the subscription is created.

For example, a billing administrator creates *Azure sub 01* on 5 March and *Azure sub 02* on 10 March. The invoice for *Azure sub 01* will have charges from the fifth day of a month to the fourth day of next month. The invoice for *Azure sub 02* will have charges from the tenth day of a month to the ninth day of next month. The invoices for all Azure subscriptions are normally generated on the day of the month that the account was created but can be up to two days later. In this example, if the billing administrator created their account on 2 February, the invoices for both *Azure sub 01* and *Azure sub 02* will normally be generated on the second day of each month. However, it could be up to two days later.

**Azure Marketplace, reservations, and spot VMs** - An invoice is generated for reservations, marketplace products, and spot VMs purchased using a subscription. The invoice shows respective charges from the previous month. For example, John purchased a reservation on 1 March and another reservation on 30 March. A single invoice is generated for both the reservations in April. The invoice for Azure Marketplace, reservations, and spot VMs are always generated around the ninth day of the month.

If you pay for Azure with a credit card and you buy reservation, Azure generates an immediate invoice. However, when billed by an invoice, you're charged for the reservation on your next monthly invoice.

**Azure support plan** - An invoice is generated each month for your support plan subscription. The first invoice is generated on the day of purchase or up to two days later. Later support plan invoices are normally generated on the same day of the month that the account was created but could be generated up to two days later.

## Download your MOSP Azure subscription invoice

An invoice is only generated for a subscription that belongs to a billing account for an MOSP. [Check your access to an MOSP account](../manage/view-all-accounts#check-the-type-of-your-account).

You must have an *account admin* role for a subscription to download its invoice. Users with owner, contributor, or reader roles can download its invoice, if the account admin gives them permission. For more information, see [Allow users to download invoices](../manage/manage-billing-access#opt-in).

Azure Government customers can’t request their invoice by email. They can only download it.

1. Select your subscription from the [Subscriptions page](https://portal.azure.com/#blade/Microsoft_Azure_Billing/SubscriptionsBlade) in the Azure portal.
2. Select **Invoices** from the billing section.[![Screenshot that shows a user selecting invoices option for a subscription.](media/download-azure-invoice/select-subscription-invoice.png)](media/download-azure-invoice/select-subscription-invoice.png#lightbox)
3. Select the invoice that you want to download and then select **Download invoices**.[![Screenshot that shows the download option for an M O S P invoice.](media/download-azure-invoice/downloadinvoice-subscription.png)](media/download-azure-invoice/downloadinvoice-subscription.png#lightbox)
4. You can also download a daily breakdown of consumed quantities and charges by selecting the download icon and then selecting **Prepare Azure usage file** button under the usage details section. It might take a few minutes to prepare the CSV file.[![Screenshot that shows the Download invoice and usage page.](media/download-azure-invoice/usage-and-invoice-subscription.png)](media/download-azure-invoice/usage-and-invoice-subscription.png#lightbox)

For more information about your invoice, see [Understand your bill for Microsoft Azure](review-individual-bill). For help identify unusual costs, see [Analyze unexpected charges](analyze-unexpected-charges).

## Download your MOSP support plan invoice

A PDF invoice is only generated for a support plan subscription that belongs to an MOSP billing account. [Check your access to an MOSP account](../manage/view-all-accounts#check-the-type-of-your-account).

You must have an account admin role on the support plan subscription to download its invoice.

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for **Cost Management + Billing**.![Screenshot that shows search in the Azure portal for Cost Management + Billing.](media/download-azure-invoice/search-cmb.png)
3. Select **Invoices** from the left-hand side.
4. Select your support plan subscription.[![Screenshot that shows an MOSP support plan invoice billing profile list.](media/download-azure-invoice/cmb-invoices.png)](media/download-azure-invoice/cmb-invoices-zoomed-in.png#lightbox)
5. Select the invoice that you want to download and then select **Download invoices**.[![Screenshot that shows the download option for an M O S P support plan invoice.](media/download-azure-invoice/download-invoice-support-plan.png)](media/download-azure-invoice/download-invoice-support-plan.png#lightbox)

## Allow others to download your subscription invoice

To download an invoice:

1. Sign in to the [Azure portal](https://portal.azure.com) as an account admin for the subscription.
2. Search for **Cost Management + Billing**.![Screenshot that shows search in the Azure portal for Cost Management + Billing.](media/download-azure-invoice/search-cmb.png)
3. Select **Invoices** from the left-hand side.
4. At the top of the page, select **Edit invoice details**, and then select **Allow others to download invoice**.[![Screenshot showing Allow others to download invoice.](media/download-azure-invoice/cmb-select-access-to-invoice.png)](media/download-azure-invoice/cmb-select-access-to-invoice.png#lightbox)
5. Select the subscription to allow others to download invoices for and then select whether to allow users and groups with subscription-level access to download invoices and then select **Save**.[![Screenshot showing the Allow others to download invoice dialog.](media/download-azure-invoice/cmb-access-to-invoice.png)](media/download-azure-invoice/cmb-access-to-invoice.png#lightbox)

Note

Microsoft doesn’t recommend sharing any of your confidential or personally identifiable information with third parties. This recommendation applies to sharing your Azure bill or invoice with a third party for cost optimizations. For more information, see https://azure.microsoft.com/support/legal/ and https://www.microsoft.com/trust-center.

## Get MOSP subscription invoice in email

You must have an account admin role on a subscription or a support plan to opt in to receive its PDF invoice by email. When you opt in, you can optionally add more recipients to receive the invoice by email. The following steps apply to subscription and support plan invoices.

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Navigate to **Cost Management + Billing**.
3. Select a billing scope, if needed.
4. Select **Invoices** on the left side.
5. At the top of the page, select **Receive invoice by email**.[![Screenshot showing navigation to Receive invoice by email.](media/download-azure-invoice/select-receive-invoice-by-email.png)](media/download-azure-invoice/select-receive-invoice-by-email.png#lightbox)
6. In the Receive invoice by email window, select the subscription where invoices are created.
7. In the **Status** area, select **Yes** for **Receive email invoices for Azure services**. You can optionally select **Yes** for **Email invoices for Azure marketplace and reservation purchases**.
8. In the **Preferred email** area, enter the email address where invoices get sent.
9. Optionally, in the **Additional recipients** area, enter one or more email addresses.[![Screenshot showing the Receive invoice by email page.](media/download-azure-invoice/receive-invoice-by-email-page.png)](media/download-azure-invoice/receive-invoice-by-email-page.png#lightbox)
10. Select **Save**.

## Invoices for MCA and MPA billing accounts

An MCA billing account is created when your organization works with a Microsoft representative to sign an MCA. Some customers in select regions, who sign up through the Azure website for an [account with pay-as-you-go rates](https://azure.microsoft.com/pricing/offers/ms-azr-0003p?cid=msft_learn) or an [Azure Free Account](https://azure.microsoft.com/pricing/offers/ms-azr-0044p?cid=msft_learn) might have a billing account for an MCA as well. For more information, see [Get started with your MCA billing account](mca-overview).

An MPA billing account is created for Cloud Solution Provider (CSP) partners to manage their customers in the new commerce experience. Partners need to have at least one customer with an [Azure plan](/en-us/partner-center/purchase-azure-plan) to manage their billing account in the Azure portal. For more information, see [Get started with your MPA billing account](mpa-overview).

A monthly invoice is generated at the beginning of the month for each billing profile in your account. The invoice contains respective charges for all Azure subscriptions and other purchases from the previous month. For example, a subscription owner created *Azure sub 01* on 5 March, *Azure sub 02* on 10 March. They purchased *Azure support 01* subscription on 28 March using *Billing profile 01*. They get a single invoice in the beginning of April that contains charges for both Azure subscriptions and the support plan.

## Download an MCA or MPA billing profile invoice

You must have an owner, contributor, reader, or an invoice manager role on a billing profile to download its invoice in the Azure portal. Users with an owner, contributor, or a reader role on a billing account can download invoices for all the billing profiles in the account.

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for **Cost Management + Billing**.

    ![Screenshot showing search in the Azure portal for Cost Management + Billing.](media/download-azure-invoice/search-cmb.png)
3. Select **Invoices** from the left-hand side.

    [![Screenshot showing the invoices page for an M C A billing account.](media/download-azure-invoice/mca-billingprofile-invoices.png)](media/download-azure-invoice/mca-billingprofile-invoices.png#lightbox)
4. In the invoices table, select the invoice that you want to download.
5. Select **Download** at the top of the page.

    [![Screenshot that shows Download option.](media/download-azure-invoice/mca-billingprofile-download-invoice.png)](media/download-azure-invoice/mca-billingprofile-download-invoice.png#lightbox)
6. You can also download your daily breakdown of estimated charges and consumed quantities. On the right side of a row, select the ellipsis (**...**) and then select **Prepare Azure usage file**. Typically, the usage file is ready within 72 hrs after the invoice is issued. It can take a few minutes to prepare the CSV file for download. When the file is ready to download, you get a notification in the Azure portal.

    [![Screenshot that shows the Prepare usage file option.](media/download-azure-invoice/prepare-azure-usage-file.png)](media/download-azure-invoice/prepare-azure-usage-file.png#lightbox)

## Get your billing profile's invoice in email

You must have an owner or a contributor role on the billing profile or its billing account to update its email invoice preference. Once you have opted-in, all users with an owner, contributor, and invoice manager roles on a billing profile get its invoice in email.

Note

The *send by email* and *invoice email preference* invoice functionality isn’t supported for Microsoft Customer Agreements when you work with a Microsoft partner.

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for **Cost Management + Billing**.
3. Select **Billing profiles** from the left-hand side and then select a billing profile.
4. Select **Properties** from the left-hand side.
5. In the **Invoice and Billing Notifications** section, select **Manage settings** under **Invoice and payment contact settings.**
6. In the **Edit invoice and contacts settings** pane, under **Get invoices in email attachments**, switch the toggle to **On**.
7. If needed, add any additional recipient email addresses in the **additional email recipients** field, then select **Save Changes**.

#### Manage accounts payable contacts

If you have an MCA billing account type and the default payment instrument is check or wire transfer, at least one Accounts payable contact is required. This contact will receive copies of the invoice by email along with statements and payment inquiries. You have full control to add, edit, and delete AP Contacts as needed. While the billing group owner, contributor, and invoice manager roles will continue to receive invoice-ready emails and access invoices in the portals, they will not receive statements and payment reminders. These contacts are optional if default payment instrument is not check or wire transfer. 

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for **Cost Management + Billing**.
3. Select **Billing profiles** from the left-hand side and then select a billing profile.
4. Select **Properties** from the left-hand side.
5. In the **Invoice and Billing Notifications** section, select **Manage settings** under **Invoice and payment contact settings.**
6. Select **Add account payable contact.**
7. Enter the required information and select **Save.**
8. The **Get invoices in email attachments** toggle will be on by default so contacts get copies of the invoice.
9. If needed, add any additional recipient email addresses, then select **Save Changes**.

You give others access to view, download, and pay invoices by assigning them the invoice manager role for an MCA or MPA billing profile. If you opted in to get your invoice in email, users also get the invoices in email.

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for **Cost Management + Billing**.
3. Select **Billing profiles** from the left-hand side. From the billing profiles list, select a billing profile for which you want to assign an invoice manager role.![Screenshot that shows the billing profile list where you select a billing profile.](media/download-azure-invoice/mca-select-profile-zoomed-in.png)
4. Select **Access Control (IAM)** from the left-hand side and then select **Add** from the top of the page.![Screenshot that shows the access control page.](media/download-azure-invoice/mca-select-access-control-zoomed-in.png)
5. In the Role drop-down list, select **Invoice Manager**. Enter the email address of the user that gets access. Select **Save** to assign the role.[![Screenshot that shows adding a user as an invoice manager.](media/download-azure-invoice/mca-added-invoice-manager.png)](media/download-azure-invoice/mca-added-invoice-manager.png#lightbox)

## Share your billing profile's invoice

You might need to send your monthly invoice to your accounting team or to another one of your email addresses. You can do so without granting your accounting team or the secondary email access to your billing profile.

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for **Cost Management + Billing**.
3. Select **Invoices** from the left-hand side and then select **Invoice email preference** from the top of the page.
4. If you have multiple billing profiles, select a billing profile.
5. In the additional recipients section, add the email addresses to receive invoices.
6. Select **Save**.

## Update the bill-to address or PO number on an invoice

1. From the **Invoice list**, select the invoice you want to update.
2. On the **Invoice details** page, select **Change bill-to + PO number** from the menu at the top of the page.
3. Update the **bill-to address** and/or **PO number**, then regenerate the invoice to apply your changes.

## Azure Government support for invoices

Azure Government users use the same agreement types as other Azure users.

Azure Government customers can’t request their invoice by email. They can only download it.

To download your invoice, follow the previous steps at Download your MOSP Azure subscription invoice.

## Why you might not see an invoice

There could be several reasons that you don't see an invoice:

- The invoice isn't ready yet

    - It's less than 30 days from the day you subscribed to Azure.
    - Azure bills you a few days after the end of your billing period. So, an invoice might not be generated yet.
- You don't have permission to view invoices.

    - If you have an MCA or MPA billing account, you must have an Owner, Contributor, Reader, or Invoice manager role on a billing profile. Or, you must have an Owner, Contributor, or Reader role on the billing account to view invoices.
    - For other billing accounts, you might not see the invoices if you aren't the Account Administrator.
- Your account doesn't support an invoice.

    - Under a Microsoft Online Services Program (MOSP) agreement, you receive an invoice only if your usage exceeds the monthly credit amount. This situation applies if you signed up for an Azure Free Account or have a subscription that includes a monthly credit.
    - If you have a billing account for a Microsoft Customer Agreement (MCA) or a Microsoft Partner Agreement (MPA), you always receive an invoice.
- You have access to the invoice through one of your other accounts.

    - This situation typically happens when you select a link in the email, asking you to view your invoice in the portal. You select the link and you see an error message - `We can't display your invoices. Please try again`. Verify that you're signed in with the email address that has permissions to view the invoices.
- You have access to the invoice through a different identity.

    - Some customers have two identities with the same email address - a work account and a Microsoft account. Typically, only one of their identities has permissions to view invoices. If they sign in with the identity that doesn't have permission, they wouldn't see the invoices. Verify that you're using the correct identity to sign in.
- You signed in to the incorrect Microsoft Entra tenant.

    - Your billing account is associated with a Microsoft Entra tenant. If you're signed in to an incorrect tenant, you don't see the invoice for subscriptions in your billing account. Verify that you're signed in to the correct Microsoft Entra tenant. If you aren't signed in the correct tenant, use the following to switch the tenant in the Azure portal:

        1. Select your email from the top right of the page.
        2. Select **Switch directory**.

            ![Screenshot that shows the Switch directory option in the Azure portal.](media/download-azure-invoice/select-switch-directory.png)
        3. Select **Switch** for a directory from the **All directories** section.

            ![Screenshot that shows selecting a directory in the Azure portal.](media/download-azure-invoice/select-directory.png)

## Need help? Contact us.

If you have questions or need help, [create a support request](https://go.microsoft.com/fwlink/?linkid=2083458).