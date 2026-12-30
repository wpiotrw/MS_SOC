---
title: Transfer Azure subscriptions between subscribers and Cloud Solution Providers - Microsoft Cost Management | Microsoft Learn
description: Learn how you can transfer Azure subscriptions between subscribers and Cloud Solution Providers (CSPs).
canonicalUrl: https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/transfer-subscriptions-subscribers-csp
platformId: 955f7d29-0d9c-7495-5111-be6db69249f2
---

# Transfer Azure subscriptions between subscribers and Cloud Solution Providers - Microsoft Cost Management

This article provides high-level steps used to transfer Azure subscriptions to and from CSP partners and their customers. This information is intended for the Azure subscriber to help them coordinate with their partner. Information that Microsoft partners use for the transfer process is documented at [Transfer subscriptions under an Azure plan from one partner to another](azure-plan-subscription-transfer-partners).

Download or export cost and billing information that you want to keep before you start a transfer request. Billing and utilization information doesn't transfer with the subscription. For more information about exporting cost management data, see [Create and manage exported data](../costs/tutorial-improved-exports). For more information about downloading your invoice and usage data, see [Download or view your Azure billing invoice and daily usage data](download-azure-invoice-daily-usage-date).

Note

You can't transfer subscriptions to a Microsoft Entra B2B or Azure B2C tenant.

## Prerequisites

None

## Transfer Direct Enterprise Agreement (EA) or Enterprise Microsoft Customer Agreement (MCA-E) subscriptions to a CSP partner

The following partners can request billing ownership transfers:

- CSP-authorized direct-bill partners with a Solutions Partner designation for Data & AI, Digital & App Innovation, or Infrastructure.
- CSP-authorized direct-bill partners enrolled in the Azure Expert MSP program.
- CSP-authorized distributors with the Frontier Distributor designation.

To get access to this tool, eligible partners must work with a Partner Technical Consultant (PTC) through a consultation using their [Technical Presales and Deployment (TPD) benefits](https://partner.microsoft.com/dashboard/v2/benefits/technicalpresales).

The customer must have a Direct Enterprise Agreement or an Enterprise Microsoft Customer Agreement. The tool doesn't support transfers from an Indirect Enterprise Agreement or Web Direct.

Subscription transfers are allowed only for customers that have accepted a Microsoft Customer Agreement and purchased an Azure plan through the CSP Program.

When the request is approved, the CSP can provide a combined invoice to their customers. To learn more about CSPs transferring subscriptions, see [Get billing ownership of Azure subscriptions for your Microsoft Partner Agreement (MPA) account](mpa-request-ownership).

Important

After transferring an EA or MCA-E subscription to a CSP partner, any previously applied quota increases will carry over to the CSP subscription. If no quota increases were previously applied, the quota will reset to the CSP default limits. If additional quota is required after the subscription transfer, have your CSP provider submit a [quota increase](/en-us/azure/azure-portal/supportability/regional-quota-requests) request.

## Other subscription transfers to a CSP partner

For Azure subscriptions that aren't eligible for billing transfer to MPA, as outlined in the [Azure subscription transfer hub](subscription-transfer#product-transfer-support) article, the subscriber must transfer resources from these source subscriptions to CSP subscriptions. Use the following guidance to move resources between subscriptions.

Azure Marketplace products may transfer differently than the Azure subscription. In particular, software as a service (SaaS) subscriptions are billed through an Azure subscription but don't move with it, so they transfer separately. For more information, see [Get billing ownership of Azure subscriptions for your MPA account](mpa-request-ownership#software-as-a-service-saas-transfer).

1. Establish a [reseller relationship](/en-us/partner-center/request-a-relationship-with-a-customer) with the customer. Review the [CSP Regional Authorization Overview](/en-us/partner-center/regional-authorization-overview) to ensure both customer and Partner tenant are within the same authorized regions.
2. Work with your CSP partner to create target Azure CSP subscriptions.
3. Ensure that the source and target CSP subscriptions are in the same Microsoft Entra tenant. You can't change the Microsoft Entra tenant for an Azure CSP subscription. Instead, you must add or associate the source subscription to the CSP Microsoft Entra tenant. For more information, see [Associate or add an Azure subscription to your Microsoft Entra tenant](../../active-directory/fundamentals/active-directory-how-subscriptions-associated-directory).

    Important

    - When you associate a subscription to a different Microsoft Entra directory, users that have roles assigned using [Azure role-based access control (Azure RBAC)](/en-us/azure/role-based-access-control/role-assignments-portal) lose their access.
    - Policy Assignments are also removed from a subscription when the subscription is associated with a different directory.
4. The user account that you use to do the transfer must have [Azure RBAC](add-change-subscription-administrator) owner access on both subscriptions.
5. Before you begin, [validate](/en-us/rest/api/resources/resources/validatemoveresources) that all Azure resources can move from the source subscription to the destination subscription. Some Azure resources can't move between subscriptions. To view the complete list of Azure resource that can move, see [Move operation support for resources](../../azure-resource-manager/management/move-support-resources).

    Important

    - Azure CSP supports only Azure Resource Manager resources. If any Azure resources in the source subscription were created using the Azure classic deployment model, you must migrate them to [Azure Resource Manager](/en-us/azure/cloud-solution-provider/migration/ea-payg-to-azure-csp/ea-open-direct-asm-to-arm) before migration. You must be a partner in order to view the web page.
6. Verify that all source subscription services use the Azure Resource Manager model. Then, transfer resources from source subscription to destination subscription using [Azure Resource Move](../../azure-resource-manager/management/move-resource-group-and-subscription).

    Important

    - Moving Azure resources between subscriptions might result in service downtime, based on resources in the subscriptions.

## Transfer CSP subscription to other offers

Subscriptions from a CSP Partner can be transferred to other Azure offers that aren't eligible for billing transfer from MPA. Details are in the [Azure subscription transfer hub](subscription-transfer#product-transfer-support) article. However, the subscriber needs to manually move resources between source CSP subscriptions and target subscriptions. All work done by a partner and a customer - it isn't work done by a Microsoft representative.

1. The customer creates target Azure subscriptions.
2. Ensure that the source and target subscriptions are in the same Microsoft Entra tenant. For more information about changing a Microsoft Entra tenant, see [Associate or add an Azure subscription to your Microsoft Entra tenant](../../active-directory/fundamentals/active-directory-how-subscriptions-associated-directory). The change directory option isn't supported for the CSP subscription. For example, you're transferring from a CSP to a pay-as-you-go subscription. You need to change the directory of the pay-as-you-go subscription to match the directory.

    Important

    - When you associate a subscription to a different directory, users that have roles assigned using [Azure RBAC](/en-us/azure/role-based-access-control/role-assignments-portal) lose their access.
    - Policy Assignments are also removed from a subscription when the subscription is associated with a different directory.
3. The customer user account that you use to do the transfer must have [Azure RBAC](add-change-subscription-administrator) owner access on both subscriptions.
4. Before you begin, [validate](/en-us/rest/api/resources/resources/validatemoveresources) that all Azure resources can move from the source subscription to the destination subscription.

    Important

    - Some Azure resources can't move between subscriptions. To view the complete list of Azure resource that can move, see [Move operation support for resources](../../azure-resource-manager/management/move-support-resources).
5. Transfer resources from the source subscription to the destination subscription using [Azure Resource Move](../../azure-resource-manager/management/move-resource-group-and-subscription).

    Important

    - Moving Azure resources between subscriptions might result in service downtime, based on resources in the subscriptions.