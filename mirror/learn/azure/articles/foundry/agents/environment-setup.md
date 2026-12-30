---
title: Set up your environment for Foundry Agent Service - Microsoft Foundry | Microsoft Learn
description: Learn how to set up your Foundry Agent Service environment, choose between basic and standard setup, and configure the required Azure resources and roles.
canonicalUrl: https://learn.microsoft.com/en-us/azure/foundry/agents/environment-setup
platformId: ae120f0c-d094-4676-97b3-cbf0232d0a0f
---

# Set up your environment for Foundry Agent Service - Microsoft Foundry

In this article, you deploy the infrastructure needed to create agents with Foundry Agent Service. After completing this setup, you can create and configure agents using either the SDK of your choice or the Foundry portal.

Creating your first agent is a two-step process:

1. Set up your agent environment (this article).
2. Create and configure your agent.

### Required permissions

| Action | Required Role |
| --- | --- |
| Create an account and project | Foundry Account Owner |
| standard setup Only: Assign RBAC for required resources (Cosmos DB, Search, Storage, etc.) | Role Based Access Control Administrator |
| Create and edit agents | Foundry User |
| Interact with agent endpoints (without creating or editing agents) | Foundry Agent Consumer |

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

Note

For Hosted agents, additional permissions and RBAC configurations are required. See [Hosted agent permissions reference](concepts/hosted-agent-permissions) for detailed requirements.

## Set up your agent environment

To get started, you need a Microsoft Foundry resource and a Foundry project. Agents are created within a specific project, and each project acts as an isolated workspace. This means:

- All agents in the same project share access to the same file storage, thread storage (conversation history), and search indexes.
- Data is isolated between projects. Agents in one project cannot access resources from another. Projects are currently the unit of sharing and isolation in Foundry. See the [What is Microsoft Foundry?](../what-is-foundry) article for more information on Foundry projects.

### Prerequisites

- An Azure subscription - [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- Ensure that the individual creating the account and project has the **Foundry Account Owner** role at the subscription scope
- If configuring a standard setup, the same individual must also have permissions to assign roles to required resources (Cosmos DB, Foundry IQ (Azure AI Search), Azure Blob Storage). For more information on RBAC roles, specific to Agent Service, see [Agent Service RBAC roles](../concepts/rbac-foundry).
    - The built-in role needed is **Role Based Access Administrator**.
    - Alternatively, having the **Owner** role at the subscription level also satisfies this requirement.
    - The key permission needed is: `Microsoft.Authorization/roleAssignments/write`

### Choose your setup

Basic and standard setup differ in who owns the Agent Service data resources.

- **Basic setup**: Microsoft provides and manages the Agent Service data resources, such as storage for conversations, files, and vector stores. Choose basic setup to get started quickly when you don't need to own or directly administer those resources.
- **Standard setup**: You provide your own Azure Storage, Azure Cosmos DB, and Foundry IQ (Azure AI Search) resources. Choose standard setup when you need direct control of these resources, such as customer-managed keys (CMK) and storage-level governance.

Your environment involves three separate choices:

- **Agent type** (prompt or hosted): whether you define the agent through prompts and tool configuration or bring your own code.
- **Setup** (basic or standard): who owns the Agent Service data resources.
- **Networking**: how access is isolated.

Both setups support private endpoints and virtual network isolation, so a bring-your-own (BYO) virtual network requirement alone doesn't require standard setup. Basic setup with a virtual network works when Microsoft-managed storage is acceptable. For more information, see [Networking options for Foundry Agent Service](concepts/networking-options).

Note

Individual agent capabilities can have additional storage behavior and limits. For example, hosted agents have runtime and durable-state storage with their own storage semantics.

For details, see [Where Agent Service stores your data](concepts/limits-quotas-regions#where-agent-service-stores-your-data), [Session storage](concepts/hosted-agents#session-storage), and [Durable state store for hosted agents](concepts/agent-state-store).

### Compare setup options

| Capability | Basic | Standard |
| --- | --- | --- |
| Agent Service data resources | Microsoft-managed | Customer-owned |
| Private endpoint or virtual network isolation | Yes | Yes |
| Customer-managed keys for eligible Agent Service data | No | Yes (on your resources) |
| Direct administration of storage | No | Yes |

Common private networking templates include:

- Basic setup with a private endpoint for inbound access only (agent egress stays public): [`10-private-network-basic`](https://github.com/microsoft-foundry/foundry-samples/tree/main/infrastructure/infrastructure-setup-bicep/10-private-network-basic)
- Basic setup with a BYO virtual network: [`11-private-network-basic-vnet`](https://github.com/microsoft-foundry/foundry-samples/tree/main/infrastructure/infrastructure-setup-bicep/11-private-network-basic-vnet)
- Standard setup with a BYO virtual network: [`15-private-network-standard-agent-setup`](https://github.com/microsoft-foundry/foundry-samples/tree/main/infrastructure/infrastructure-setup-bicep/15-private-network-standard-agent-setup)

For all options, including a managed virtual network, see [Networking options by scenario](concepts/networking-options#networking-options-by-scenario). For requirements, see [Bring-your-own virtual network requirements](concepts/networking-options#bring-your-own-virtual-network-requirements).

### Deployment options

To customize the basic or standard setup templates, see [Use your own resources](how-to/use-your-own-resources).

To add network isolation to either setup, see [Networking options for Foundry Agent Service](concepts/networking-options). For standard setup with a BYO virtual network, see [Set up private networking](how-to/virtual-networks).

| Description and Autodeploy | Diagram (click to zoom in) |
| --- | --- |
| Deploy a basic agent setup that uses **Managed Identity** for authentication.  An account and project are created.  A GPT-4.1 model is deployed.  A Microsoft-managed Key Vault is used by default. | [![An architecture diagram for basic agent setup.](media/quickstart/basic-setup-resources-foundry.png)](media/quickstart/basic-setup-resources-foundry.png#lightbox) |
| Deploy a standard agent setup that uses **Managed Identity** for authentication. An account and project are created.  A GPT-4.1 model is deployed.  Azure resources for storing customer data—**Azure Storage**, **Azure Cosmos DB**, and **Foundry IQ**—are automatically created if existing resources aren't provided.  These resources are connected to your project to store files, threads, and vector data.  A Microsoft-managed Key Vault is used by default. | [![An architecture diagram for standard agent setup.](media/quickstart/standard-agent-setup.png)](media/quickstart/standard-agent-setup.png#lightbox) |

### [Optional] Model selection in autodeploy template

Important

**Don't change the modelFormat parameter.**

The templates only support deployment of Azure OpenAI models. See which Azure OpenAI models are supported in the [model support](concepts/limits-quotas-regions) article.

You can customize the model used by your agent by editing the model parameters in the autodeploy template. To deploy a different model, you need to update at least the `modelName` and `modelVersion` parameters.

By default, the deployment template is configured with the following values:

| Model Parameter | Default Value |
| --- | --- |
| modelName | gpt-4.1 |
| modelFormat | OpenAI (for Azure OpenAI) |
| modelVersion | 2025-04-14 |
| modelSkuName | GlobalStandard |
| modelLocation | eastus |

### Verify your deployment

After deployment completes (typically 5-10 minutes), verify that your resources were created successfully:

1. Go to the [Azure portal](https://portal.azure.com).
2. Search for your resource group name.
3. Confirm that the following resources exist:
    - **Basic setup**: Foundry account, project, and model deployment.
    - **Standard setup**: All basic resources plus Azure Storage account, Azure Cosmos DB account, and Foundry IQ service.

Tip

If the deployment fails, check the **Deployments** section in your resource group for error details. Common issues include insufficient quota for the model or missing permissions.

### Troubleshooting

| Issue | Cause | Solution |
| --- | --- | --- |
| Deployment fails with quota error | Insufficient quota for GPT-4.1 in the selected region | Request a quota increase or select a different region |
| Permission denied during deployment | Missing **Role Based Access Administrator** role | Ask your subscription owner to grant you the required role |
| Resources created but agent creation fails | Project not properly connected to resources | Verify the connection in the Foundry portal under **Manage** &gt; **Project details** &gt; **Connected resources** |
| Model not available | Model not deployed in your region | Check [model region support](concepts/limits-quotas-regions) and select an available region |

### What's next?

- [Create your first agent](../quickstarts/get-started-code)
- Explore more:

    - [Elevated-role tasks in Microsoft Foundry](../concepts/administrator-guide#configure-agent-infrastructure) — role requirements for agent setup.
    - [Use your existing resources](how-to/use-your-own-resources)
    - [Network secured agent setup](how-to/virtual-networks)