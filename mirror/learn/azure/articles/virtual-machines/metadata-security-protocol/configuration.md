---
layout: Conceptual
title: MSP feature configuration - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/metadata-security-protocol/configuration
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
description: Get configuration details for the Metadata Security Protocol (MSP) feature.
author: kaisulkin
ms.service: azure-virtual-machines
ms.topic: concept-article
ms.date: 2026-08-10T00:00:00.0000000Z
ms.author: kaisulkin
ai-usage: ai-assisted
locale: en-us
document_id: 3334d4d0-97eb-a570-57da-1af4fd9284c2
document_version_independent_id: 48be92fb-4273-6618-9d80-e508d899ef1f
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/metadata-security-protocol/configuration.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
toc_rel: ../toc.json
asset_id: virtual-machines/metadata-security-protocol/configuration
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/metadata-security-protocol/configuration.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
- https://authoring-docs-microsoft.poolparty.biz/devrel/96f6b0a2-2fd7-4de1-936d-89ad6e0eb7cc
- https://authoring-docs-microsoft.poolparty.biz/devrel/fcc3cd4a-59ea-47a2-9cc1-784142a5a25d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
- https://authoring-docs-microsoft.poolparty.biz/devrel/ef8b0a5a-ba0a-4ec0-8636-48246ccd954f
- https://authoring-docs-microsoft.poolparty.biz/devrel/d7a55faf-a992-4e27-aa3a-eadc9830e778
platformId: 3cc5ab3b-0742-96c7-1bbe-c55a7d8e6bdf
---

# MSP feature configuration - Azure Virtual Machines | Microsoft Learn

Metadata Security Protocol (MSP) offers customization to maximally restrict metadata server access in your workload. This article introduces fundamental concepts that you can quickly enable on any supported virtual machine (VM) or virtual machine scale set.

If you're familiar with how your workload uses metadata services, you can harden access further by following the [guide for advanced configuration](advanced-configuration).

Before you configure MSP, confirm that the Azure VM Guest Agent is healthy and that WireServer traffic bypasses all proxies. Both the Azure VM Guest Agent and Guest Proxy Agent (GPA) require direct access to `168.63.129.16` over TCP ports 80 and 32526. For more information, see [Network and proxy requirements](overview#network-and-proxy-requirements).

You can configure MSP via:

- [Azure Resource Manager templates](other-examples/arm-templates)
- REST API
- PowerShell
- [Azure portal](other-examples/portal)

## Concepts

| Term | Definition |
| --- | --- |
| Metadata services | A general term for the industry practice of offering private, non-internet, anonymous HTTP APIs available at a fixed location. The location is typically `169.254.169.254`. Although the exact features, details, and service count vary by cloud provider, they all share a similar architecture and purpose. |
| [Azure Instance Metadata Service](https://aka.ms/azureimds) | A user-facing metadata service that comes with support and full API documentation. It's intended for both Azure and non-Microsoft integrations. It offers a mix of metadata and credentials. |
| [WireServer](https://aka.ms/azurewireserver) | A platform-facing metadata service that organizations use to implement core infrastructure as a service (IaaS) functionality. It isn't intended for general consumption, and Azure offers no support for doing so. Although the consumers of the service are related to an Azure implementation, the service must still be considered in security assessments. WireServer resources are treated as privileged by default. However, you shouldn't view Instance Metadata Service resources as nonprivileged. Depending on your workload, Instance Metadata Service can also provide sensitive information. |
| Guest Proxy Agent (GPA) | An in-guest agent that enables MSP protections. |

## Azure Resource Manager fields

You manage all configuration via new properties in the `securityProfile` section of your resource's configuration.

The minimum API version to configure MSP is `2024-03-01`. The `addProxyAgentExtension` property requires API version `2025-04-01` or later.

### General configuration

`ProxyAgentSettings` is the new property in the VM model for Azure VMs and virtual machine scale sets that you use to configure the MSP feature.

| Parameter name | Type | Default | Details |
| --- | --- | --- | --- |
| `enabled` | `Bool` | `false` | Specifies whether to enable the MSP feature on the VM or virtual machine scale set. Default is `false`. This property controls: <br>- Applying other settings.<br>- Platform latched-key generation.<br>- Automatic GPA installation (when `true`) or uninstallation (when `false`) on a Windows VM or virtual machine scale set. |
| `addProxyAgentExtension` | `Bool` | Not applicable | For Linux only. Set this property to `true` during initial provisioning to implicitly install the `Microsoft.CPlat.ProxyAgent.ProxyAgentLinux` extension when the image doesn't already contain GPA. |
| `imds` | `HostEndpointSettings` | Not applicable | Instance Metadata Service-specific configuration. See Configuration for each metadata service later in this article. |
| `wireServer` | `HostEndpointSettings` | Not applicable | Settings for the WireServer endpoint. See Configuration for each metadata service later in this article. |
| `keyIncarnationId` | `Integer` | `0` | A counter for key generation. Increasing this value instructs MSP to reset the key used for securing a communication channel between guest and host. The GPA notices the key reset and automatically acquires a new one.This property is only for recovery and troubleshooting purposes. |

### Configuration for each metadata service

You can configure individual protections for each metadata service. The schema is the same for each service.

Inline and linked configurations are mutually exclusive on a per-service basis.

#### Inline configuration

You can define an inline configuration by using the `mode` property of `HostEndpointSettings`. Inline configurations don't support customization.

In the following table, `mode` is an enumeration that's expressed as `String`.

| `mode`value | GPA behavior | Service behavior |
| --- | --- | --- |
| `Disabled` | The GPA doesn't set up eBPF interception of requests to this service. Requests go directly to the service. | Unchanged. The service does *not* require the GPA to endorse (sign) requests. |
| `Audit` | The GPA intercepts requests to this service and determines if the current configuration authorizes them. The request is always forwarded to the service, but the result and caller information are logged. | Unchanged. The service does *not* require the GPA to endorse (sign) requests. |
| `Enforce` | The GPA intercepts requests to this service and determines if the current configuration authorizes them. If the caller is authorized, the GPA signs the request to endorse it. If the caller isn't authorized, the GPA responds with status code `401` or `403`. All outcomes are recorded in the audit log. | The GPA *must* endorse (sign) requests to the service. Unsigned requests are rejected with a `401` status code. |

Important

You can't use this property at the same time as `inVMAccessControlProfileReferenceId`.

In WireServer `Enforce` mode, the GPA implicitly requires that a process runs as `Administrator` or `root` to access WireServer. This requirement is equivalent to the in-guest firewall rule that exists even when MSP is disabled, but with a more secure implementation.

#### Linked configuration

The `inVMAccessControlProfiles` resource type defines a per-service configuration that can be linked against a VM or virtual machine scale set. These configurations support full customizations. For full details, see [Advanced configuration for MSP](advanced-configuration).

| `HostEndpointSettings`property | Type | Details |
| --- | --- | --- |
| `inVMAccessControlProfileReferenceId` | `String` | The resource ID of the configuration to apply. |

This property must be a full Resource Manager ID, which takes this form: `/subscriptions/{SubscriptionId}/resourceGroups/{ResourceGroupName}/providers/Microsoft.Compute/galleries/{galleryName}/inVMAccessControlProfiles/{profile}/versions/{version}`.

Important

You can't use this property at the same time as `mode`.

#### Full example

- VM: `https://management.azure.com/subscriptions/{subscription-id}/resourceGroups/{resource-group-name}/providers/Microsoft.Compute/virtualMachines/{virtualMachine-Name}?api-version=2024-03-01`
- Virtual machine scale set: `https://management.azure.com/subscriptions/{subscription-id}/resourceGroups/{resource-group-name}/providers/Microsoft.Compute/virtualMachineScaleSets/{vmScaleSet-name}/virtualMachines/{instance-id}?api-version=2024-03-01`

The following example uses `mode`:

```json
{
  "name": "GPAWinVM",
  "location": "centraluseuap",
  "properties": {
    ...
    ...
    "securityProfile": {
      "proxyAgentSettings": {
        "enabled": true,
        "wireServer": {
          "mode": "Enforce"
        },
        "imds": {
          "mode": "Audit"
        }
      }
    },
  }
}
```

The following example uses `inVMAccessControlProfileReferenceId:`

```json
{
  "name": "GPAWinVM",
  "location": "centraluseuap",
  "properties": {
    ...
    ...
    "securityProfile": {
      "proxyAgentSettings": {
        "enabled": true,
        "wireServer": {
          "inVMAccessControlProfileReferenceId": "/subscriptions/{SubscriptionId}/resourceGroups/{ResourceGroupName}/providers/Microsoft.Compute/galleries/{galleryName}/inVMAccessControlProfiles/{profile}/versions/{version}"
        },
        "imds": {
          "inVMAccessControlProfileReferenceId": "/subscriptions/{SubscriptionId}/resourceGroups/{ResourceGroupName}/providers/Microsoft.Compute/galleries/{galleryName}/inVMAccessControlProfiles/{profile}/versions/{version}"
        }
      }
    },
  }
}
```

## Audit logs

In `Audit` and `Enforce` modes, audit logs are generated on the local disk.

| OS family | Audit log location |
| --- | --- |
| Linux | `/var/lib/azure-proxy-agent/ProxyAgent.Connection.log` |
| Windows | `C:\WindowsAzure\ProxyAgent\Logs\ProxyAgent.Connection.log` |

## Recommended progression

Customers often aren't aware of the full extent of WireServer and Instance Metadata Service usage in their workload. Your VM's usage is a combination of any custom integrations that you create and the implementation details of any other software that you run. We recommend starting with a simpler configuration and iterating over time as you gain more information. In general, it's best to go in this order:

1. Enable MSP for WireServer and Instance Metadata Service, in `Audit` mode. This step enables you to confirm compatibility and learn more about your workload. It also generates valuable data for detecting threat actors.
2. Review the audit data. Pay close attention to any flagged requests. These requests might be signs of an ongoing attack or a workload incompatibility.
3. Remediate any problems. Under the default setup, anything that's flagged is a misuse of the metadata services. Contact your security team or the corresponding service owners as needed.
4. Switch from `Audit` mode to `Enforce` mode. Flagged requests are rejected to help protect your workload.
5. Experiment with [advanced configuration](advanced-configuration). The default configuration mirrors pre-MSP security rules, which are often overly permissive. Defining a custom configuration for your workload enables you to further enhance security by applying the principle of least-privileged access.

Don't worry about following a perfect progression. *Any* level of MSP enablement greatly improves your security and helps protect against most real-world attacks.

## Configuration lifecycle

Use this sequence to enable, enforce, or remove MSP protections:

1. Enable MSP with both WireServer and Azure Instance Metadata Service in `Audit` mode.
2. Confirm GPA health, review audit logs, and validate extension, monitoring, provisioning, backup, and restore-point operations that the workload uses.
3. Move one endpoint at a time to `Enforce` mode. Repeat the health, log, and workload validation after each transition.
4. To opt out, move both endpoints to `Disabled` mode and verify that the VM remains healthy before you set `proxyAgentSettings.enabled` to `false`.
5. On Linux, remove the GPA extension only after both endpoints are disabled and you validate direct metadata access. On Windows, setting `enabled` to `false` triggers GPA uninstallation.

For the expected health values and functional checks, see [Validate MSP health and rules](brownfield#validate-msp-health-and-rules).

Warning

Don't remove or stop GPA while WireServer or Azure Instance Metadata Service is in `Enforce` mode. These services require GPA-signed requests in `Enforce` mode, so removing GPA first can interrupt metadata, extension, and recovery operations.