---
title: Create and encrypt a Linux VM with the Azure portal - Azure Virtual Machines | Microsoft Learn
description: In this quickstart, you learn how to use the Azure portal to create and encrypt a Linux virtual machine.
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/linux/disk-encryption-portal-quickstart
platformId: 9cf4e6b9-2577-c425-3def-255d89176c93
---

# Create and encrypt a Linux VM with the Azure portal - Azure Virtual Machines

Important

Azure Disk Encryption is scheduled for retirement on **September 15, 2028**. Until that date, you can continue to use Azure Disk Encryption without disruption. On September 15, 2028, ADE-enabled workloads will continue to run, but encrypted disks will fail to unlock after VM reboots, resulting in service disruption.

Also, Azure Disk Encryption (ADE) has **no planned support for post-quantum cryptography (PQC)**.

Use [encryption at host](/en-us/azure/virtual-machines/disk-encryption) for new VMs, or consider [Confidential VM sizes with OS disk encryption](/en-us/azure/confidential-computing/confidential-vm-overview#confidential-os-disk-encryption) for confidential computing workloads. All ADE-enabled VMs (including backups) must migrate to encryption at host before the retirement date to avoid service disruption. If you require PQC protection and use customer-managed keys with encryption at host, validate your key configuration against your specific PQC requirements. For more information, see [Migrate from Azure Disk Encryption to encryption at host](/en-us/azure/virtual-machines/disk-encryption-migrate).

**Applies to:** ✔️ Linux VMs ✔️ Flexible scale sets

You can create Azure virtual machines (VMs) through the Azure portal. The Azure portal is a browser-based user interface to create VMs and their associated resources. In this quickstart you'll use the Azure portal to deploy a Linux virtual machine (VM) running Ubuntu 18.04 LTS, create a key vault for the storage of encryption keys, and encrypt the VM. However, you can use any [ADE-supported Linux image version](/en-us/azure/virtual-machines/linux/disk-encryption-overview#supported-operating-systems) instead of an Ubuntu VM.

If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.

## Sign in to Azure

Sign in to the [Azure portal](https://portal.azure.com).

## Create a virtual machine

1. Choose **Create a resource** in the upper left corner of the Azure portal.
2. In the New page, under Popular, select **Ubuntu Server 18.04 LTS**.
3. In the Basics tab, under Project details, verify that the correct subscription is selected.
4. For **Resource group**, select **Create new**. Enter *myResourceGroup* as the name and select **OK**.
5. For **Virtual machine name**, enter *MyVM*.
6. For **Region**, select *(US) East US*.
7. Verify the **Size** is *Standard D2s v3*.
8. Under **Administrator account**, select *Password* as the **Authentication type**. Enter a user name and a password.

    ![Linux VM creation screen](../media/disk-encryption/portal-quickstart-linux-vm-creation.png)

    Warning

    The "Disks" tab features an "Encryption Type" field under **Disk options**. This field is used to specify encryption options for [managed disks](../managed-disks-overview) + CMK, **not** for Azure Disk Encryption.

    To avoid confusion, we suggest you skip the *Disks* tab entirely while completing this tutorial.
9. Select the **Monitoring** tab and verify that you have a diagnostics storage account. If you have no storage accounts, select **Create new**, name your storage account *myStorageAccount*, and select **OK**.

    ![ResourceGroup creation screen](../media/disk-encryption/portal-quickstart-vm-creation-storage.png)
10. Select **Review + create**.
11. On the **Create a virtual machine** page, you can see the details about the VM you're about to create. When you're ready, select **Create**.

It takes a few minutes for your VM to be deployed. When the deployment is finished, move on to the next section.

## Encrypt the virtual machine

1. When the VM deployment is complete, select **Go to resource**.
2. On the left-hand sidebar, select **Disks**.
3. On the top bar, select **Additional settings** .
4. Under **Encryption settings** &gt; **Disks to encrypt**, select **OS and data disks**.

    ![Screenshot that highlights OS and data disks.](../media/disk-encryption/portal-quickstart-disks-to-encryption.png)
5. Under **Encryption settings**, choose **Select a key vault and key for encryption**.
6. On the **Select key from Azure Key Vault** screen, select ***Create new***.

    ![Screenshot that highlights Create new.](../media/disk-encryption/portal-qs-keyvault-create.png)
7. To the left of **Key vault and key**, select **Click to select a key**.
8. On the **Select key from Azure Key Vault**, under the **key vault** field, select **Create new**.
9. On the **Create key vault** screen, ensure that the Resource Group is *myResourceGroup*, and give your key vault a name. Every key vault across Azure must have a unique name.
10. On the **Access Policies** tab, check the **Azure Disk Encryption for volume encryption** box.

    ![disks and encryption selection](../media/disk-encryption/portal-quickstart-keyvault-enable.png)
11. Select **Review + create**.
12. After the key vault passes validation, select **Create**. This returns you to the **Select key from Azure Key Vault** screen.
13. Leave the **Key** field blank and choose **Select**.
14. At the top of the encryption screen, select **Save**. A popup will warn you that the VM will reboot. Select **Yes**.

## Clean up resources

When no longer needed, you can delete the resource group, virtual machine, and all related resources. To do so, select the resource group for the virtual machine, select Delete, then confirm the name of the resource group to delete.