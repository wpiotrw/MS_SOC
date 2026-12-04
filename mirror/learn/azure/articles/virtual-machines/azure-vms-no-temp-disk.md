---
layout: FAQ
title: FAQ Azure VM sizes with no local temporary disk - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/azure-vms-no-temp-disk
summary: >
  <div class="TIP">

  <p>Tip</p>

  <p>Try the <strong><a href="https://aka.ms/vm-selector">Virtual Machine selector tool</a></strong> to find other sizes that best fit your workload.</p>

  </div>

  <p>This article provides answers to frequently asked questions (FAQ) about Azure VM sizes that don't have a local temporary disk (that is, no local temp disk).</p>
breadcrumb_path: ../breadcrumb/azure-compute/toc.json
feedback_help_link_url: https://learn.microsoft.com/answers/tags/94/azure-virtual-machines/
feedback_help_link_type: get-help-at-qna
feedback_product_url: https://feedback.azure.com/d365community/forum/79b1327d-d925-ec11-b6e6-000d3a4f06a4
feedback_system: Standard
permissioned-type: public
recommendations: true
recommendation_types:
- Training
- Certification
uhfHeaderId: azure
ms.suite: office
manager: rayoflores
ms.reviewer: mimckitt
description: This article provides answers to frequently asked questions (FAQ) about Microsoft Azure VM sizes that don’t have local temporary disk.
author: kaza-sriram
ms.service: azure-virtual-machines
ms.topic: faq
ms.subservice: sizes
ms.author: prkazasr
ms.date: 2020-06-15T00:00:00.0000000Z
locale: en-us
document_id: 491f3079-7fe0-9bba-dde4-89b5de7eb8e7
document_version_independent_id: ca05a139-92b7-299a-dd2e-a8a62e82937d
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/azure-vms-no-temp-disk.yml
site_name: Docs
depot_name: Learn.azure-compute
page_type: faq
toc_rel: toc.json
asset_id: virtual-machines/azure-vms-no-temp-disk
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/azure-vms-no-temp-disk.yml
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/bcbcbad5-4208-4783-8035-8481272c98b8
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/43b2e5aa-8a6d-4de2-a252-692232e5edc8
platformId: 2014e6bf-e008-9aa0-6778-c2b6d9704b87
---

# FAQ Azure VM sizes with no local temporary disk - Azure Virtual Machines | Microsoft Learn

Tip

Try the **[Virtual Machine selector tool](https://aka.ms/vm-selector)** to find other sizes that best fit your workload.

This article provides answers to frequently asked questions (FAQ) about Azure VM sizes that don't have a local temporary disk (that is, no local temp disk).

## What does no local temp disk mean?

Traditionally, we have had VM sizes (for example, Standard\_D2s\_v3, Standard\_E48\_v3) that include a small local disk (that is, a D: Drive). With the VM series such as [Dasv5](dasv5-dadsv5-series) and [Easv5](easv5-eadsv5-series) that small local disk no longer exists. However, you can still attach Standard HDD, Premium SSD or Ultra Disk to use as remote storage.

## What if I still want a local temp disk?

If your workload requires a local temporary disk, we still offer sizes such as the [Dadsv5](dasv5-dadsv5-series).

Note

Local temporary disk isn't persistent; to ensure your data is persistent, please use Standard HDD, Premium SSD or Ultra Disk options.

## Can I resize a VM size that has a local temp disk to a VM size with no local temp disk?

Resize between disk and diskless sizes is supported for Linux VMs. For Windows, the only combinations allowed for resizing are:

1. VM (with local temp disk) -&gt; VM (with local temp disk); and
2. VM (with no local temp disk) -&gt; VM (with no local temp disk).

If interested in a work around for Windows, please see next question.

Note

If an image depends on the resource disk, or a pagefile or swapfile exists on the local temp disk, the diskless images won't work—instead, use the ‘with disk’ alternative.

## How do I migrate my Windows VM from a size with local temp disk to a VM size with no local temp disk?

You can migrate by following these steps:

1. Connect to your Virtual Machine that has a local temporary disk (for example, a D: Drive) as a local admin.
2. Follow the guidelines on the "Temporarily move pagefile.sys to C drive" section of [Use the D: drive as a data drive on a Windows VM](windows/change-drive-letter) to move the page file from the local temporary disk (D: drive) to the C: drive.

    Note

    Follow the guidelines on the "Temporarily move pagefile.sys to C drive" section of Use the D: drive as a data drive on a Windows VM to move page file from the local temporary disk (D: drive) to C: drive. **Deviation from the steps outlined will lead to the error message - "Unable to resize the VM since changing from resource disk to non-resource disk VM size and vice-versa is not allowed.**
3. Take a snapshot of the VM by following the steps outlined in [Create a snapshot using the portal or Azure CLI](linux/snapshot-copy-managed-disk).
4. Use snapshot to create a new diskless VM (such as, Dv5, Dsv5, Dasv5, Ev5, Esv5, Easv5 series) by following the steps outlined in [Create a virtual machine from a snapshot with CLI](/en-us/previous-versions/azure/virtual-machines/scripts/virtual-machines-linux-cli-sample-create-vm-from-snapshot).

## Are VM sizes with no local temp disk supported by both Linux and Windows Operating Systems (OS)?

Yes.

## Will this break my custom scripts, custom images or OS images that have scratch files or page files on a local temp disk?

If the custom OS image points to the local temp disk, the image might not work correctly with this diskless size.