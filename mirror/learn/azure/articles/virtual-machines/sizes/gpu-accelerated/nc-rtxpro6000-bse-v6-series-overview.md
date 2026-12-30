---
title: NC_RTXPRO6000BSE_v6 Size Series Overview - Azure Virtual Machines | Microsoft Learn
description: Overview and FAQs for NC_RTXPRO6000BSE_v6-series sizes
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nc-rtxpro6000-bse-v6-series-overview
platformId: 52f1c9eb-2a69-b325-fd52-65ba833d8070
---

# NC_RTXPRO6000BSE_v6 Size Series Overview - Azure Virtual Machines

The NCv6-series is a single virtual machine (VM) family for single-node compute, virtual desktop infrastructure (VDI), and gaming workloads. Below we outline general information and onboarding for the NCv6-series.

## VM Software Driver Installation

**Linux**

For information on installing NVIDIA GPU drivers on N-series VMs (including NCv6-series) running Linux - refer to [the documentation](/en-us/azure/virtual-machines/linux/n-series-driver-setup#install-grid-drivers-on-ncv6-rtx-pro-6000-bse-vms).

**Windows**

For information on installing NVIDIA GPU drivers on N-series VMs (including NCv6-series) running Windows – refer to [the documentation](/en-us/azure/virtual-machines/windows/n-series-driver-setup#nvidia-gridvgpu-drivers).

## Supported Operating Systems (OS) and Versions

| OS Family | Versions |
| --- | --- |
| Windows | • Windows 11 26H2 (including all supported Windows 11 releases up to 26H2. Windows Enterprise multi-session not supported). |
| Windows Server | • Windows Server 2025  • Windows Server 2022 |
| Ubuntu | • Ubuntu 26.04 LTS  • Ubuntu 24.04 LTS  • Ubuntu 22.04 LTS |
| Red Hat Enterprise Linux (RHEL) | • RHEL 10.2  • RHEL 9.8 |
| SUSE Linux Enterprise Server | • SUSE Linux Enterprise Server 15.6 |

## HPC Image

If you would like to create an NCv6-series VM using an [HPC image](/en-us/azure/virtual-machines/azure-hpc-vm-images), please use the following commands and replace the vmname, username, resourcegroup, and VM size inputs as necessary:

```
vmname="myVM"
username="azureuser"
resourcegroup="myresourcegroup"
az vm create \
 --resource-group $resourcegroup \
 --name $vmname \
 --image azure-hpc:ubuntu-hpc-test:2404-rtx:latest \
 --size Standard_NC144lds_xl_RTXPRO6000BSE_v6 \
 --public-ip-sku Standard \
 --admin-username $username \
 --generate-ssh-keys
```