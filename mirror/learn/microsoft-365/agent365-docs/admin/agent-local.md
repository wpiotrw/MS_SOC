---
title: Understand local agents in Microsoft 365 admin center | Microsoft Learn
description: Learn how to discover, monitor, and govern local AI agents that run on devices in your organization by using Agent 365 in the Microsoft 365 admin center.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local
platformId: 7856af78-7852-7315-1771-2ce9ff5420b0
---

# Understand local agents in Microsoft 365 admin center

Local agents are known AI agents that run on your users' devices, such as coding agents, desktop assistants, and Visual Studio Code extensions. Microsoft Defender for Endpoint discovers these agents on onboarded devices, and Agent 365 adds them to the Agent registry in the Microsoft 365 admin center, marked as local agents. You can see local agents alongside your other agents, review where and how they're used, and apply controls such as blocking, restricting network access, or enabling runtime protection.

## What are local agents?

A local agent is a known, identifiable agent that runs on a device. Running locally doesn't make an agent shadow AI. When Microsoft can identify an agent, it appears in the Agent registry and you govern it with your other agents.

Shadow AI is agentic activity that isn't yet understood well enough to govern, such as a homegrown agent or an unidentified executable. For more information, see [Shadow AI in Microsoft 365 admin center](agent-shadow-ai).

## Prerequisites

To discover and govern local agents, you need:

- A Microsoft 365 E3 license to view local agents.
- Microsoft Defender for Endpoint Plan 2, which is included in Microsoft 365 E5 and Microsoft 365 E7. Devices must be onboarded to Defender for Endpoint. For more information, see [Local AI agent discovery with Microsoft Defender for Endpoint](/en-us/defender-endpoint/local-agent-discovery-overview).
- Devices that run a supported version of Windows or macOS. Local agent discovery is available in the commercial cloud only. Sovereign and national clouds aren't supported.
- To block agents: Windows devices enrolled in [Microsoft Intune](/en-us/intune/fundamentals/what-is-intune).
- To view risk levels: Microsoft 365 E7, or Microsoft Agent 365 together with Microsoft Defender for Endpoint Plan 2.
- To view network traffic and usage metadata, or to restrict network access: Global Secure Access (GSA) enabled for your tenant and devices, with a Microsoft Entra Internet Access, Microsoft Entra Suite, or Microsoft 365 E7 license. For more information, see [Tutorial: Enable Internet Access traffic forwarding](/en-us/entra/global-secure-access/tutorial-internet-access-enable-traffic-forwarding).
- At least one of the following roles:

    - [Security Administrator](/en-us/entra/identity/role-based-access-control/permissions-reference#security-administrator).
    - [AI Administrator](/en-us/entra/identity/role-based-access-control/permissions-reference#ai-administrator).
    - [Global Reader](/en-us/entra/identity/role-based-access-control/permissions-reference#global-reader).
    - [Security Reader](/en-us/entra/identity/role-based-access-control/permissions-reference#security-reader).
    - [Security Operator](/en-us/entra/identity/role-based-access-control/permissions-reference#security-operator).
    - [Reports Reader](/en-us/entra/identity/role-based-access-control/permissions-reference#reports-reader).
    - [User Experience Success Manager](/en-us/entra/identity/role-based-access-control/permissions-reference#user-experience-success-manager).
    - [Intune Administrator](/en-us/entra/identity/role-based-access-control/permissions-reference#intune-administrator).

## Needed services

Each local agent capability depends on a Microsoft service. Use the following table to confirm which services you need for the capabilities you plan to use.

| Capability | Service | Purpose |
| --- | --- | --- |
| Agent discovery | Microsoft Defender for Endpoint (active mode) | Discover 60+ local agents running on devices |
| Agent discovery | Global Secure Access | Discover agent network traffic for some local agents, and discover unknown agents |
| Blocking | Microsoft Intune | Node.js-based blocking, App Control for Business blocking, and VS Code extension blocking |
| Restriction: network traffic | Global Secure Access | Restrict agent network traffic. Prevent agents from accessing all websites or specific websites. |
| Restriction: runtime protection | Microsoft Defender for Endpoint (active mode) | Protect against malicious agent activity at runtime |
| Restriction: runtime protection | Microsoft Intune | Deploy and manage runtime protection policies |

## Supported local agents

Agent 365 shows the following local agents when Defender discovers them on your devices. The **Windows** and **macOS** columns show where Defender can discover each agent. Blocking applies to Windows devices enrolled in Intune. Restricting network access requires Global Secure Access and is in preview. For Defender's discovery support details for each agent, see [AI agent discovery support](/en-us/defender-endpoint/ai-agent-support-matrix#ai-agent-discovery-support).

| Agent | Publisher | Block | Restrict network access (preview) |
| --- | --- | --- | --- |
| Amp CLI | Amp | No | Yes |
| Antigravity CLI | Google | Yes, launcher only | Yes |
| Antigravity Desktop | Google | Yes, launcher only | Yes |
| Antigravity IDE | Google | Yes, launcher only | Yes |
| Buzz | Block | Yes, launcher only | Yes |
| ChatGPT Classic | OpenAI | No | Yes |
| ChatGPT Desktop | OpenAI | Yes, launcher only | Yes |
| Claude Code | Anthropic | Yes | Yes |
| Claude Desktop | Anthropic | Yes | Yes |
| Clawpilot | Microsoft | No | Yes |
| Cline CLI | Cline | No | Yes |
| CoCo CLI | Snowflake | Yes, launcher only | Yes |
| CoCo Desktop | Snowflake | No | Yes |
| Codex CLI | OpenAI | No | Yes |
| Codex Desktop | OpenAI | Yes, launcher only | Yes |
| Cursor | Anysphere | Yes | Yes |
| DeepSeek Harness | DeepSeek | Yes | Yes |
| Devin CLI | Cognition | No | Yes |
| Devin Desktop | Cognition | Yes, launcher only | Yes |
| Droid CLI | Factory | No | Yes |
| Factory App | Factory | No | Yes |
| Foundry Local | Microsoft | Yes, launcher only | Yes |
| Gemini CLI | Google | Yes | Yes |
| GitHub Copilot App | GitHub | Yes, launcher only | Yes |
| GitHub Copilot CLI | GitHub | Yes, launcher only | Yes |
| Goose CLI | Agentic AI Foundation | No | Yes |
| Goose Desktop | Agentic AI Foundation | No | Yes |
| Grok Bot | SpaceXAI | Yes, launcher only | Yes |
| Grok Build | SpaceXAI | No | Yes |
| Hermes Agent | Nous Research | No | Yes |
| Junie CLI | JetBrains | Yes, launcher only | Yes |
| Kilo CLI | Kilo Code | No | Yes |
| Kimi Code CLI | Moonshot AI | No | Yes |
| Kimi Work | Moonshot AI | No | Yes |
| Kiro CLI | Amazon | No | Yes |
| Kiro IDE | Amazon | Yes, launcher only | Yes |
| LM Studio | Element Labs | No | Yes |
| LM Studio Bionic | Element Labs | No | Yes |
| Microsoft Scout | Microsoft | No | Yes |
| Nanobot | Claw | No | Yes |
| Oh My Pi | Stencil | No | Yes |
| Ollama Desktop | Ollama | No | Yes |
| OpenClaw | OpenClaw Foundation | Yes | Yes |
| OpenCode | Anomaly | No | Yes |
| Perplexity Desktop | Perplexity | Yes | Yes |
| Pi Coder | Earendil Works | No | Yes |
| Poe Desktop | Quora | Yes | Yes |
| QClaw | Tencent | No | Yes |
| Qwen Code | Alibaba Cloud | No | Yes |
| Qwen Code Desktop | Alibaba Cloud | Yes, launcher only | Yes |
| Qwen Studio | Alibaba Cloud | Yes, launcher only | Yes |
| Replit Agent | Replit | No | Yes |
| Trae IDE | ByteDance | Yes, launcher only | Yes |
| VS Code AI Foundry Extension | Microsoft | No | No |
| VS Code Windows AI Studio Extension | Microsoft | No | No |
| VSCode Claude Code Extension | Anthropic | Yes | No |
| VSCode Cline Extension | Cline | Yes | No |
| VSCode Codex Extension | OpenAI | Yes | No |
| VSCode Gemini Code Assist Extension | Google | Yes | No |
| VSCode GitHub Copilot Extension | GitHub | Yes | No |
| VSCode Kimi Code Extension | Moonshot AI | No | No |
| VSCode Roo Code Extension | Roo Code | Yes | No |
| Warp | Warp | Yes | Yes |
| Windsurf | Cognition | Yes, launcher only | Yes |
| ZCode | Z.ai | Yes, launcher only | Yes |
| ZeroClaw | Claw | No | Yes |

Note

*Launcher only* means the block stops the agent's launcher, not every way the agent can run. For details, see How local agents are blocked.

## View local agents

Local agents appear in the Agent registry with your other agents.

1. Sign in to the [Microsoft 365 admin center](https://go.microsoft.com/fwlink/p/?linkid=2024339).
2. Select **Agents** &gt; **All agents**.
3. Filter the list to **Local agents**.

Each local agent appears once in the list, with the number of instances, devices, and users where Defender discovered it.

## View the details of a local agent

Select a local agent from the list to open its details pane. The **Details** tab provides the following information:

- **Details** tile:

    - **First used**: Date the agent was first used in your organization.
    - **Last detected**: Date Defender most recently detected the agent on a device.
    - **Publisher**: The company or organization that publishes the agent.
    - **Agent type identifier**: The identifier for this type of agent.

### View instances

An instance is one occurrence of the agent for a user on a device. Defender counts an agent that runs in several project folders on the same device for the same user as a single instance.

Select the **Instances** tab to see each instance with its agent instance ID, device, first and last seen dates, and the MCP servers the instance has configured, including local and remote MCP servers.

#### View instance details

Select an instance name to open its details. The instance details have three tabs: **Details**, **Data and tools**, and **Security**.

**Details** tab

| Field | Description |
| --- | --- |
| Dynamic agent risk | The current risk level of this instance. |
| LLM model | The large language model the instance uses. |
| Last detected | Date Defender most recently detected the instance. |
| Entra agent identifier | The Microsoft Entra identifier for the agent. |
| Device name | Name of the device the instance runs on. |
| Device type | Type of device, such as Desktop or Laptop. |
| Operating system | Operating system installed on the device. |

**Data and tools** tab

Lists the MCP tools available to the instance.

**Security** tab

- **Dynamic agent risk**: Shows the **Overall** risk level for the instance, broken down into **Runtime risk**, **Exposure risk**, and **Blast radius risk**, along with the number of **Security recommendations**.
- **Related cases**: Lists the investigations opened for risks associated with this instance. A case can cover one or more risks. For each case, you see the case name, **Source**, **Severity**, **Status**, **Assigned to**, and **Created on** date. Select **View all** to see every related case.
- **Risk details**: Expand a category to see its details: **Runtime alerts**, **Exposure indicators**, **Blast radius indicators**, and **Security recommendations**. Select **View details** to open a category in Microsoft Defender. You can also select **Create case** to open a new case, or **Export all risks** to export the risks for this instance.

### View activity

Select the **Activity** tab to see the current number of instances, devices, and users for the agent, along with a graph of instance and user counts over time. When Global Secure Access is enabled, the tab also shows network traffic metadata.

## Understand local agent risk

Agent 365 shows a risk level for each local agent. The risk level comes from dynamic agent risk, which combines runtime signals across identity, access, data, endpoints, cloud, and network with the agent's exposure, and updates as the agent's behavior changes. The same risk level appears in Microsoft Defender, Microsoft Entra, and Microsoft Purview, so IT and security teams work from the same view. To learn more about agent risk, see [Risky agents (preview)](/en-us/entra/id-protection/concept-risky-agents?toc=/microsoft-agent-365/toc.json&amp;bc=/microsoft-agent-365/breadcrumb/agent365/toc.json).

## Block a local agent

When you block a local agent, Agent 365 creates a Microsoft Intune policy. Blocking works only on Windows devices enrolled in Intune. VS Code extension and Node.js blocks apply to all managed Windows devices enrolled in Intune. App Control for Business blocks apply only to the Microsoft Entra groups you choose. For example, blocking OpenClaw creates a policy named **A365 - Block OpenClaw**. To find the policy, see [Assign policies in Microsoft Intune](/en-us/intune/device-configuration/assign-device-profile). Depending on how Intune is configured in your organization, VS Code extension and Node.js block policies can take up to 8 hours to apply, and App Control for Business block policies can take up to 24 hours. Devices that are turned off or not connected get the policy the next time they check in with Intune. You can review the policy in Intune, including when it applies, and edit it to add more controls. For details on group targeting, see Block agents with App Control for Business.

### How local agents are blocked

Agents run in different ways, so Agent 365 uses a different block method for each.

| Block method | Applies to | What's blocked |
| --- | --- | --- |
| App Control for Business | Agents that run as standalone executables, such as Claude Code, Cursor, and Warp | The agent's executable |
| App Control for Business (launcher only) | Agents such as ChatGPT Desktop, GitHub Copilot CLI, and Windsurf | The agent's launcher. Other ways of starting the agent might still work. |
| VS Code extension policy | Agents that run as Visual Studio Code extensions | The extension, enforced by Visual Studio Code |
| Node.js block (Intune policy) | Node.js-based agents: OpenClaw, QClaw, Nanobot, and Gemini CLI | Node.js, so every agent and process that runs on Node.js |

### Block agents with App Control for Business

Most local agents are blocked with App Control for Business. Agent 365 creates an App Control for Business block policy in Intune and assigns it to the Microsoft Entra groups you onboard. Intune delivers the policy to the devices in those groups, and Windows then stops the agent's executable, or its launcher, from starting. Unlike the VS Code extension and Node.js blocks, an App Control for Business block doesn't apply to every device.

#### Why groups must be onboarded first

An App Control for Business policy turns on user mode code integrity (UMCI) on every device it reaches. UMCI changes how Windows validates every user-mode app and script on the device, so turning it on for the first time can disrupt devices such as kiosks, shared displays, or lab machines. Agent 365 doesn't turn on UMCI for your organization. Before Agent 365 can create a block policy for a group, every device in the group must already have UMCI enforced by your organization's own App Control for Business policy. For more information about UMCI, see [Understand App Control for Business policy rules and file rules](/en-us/windows/security/application-security/application-control/app-control-for-business/design/select-types-of-rules-to-create#app-control-for-business-policy-rules).

Agent 365 can't create a block policy for a group if:

- The group contains users. The group must contain only devices.
- Any device in the group doesn't have UMCI enforced.

#### Step 1: Onboard groups

You onboard a group once. After a group is onboarded, you can use it for every agent that's blocked with App Control for Business.

1. In the **Set up App Control agent blocking** banner, select **View readiness**.
2. In **Device groups**, search by group name or paste a group ID, and add each Microsoft Entra device group you want to onboard.
3. Select **Check readiness**.

    Checking readiness assigns a detection-only readiness check to the selected groups in Intune. The check doesn't block apps or turn on App Control enforcement. Devices report results as they check in with Intune, usually within about an hour, but this could take up to 24 hours. Devices that are turned off or not connected report after their next check-in.
4. Come back later and then select **View readiness** to see the results. The banner shows when the last readiness check started and which groups it covers. Agent 365 doesn't notify you when the check is complete.

    Under **Readiness by group**, each group shows one of the following statuses:

    | Status | Meaning |
    | --- | --- |
    | **Ready** | Every device in the group is enforcing App Control (UMCI). The group can be onboarded. |
    | **Not available** | The group can't be onboarded, for example because it has no devices managed by Intune. |

    For each group with devices, the results show the percentage of devices enforcing App Control (UMCI), and the number of devices that are **Enforcing**, **Reported, not configured**, **Not reported**, or **Dormant**. To see the devices, select the device count link, such as **View 1 device**.
5. Select **Onboard** to onboard the groups that are ready. To change the groups, select **Add or change groups**. To run the check again, select **Check again**.

If a group isn't ready:

- If the group has no devices managed by Intune, add Intune-managed devices to the group, or select another group. The readiness check stays assigned to the group, so devices you add later are measured after their next Intune check-in.
- If any device in the group doesn't have UMCI enforced, contact your Intune admin. Your Intune admin can turn on App Control for Business for those devices, or remove them from the group. Then select **Check again**.

#### Step 2: Block the agent

After a group is onboarded, you can apply the App Control for Business block to it.

1. Select the agent, and then select **Block**.
2. In **Device groups**, enter the name of an onboarded group. Add each group you want to apply the block to.
3. Select **Apply policies**.

Agent 365 creates the block policy in Intune for the groups you chose. The block applies only to devices in these groups. The block policy can take up to 24 hours to reach devices.

Note

Agent 365 doesn't apply a block automatically after a readiness check finishes. Onboarding and blocking are two separate steps, and you must complete each one.

Note

Some agents share an App Control for Business rule, so blocking one of them also blocks the others. For example, blocking GitHub Copilot CLI also blocks the GitHub Copilot app.

Important

You can't remove an App Control for Business block from the Microsoft 365 admin center. To remove the block, contact your Intune admin.

### Block and unblock VS Code extension agents

Agents that run as Visual Studio Code extensions are blocked by a VS Code extension policy. The policy is deployed to managed devices and enforced by Visual Studio Code. You can view blocked extensions in Visual Studio Code under the allowed extensions list. For more information, see [Manage extensions in enterprise environments](https://code.visualstudio.com/docs/enterprise/extensions).

To block an agent that runs as a Visual Studio Code extension:

1. Select the agent, and then select the **Access** tab.
2. Under **Block**, select **Block agent**.
3. Select **Apply policies**.

To unblock the agent:

1. Select the agent, and then select the **Access** tab.
2. Under **Block**, clear the **Block agent** checkbox.
3. Select **Apply policies** to remove the block policy.

To review the policy in Intune, select **Manage in Intune**.

### Block and unblock Node.js-based agents

Node.js-based agents share a single run type, so blocking one blocks them all. When you block any of the following agents, you block all of them, along with every other process that runs on Node.js on managed devices:

- OpenClaw
- QClaw
- Nanobot
- Gemini CLI

[Learn more about this Intune policy](/en-us/intune/device-security/security-baselines/ref-openclaw-settings).

Warning

Make sure no legitimate business processes depend on Node.js before you apply the policy. Removing the block from any Node.js-based agent removes it for all of them, not just the one you selected.

To block a Node.js-based agent:

1. Select the agent, and then select the **Access** tab.
2. Under **Block**, select **Block agent**.
3. Select **Apply policies**.

To unblock the agent:

1. Select the agent, and then select the **Access** tab.
2. Under **Block**, clear the **Block agent** checkbox.
3. Select **Apply policies** to remove the block policy.

To review the policy in Intune, select **Manage in Intune**.

## Restrict a local agent

Restricting lets a local agent keep running with guardrails, instead of blocking it. You can apply these restrictions:

| Restriction | What it does | Applies to |
| --- | --- | --- |
| Restrict network access (preview) | Blocks the agent from reaching specific websites, or all websites. Requires Global Secure Access. | Local agents that don't run as Visual Studio Code extensions |
| Enable runtime protection (preview) | Microsoft Defender inspects the agent at runtime and stops malicious actions, such as a prompt injection, without blocking the agent. | Claude Code, Codex CLI, GitHub Copilot app, and GitHub Copilot CLI |

### Restrict network access for a local agent (Preview)

Before you start, ensure Global Secure Access is enabled for your tenant and devices. For more information, see Prerequisites.

1. Sign in to the [Microsoft 365 admin center](https://go.microsoft.com/fwlink/p/?linkid=2024339) and select **Agents** &gt; **All agents**.
2. Select the local agent to open its details pane.
3. Select **Restrict**.
4. Select **Restrict network access**, and then choose the websites the agent can't reach, or block all of the agent's network access.
5. Select **Apply policies**.

The agent's status changes to **Restricted**. The restriction can take up to 8 hours to take effect on devices.

To change or remove a restriction, open the agent's details pane and select **Manage restrictions**. If you later block an agent that's restricted, its status shows **Blocked**, because a block takes precedence over a restriction.

### Enable runtime protection (Preview)

Runtime protection uses Microsoft Defender to inspect critical points in the agent loop and block malicious instructions, such as a prompt injection, before the agent acts on them. The agent keeps running. Each detection raises an alert in Microsoft Defender. Runtime protection is in preview. For more information, see [AI agent runtime protection with Microsoft Defender for Endpoint (Preview)](/en-us/defender-endpoint/ai-agent-runtime-protection-overview).

Runtime protection is available for Claude Code, Codex CLI, the GitHub Copilot app, and GitHub Copilot CLI. These four agents share one runtime protection policy, so enabling or disabling it for one agent enables or disables it for all four.

1. Select the agent, and then select the **Access** tab.
2. Select **Block AI agents with Microsoft Defender**.
3. Select **Apply policies**.

To turn off runtime protection, clear the **Block AI agents with Microsoft Defender** checkbox.