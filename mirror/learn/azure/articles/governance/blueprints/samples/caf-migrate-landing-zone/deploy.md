---
layout: Conceptual
title: Deploy CAF Migration landing zone blueprint sample - Azure Blueprints | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/governance/blueprints/samples/caf-migrate-landing-zone/deploy
breadcrumb_path: /azure/bread/toc.json
feedback_help_link_url: https://learn.microsoft.com/answers/tags/133/azure
feedback_help_link_type: get-help-at-qna
feedback_product_url: https://feedback.azure.com/d365community/forum/675ae472-f324-ec11-b6e6-000d3a4f0da0
feedback_system: Standard
permissioned-type: public
recommendations: true
recommendation_types:
- Training
- Certification
uhfHeaderId: azure
ms.suite: office
adobe-target: true
author: kgremban
learn_banner_products:
- azure
ms.author: kgremban
ms.service: azure-blueprints
description: Deploy steps for the CAF Migration landing zone blueprint sample including blueprint artifact parameter details.
ms.date: 2023-09-07T00:00:00.0000000Z
ms.topic: sample
locale: en-us
document_id: 903b0bd9-e17e-0af6-c98b-83391c554f52
document_version_independent_id: ce56a371-505f-ff9c-d576-7b2bb4ed192b
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-pr/blob/live/articles/governance/blueprints/samples/caf-migrate-landing-zone/deploy.md
site_name: Docs
depot_name: Azure.azure-documents
page_type: conceptual
toc_rel: ../../toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/Azure.azure-documents/{branchName}{pdfName}
asset_id: governance/blueprints/samples/caf-migrate-landing-zone/deploy
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/governance/blueprints/samples/caf-migrate-landing-zone/deploy.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/40ba597f-f235-4787-be4d-fde8258e1045
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/4e834929-0ce1-4c1d-9c81-fcb14721edfb
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/0c4bc7fc-8fc8-4dea-bc53-680da859ef46
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/75670257-a3f0-4627-9981-8046f99219e6
platformId: 84e84249-da0d-eb31-a236-6ac0fb7d5d8a
---

# Deploy CAF Migration landing zone blueprint sample - Azure Blueprints | Microsoft Learn

Important

Azure Blueprints (Preview) will be **retired on January 31, 2027**, with a phased retirement that began July 31, 2026. Migrate your existing blueprint definitions and assignments to [Deployment Stacks](../../../../azure-resource-manager/bicep/deployment-stacks) (recommended) and [Template Specs](../../../../azure-resource-manager/bicep/template-specs). Blueprint artifacts are converted to ARM JSON templates or Bicep files used to define deployment stacks. For the full phased timeline, impact, and FAQ, see [Azure Blueprints retirement](../../blueprint-retirement) or https://aka.ms/AzureBlueprintsRetirement. To learn how to author an artifact as an ARM resource, see:

- [Policy](/en-us/azure/templates/microsoft.authorization/policyassignments?pivots=deployment-language-bicep)
- [RBAC](/en-us/azure/templates/microsoft.authorization/roleassignments?pivots=deployment-language-bicep)
- [Deployments](/en-us/azure/templates/microsoft.resources/deployments?pivots=deployment-language-bicep)

To deploy the Azure Blueprints CAF Migration landing zone blueprint sample, the following steps must be taken:

- Recommended to deploy the [CAF Foundation](../caf-foundation/) blueprint sample

- Create a new blueprint from the sample
- Mark your copy of the sample as **Published**
- Assign your copy of the blueprint to an existing subscription

If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.

## Create blueprint from sample

First, implement the blueprint sample by creating a new blueprint in your environment using the sample as a starter.

1. Select **All services** in the left pane. Search for and select **Blueprints**.
2. From the **Getting started** page on the left, select the **Create** button under *Create a blueprint*.
3. Find the **CAF Migration landing zone** blueprint sample under *Other Samples* and select **Use this sample**.
4. Enter the *Basics* of the blueprint sample:

    - **Blueprint name** Provide a name for your copy of the CAF Migration landing zone blueprint sample.
    - **Definition location** Use the ellipsis and select the management group to save your copy of the sample to.
5. Select the *Artifacts* tab at the top of the page or **Next: Artifacts** at the bottom of the page.
6. Review the list of artifacts that make up the blueprint sample. Many of the artifacts have parameters that we'll define later. Select **Save Draft** when you've finished reviewing the blueprint sample.

## Publish the sample copy

Your copy of the blueprint sample has now been created in your environment. It's created in **Draft** mode and must be **Published** before it can be assigned and deployed. The copy of the blueprint sample can be customized to your environment and needs, but that modification may move it away from the CAF migrate landing zone guidance.

1. Select **All services** in the left pane. Search for and select **Blueprints**.
2. Select the **Blueprint definitions** page on the left. Use the filters to find your copy of the blueprint sample and then select it.
3. Select **Publish blueprint** at the top of the page. In the new page on the right, provide a **Version** for your copy of the blueprint sample. This property is useful for if you make a modification later. Provide **Change notes** such as "First version published from the CAF migration landing zone blueprint sample." Then select **Publish** at the bottom of the page.

## Assign the sample copy

Once the copy of the blueprint sample has been successfully **Published**, it can be assigned to a subscription within the management group it was saved to. This step is where parameters are provided to make each deployment of the copy of the blueprint sample unique.

1. Select **All services** in the left pane. Search for and select **Blueprints**.
2. Select the **Blueprint definitions** page on the left. Use the filters to find your copy of the blueprint sample and then select it.
3. Select **Assign blueprint** at the top of the blueprint definition page.
4. Provide the parameter values for the blueprint assignment:

    - Basics

        - **Subscriptions**: Select one or more of the subscriptions that are in the management group you saved your copy of the blueprint sample to. If you select more than one subscription, an assignment will be created for each using the parameters entered.
        - **Assignment name**: The name is pre-populated for you based on the name of the blueprint. Change as needed or leave as is.
        - **Location**: Select a region for the managed identity to be created in.
        - Azure Blueprints uses this managed identity to deploy all artifacts in the assigned blueprint. To learn more, see [managed identities for Azure resources](../../../../active-directory/managed-identities-azure-resources/overview).
        - **Blueprint definition version**: Pick a **Published** version of your copy of the blueprint sample.
    - Lock Assignment

        Select the blueprint lock setting for your environment. For more information, see [blueprints resource locking](../../concepts/resource-locking).
    - Managed Identity

        Choose either the default *system assigned* managed identity option or the *user assigned* identity option.
    - Blueprint parameters

        The parameters defined in this section are used by many of the artifacts in the blueprint definition to provide consistency.

        - **Organization**: Enter your organization name such as Contoso or Fabrikam, must be unique.
        - **AzureRegion**: Select one Azure Region for Deployment.
    - Artifact parameters

        The parameters defined in this section apply to the artifact under which it's defined. These parameters are [dynamic parameters](../../concepts/parameters#dynamic-parameters) since they're defined during the assignment of the blueprint. For a full list or artifact parameters and their descriptions, see Artifact parameters table.
5. Once all parameters have been entered, select **Assign** at the bottom of the page. The blueprint assignment is created and artifact deployment begins. Deployment takes roughly five minutes. To check on the status of deployment, open the blueprint assignment.

Warning

The Azure Blueprints service and the built-in blueprint samples are **free of cost**. Azure resources are [priced by product](https://azure.microsoft.com/pricing/). Use the [pricing calculator](https://azure.microsoft.com/pricing/calculator/) to estimate the cost of running resources deployed by this blueprint sample.

## Artifact parameters table

The following table provides a list of the blueprint artifact parameters:

| Artifact name | Artifact type | Parameter name | Description |
| --- | --- | --- | --- |
| Deploy vNET Landing Zone | Resource Manager template | IPAddress\_Space | **Locked** - Provide first two octets example, 10.0 |
| Deploy Key Vault | Resource Manager template | KV-AccessPolicy | **Locked** - Group or User Object ID to grant permissions to in Key Vault |
| Deploy Log Analytics | Resource Manager template | LogAnalytics\_DataRetention | **Locked** - Number of days data will be retained in Log Analytics |
| Deploy Log Analytics | Resource Manager template | LogAnalytics\_Location | **Locked** - Region used when establishing the workspace |
| Deploy Azure Catalyst | Resource Manager template | Azure\_Migrate\_Location | **Locked** - Select the Region to deploy Azure Catalyst |