---
layout: Conceptual
title: MSP via CLI - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/metadata-security-protocol/other-examples/cli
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
description: MSP via  CLI
author: kaisulkin
ms.service: azure-virtual-machines
ms.topic: how-to
ms.date: 2025-09-04T00:00:00.0000000Z
ms.author: kaisulkin
locale: en-us
document_id: 520252e9-6c6b-27fc-e869-575ab28f2556
document_version_independent_id: db0de271-62d2-1499-6a72-8740221fccf4
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/metadata-security-protocol/other-examples/cli.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
interactive_type: azurecli
toc_rel: ../../toc.json
asset_id: virtual-machines/metadata-security-protocol/other-examples/cli
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/metadata-security-protocol/other-examples/cli.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
platformId: 60688a14-d6b3-cc51-7c6f-d210aae50396
---

# MSP via CLI - Azure Virtual Machines | Microsoft Learn

You can configure MSP in inline and advanced configuration using CLI. MSP supports CLI version &gt;= 2.74.0

Note

Before using CLI to configure MSP, ensure that you're registered with Azure Feature Exposure Control (AFEC) flag. If not, follow instructions [here.](../configuration)

## Deploy a Virtual Machine (VM) with MSP

For a new VM, use the command `az vm create`. You must specify `enable-proxy-agent`, `wire-server-mode` (Audit, Enforce, Disabled), and `imds-mode` (Audit, Enforce, Disabled)

#### Example of inline configuration

```azurecli
az vm create -g <Resource Group Name> --image Win2022DataCenter --enable-proxy-agent --wire-server-mode Audit --imds-mode Enforce --size Standard_DS1_v2 --name <VMName>
```

#### Example of advanced configuration

The main difference between inline and advanced configuration is that you provide a link to the SIG artifact that contains the allowlist for a more granular control over which applications or services can communicate with which endpoints. Instead of using `wire-server-mode`, use `wire-server-profile-id`. Similarly, instead of using `imds-mode`, use `imds-profile-id`.

```azurecli
az vm create -g <Resource Group Name> --image Win2022DataCenter --enable-proxy-agent --wire-server-profile-id <SIG artifact link> --imds-profile-id Enforce --size Standard_DS1_v2 --name <VMName>
```

![Screenshot of deploying a new Virtual Machine(VM) with MSP.](../images/portal-greenfield.png)

Note

Portal currently only supports [inline](../configuration#inline-configuration) configuration.

## Enable MSP on an existing VM with CLI

For an existing VM, use the command `az vm update`. You must specify `enable-proxy-agent`, `wire-server-mode` (Audit, Enforce, Disabled), and `imds-mode` (Audit, Enforce, Disabled)

#### Example of inline configuration

```azurecli
az vm update -g <Resource Group Name> --image Win2022DataCenter --enable-proxy-agent --wire-server-mode Audit --imds-mode Enforce --size Standard_DS1_v2 --name <VMName>
```

#### Example of advanced configuration

The main difference between inline and advanced configuration is that you'll provide a link to the SIG artifact that contains the allowlist for a more granular control over which applications/services can communicate with which endpoints. Instead of using `wire-server-mode`, use `wire-server-profile-id`. Similarly, instead of using `imds-mode`, use `imds-profile-id`.

```azurecli
az vm update -g <Resource Group Name> --image Win2022DataCenter --enable-proxy-agent --wire-server-profile-id <SIG artifact link> --imds-profile-id Enforce --size Standard_DS1_v2 --name <VMName>
```