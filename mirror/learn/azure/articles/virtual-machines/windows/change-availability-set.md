---
layout: HowTo
title: Change a VM's availability set by using Azure PowerShell - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/windows/change-availability-set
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
ms.reviewer: mimckitt
description: Learn how to change the availability set for your virtual machine by using Azure PowerShell.
author: kaza-sriram
ms.author: prkazasr
ms.date: 2021-03-08T00:00:00.0000000Z
ms.service: azure-virtual-machines
ms.topic: how-to
ms.custom:
- devx-track-azurepowershell
- ge-structured-content-pilot
locale: en-us
document_id: 7eed234f-9a8d-4c1b-2368-fe4c8fbe8299
document_version_independent_id: 876980d5-e42c-b070-c0a6-73ed3f2c91d1
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/windows/change-availability-set.yml
site_name: Docs
depot_name: Learn.azure-compute
page_type: HowTo
toc_rel: ../toc.json
asset_id: virtual-machines/windows/change-availability-set
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/windows/change-availability-set.yml
platformId: ad497ee8-0fcb-da7a-7914-adc4d7ee0b8c
---

# Change a VM's availability set by using Azure PowerShell - Azure Virtual Machines | Microsoft Learn

**Applies to:** ✔️ Linux VMs ✔️ Windows VMs

The following steps describe how to change the availability set of a virtual machine (VM) by using Azure PowerShell. You can add a VM to an availability set only when you're creating the VM. To change the availability set, you need to delete and then re-create the VM.

This article was last tested on February 12, 2019 by using [Azure Cloud Shell](https://shell.azure.com/powershell) and the [Az PowerShell module](/en-us/powershell/azure/install-azure-powershell) version 1.2.0.

Warning

This is just an example. In some cases, you'll need to update it for your specific deployment.

Make sure the disks are set to `detach` as the [delete](../delete) option. If they're set to `delete`, update the VMs before you delete the VMs.

If your VM is attached to a load balancer, you need to update the script to handle that case.

Some extensions might also need to be reinstalled after you finish this process.

If your VM uses hybrid benefits, you need to update the example to enable hybrid benefits on the new VM.

## Prerequisites

None

## Change the availability set

The following script provides an example of gathering the required information, deleting the original VM, and then re-creating it in a new availability set:

```powershell
  # Set variables
      $resourceGroup = "myResourceGroup"
      $vmName = "myVM"
      $newAvailSetName = "myAvailabilitySet"

  # Get the details of the VM to be moved to the availability set
      $originalVM = Get-AzVM `
        -ResourceGroupName $resourceGroup `
        -Name $vmName

  # Create a new availability set if it doesn't exist
      $availSet = Get-AzAvailabilitySet `
        -ResourceGroupName $resourceGroup `
        -Name $newAvailSetName `
        -ErrorAction Ignore
      if (-Not $availSet) {
      $availSet = New-AzAvailabilitySet `
        -Location $originalVM.Location `
        -Name $newAvailSetName `
        -ResourceGroupName $resourceGroup `
        -PlatformFaultDomainCount 2 `
        -PlatformUpdateDomainCount 2 `
        -Sku Aligned
      }

  # Remove the original VM
      Remove-AzVM -ResourceGroupName $resourceGroup -Name $vmName

  # Create the basic configuration for the replacement VM.
      $newVM = New-AzVMConfig `
        -VMName $originalVM.Name `
        -VMSize $originalVM.HardwareProfile.VmSize `
        -AvailabilitySetId $availSet.Id
  
  # For a Linux VM, change the last parameter from -Windows to -Linux
      Set-AzVMOSDisk `
        -VM $newVM -CreateOption Attach `
        -ManagedDiskId $originalVM.StorageProfile.OsDisk.ManagedDisk.Id `
        -Name $originalVM.StorageProfile.OsDisk.Name `
        -Windows

  # Add data disks
      foreach ($disk in $originalVM.StorageProfile.DataDisks) { 
      Add-AzVMDataDisk -VM $newVM `
        -Name $disk.Name `
        -ManagedDiskId $disk.ManagedDisk.Id `
        -Caching $disk.Caching `
        -Lun $disk.Lun `
        -DiskSizeInGB $disk.DiskSizeGB `
        -CreateOption Attach
      }
      
  # Add NICs and keep the same NICs as primary; keep the private IP too, if it exists
      foreach ($nic in $originalVM.NetworkProfile.NetworkInterfaces) {	
      if ($nic.Primary -eq "True")
      {
              Add-AzVMNetworkInterface `
                -VM $newVM `
                -Id $nic.Id -Primary
                }
            else
                {
                  Add-AzVMNetworkInterface `
                  -VM $newVM `
                  -Id $nic.Id 
                  }
        }

  # Re-create the VM
      New-AzVM `
        -ResourceGroupName $resourceGroup `
        -Location $originalVM.Location `
        -VM $newVM `
        -DisableBginfoExtension
```