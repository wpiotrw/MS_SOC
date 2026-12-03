---
layout: Conceptual
title: Enable MSP on an existing virtual machine or virtual machine scale set - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/metadata-security-protocol/brownfield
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
description: Learn about the methods for enabling Metadata Security Protocol (MSP) on existing VMs or virtual machine scale sets.
author: kaisulkin
ms.service: azure-virtual-machines
ms.topic: how-to
ms.date: 2026-08-10T00:00:00.0000000Z
ms.author: kaisulkin
ai-usage: ai-assisted
locale: en-us
document_id: 2d0cb2bf-6a7a-29e0-64b1-2e1f1d8af01f
document_version_independent_id: 6b57598f-4607-2ab8-1b6d-eb562f5d8a68
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/metadata-security-protocol/brownfield.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
toc_rel: ../toc.json
asset_id: virtual-machines/metadata-security-protocol/brownfield
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/metadata-security-protocol/brownfield.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/96f6b0a2-2fd7-4de1-936d-89ad6e0eb7cc
- https://authoring-docs-microsoft.poolparty.biz/devrel/68ec7f3a-2bc6-459f-b959-19beb729907d
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/ef8b0a5a-ba0a-4ec0-8636-48246ccd954f
- https://authoring-docs-microsoft.poolparty.biz/devrel/90370425-aca4-4a39-9533-d52e5e002a5d
platformId: a1642cb6-00ab-ae0d-775a-35f0a9493457
---

# Enable MSP on an existing virtual machine or virtual machine scale set - Azure Virtual Machines | Microsoft Learn

This article explains the ways that you can enable Metadata Security Protocol (MSP) on an existing virtual machine (VM) or virtual machine scale set. You can enable MSP on a VM by using the Azure portal, an Azure Resource Manager template (ARM template), or the REST API.

## Prerequisites

- Confirm that MSP is available for your subscription and region. For more information, see [Availability and registration](overview#availability-and-registration).
- Ensure that your image of choice is [compatible](overview#compatibility).
- Confirm that the Azure VM Guest Agent is healthy and that VM extension operations are enabled.
- Confirm direct, no-proxy connectivity to WireServer at `168.63.129.16` over TCP ports 80 and 32526. For more information, see [Network and proxy requirements](overview#network-and-proxy-requirements).
- Check machine, system, WinHTTP, environment, service, and transparent proxy configuration. Configure each applicable proxy to bypass `168.63.129.16` and `169.254.169.254`.
- Preserve RDP, SSH, or Azure Serial Console access for recovery before rollout.
- Familiarize yourself with the [basic configuration](configuration#msp-feature-configuration) options.

Start with both WireServer and Azure Instance Metadata Service in `Audit` mode. Validate GPA health, audit logs, and representative VM operations before you move either endpoint to `Enforce` mode.

## Enable MSP on a VM

### Use the Azure portal

See [Configure MSP via the portal](other-examples/portal).

### Use an ARM template

See [examples](other-examples/arm-templates)

### With REST API

Enable MSP with both WireServer and Azure Instance Metadata Service protected in `Audit` mode:

```http
PATCH https://management.azure.com/subscriptions/{subscription-id}/resourceGroups/{resource-group-name}/providers/Microsoft.Compute/virtualMachines/{virtualMachine-Name}?api-version=2024-03-01

{
  "properties": {
    "securityProfile": {
      "proxyAgentSettings": {
        "enabled": true,
        "wireServer": {
          "mode": "Audit"
        },
        "imds": {
          "mode": "Audit"
        }
      }
    },
  }
}
```

For Windows VMs, if `ProxyAgentSettings.Enabled` is `true`, the `Microsoft.CPlat.ProxyAgent.ProxyAgentWindows` extension is installed by default.

For Linux VMs, setting `proxyAgentSettings.enabled` to `true` alone doesn't implicitly install the Proxy Agent extension. During initial provisioning with API version `2025-04-01` or later, set `proxyAgentSettings.addProxyAgentExtension` to `true` to install the extension implicitly. For an existing VM, use an explicit `PUT` REST API call on the `Microsoft.CPlat.ProxyAgent.ProxyAgentLinux` extension. The purpose of the Proxy Agent extension is to enable, automatically update, and report the status of the Proxy Agent.

Warning

If the VM can't receive instructions from WireServer, don't depend on a new VM extension or Guest Agent self-update to repair it. Restore direct WireServer connectivity through an existing in-guest or out-of-band access path before you retry deployment.

### Validate MSP health and rules

After you enable MSP, validate both the in-guest component health and the applied configuration:

1. In the VM instance view, confirm that the `Microsoft.CPlat.ProxyAgent.ProxyAgentWindows` extension for Windows or the `Microsoft.CPlat.ProxyAgent.ProxyAgentLinux` extension for Linux reports `ProvisioningState/succeeded`.
2. In the `ComponentStatus/ProxyAgentStatus/succeeded` message or the GPA `status.json` file, confirm these values:

| Status | Expected value |
| --- | --- |
| `proxyAgentStatus` | `SUCCESS` |
| `keyLatchStatus.status` | `RUNNING` |
| `ebpfProgramStatus.status` | `RUNNING` |
| `proxyListenerStatus.status` | `RUNNING` |

1. For linked rules, confirm that the status includes `imdsRuleId` and `wireServerRuleId` values that match the referenced `InVMAccessControlProfile` resources.
2. For inline configuration, confirm that `secureChannelState` reports the intended `Audit` or `Enforce` mode for both endpoints. Inline configuration doesn't require linked rule IDs.
3. Review GPA audit logs for unexpected denied or flagged requests.
4. Run a benign VM extension operation to confirm that the Azure VM Guest Agent can receive and process platform instructions. If the workload uses Azure Backup or restore points, validate those operations before you move to `Enforce` mode.

The following example shows the linked rule IDs and component health in a successful instance view response:

```json
"extensions": [
    {
      "name": "AzureGuestProxyAgentExtension",
      "type": "Microsoft.CPlat.ProxyAgent.ProxyAgentWindows",
      "typeHandlerVersion": "1.0.21",
      "substatuses": [
        {
          "code": "ComponentStatus/ProxyAgentConnectionSummary/succeeded",
          "level": "Info",
          "displayStatus": "Provisioning succeeded",
          "message": "[{\"userName\":\"SYSTEM\",\"ip\":\"169.254.169.254\",\"port\":80,\"processCmdLine\":\"\\\"C:\\\\Packages\\\\Plugins\\\\Microsoft.Azure.Geneva.GenevaMonitoring\\\\2.45.0.4\\\\GenevaMonitoringExtension.exe\\\" collectLogs\",\"responseStatus\":\"200 OK\",\"count\":344,\"userGroups\":[],\"processFullPath\":\"C:\\\\Packages\\\\Plugins\\\\Microsoft.Azure.Geneva.GenevaMonitoring\\\\2.45.0.4\\\\GenevaMonitoringExtension.exe\"]"
        },
        {
          "code": "ComponentStatus/ProxyAgentStatus/succeeded",
          "level": "Info",
          "displayStatus": "Provisioning succeeded",
          "message": "{\"version\":\"1.0.21\",\"status\":\"SUCCESS\",\"monitorStatus\":{\"status\":\"RUNNING\",\"message\":\"proxy_agent_status thread started.\"},\"keyLatchStatus\":{\"status\":\"RUNNING\",\"message\":\"Found key details from local and ready to use. - 122\",\"states\":{\"imdsRuleId\":\"/SUBSCRIPTIONS/A53F7094-A16C-47AF-ABE4-B05C05D0D79A/RESOURCEGROUPS/HUIYARG-EASTUS2EUAP/PROVIDERS/MICROSOFT.COMPUTE/GALLERIES/GALLERYXX/INVMACCESSCONTROLPROFILES/WINDOWSIMDS/VERSIONS/1.3.0\",\"secureChannelState\":\"WireServer Audit -  IMDS Audit\",\"keyGuid\":\"7512289d-6e5c-449b-9cbf-06728c1c1e4a\",\"wireServerRuleId\":\"/SUBSCRIPTIONS/A53F7094-A16C-47AF-ABE4-B05C05D0D79A/RESOURCEGROUPS/HUIYARG-EASTUS2EUAP/PROVIDERS/MICROSOFT.COMPUTE/GALLERIES/GALLERYXX/INVMACCESSCONTROLPROFILES/WINDOWSWIRESERVER/VERSIONS/1.2.0\"}},\"ebpfProgramStatus\":{\"status\":\"RUNNING\",\"message\":\"Started Redirector with eBPF maps - 79\"},\"proxyListenerStatus\":{\"status\":\"RUNNING\",\"message\":\"Started proxy listener 127.0.0.1:3080, ready to accept request - 9\"},\"telemetryLoggerStatus\":{\"status\":\"RUNNING\",\"message\":\"Telemetry event logger thread started.\"},\"proxyConnectionsCount\":259356}"
        },
        {
          "code": "ComponentStatus/EbpfStatus/succeeded",
          "level": "Info",
          "displayStatus": "Provisioning succeeded",
          "message": "Ebpf Drivers successfully queried."
        }
      ],
      "statuses": [
        {
          "code": "ProvisioningState/succeeded",
          "level": "Info",
          "displayStatus": "Provisioning succeeded",
          "message": "Update Proxy Agent command output successfully",
          "time": "2024-09-24T16:42:59+00:00"
        }
      ]
    }
```

## Enable MSP on a virtual machine scale set

The preceding steps for enabling MSP on a VM also apply to a virtual machine scale set. Update a small batch of instances first. Validate Guest Agent and GPA health, extension operations, and workload-specific backup or restore-point operations before you expand the rollout.