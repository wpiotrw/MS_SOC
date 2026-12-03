---
layout: Conceptual
title: ARM templates - Azure Virtual Machines | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/virtual-machines/metadata-security-protocol/other-examples/arm-templates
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
learn_banner_products:
- azure-virtual-machines
manager: rayoflores
ms.reviewer: azmetadatadev
description: Azure Resource Manager template examples for configuring Metadata Security Protocol (MSP).
author: kaisulkin
ms.service: azure-virtual-machines
ms.topic: how-to
ms.date: 2026-08-10T00:00:00.0000000Z
ms.author: kaisulkin
ai-usage: ai-assisted
locale: en-us
document_id: e489a2c1-f37d-9114-90d4-56d00ac8b96e
document_version_independent_id: 915179d3-6771-9164-4354-ba3a1f2ea210
original_content_git_url: https://github.com/MicrosoftDocs/azure-compute-docs-pr/blob/live/articles/virtual-machines/metadata-security-protocol/other-examples/arm-templates.md
site_name: Docs
depot_name: Learn.azure-compute
page_type: conceptual
toc_rel: ../../toc.json
asset_id: virtual-machines/metadata-security-protocol/other-examples/arm-templates
moniker_range_name: 
monikers: []
item_type: Content
source_path: articles/virtual-machines/metadata-security-protocol/other-examples/arm-templates.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/4e834929-0ce1-4c1d-9c81-fcb14721edfb
- https://authoring-docs-microsoft.poolparty.biz/devrel/2ed91286-6cf7-4b83-810d-75d0ee3b09dd
- https://authoring-docs-microsoft.poolparty.biz/devrel/bcbcbad5-4208-4783-8035-8481272c98b8
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/75670257-a3f0-4627-9981-8046f99219e6
- https://authoring-docs-microsoft.poolparty.biz/devrel/6735bd7e-4f7b-457d-b58c-29e6f0198677
- https://authoring-docs-microsoft.poolparty.biz/devrel/43b2e5aa-8a6d-4de2-a252-692232e5edc8
platformId: ca74df85-3265-c74a-9a13-7a00b8a38b76
---

# ARM templates - Azure Virtual Machines | Microsoft Learn

This page provides examples of Azure Resource Manager (ARM) templates to:

- Deploy a Virtual Machine (VM) with MSP on Windows
- Deploy a VM with MSP on Linux

For the Windows template, update `proxyAgentSettings` to configure MSP and use API version `2024-03-01` or later. The Linux template uses API version `2025-04-01` so it can install GPA during provisioning. For configuration details, see [MSP feature configuration](../configuration).

Important

Before you deploy either template, confirm that the Azure VM Guest Agent is healthy in the selected image. Ensure that traffic to WireServer (`168.63.129.16`) and IMDS (`169.254.169.254`) bypasses all proxies. The VM requires direct access to WireServer over TCP ports 80 and 32526. Configure custom images with these proxy bypasses before first boot. For more information, see [Network and proxy requirements](../overview#network-and-proxy-requirements).

These templates are illustrative starting points for the MSP. Review image references, network exposure, authentication, API versions, extension versions, upgrade settings, regional availability, and MSP modes before production use. Begin with both endpoints in `Audit` mode.

## Deploy a VM with MSP on Windows

The following JSON is an example ARM template for deploying a Windows VM with MSP enabled.

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
  "contentVersion": "1.0.0.0",
  "languageVersion": "2.0",
  "parameters": {
    "proxyAgentEnabledValue": {
      "type": "bool",
      "nullable": true,
      "metadata": {
        "description": "Opt-in or Opt-out proxyagent feature"
      }
    },
    "proxyAgentWireServerSettingsJson": {
      "type": "object",
      "nullable": true,
      "metadata": {
        "description": "Input 'null' if you don't have any setting."
      },
      "properties": {
        "mode": {
          "type": "string",
          "allowedValues": ["Audit", "Enforce", "Disabled"],
          "nullable": true
        },
        "inVMAccessControlProfileReferenceId": {
          "type": "string",
          "nullable": true,
          "metadata": {
            "description": "Specifies the InVMAccessControlProfileVersion resource id on the form of /subscriptions/{SubscriptionId}/resourceGroups/{ResourceGroupName}/providers/Microsoft.Compute/galleries/{galleryName}/inVMAccessControlProfiles/{profile}/versions/{version}"
          }
        }
      }
    },
    "proxyAgentImdsSettingsJson": {
      "type": "object",
      "nullable": true,
      "metadata": {
        "description": "Input 'null' if you don't have any setting."
      },
      "properties": {
        "mode": {
          "type": "string",
          "allowedValues": ["Audit", "Enforce", "Disabled"],
          "nullable": true
        },
        "inVMAccessControlProfileReferenceId": {
          "type": "string",
          "nullable": true,
          "metadata": {
            "description": "Specifies the InVMAccessControlProfileVersion resource id on the form of /subscriptions/{SubscriptionId}/resourceGroups/{ResourceGroupName}/providers/Microsoft.Compute/galleries/{galleryName}/inVMAccessControlProfiles/{profile}/versions/{version}"
          }
        }
      }
    },
    "proxyAgentKeyIncarnation": {
      "type": "Int",
      "defaultValue": null,
      "metadata": {
        "description": "Increase this value to trigger a reset key flow. Set to 'null' if you don't care"
      },
      "nullable": true
    },
    "availabilitySet": {
      "type": "string",
      "defaultValue": null,
      "metadata": {
        "description": "Set to 'null' if you don't need to specify availabilitySet"
      },
      "nullable": true
    },
    "location": {
      "defaultValue": "[resourceGroup().location]",
      "type": "String",
      "metadata": {
        "description": "Location for all resources."
      }
    },
    "imageReference": {
      "type": "object",
      "defaultValue": {
        "publisher": "MicrosoftWindowsServer",
        "offer": "WindowsServer",
        "sku": "2019-Datacenter",
        "version": "latest"
      },
      "properties": {
        "publisher": {
          "type": "String",
          "nullable": true
        },
        "offer": {
          "type": "String",
          "nullable": true
        },
        "sku": {
          "type": "String",
          "nullable": true
        },
        "version": {
          "type": "String",
          "nullable": true
        },
        "sharedGalleryImageId": {
          "type": "String",
          "nullable": true
        }
      }
    },
    "adminUsername": {
      "type": "String"
    },
    "adminPassword": {
      "type": "secureString"
    },
    "vmSize": {
      "type": "String",
      "defaultValue": "Standard_DS1_v2"
    },
    "vmName": {
      "type": "String",
      "metadata": {
        "description": "Name of the virtual machine. Will also be used as computerName so please using simple character and no more than 9 characters."
      }
    }
  },
  "variables": {
    "nicName": "[format('{0}-VMNic', parameters('vmName'))]",
    "addressPrefix": "10.0.0.0/16",
    "subnetName": "Subnet",
    "subnetPrefix": "10.0.0.0/24",
    "virtualNetworkName": "[format('{0}-VNET', parameters('vmName'))]",
    "publicIpName": "[format('{0}-PublicIp', parameters('vmName'))]",
    "dnsLabelPrefix": "[toLower(format('{0}-{1}', parameters('vmName'), uniqueString(resourceGroup().id, parameters('vmName'))))]",
    "networkSecurityGroupName": "[format('{0}-NSG', parameters('vmName'))]",
    "availabilitySet": {
      "id": "[parameters('availabilitySet')]"
    }
  },
  "resources": {
    "publicIP": {
      "type": "Microsoft.Network/publicIPAddresses",
      "apiVersion": "2022-05-01",
      "name": "[variables('publicIpName')]",
      "location": "[parameters('location')]",
      "sku": {
        "name": "Basic"
      },
      "properties": {
        "publicIPAllocationMethod": "Dynamic",
        "dnsSettings": {
          "domainNameLabel": "[variables('dnsLabelPrefix')]"
        }
      }
    },
    "nsg": {
      "type": "Microsoft.Network/networkSecurityGroups",
      "apiVersion": "2022-05-01",
      "name": "[variables('networkSecurityGroupName')]",
      "location": "[parameters('location')]",
      "properties": {
        "securityRules": [
          {
            "name": "rdp-3389",
            "properties": {
              "priority": 1000,
              "access": "Deny",
              "direction": "Inbound",
              "destinationPortRange": "3389",
              "protocol": "Tcp",
              "sourcePortRange": "*",
              "sourceAddressPrefix": "*",
              "destinationAddressPrefix": "*"
            }
          }
        ]
      }
    },
    "vNet": {
      "type": "Microsoft.Network/virtualNetworks",
      "apiVersion": "2022-05-01",
      "name": "[variables('virtualNetworkName')]",
      "location": "[parameters('location')]",
      "dependsOn": [
        "[resourceId('Microsoft.Network/networkSecurityGroups', variables('networkSecurityGroupName'))]"
      ],
      "properties": {
        "addressSpace": {
          "addressPrefixes": ["[variables('addressPrefix')]"]
        },
        "subnets": [
          {
            "name": "[variables('subnetName')]",
            "properties": {
              "addressPrefix": "[variables('subnetPrefix')]",
              "networkSecurityGroup": {
                "id": "[resourceId('Microsoft.Network/networkSecurityGroups', variables('networkSecurityGroupName'))]"
              }
            }
          }
        ]
      }
    },
    "networkNic": {
      "type": "Microsoft.Network/networkInterfaces",
      "apiVersion": "2022-05-01",
      "name": "[variables('nicName')]",
      "location": "[parameters('location')]",
      "dependsOn": [
        "[resourceId('Microsoft.Network/publicIPAddresses', variables('publicIpName'))]",
        "[resourceId('Microsoft.Network/virtualNetworks', variables('virtualNetworkName'))]"
      ],
      "properties": {
        "ipConfigurations": [
          {
            "name": "ipconfig1",
            "properties": {
              "privateIPAllocationMethod": "Dynamic",
              "publicIPAddress": {
                "id": "[resourceId('Microsoft.Network/publicIPAddresses', variables('publicIpName'))]"
              },
              "subnet": {
                "id": "[resourceId('Microsoft.Network/virtualNetworks/subnets', variables('virtualNetworkName'), variables('subnetName'))]"
              }
            }
          }
        ]
      }
    },
    "vm": {
      "type": "Microsoft.Compute/virtualMachines",
      "apiVersion": "2024-03-01",
      "name": "[parameters('vmName')]",
      "location": "[parameters('location')]",
      "dependsOn": [
        "[resourceId('Microsoft.Network/networkInterfaces', variables('nicName'))]"
      ],
      "properties": {
        "hardwareProfile": {
          "vmSize": "[parameters('vmSize')]"
        },
        "osProfile": {
          "computerName": "[parameters('vmName')]",
          "adminUsername": "[parameters('adminUsername')]",
          "adminPassword": "[parameters('adminPassword')]"
        },
        "storageProfile": {
          "imageReference": "[parameters('imageReference')]"
        },
        "networkProfile": {
          "networkInterfaces": [
            {
              "id": "[resourceId('Microsoft.Network/networkInterfaces', variables('nicName'))]"
            }
          ]
        },
        "securityProfile": {
          "proxyAgentSettings": {
            "enabled": "[parameters('proxyAgentEnabledValue')]",
            "wireServer": "[parameters('proxyAgentWireServerSettingsJson')]",
            "imds": "[parameters('proxyAgentImdsSettingsJson')]",
            "keyIncarnationId": "[parameters('proxyAgentKeyIncarnation')]"
          }
        },
        "availabilitySet": "[if(equals(parameters('availabilitySet'), 'null'), json('null'), variables('availabilitySet'))]"
      }
    }
  },
  "outputs": {
    "hostname": {
      "type": "String",
      "value": "[reference(resourceId('Microsoft.Network/publicIPAddresses', variables('publicIpName')), '2022-05-01').dnsSettings.fqdn]"
    }
  }
}
```

## Deploy a VM with MSP on Linux

Use a Linux image with cloud-init version 24.3 or later. The `addProxyAgentExtension` parameter defaults to `true`, which instructs the platform to install the `Microsoft.CPlat.ProxyAgent.ProxyAgentLinux` extension during provisioning when the image doesn't already contain GPA. Set the parameter to `false` when the image already contains GPA.

```json
{
    "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
    "contentVersion": "1.0.0.0",
    "languageVersion": "2.0",
    "parameters": {
        "proxyAgentEnabledValue": {
            "type": "bool",
            "nullable": true,
            "metadata": {
                "description": "Opt-in or Opt-out proxyagent feature"
            }
        },
        "addProxyAgentExtension": {
            "type": "bool",
            "defaultValue": true,
            "metadata": {
                "description": "Whether to install the Proxy Agent extension during Linux VM provisioning. Set to false when the image already contains GPA."
            }
        },
        "proxyAgentWireServerSettingsJson": {
            "type": "object",
            "nullable": true,
            "metadata": {
                "description": "Input 'null' if you don't have any setting."
            },
            "properties": {
                "mode": {
                    "type": "string",
                    "allowedValues": [
                        "Audit",
                        "Enforce",
                        "Disabled"
                    ],
                    "nullable": true
                },
                "inVMAccessControlProfileReferenceId": {
                    "type": "string",
                    "nullable": true,
                    "metadata": {
                        "description": "Specifies the InVMAccessControlProfileVersion resource id on the form of /subscriptions/{SubscriptionId}/resourceGroups/{ResourceGroupName}/providers/Microsoft.Compute/galleries/{galleryName}/inVMAccessControlProfiles/{profile}/versions/{version}"
                    }
                }
            }
        },
        "proxyAgentImdsSettingsJson": {
            "type": "object",
            "nullable": true,
            "metadata": {
                "description": "Input 'null' if you don't have any setting."
            },
            "properties": {
                "mode": {
                    "type": "string",
                    "allowedValues": [
                        "Audit",
                        "Enforce",
                        "Disabled"
                    ],
                    "nullable": true
                },
                "inVMAccessControlProfileReferenceId": {
                    "type": "string",
                    "nullable": true,
                    "metadata": {
                        "description": "Specifies the InVMAccessControlProfileVersion resource id on the form of /subscriptions/{SubscriptionId}/resourceGroups/{ResourceGroupName}/providers/Microsoft.Compute/galleries/{galleryName}/inVMAccessControlProfiles/{profile}/versions/{version}"
                    }
                }
            }
        },
        "proxyAgentKeyIncarnation": {
            "type": "Int",
            "defaultValue": null,
            "metadata": {
                "description": "Increase this value to trigger a reset key flow. Set to 'null' if you don't care"
            },
            "nullable": true
        },
        "availabilitySet": {
            "type": "string",
            "defaultValue": null,
            "metadata": {
                "description": "Set to 'null' if you don't need to specify availabilitySet"
            },
            "nullable": true
        },
        "location": {
            "defaultValue": "[resourceGroup().location]",
            "type": "String",
            "metadata": {
                "description": "Location for all resources."
            }
        },
        "imageReference": {
            "type": "object",
            "properties": {
                "publisher": {
                    "type": "String",
                    "nullable": true
                },
                "offer": {
                    "type": "String",
                    "nullable": true
                },
                "sku": {
                    "type": "String",
                    "nullable": true
                },
                "version": {
                    "type": "String",
                    "nullable": true
                },
                "sharedGalleryImageId": {
                    "type": "String",
                    "nullable": true
                }   
            }                    
        },
            "adminUsername": {
              "type": "String"
            },
            "adminPassword": {
              "type": "secureString"
            },
        "vmSize": {
            "type": "String",
            "defaultValue": "Standard_D2s_v3"
        },
        "vmName": {
            "type": "String",
            "metadata": {
                "description": "Name of the virtual machine. Will also be used as computerName so please using simple character and no more than 9 characters."
            }
        }
    },
    "variables": {
        "nicName": "[format('{0}-VMNic', parameters('vmName'))]",
        "addressPrefix": "10.0.0.0/16",
        "subnetName": "Subnet",
        "subnetPrefix": "10.0.0.0/24",
        "virtualNetworkName": "[format('{0}-VNET', parameters('vmName'))]",
        "publicIpName": "[format('{0}-PublicIp', parameters('vmName'))]",
        "dnsLabelPrefix": "[toLower(format('{0}-{1}', parameters('vmName'), uniqueString(resourceGroup().id, parameters('vmName'))))]",
        "networkSecurityGroupName": "[format('{0}-NSG', parameters('vmName'))]",
        "availabilitySet": {
            "id": "[parameters('availabilitySet')]"
        }
    },
    "resources": {
        "publicIP":
        {
            "type": "Microsoft.Network/publicIPAddresses",
            "apiVersion": "2022-05-01",
            "name": "[variables('publicIpName')]",
            "location": "[parameters('location')]",
            "sku": {
                "name": "Basic"
            },
            "properties": {
                "publicIPAllocationMethod": "Dynamic",
                "dnsSettings": {
                    "domainNameLabel": "[variables('dnsLabelPrefix')]"
                }
            }
        },
        "nsg":
        {
            "type": "Microsoft.Network/networkSecurityGroups",
            "apiVersion": "2022-05-01",
            "name": "[variables('networkSecurityGroupName')]",
            "location": "[parameters('location')]",
            "properties": {
                "securityRules": [
                    {
                        "name": "rdp-3389",
                        "properties": {
                            "priority": 1000,
                            "access": "Deny",
                            "direction": "Inbound",
                            "destinationPortRange": "3389",
                            "protocol": "Tcp",
                            "sourcePortRange": "*",
                            "sourceAddressPrefix": "*",
                            "destinationAddressPrefix": "*"
                        }
                    }
                ]
            }
        },
        "vNet":
        {
            "type": "Microsoft.Network/virtualNetworks",
            "apiVersion": "2022-05-01",
            "name": "[variables('virtualNetworkName')]",
            "location": "[parameters('location')]",
            "dependsOn": [
                "[resourceId('Microsoft.Network/networkSecurityGroups', variables('networkSecurityGroupName'))]"
            ],
            "properties": {
                "addressSpace": {
                    "addressPrefixes": [
                        "[variables('addressPrefix')]"
                    ]
                },
                "subnets": [
                    {
                        "name": "[variables('subnetName')]",
                        "properties": {
                            "addressPrefix": "[variables('subnetPrefix')]",
                            "networkSecurityGroup": {
                                "id": "[resourceId('Microsoft.Network/networkSecurityGroups', variables('networkSecurityGroupName'))]"
                            }
                        }
                    }
                ]
            }
        },
        "networkNic":
        {
            "type": "Microsoft.Network/networkInterfaces",
            "apiVersion": "2022-05-01",
            "name": "[variables('nicName')]",
            "location": "[parameters('location')]",
            "dependsOn": [
                "[resourceId('Microsoft.Network/publicIPAddresses', variables('publicIpName'))]",
                "[resourceId('Microsoft.Network/virtualNetworks', variables('virtualNetworkName'))]"
            ],
            "properties": {
                "ipConfigurations": [
                    {
                        "name": "ipconfig1",
                        "properties": {
                            "privateIPAllocationMethod": "Dynamic",
                            "publicIPAddress": {
                                "id": "[resourceId('Microsoft.Network/publicIPAddresses', variables('publicIpName'))]"
                            },
                            "subnet": {
                                "id": "[resourceId('Microsoft.Network/virtualNetworks/subnets', variables('virtualNetworkName'), variables('subnetName'))]"
                            }
                        }
                    }
                ]
            }
        },
        "vm":
        {
            "type": "Microsoft.Compute/virtualMachines",
            "apiVersion": "2025-04-01",
            "name": "[parameters('vmName')]",
            "location": "[parameters('location')]",
            "dependsOn": [
                "[resourceId('Microsoft.Network/networkInterfaces', variables('nicName'))]"
            ],
            "properties": {
                "hardwareProfile": {
                    "vmSize": "[parameters('vmSize')]"
                },
                "osProfile": {
                    "computerName": "[parameters('vmName')]",
                  "adminUsername": "[parameters('adminUsername')]",
                  "adminPassword": "[parameters('adminPassword')]"
                },
                "storageProfile": {
                    "imageReference": "[parameters('imageReference')]"
                },
                "networkProfile": {
                    "networkInterfaces": [
                        {
                            "id": "[resourceId('Microsoft.Network/networkInterfaces', variables('nicName'))]"
                        }
                    ]
                },
                "securityProfile": {
                    "proxyAgentSettings": {
                        "enabled": "[parameters('proxyAgentEnabledValue')]",
                    "addProxyAgentExtension": "[parameters('addProxyAgentExtension')]",
                        "wireServer": "[parameters('proxyAgentWireServerSettingsJson')]",
                        "imds": "[parameters('proxyAgentImdsSettingsJson')]",
                        "keyIncarnationId": "[parameters('proxyAgentKeyIncarnation')]"                    
                    }   
                },
                "availabilitySet": "[if(equals(parameters('availabilitySet'), 'null'), json('null'), variables('availabilitySet'))]"
            }
        }
    },
    "outputs": {
        "hostname": {
            "type": "String",
            "value": "[reference(resourceId('Microsoft.Network/publicIPAddresses', variables('publicIpName')), '2022-05-01').dnsSettings.fqdn]"
        }
    }
}
```

## Validate the deployment

After each deployment or configuration change:

1. Confirm that the VM or scale-set instance reports successful provisioning.
2. Follow [Validate MSP health and rules](../brownfield#validate-msp-health-and-rules) to verify GPA component health and the intended inline modes or linked rules.
3. Review GPA audit logs for unexpected requests.
4. Run a benign VM extension operation. If the workload uses Azure Backup or restore points, validate those operations before you move to `Enforce` mode.

For scale sets or large VM fleets, deploy to a small batch first. Expand the rollout only after Guest Agent and GPA health, extension operations, and workload-specific backup or restore-point operations succeed.