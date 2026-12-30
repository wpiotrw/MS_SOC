---
title: Pricing guidelines for classic Microsoft Purview data governance | Microsoft Learn
description: Understand pricing for the classic data governance components of Microsoft Purview (formerly Azure Purview) in the classic governance portal.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-gov-classic-pricing
platformId: c944e12e-fdf5-79df-21e1-97cf9e845f69
---

# Pricing guidelines for classic Microsoft Purview data governance

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

Classic data governance solutions in Microsoft Purview in the classic governance portal provided a single pane of glass for managing data governance by enabling automated scanning and classifying data.

Tip

For specific price details for governance in the classic portal, see the [Microsoft Purview (formerly Azure Purview) pricing page](https://azure.microsoft.com/pricing/details/purview/). This article will guide you through the features and factors that will affect pricing.

## Why do you need to understand the components of pricing?

- While the pricing for classic data governance solutions in Microsoft Purview is on a subscription-based **Pay-As-You-Go** model, there are various dimensions that you can consider while budgeting
- This guideline is intended to help you plan the budgeting for classic data governance solutions by providing a view on the control factors that impact the budget

## Factors impacting Azure Pricing

There are **direct** and **indirect** costs that need to be considered while planning budgeting and cost management.

Direct costs impacting Microsoft Purview pricing are based on these applications:

- [The Microsoft Purview Data Map](data-gov-classic-pricing-data-map)
- [Data Estate Insights](concept-guidelines-pricing-data-estate-insights)

## Indirect costs

Indirect costs impacting classic data governance solutions in Microsoft Purview pricing are:

- [Managed resources](https://azure.microsoft.com/pricing/details/azure-purview/)

    - An Event Hubs namespace can be [configured at creation](create-microsoft-purview-portal#create-an-account) or enabled in the [Azure portal](https://portal.azure.com) on the Kafka configuration page of the account to enable monitoring with [*Atlas Kafka* topics events](data-map-kafta-send-receive-events). [The Event Hubs will be charged separately](https://azure.microsoft.com/pricing/details/event-hubs/).
- [Azure private endpoint](data-gov-classic-private-link)

    - Azure private end points are used for classic data governance solutions in Microsoft Purview, where it's required for users on a virtual network (virtual network) to securely access the catalog over a private link
    - The [prerequisites](data-gov-classic-private-link#prerequisites) for setting up private endpoints could result in extra costs, for example, [costs if you deploy a virtual network](https://azure.microsoft.com/pricing/details/virtual-network/).
- [Self-hosted integration runtime related costs](data-map-integration-runtime-self-hosted)

    - Self-hosted integration runtime requires infrastructure, which results in extra costs
    - It's required to deploy and register Self-hosted integration runtime (SHIR) inside the same virtual network where Microsoft Purview ingestion private endpoints are deployed
    - [Other memory requirements for scanning](register-scan-sapecc-source#create-and-run-scan)
        - Certain data sources such as SAP require more memory on the SHIR machine for scanning
- [Virtual Machine Sizing](/en-us/azure/virtual-machines/sizes)

    - Plan virtual machine sizing in order to distribute the scanning workload across VMs to optimize the v-cores utilized while running scans
- [Microsoft 365 license](data-map-sensitivity-labels)

    - Microsoft Purview Information Protection sensitivity labels can be automatically applied to your Azure assets in the Microsoft Purview Data Map.
    - Microsoft Purview Information Protection sensitivity labels are created and managed in the Microsoft Purview portal.
    - To create sensitivity labels for use in Microsoft Purview, you must have an active Microsoft 365 license, which offers the benefit of automatic labeling. For the full list of licenses, see the Sensitivity labels in Microsoft Purview FAQ.
- [Azure Alerts](/en-us/azure/azure-monitor/alerts/alerts-overview)

    - Azure Alerts can notify customers of issues found with infrastructure or applications using the monitoring data in Azure Monitor
    - The pricing for Azure Alerts is available [here](https://azure.microsoft.com/pricing/details/monitor/)
- [Cost Management Budgets & Alerts](/en-us/azure/cost-management-billing/costs/cost-mgt-alerts-monitor-usage-spending)

    - Automatically generated cost alerts are used in Azure to monitor Azure usage and spending based on when Azure resources are consumed
    - Azure allows you to create and manage Azure budgets. Refer [tutorial](/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
- Multicloud egress charges

    - Consider the egress charges (minimal charges added as a part of the multicloud subscription) associated with scanning multicloud (for example AWS, Google) data sources running native services excepting the S3 and RDS sources