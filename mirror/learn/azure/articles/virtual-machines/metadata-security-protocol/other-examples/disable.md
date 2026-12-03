---
layout: Conceptual
title: Disable MSP - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/metadata-security-protocol/other-examples/disable
breadcrumb_path: ../../../breadcrumb/azure-compute/toc.json
feedback_help_link_url: https://learn.microsoft.com/answers/tags/94/azure-virtual-machines/
feedback_help_link_type: get-help-at-qna
feedback_product_url: https://feedback.azure.com/d365community/forum/ec2f1827-be25-ec11-b6e6-000d3a4f0f1c
feedback_system: Standard
permissioned-type: public
recommendations: true
recommendation_types:
- Training
- Certification
uhfHeaderId: azure
ms.suite: office
learn_banner_products:
- azure-virtual-machines
manager: rayoflores
ms.reviewer: azmetadatadev
description: Learn how to disable Metadata Security Protocol (MSP) by using the REST API and the Azure portal.
author: kaisulkin
ms.service: azure-virtual-machines
ms.topic: how-to
ms.date: 2025-04-08T00:00:00.0000000Z
ms.author: kaisulkin
locale: en-us
document_id: 96069cac-5909-83ea-5a26-0fba9ff0dfe5
document_version_independent_id: 17af08f1-ecbe-3ff6-7b73-5451621a9eaa
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/metadata-security-protocol/other-examples/disable.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
toc_rel: ../../toc.json
asset_id: virtual-machines/metadata-security-protocol/other-examples/disable
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/metadata-security-protocol/other-examples/disable.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/970f20f1-2f12-4aa9-9c95-c00fe1f5e722
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/432c4950-b799-4ed5-93d5-b9b2934edf7d
platformId: 864d4c7d-aa6a-64cb-18c9-a37b007a7114
---

# Disable MSP - Azure Virtual Machines | Microsoft Learn

You can disable Metadata Security Protocol (MSP) by using the REST API and (partially) by using the Azure portal.

## REST API

Set `securityProfile.proxyAgentSettings.enabled` to `false`:

```http
PATCH https://management.azure.com/subscriptions/{subscription-id}/resourceGroups/{resource-group-name}/providers/Microsoft.Compute/virtualMachines/{virtualMachine-Name}?api-version=2024-03-01
{
  "properties": {
    "securityProfile": {
      "proxyAgentSettings": {
        "enabled": false,
      }
    },
  }
}
```

## Azure portal

The portal doesn't allow disabling MSP completely at this time. But you can disable enforcement of security requirements to allow requests to flow normally.

Go to your virtual machine, and then go to **Settings** &gt; **Configuration**. In the **Metadata Security Protocol** area, in the boxes for enforcement mode, select **Disabled**.

![Screenshot that shows selections in the Azure portal for disabling enforcement mode.](../images/disable-msp-portal.png)