---
layout: Conceptual
title: Mbdsv4 size series (Preview) - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/memory-optimized/mbdsv4-series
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
author: chiefabel7
learn_banner_products:
- azure-virtual-machines
manager: rayoflores
ms.reviewer: mattmcinnes
ms.author: zhangjay
ms.update-cycle: 1095-days
description: Information on and specifications of the Mbdsv4-series sizes
ms.service: azure-virtual-machines
ms.subservice: sizes
ms.topic: concept-article
ms.date: 2026-03-05T00:00:00.0000000Z
locale: en-us
document_id: 5620a8c4-c995-4171-92c2-70354b9f99c7
document_version_independent_id: 7aa90c66-f72f-1b4f-782f-5eaf425759bc
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/sizes/memory-optimized/mbdsv4-series.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
toc_rel: ../../toc.json
asset_id: virtual-machines/sizes/memory-optimized/mbdsv4-series
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/sizes/memory-optimized/mbdsv4-series.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/0811fd70-54cc-4b30-9df4-d821a6be00ca
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/e026b98e-678e-4406-bc80-b3daea608acc
platformId: 8e75c096-fc30-d102-a0ab-7daaca917454
---

# Mbdsv4 size series (Preview) - Azure Virtual Machines | Microsoft Learn

The memory and storage optimized Mbdsv4 VM series use 6th generation Intel® Xeon® Scalable processors and provide higher remote disk storage performance. These new VM sizes offer up to 4 TB of RAM, up to 780,000 IOPS, and 16 GBps throughput to remote disk storage with an NVMe interface by using Ultra Disk and Premium SSD v2.

The increased remote storage performance of these VMs is ideal for storage throughput-intensive workloads such as relational databases and data analytics applications.

## Host specifications

| Part | Quantity^Count Units^ | Specs^SKU ID, Performance Units, etc.^ |
| --- | --- | --- |
| Processor | 16 - 304 vCPUs | 6th generation Intel® Xeon® Scalable processors (Granite Rapids) [x86-64] |
| Memory | 128 - 3892 GiB |  |
| Local Storage | 2 Disks | 800 - 12000 GiB 200,000 - 3,200,000 IOPS (RR) 2,000 - 16,000 MBps (SR) |
| Remote Storage | 64 Disks | 64,000 - 780,000 IOPS 2,000 - 16,000 MBps |
| Network | 8 NICs | 16,000 - 100,000 Mbps  Interfaces: NetVSC, MANA |
| Accelerators | None |  |

## Feature support

[Premium Storage](../../premium-storage-performance): Supported [Premium Storage caching](../../premium-storage-performance): Supported [Live Migration](../../maintenance-and-updates): Limited Support [Memory Preserving Updates](../../maintenance-and-updates): Not Supported [Generation 2 VMs](../../generation-2): Supported [Generation 1 VMs](../../generation-2): Not Supported [Accelerated Networking](/en-us/azure/virtual-network/create-virtual-machine-accelerated-networking): Supported [Ephemeral OS Disk](../../ephemeral-os-disks): Supported [Nested Virtualization](/en-us/virtualization/hyper-v-on-windows/user-guide/nested-virtualization): Not Supported [Hibernation](../../hibernate-resume): Not Supported [Write Accelerator](/en-us/azure/virtual-machines/how-to-enable-write-accelerator): Not Supported

## Sizes in series (NVMe)

# [Basics](#tab/sizebasic)
vCPUs and memory for each size

| Size Name | vCPUs (Qty.) | Memory (GiB) |
| --- | --- | --- |
| Standard\_M16bds\_v4 | 16 | 128 |
| Standard\_M32bds\_v4 | 32 | 256 |
| Standard\_M48bds\_v4 | 48 | 384 |
| Standard\_M64bds\_v4 | 64 | 512 |
| Standard\_M96bds\_1\_v4 | 96 | 768 |
| Standard\_M128bds\_1\_v4 | 128 | 1024 |
| Standard\_M64bds\_1\_v4 | 64 | 1440 |
| Standard\_M96bds\_2\_v4 | 96 | 1946 |
| Standard\_M128bds\_3\_v4 | 128 | 2796 |
| Standard\_M176bds\_4\_v4 | 176 | 3892 |
| Standard\_M256bds\_2\_v4 | 256 | 2048 |
| Standard\_M304bds\_4\_v4 | 304 | 3800 |

#### VM Basics resources

- [Check vCPU quotas](../../quotas)

# [Local Storage](#tab/sizestoragelocal)
| Size Name | MAX Temp Storage Disks (Qty.) | Temp Storage (GiB) | Temp Disk Random Read IOPS | Temp Disk Sequential ReadThroughput (MBps) | Temp Disk Random Write IOPS | Temp Disk Sequential Write Throughpit (MBps) |
| --- | --- | --- | --- | --- | --- | --- |
| Standard\_M16bds\_v4 | 2 | 400 | 200,000 | 2,000 | 100,000 | 1,000 |
| Standard\_M32bds\_v4 | 2 | 400 | 400,000 | 4,000 | 200,000 | 2,000 |
| Standard\_M48bds\_v4 | 2 | 400 | 400,000 | 4,000 | 200,000 | 2,000 |
| Standard\_M64bds\_v4 | 2 | 800 | 800,000 | 6,000 | 400,000 | 3,000 |
| Standard\_M96bds\_1\_v4 | 2 | 800 | 1,200,000 | 8,000 | 600,000 | 4,000 |
| Standard\_M128bds\_1\_v4 | 2 | 800 | 1,600,000 | 10,000 | 800,000 | 5,000 |
| Standard\_M64bds\_1\_v4 | 2 | 1500 | 1,200,000 | 8,000 | 600,000 | 4,000 |
| Standard\_M96bds\_2\_v4 | 2 | 2250 | 1,600,000 | 10,000 | 800,000 | 5,000 |
| Standard\_M128bds\_3\_v4 | 2 | 3000 | 2,000,000 | 12,000 | 1,000,000 | 6,000 |
| Standard\_M176bds\_4\_v4 | 2 | 4000 | 3,000,000 | 16,000 | 1,500,000 | 8,000 |
| Standard\_M256bds\_2\_v4 | 2 | 3000 | 2,000,000 | 12,000 | 1,000,000 | 6,000 |
| Standard\_M304bds\_4\_v4 | 2 | 6000 | 3,200,000 | 16,000 | 1,600,000 | 8,000 |

#### Table definitions

- Total local temporary storage is calculated by multiplying the max number of storage disks with the temp disk size. For example, for the Standard\_M304bds\_4\_v4, the total local temporary storage capacity is 2 x 6000 GiB = 12000 GiB.
- Temp disk performance depends on many factors including block size, workload patterns of read/writes, queue depth (QD), and others. Temp disk performance specifications should be viewed as best case performance numbers, assuming 4k block sizes and QD=256 for IOPS, and 256k block sizes with QD=64 for throughput. Read performance specs assume 100% reads, and write performance specs assume 100% writes. Additionally, write performance is heavily impacted by how many blocks in use on a device. Temp disk write performance specs assume a device has a clean slate to enable the best performance. During steady state operations, write performance is expected to be lower than the published specs. - IOPS/MBps listed here refer to uncached mode for data disks.
- Storage capacity is shown in units of GiB or 1024^3 bytes. When you compare disks measured in GB (1000^3 bytes) to disks measured in GiB (1024^3) remember that capacity numbers given in GiB may appear smaller. For example, 1023 GiB = 1098.4 GB.
- Disk throughput is measured in input/output operations per second (IOPS) and MBps where MBps = 10^6 bytes/sec.
- To learn how to get the best storage performance for your VMs, see Virtual machine and disk performance.

# [Remote Storage](#tab/sizestorageremote)
Remote (uncached) storage info for each size

| Size Name | Max Remote Storage Disks (Qty.) | Max Uncached Premium SSD IOPS | Max Uncached Premium SSD Throughput (MB/s) | Max Uncached Ultra Disk and Premium SSD v2 IOPS | Max Uncached Ultra Disk and Premium SSD v2 Throughput (MB/s) |
| --- | --- | --- | --- | --- | --- |
| Standard\_M16bds\_v4 | 64 | 64,000 | 2,000 | 64,000 | 2,000 |
| Standard\_M32bds\_v4 | 64 | 88,000 | 4,000 | 88,000 | 4,000 |
| Standard\_M48bds\_v4 | 64 | 88,000 | 4,000 | 130,000 | 4,000 |
| Standard\_M64bds\_v4 | 64 | 160,000 | 6,000 | 160,000 | 6,000 |
| Standard\_M96bds\_1\_v4 | 64 | 260,000 | 12,000 | 400,000 | 12,000 |
| Standard\_M128bds\_1\_v4 | 64 | 400,000 | 12,000 | 500,000 | 12,000 |
| Standard\_M64bds\_1\_v4 | 64 | 160,000 | 6,000 | 160,000 | 6,000 |
| Standard\_M96bds\_2\_v4 | 64 | 260,000 | 12,000 | 400,000 | 12,000 |
| Standard\_M128bds\_3\_v4 | 64 | 400,000 | 14,000 | 500,000 | 16,000 |
| Standard\_M176bds\_4\_v4 | 64 | 500,000 | 14,000 | 780,000 | 16,000 |
| Standard\_M256bds\_2\_v4 | 64 | 500,000 | 14,000 | 780,000 | 16,000 |
| Standard\_M304bds\_4\_v4 | 64 | 500,000 | 14,000 | 780,000 | 16,000 |

#### Storage resources

- [Introduction to Azure Managed Disks](../../managed-disks-overview)
- [Azure Managed Disk types](../../disks-types)
- [Share an Azure Managed Disk](../../disks-shared)

#### Table definitions

- Storage capacity is shown in units of GiB or 1024^3 bytes. When you compare disks measured in GB (1000^3 bytes) to disks measured in GiB (1024^3), remember that capacity numbers given in GiB might appear smaller. For example, 1023 GiB = 1098.4 GB.
- Disk throughput is measured in input/output operations per second (IOPS) and MBps where MBps = 10^6 bytes/sec.
- IOPS and MBps listed here refer to uncached mode for data disks.
- To learn how to get the best storage performance for your VMs, see [Virtual machine and disk performance](/en-us/azure/virtual-machines/disks-performance).
- The IOPS specification uses common small random block sizes like 4 KiB or 8 KiB. Maximum IOPS is an "up-to" value and is measured using 4 KiB random reads workloads.
- The throughput specification uses common large sequential block sizes like 128 KiB or 1024 KiB. Maximum throughput is an "up-to" value and is measured using 128 KiB sequential reads workloads.

# [Network](#tab/sizenetwork)
Network interface information for each size

| Size Name | Max NICs (Qty.) | Max Network Bandwidth (Mb/s) |
| --- | --- | --- |
| Standard\_M16bds\_v4 | 8 | 16,000 |
| Standard\_M32bds\_v4 | 8 | 16,000 |
| Standard\_M48bds\_v3 | 8 | 24,000 |
| Standard\_M64bds\_v4 | 8 | 24,000 |
| Standard\_M96bds\_1\_v4 | 8 | 50,000 |
| Standard\_M128bds\_1\_v4 | 8 | 80,000 |
| Standard\_M64bds\_1\_v4 | 8 | 24,000 |
| Standard\_M96bds\_2\_v4 | 8 | 50,000 |
| Standard\_128bds\_3\_v4 | 8 | 80,000 |
| Standard\_176bds\_4\_v4 | 8 | 100,000 |
| Standard\_M256bds\_2\_v4 | 8 | 100,000 |
| Standard\_M304bds\_4\_v4 | 8 | 100,000 |

#### Networking resources

- [Virtual networks and virtual machines in Azure](/en-us/azure/virtual-network/network-overview)
- [Virtual machine network bandwidth](/en-us/azure/virtual-network/virtual-machine-network-throughput)

#### Table definitions

- Expected network bandwidth is the maximum aggregated bandwidth allocated per VM type across all NICs, for all destinations. For more information, see [Virtual Machine network bandwidth](/en-us/azure/virtual-network/virtual-machine-network-throughput).
- Upper limits aren't guaranteed. Limits offer guidance for selecting the right VM type for the intended application. Actual network performance depends on several factors, including network congestion, application loads, and network settings. For information on optimizing network throughput, see [Optimize network throughput for Azure virtual machines](/en-us/azure/virtual-network/virtual-network-optimize-network-bandwidth).
- To achieve the expected network performance on Linux or Windows, you might need to select a specific version or optimize your VM. For more information, see [Bandwidth/Throughput testing (NTTTCP)](/en-us/azure/virtual-network/virtual-network-bandwidth-testing).

# [Accelerators](#tab/sizeaccelerators)
Accelerator (GPUs, FPGAs, and other accelerators) information for each size.

Note

This series doesn't include any accelerators.

---

## Other size information

List of all available sizes: [Sizes](../../sizes)

Pricing Calculator: [Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)

Information on Disk Types: [Disk Types](../../disks-types)