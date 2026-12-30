---
title: Create an Azure policy exclusion for Microsoft Purview | Microsoft Learn
description: Learn how to create an exception to deploy Microsoft Purview while leaving existing Azure policies in place to maintain security.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-gov-azure-policy-exclusion
platformId: 6f691529-3453-1fcf-4528-3be08fc8c32b
---

# Create an Azure policy exclusion for Microsoft Purview

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Many subscriptions have [Azure Policies](/en-us/azure/governance/policy/overview) in place that restrict the creation or update of some resources. This is to maintain subscription security and cleanliness. However, Microsoft Purview accounts created before December 15, 2023 (or deployed using API version previous to 2023-05-01-preview) deployed an Azure Storage account when it was created. It's managed by Azure, so you don't need to maintain it, but it's necessary for Microsoft Purview to run correctly. Existing policies could block Microsoft Purview from updating this Azure Storage account, which can cause errors during scanning.

Overall, your approach to resolving this error is going to be dependent on your organizations needs and policies, but here are a few ways you could update your policies to resolve this issue.

To maintain your policies in your subscription, but still allow the creation and updates to these managed resources, you can create an exclusion. For example, adding an exclusion for the resource group where your Microsoft Purview account is being deployed.

For steps to create an exclusion for your policies, see [these steps to add an exclusion to your policy](/en-us/azure/governance/policy/tutorials/create-and-manage#update-assignment-with-exclusion).

## Use resource selectors on a created policy

Depending on other policies deployed in your subscription, or depending on your region, you could need to add **Resource selectors** under the **Advanced** tab when assigning a policy. For example, you might need to add a resource selector for **resourceLocation** set to the region where you'll deploy your Microsoft Purview account. For more information about these conditions, see [our documentation on location conditions](/en-us/azure/active-directory/conditional-access/location-condition).

## Create an exemption

Exemptions are recommended for time-bound or specific scenarios where a resource or resource hierarchy should still be tracked and would otherwise be evaluated, but there's a specific reason it shouldn't be assessed for compliance. It would allow a temporary exception to your policy for a resource to exist for a finite amount of time.

For more information, see [the documentation for policy exemptions](/en-us/azure/governance/policy/concepts/exemption-structure#exemption-creation-and-management).