---
title: Data classification in Microsoft Purview Data Map | Microsoft Learn
description: Understand the concepts behind data classification in Microsoft Purview Data Map.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-map-classification
platformId: cf34a8e8-65b6-dc14-154a-ac87c8426d96
---

# Data classification in Microsoft Purview Data Map

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Data classification in Microsoft Purview Data Map is a way of categorizing data assets by assigning unique logical tags or classes to the data assets. Classification is based on the business context of the data. For example, you might classify assets by *Passport Number*, *Driver's License Number*, *Credit Card Number*, *SWIFT Code*, *Person’s Name*, and so on.

When you classify data assets, you make them easier to understand, search, and govern. Classifying data assets also helps you understand the risks associated with them. This in turn can help you implement measures to protect sensitive or important data from ungoverned proliferation and unauthorized access across the data estate.

Data Map provides an automated classification capability while you scan your data sources. You get more than 200+ built-in system classifications and the ability to create custom classifications for your data. You can classify assets automatically when they're ingested as part of a configured scan, or you can edit them manually in the Microsoft Purview governance portal after they're scanned and ingested.

## Uses of classification

Classification is the process of organizing data into *logical categories* that make the data easy to retrieve, sort, and identify for future use. This can be important for data governance. Among other reasons, classifying data assets is important because it helps you:

- Narrow down the search for data assets that you're interested in.
- Organize and understand the variety of data classes that are important in your organization and where they're stored.
- Understand the risks associated with your most important data assets and then take appropriate measures to mitigate them.

Following image shows classification applied while scanning on the *Customer* table in Azure SQL Database.

[![Screenshot that shows the classification of the 'Customers' table in Azure SQL Database.](media/concept-classification/classification-customers-example-1.png)](media/concept-classification/classification-customers-example-1.png#lightbox)

## Types of classification

The Microsoft Purview governance portal supports both system and custom classifications.

- **System classifications**: 200+ system classifications supported are out of the box. See the full [list of available system classifications](data-map-classification-supported-list).

    In the example in the preceding image, *Person’s Name* is a system classification. System classification has the thunderbolt icon along with classification name. Hovering over the classification itself provides more details on the type of classification, and more details on how it was applied
- **Custom classifications**: You can create custom classifications when you want to classify assets based on a pattern or a specific column name that's unavailable as a system classification. Custom classification rules can be based on a *regular expression* pattern or *dictionary*.

    Let's say that the *Employee ID* column follows the EMPLOYEE{GUID} pattern (for example, EMPLOYEE9c55c474-9996-420c-a285-0d0fc23f1f55). You can create your own custom classification by using a regular expression, such as `\^Employee\[A-Za-z0-9\]{8}-\[A-Za-z0-9\]{4}-\[A-Za-z0-9\]{4}-\[A-Za-z0-9\]{4}-\[A-Za-z0-9\]{12}\$`.

Note

Sensitivity labels are different from classifications. Sensitivity labels categorize assets in the context of data security and privacy, such as *Highly Confidential*, *Restricted*, *Public*, and so on. To use sensitivity labels in the Microsoft Purview Data Map, you'll need at least one Microsoft 365 license or account within the same Microsoft Entra tenant as your Microsoft Purview Data Map. For more information about the differences between sensitivity labels and classifications, see [sensitivity labels in the Microsoft Purview governance portal FAQ](data-map-sensitivity-labels-faq#what-is-the-difference-between-classifications-and-sensitivity-labels).