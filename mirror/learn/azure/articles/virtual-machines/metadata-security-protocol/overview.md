---
layout: Conceptual
title: Metadata Security Protocol (MSP) - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/metadata-security-protocol/overview
breadcrumb_path: ../../breadcrumb/azure-compute/toc.json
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
description: Get an overview of the Metadata Security Protocol feature.
author: kaisulkin
ms.service: azure-virtual-machines
ms.topic: concept-article
ms.date: 2026-08-10T00:00:00.0000000Z
ms.author: kaisulkin
ai-usage: ai-assisted
locale: en-us
document_id: dfefe709-d2c7-80d6-1c77-45181f53db3f
document_version_independent_id: ae49ecae-f263-bbd1-5f55-871466879844
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/metadata-security-protocol/overview.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
toc_rel: ../toc.json
asset_id: virtual-machines/metadata-security-protocol/overview
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/metadata-security-protocol/overview.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/96f6b0a2-2fd7-4de1-936d-89ad6e0eb7cc
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/ef8b0a5a-ba0a-4ec0-8636-48246ccd954f
platformId: 4baa88ba-e3d4-7e17-2786-dfb457a30623
---

# Metadata Security Protocol (MSP) - Azure Virtual Machines | Microsoft Learn

Metadata Security Protocol (MSP) is a feature in the Azure Virtual Machines and Azure Virtual Machine Scale Sets services. It enhances the security of the [Azure Instance Metadata Service](https://aka.ms/azureimds) and [WireServer](https://aka.ms/azureWireserver) services. These services are available in Azure infrastructure as a service (IaaS) virtual machines (VMs) or virtual machine scale sets at 169.254.169.254 and 168.63.129.16, respectively.

Organizations use Instance Metadata Service and WireServer for providing metadata and bootstrapping VM credentials. As a result, threat actors frequently target these services. Common vectors include confused deputy attacks against in-guest workloads and sandbox escapes. These vectors are of particular concern for hosted-on-behalf-of workloads where untrusted code loads into the VM.

With metadata services, the trust boundary is the VM itself. Any software within the guest is authorized to request secrets from Instance Metadata Service and WireServer. VM owners are responsible for carefully sandboxing any software that they run inside the VM and ensuring that external actors can't exfiltrate data. In practice, the complexity of the problem leads to mistakes at scale, which in turn lead to exploits.

Although numerous defense-in-depth strategies exist, providing secrets over an unauthenticated HTTP API carries inherent risk. Across the industry, this class of vulnerabilities has affected hundreds of companies, affected millions of individuals, and caused financial losses in the hundreds of millions of dollars.

MSP closes the most common vulnerabilities by:

- Addressing the root cause of these attacks.
- Introducing strong authentication and authorization concepts to cloud metadata services.

## Network and proxy requirements

Important

Don't route Azure platform traffic through a proxy. The Azure VM Guest Agent and Guest Proxy Agent (GPA) require direct access to WireServer at `168.63.129.16` over TCP ports 80 and 32526. Configure HTTP, HTTPS, system, service, and transparent proxies to bypass this IP address. Allowing the address through a proxy isn't sufficient. Also configure proxy bypass for Azure Instance Metadata Service at `169.254.169.254`.

Validate the bypass from the same service context that runs the Azure VM Guest Agent and GPA. A successful TCP connection alone doesn't prove that an HTTP request bypasses the proxy. For more information about the Azure platform virtual IP address, see [What is IP address 168.63.129.16?](/en-us/azure/virtual-network/what-is-ip-address-168-63-129-16)

The Azure VM Guest Agent and GPA are separate components:

- The Azure VM Guest Agent receives platform instructions from WireServer and HostGAPlugin, manages VM extensions, and reports VM status.
- The GPA protects requests to WireServer and Azure Instance Metadata Service when MSP is enabled.

GPA deployment and recovery depend on a healthy Azure VM Guest Agent forward path. If a VM can report status but can't receive new platform instructions, extension deployment, backup or restore-point operations, Guest Agent updates, and GPA installation or recovery can fail.

Warning

Don't rely on a new VM extension, Guest Agent self-update, or platform rollback to repair a VM after WireServer communication fails. Preserve an existing in-guest or out-of-band access path so that you can restore direct connectivity.

## Availability and registration

MSP is in preview, requires the `Microsoft.Compute/ProxyAgentPreview` preview feature to be registered for the subscription, and is available only in supported regions. For instructions to register a preview feature and check its registration state, see [Set up preview features in an Azure subscription](/en-us/azure/azure-resource-manager/management/preview-features). Confirm regional availability before you deploy MSP.

## Compatibility

MSP is supported on Azure IaaS VMs and virtual machine scale sets that run these operating systems:

- Windows 10 or later (x64)
- Windows Server 2019 (x64)
- Windows Server 2022 (x64)
- Windows Server 2025 (x64)
- Mariner 2.0 (x64, ARM64)
- Azure Linux (Mariner 3.0) (x64, ARM64)
- Ubuntu 20.04+ (x64, ARM64)

The following items are currently not supported:

- Red Hat Enterprise Linux 9+
- Rocky Linux 9+
- SUSE Linux Enterprise Server 15 SP4+
- Ephemeral disks
- Compatibility with Azure Backup

## Enhanced security

The Guest Proxy Agent (GPA) hardens against these types of attacks by:

- Limiting metadata access to a subset of the VM (applying the principle of least-privileged access).
- Switching from a *default-open* model to a *default-closed* model.

    For instance, with nested virtualization, a misconfigured L2 VM that has access to the L1 VM's vNIC can communicate with a metadata service as the L1. With the GPA, a misconfigured L2 could no longer gain access, because it would be unable to authenticate with the service.

At provisioning time, the metadata service establishes a trusted delegate within the guest (the GPA). A long-lived secret is negotiated to authenticate with the trusted delegate. The delegate must endorse all requests to the metadata service by using a [hash-based message authentication code (HMAC)](https://en.wikipedia.org/wiki/HMAC). The HMAC establishes a point-to-point trust relationship with strong authorization.

The GPA uses [eBPF](https://ebpf.io/what-is-ebpf/) to intercept HTTP requests to the metadata service. By using eBPF, the GPA can verify the identity of the in-guest software that made the request. The GPA uses eBPF to intercept requests without requiring an extra kernel module. The GPA uses this information to compare the identity of the client against an allow list defined as part of the VM model in Azure Resource Manager (ARM). The GPA then endorses requests by adding a signature header. Start in `Audit` mode and validate workload compatibility before you move to `Enforce` mode.

By default, the existing authorization levels are enforced:

- Instance Metadata Service is open to all users.
- WireServer is root/admin only.

This restriction is currently accomplished with firewall rules in the guest. This is still a default-open mechanism. If that rule can be disabled or bypassed for any reason, the metadata service still accepts the request. The authorization mechanism enabled here is default-closed. Bypassing interception maliciously or by error doesn't grant access to the metadata service.

You can set up an advanced authorization configuration (that is, authorize specific in-guest processes and users to access only specific endpoints) by defining a custom allow list with role-based access control (RBAC) semantics.

Windows images can enable the GPA during provisioning through an ARM template. For Linux deployment options, including images that don't contain the GPA, see [Deploy a VM or virtual machine scale set with MSP](greenfield).