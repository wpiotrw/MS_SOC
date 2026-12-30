---
title: Create and encrypt a Linux VM with Azure CLI - Azure Virtual Machines | Microsoft Learn
description: In this quickstart, you learn how to use Azure CLI to create and encrypt a Linux virtual machine.
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/linux/disk-encryption-cli-quickstart
platformId: 78343a64-f27e-48c8-2758-a1b62fc9bf5d
---

# Create and encrypt a Linux VM with Azure CLI - Azure Virtual Machines

Important

Azure Disk Encryption is scheduled for retirement on **September 15, 2028**. Until that date, you can continue to use Azure Disk Encryption without disruption. On September 15, 2028, ADE-enabled workloads will continue to run, but encrypted disks will fail to unlock after VM reboots, resulting in service disruption.

Also, Azure Disk Encryption (ADE) has **no planned support for post-quantum cryptography (PQC)**.

Use [encryption at host](/en-us/azure/virtual-machines/disk-encryption) for new VMs, or consider [Confidential VM sizes with OS disk encryption](/en-us/azure/confidential-computing/confidential-vm-overview#confidential-os-disk-encryption) for confidential computing workloads. All ADE-enabled VMs (including backups) must migrate to encryption at host before the retirement date to avoid service disruption. If you require PQC protection and use customer-managed keys with encryption at host, validate your key configuration against your specific PQC requirements. For more information, see [Migrate from Azure Disk Encryption to encryption at host](/en-us/azure/virtual-machines/disk-encryption-migrate).

**Applies to:** ✔️ Linux VMs ✔️ Flexible scale sets

Use the Azure CLI to create and manage Azure resources from the command line or in scripts. This quickstart shows you how to use the Azure CLI to create and encrypt a Linux virtual machine (VM).

If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.

If you choose to install and use the Azure CLI locally, this quickstart requires that you're running the Azure CLI version 2.0.30 or later. Run `az --version` to find the version. If you need to install or upgrade, see [Install Azure CLI](/en-us/cli/azure/install-azure-cli).

## Create a resource group

Create a resource group with the [az group create](/en-us/cli/azure/group#az-group-create) command. An Azure resource group is a logical container into which Azure resources are deployed and managed. The following example creates a resource group named *myResourceGroup* in the *eastus* location:

```azurecli
az group create --name "myResourceGroup" --location "eastus"
```

## Create a virtual machine

Create a VM with [az vm create](/en-us/cli/azure/vm#az-vm-create). The following example creates a VM named *myVM*.

```azurecli
az vm create \
    --resource-group "myResourceGroup" \
    --name "myVM" \
    --image "Canonical:UbuntuServer:20.04-LTS:latest" \
    --size "Standard_D2S_V3"\
    --generate-ssh-keys
```

Note

You can use any [ADE-supported Linux image version](/en-us/azure/virtual-machines/linux/disk-encryption-overview#supported-operating-systems) instead of an Ubuntu VM. Replace `Canonical:UbuntuServer:20.04-LTS:latest` accordingly.

It takes a few minutes to create the VM and supporting resources. The following example output shows the VM create operation was successful.

```json
{
  "fqdns": "",
  "id": "/subscriptions/<guid>/resourceGroups/myResourceGroup/providers/Microsoft.Compute/virtualMachines/myVM",
  "location": "eastus",
  "macAddress": "00-0D-3A-23-9A-49",
  "powerState": "VM running",
  "privateIpAddress": "10.0.0.4",
  "publicIpAddress": "52.174.34.95",
  "resourceGroup": "myResourceGroup"
}
```

## Create a key vault configured for encryption keys

Azure Disk Encryption stores its encryption key in an Azure Key Vault. Create a key vault with [az keyvault create](/en-us/cli/azure/keyvault#az-keyvault-create). To enable the key vault to store encryption keys, use the `--enabled-for-disk-encryption` parameter.

Important

Every key vault must have a name that is unique across Azure. Replace &lt;your-unique-keyvault-name&gt; with the name you choose.

```azurecli
az keyvault create --name "<your-unique-keyvault-name>" --resource-group "myResourceGroup" --location "eastus" --enabled-for-disk-encryption
```

## Encrypt the virtual machine

Encrypt your VM with [az vm encryption](/en-us/cli/azure/vm/encryption), providing your unique key vault name to the `--disk-encryption-keyvault` parameter.

```azurecli
az vm encryption enable -g "MyResourceGroup" --name "myVM" --disk-encryption-keyvault "<your-unique-keyvault-name>"
```

After a moment the process returns, "The encryption request was accepted. Use 'show' command to monitor the progress.". The "show" command is [az vm show](/en-us/cli/azure/vm/encryption#az-vm-encryption-show).

```azurecli
az vm encryption show --name "myVM" -g "MyResourceGroup"
```

When encryption is enabled, you'll see "EnableEncryption" in the returned output:

```output
"EncryptionOperation": "EnableEncryption"
```

## Clean up resources

When no longer needed, you can use the [az group delete](/en-us/cli/azure/group) command to remove the resource group, VM, and key vault.

```azurecli
az group delete --name "myResourceGroup"
```