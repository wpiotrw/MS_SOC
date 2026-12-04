---
layout: FAQ
title: Frequently asked questions for Linux VMs in Azure - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/linux/faq
summary: >
  <p>This article addresses some common questions about Linux virtual machines created in Azure using the Resource Manager deployment model. For the Windows version of this topic, see <a href="../windows/faq">Frequently asked question about Windows Virtual Machines</a></p>
breadcrumb_path: ../../breadcrumb/azure-compute/toc.json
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
ms.reviewer: wwilliams
description: Provides answers to some of the common questions about Linux virtual machines created with the Resource Manager model.
author: kaza-sriram
ms.service: azure-virtual-machines
ms.collection: linux
ms.topic: faq
ms.date: 2024-03-06T00:00:00.0000000Z
ms.author: prkazasr
locale: en-us
document_id: 438a36d1-e1ed-c78e-e9f4-396afe36928c
document_version_independent_id: 741c1587-7252-1edb-20d6-afaf77004bd6
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/linux/faq.yml
site_name: Docs
depot_name: Learn.azure-compute
page_type: faq
toc_rel: ../toc.json
asset_id: virtual-machines/linux/faq
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/linux/faq.yml
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
platformId: 116cac7e-f94a-0f1c-7a4b-a3b58a81196e
---

# Frequently asked questions for Linux VMs in Azure - Azure Virtual Machines | Microsoft Learn

This article addresses some common questions about Linux virtual machines created in Azure using the Resource Manager deployment model. For the Windows version of this topic, see [Frequently asked question about Windows Virtual Machines](../windows/faq)

## What can I run on an Azure VM?

All subscribers can run server software on an Azure virtual machine. For more information, see [Linux on Azure-Endorsed Distributions](endorsed-distros)

## How much storage can I use with a virtual machine?

Each data disk can be up to 32,767 GiB. The number of data disks you can use depends on the size of the virtual machine. For details, see [Sizes for Virtual Machines](../sizes).

Azure managed disks are the recommended disk storage offerings for use with Azure Virtual Machines for persistent storage of data. You can use multiple managed disks with each Virtual Machine. Managed disks offer two types of durable storage options: Premium and Standard managed disks. For pricing information, see [managed disks Pricing](https://azure.microsoft.com/pricing/details/managed-disks).

Azure storage accounts can also provide storage for the operating system disk and any data disks. Each disk is a .vhd file stored as a page blob. For pricing details, see [Storage Pricing Details](https://azure.microsoft.com/pricing/details/storage/).

## How can I access my virtual machine?

Establish a remote connection to sign on to the virtual machine, using Secure Shell (SSH). See the instructions on how to connect [from Windows](ssh-from-windows) or [from Linux and Mac](mac-create-ssh-keys). By default, SSH allows a maximum of 10 concurrent connections. You can increase this number by editing the configuration file.

If you’re having problems, check out [Troubleshoot Secure Shell (SSH) connections](/en-us/troubleshoot/azure/virtual-machines/troubleshoot-ssh-connection?toc=%2fazure%2fvirtual-machines%2flinux%2ftoc.json).

## Can I use the temporary disk, mounted under (/mnt) to store data?

Don't use the temporary disk, mounted under (/mnt) to store data. It's only there for temporary storage and if you want swap files. Data stored in there can't be recovered and it will be removed during certain virtual machine operations (stop/start, redeploy, and others).

## Can I copy or clone an existing Azure VM?

Yes. For instructions, see [How to create a copy of a Linux virtual machine in the Resource Manager deployment model](/en-us/previous-versions/azure/virtual-machines/linux/copy-vm).

## Why am I not seeing Canada Central and Canada East regions through Azure Resource Manager?

The two new regions of Canada Central and Canada East aren't automatically registered for virtual machine creation for existing Azure subscriptions. This registration is done automatically when a virtual machine is deployed through the Azure portal to any other region using Azure Resource Manager. After a virtual machine is deployed to any other Azure region, the new regions should be available for subsequent virtual machines.

## Can I add a NIC to my VM after it's created?

Yes, this is now possible. The VM first needs to be stopped deallocated. Then you can add or remove a NIC (unless it's the last NIC on the VM).

## Are there any computer name requirements?

Yes. The computer name can be a maximum of 64 characters in length. See [Naming conventions rules and restrictions](/en-us/azure/architecture/best-practices/resource-naming) for more information around naming your resources.

## Are there any resource group name requirements?

Yes. The resource group name can be a maximum of 90 characters in length. See [Naming conventions rules and restrictions](/en-us/azure/architecture/best-practices/resource-naming) for more information about resource groups.

## What are the username requirements when creating a VM?

Usernames should be 1 - 32 characters in length.

The following usernames aren't allowed:

- `1`
- `123`
- `a`
- `actuser`
- `adm`
- `admin`
- `admin1`
- `admin2`
- `administrator`
- `aspnet`
- `backup`
- `console`
- `david`
- `guest`
- `john`
- `owner`
- `root`
- `server`
- `sql`
- `support_388945a0`
- `support`
- `sys`
- `test`
- `test1`
- `test2`
- `test3`
- `user`
- `user1`
- `user2`
- `user3`
- `user4`
- `user5`
- `video`

## What are the password requirements when creating a VM?

There are varying password length requirements, depending on the tool you're using:

- Azure portal - between 12 - 72 characters
- Azure PowerShell - between 8 - 123 characters
- Azure CLI - between 12 - 123 characters
- Azure Resource Manager (ARM) templates - 12 - 72 characters and control characters aren't allowed

Passwords must also meet three out of the following four complexity requirements:

- Have lower characters
- Have upper characters
- Have a digit
- Have a special character (Regex match [\W\_])

The following passwords aren't allowed:

- abc@123
- P@$$w0rd
- P@ssw0rd
- P@ssword123
- Pa$$word
- pass@word1
- Password!
- Password1
- Password22
- iloveyou!