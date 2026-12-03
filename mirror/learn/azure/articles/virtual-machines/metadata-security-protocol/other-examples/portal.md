---
layout: Conceptual
title: Configure MSP via the portal - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/metadata-security-protocol/other-examples/portal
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
description: View examples of configuring Metadata Security Protocol (MSP) for a new or existing virtual machine via the Azure portal.
author: kaisulkin
ms.service: azure-virtual-machines
ms.topic: how-to
ms.date: 2026-08-10T00:00:00.0000000Z
ms.author: kaisulkin
ai-usage: ai-assisted
locale: en-us
document_id: 4cbf440e-a298-0214-f4b4-38337f838226
document_version_independent_id: 35e69531-1e2c-52e0-2b1c-7554e80beaad
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/metadata-security-protocol/other-examples/portal.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
toc_rel: ../../toc.json
asset_id: virtual-machines/metadata-security-protocol/other-examples/portal
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/metadata-security-protocol/other-examples/portal.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/970f20f1-2f12-4aa9-9c95-c00fe1f5e722
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/432c4950-b799-4ed5-93d5-b9b2934edf7d
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
platformId: 49d4a589-6989-1943-d929-090972e1c841
---

# Configure MSP via the portal - Azure Virtual Machines | Microsoft Learn

Azure portal has preview support for configuring some aspects of Metadata Security Protocol (MSP).

Note

Currently, the portal is available only for subscriptions registered with the `Microsoft.Compute/ProxyAgentPreview` Azure Feature Exposure Control (AFEC) flag.

Important

Before you enable MSP, confirm that the Azure VM Guest Agent is healthy and that WireServer traffic bypasses all proxies. The VM requires direct access to `168.63.129.16` over TCP ports 80 and 32526. For more information, see [Network and proxy requirements](../overview#network-and-proxy-requirements).

## Deploy a VM with MSP

On the **Create a virtual machine** pane, make selections in the **Metadata Security Protocol** area.

![Screenshot that shows selections for deploying a new virtual machine with Metadata Security Protocol.](../images/portal-greenfield.png)

Note

The portal currently supports only [inline/basic](../configuration#inline-configuration) configuration.

## Enable MSP on an existing VM

Go to your virtual machine, and then go to **Settings** &gt; **Configuration**. Make your selections in the **Metadata Security Protocol** area.

![Screenshot that shows selections for enabling Metadata Security Protocol on an existing virtual machine.](../images/portal-brownfield.png)

## Validate the configuration

Start with both endpoints in `Audit` mode. After you save the configuration:

1. Follow [Validate MSP health and rules](../brownfield#validate-msp-health-and-rules) to verify GPA component health and the applied endpoint modes.
2. Review GPA audit logs for unexpected requests.
3. Run a benign VM extension operation. If the workload uses Azure Backup or restore points, validate those operations before you move to `Enforce` mode.

For scale sets or large VM fleets, update a small batch first. Expand the rollout only after Guest Agent and GPA health and representative workload operations succeed.