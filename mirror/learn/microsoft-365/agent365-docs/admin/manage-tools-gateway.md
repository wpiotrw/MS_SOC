---
title: Tools Gateway integrations in Microsoft Agent 365 | Microsoft Learn
description: Explore Tools Gateway integrations for Azure AI Gateway, LiteLLM, and Databricks Unity Gateway to discover and govern MCP servers in Agent 365.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway
platformId: 82e398ed-872d-3124-af2b-cb9518ab0ea3
---

# Tools Gateway integrations in Microsoft Agent 365

Connect a supported gateway to Microsoft Agent 365 to discover and govern Model Context Protocol (MCP) servers alongside your other tools in the Microsoft 365 admin center. Bring MCP servers from gateways you already use into a centralized inventory without rebuilding them.

Gateway discovery and governance apply to MCP servers registered with the connected gateway and supported by the integration. Don't assume the gateway covers every MCP integration or calls made outside that gateway.

## Benefits of gateway connections

Use gateway connections to:

- Discover MCP servers from supported gateways in the same place as your other tools.
- Review each server's metadata and the tools it exposes.
- Block or allow supported MCP servers centrally, with blocking enforced through the connected gateway.

## Gateway integrations

Each gateway has its own connection requirements and preview availability. Use the guide for your gateway to get started.

| Gateway | Guide |
| --- | --- |
| Azure AI Gateway | [Connect Azure AI Gateway](connect-azure-ai-gateway) for tenant consent, connection creation, MCP discovery, and migration from the legacy experience. |
| LiteLLM Gateway | [Connect LiteLLM Gateway](connect-lite-gateway) for gateway access, MCP discovery, and tool-call protection. |
| Databricks Unity Gateway | [Connect Databricks Unity Gateway](connected-platforms-databricks-unity-gateway) to synchronize agents and MCP servers through the same connection. |

## Discover and govern MCP servers

After synchronization, open **Agents** &gt; **Tools** and select an MCP server to review its details and the tools it exposes. Discovery and synchronization capabilities vary by integration. Follow the gateway-specific guide.

You can block or allow an MCP server to manage its availability. For the common governance procedure, see [Block or allow an MCP server](manage-plugins-skills-mcp-servers#block-or-allow-an-mcp-server).

For supported MCP servers, you can also manage the availability of individual tools. For more information, see [Manage individual tools within an MCP server](manage-plugins-skills-mcp-servers#manage-individual-tools-within-an-mcp-server).

For activity guidance, see [MCP server activity insights](agent-tools-overview#mcp-server-activity-insights-preview) and [Monitor and observe MCP server activity](manage-byo-mcp-server#monitor-and-observe-mcp-server-activity).