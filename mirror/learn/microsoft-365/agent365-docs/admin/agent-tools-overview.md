---
title: Overview of the Tools page in Microsoft 365 admin center | Microsoft Learn
description: Learn about the Tools page in the Microsoft 365 admin center, where you can view and manage agent tools and MCP servers available in your tenant.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview
platformId: bd321fc5-cb4a-8c8d-c893-e4195f56f6c6
---

# Overview of the Tools page in Microsoft 365 admin center

The **Tools** page in the [Microsoft 365 admin center](https://admin.microsoft.com/) provides a centralized view of the AI-powered tools available in your organization, including plugins, skills, Model Context Protocol (MCP) servers, and connectors. Use this page to monitor tool availability, manage access, and help ensure compliance with organizational policies. For more information about how plugins extend Microsoft Copilot, see [Plugins hub](/en-us/plugins) on Microsoft Learn.

Use the **Registry** tab to discover and manage tools available in your tenant. Use the **Requests** tab to review and approve user requests for tools.

For more information about managing tools, see the following articles:

- [Manage plugins, skills, and MCP servers](manage-plugins-skills-mcp-servers)
- [Tools Gateway overview](manage-tools-gateway)
- [Connect a GitHub Enterprise tool catalog (preview)](connected-platforms-github-enterprise)
- [Govern tools with Microsoft Agent 365 and Azure API Management (preview)](/en-us/azure/api-management/agent-365)
- [Bring your own (BYO) MCP server](manage-byo-mcp-server)

## Key concepts

The Tools page brings together several types of tools that agents can use. The following table describes each tool type:

| Tool type | Description |
| --- | --- |
| **Plugins** | Installable packages that bundle capabilities an agent can use, such as skills, MCP servers, and connectors. |
| **Skills** | Reusable instructions or workflows that teach an agent how to do a task consistently. |
| **MCP servers** | Standardized servers that expose tools and resources an agent can dynamically discover and use. |
| **Connectors** | Connections to external systems and data sources. The **Connectors** view shows Power Platform connector usage; manage connector policies in the Power Platform admin center. |

## Connect tool catalogs and gateways (preview)

Important

This feature is part of [Frontier preview program](https://www.microsoft.com/microsoft-365-copilot/frontier-program). Frontier connects you directly with Microsoft's latest AI innovations. Frontier previews are subject to the existing preview terms of your customer agreements. As these features are still in development, their availability and capabilities might change over time.

From **Agents** &gt; **Tools**, select **Manage connected tools** &gt; **Add connections**. Choose **Tool catalog** &gt; **GitHub** to [import repository assets](connected-platforms-github-enterprise), or **Gateway** to [connect a supported gateway](manage-tools-gateway).

Note

These connection experiences are rolling out gradually and might not yet be available in your region.

For enrollment guidance, see [Preview Agent 365 features through the Frontier program](../frontier).

## View the tools registry

1. Sign in to the [Microsoft 365 admin center](https://admin.microsoft.com/).
2. In the left navigation pane, select **Agents** &gt; **Tools** &gt; **Registry**.

    [![Screenshot showing the Tools registry in the Microsoft 365 admin center with tool categories, filters, and column headings.](media/agents/agent-tools-registry.png)](media/agents/agent-tools-registry.png#lightbox)

## Key components of the Tools page

The agent tools lists on the **Registry** and **Requests** tabs provide filters, columns, and actions to help you manage tools.

### Actions

Select actions directly from the list, or select a tool to view its overview page. The available actions depend on the tool type. For supported items, you can take the following actions:

| Action | Description |
| --- | --- |
| Block | Prevents the selected tool from being used by agents or workflows. |
| Unblock | Restores access to a previously blocked tool. |

These actions don't apply to the Power Platform connector usage view, which provides visibility only. To block, allow, or govern a Power Platform connector, select **View in Power Platform** on the connector's overview page. For details, see View Power Platform connector usage (preview).

Blocking a plugin doesn't block associated MCP servers or connectors that other plugins use. For the effects of blocking plugins and their components, see [Block a plugin or skill](manage-plugins-skills-mcp-servers#block-a-plugin-or-skill).

Deletion support depends on the item type and source. For supported procedures, see [Delete a plugin or skill](manage-plugins-skills-mcp-servers#delete-a-plugin-or-skill) and [Delete a BYO MCP server](manage-byo-mcp-server#delete-a-byo-mcp-server). Don't treat these actions as deleting a remote service or revoking its credentials.

Note

Microsoft Agent 365 provides administrative controls for supported tools. Copilot Studio and Power Platform can have separate controls for their components. An approval or block doesn't necessarily apply across all products or connected components.

### Filters

The agent tools registry can contain a large and diverse inventory of tools. Filter the list to narrow the view to the agent tools you want to focus on.

Filters are based on the following criteria:

| Filter | Description |
| --- | --- |
| Status | Filter tools by their current state, such as **Available** or **Blocked**. |
| Publisher | View tools published by Microsoft or other providers. |

### Columns

The following table describes the columns that are available in the agent tools registry:

| Column | Description |
| --- | --- |
| Name | The tool's display name, such as **Microsoft Teams MCP Server**. |
| Status | Shows whether the tool is **Available**, **Blocked**, or **Not available**. |
| Type | Shows the tool category, such as **MCP Server**. |
| Publisher | Shows the publisher, such as Microsoft for first-party tools. |

For MCP servers, registration approval and required Microsoft Entra consent are separate steps. The server becomes available to agent-building surfaces only after consent is granted. For details, see [Review and approve MCP requests](manage-plugins-skills-mcp-servers#review-and-approve-mcp-requests).

## MCP server activity insights (preview)

Important

This feature is part of [Frontier preview program](https://www.microsoft.com/microsoft-365-copilot/frontier-program). Frontier connects you directly with Microsoft's latest AI innovations. Frontier previews are subject to the existing preview terms of your customer agreements. As these features are still in development, their availability and capabilities might change over time.

Note

This feature is rolling out gradually and might not yet be available in your region.

MCP server activity insights cover the last 30 days and include top agents, total calls, and exceptions. Use these insights to review MCP server usage and investigate activity that needs attention.

To view these insights, go to **Agents** &gt; **Tools**, select an MCP server, and then select the **Activity** tab.

[![Screenshot of an MCP server's Activity tab showing total calls, agents, exceptions, calls over time, and activity by agent for the past 30 days.](media/agents/mcp-server-activity.png)](media/agents/mcp-server-activity.png#lightbox)

For the existing Defender-based monitoring procedure and its coverage limits, see [Monitor and observe MCP server activity](manage-byo-mcp-server#monitor-and-observe-mcp-server-activity).

## View Power Platform connector usage (preview)

Important

- This feature is in preview.
- Preview features aren't meant for production use and might have restricted functionality. These features are subject to [supplemental terms of use](/en-us/legal/microsoft-365/supplemental-terms), and are available before an official release so that customers can get early access and provide feedback.

Use the Microsoft 365 admin center to view the Power Platform connectors that agents use in your organization. This view helps you understand which connectors are connected to agents.

Viewing connector usage can help you:

- Discover the Power Platform connectors used by agents in your organization.
- Identify which agents use a specific connector.
- Better understand how connectors are used before applying governance policies.

Note

This experience provides visibility into connector usage but doesn't include management controls.

To view connector usage, follow these steps:

1. Sign in to the [Microsoft 365 admin center](https://go.microsoft.com/fwlink/p/?linkid=2024339).
2. Select **Agents** &gt; **Tools** &gt; **Registry**.
3. Select **Connectors**.
4. Review the list of Power Platform connectors used by agents in your organization.

    [![Screenshot showing the Power Platform connectors filtered view in the agent tools registry.](media/tools-registry-connectors.png)](media/tools-registry-connectors.png#lightbox)
5. Select a connector to view the agents that use it. The connector's overview page shows the agents associated with the selected connector, making it easier to understand how the connector is used across your organization.
6. To manage the connector's policy, select **View in Power Platform** on the connector's overview page. In the Power Platform admin center, you can block, allow, and govern the connector's use. For more information, see [Advanced connector policies](/en-us/power-platform/admin/advanced-connector-policies).

    [![Screenshot showing a connector's overview page with the list of agents that use the connector and the View in Power Platform link.](media/connector-overview-agents.png)](media/connector-overview-agents.png#lightbox)