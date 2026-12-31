---
title: Integrate voice agents with Teams Phone Agent - Microsoft Copilot Studio | Microsoft Learn
description: Create and configure Microsoft Copilot Studio voice agents built by using the standard harness for use with Microsoft Teams Phone Agent.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-teams-phone-agent
platformId: d38814b9-adb6-5af8-85e1-c66dd243e3e4
---

# Integrate voice agents with Teams Phone Agent - Microsoft Copilot Studio

Note

This article describes features used in agents or agent flows powered by the [standard harness](harnesses-overview#standard-harness).

When you integrate Teams Phone Agent with Copilot Studio, your organization can create custom voice agents to handle specialized workflows like billing, prescription refill, order status, and more. This functionality goes beyond what built-in appointments and Q&A tools provide. Customers experience a seamless handoff between Teams Phone Agent and Copilot Studio custom voice agents.

This article describes how to integrate voice agents built by using the standard harness. For agents built by using the Customer Conversation harness, see [Integrate voice agents with Teams Phone Agent (Customer Conversation)](agents-experience/voice-teams-phone-agent-customer-conversation).

Teams Phone Agent is generally available. Learn more in [Planning - Agents and Queues for Teams Phone Agent](/en-us/microsoftteams/aa-cq-plan-teams-phone-agent-agents-queues).

Note

- This channel supports only [basic voice agents](voice-basic-overview). [Real-time voice agents](voice-realtime-voice-agents) aren't supported. Changing an agent's voice type is an irreversible action.
- Administrators can turn off access to the **Microsoft Teams Phone** channel for Copilot Studio agents by using the **Agent access channels** setting in the Power Platform admin center. Learn more in [Configure channel publishing and connected agent access (preview)](/en-us/power-platform/admin/security/configure-channel-connected-agent-publishing).

## Prerequisites

To use Copilot Studio with Teams Phone Agent, you need the following [licenses](requirements-licensing) and access:

- **Copilot Studio tenant license**: These entitlements are needed to run the agents and publish the agents to a channel.
- **Copilot Studio user license**: Required for creating and using Copilot Studio applications.
- **Teams Phone licenses**: Depending on your scenario, certain Teams Phone licenses are required. Learn more in [Reference - Voice applications prerequisites and licensing](/en-us/microsoftteams/aa-cq-reference-prerequisites-licensing).

### Supported Copilot Studio regions

When you create a new Copilot Studio environment, ensure that you create it in one of the following supported regions:

- Asia
- Australia
- Canada
- Europe
- Japan
- Korea
- Norway
- Sweden
- Switzerland
- US
- United Kingdom
- United Arab Emirates (UAE)

To minimize latency, choose the region closest to you.

Note

Copilot Studio voice agents aren't supported in:

- France
- Germany
- India
- South Africa

However, you can still use Copilot Studio voice agents even if your tenant is based in these countries or regions.

### Power Platform admin center environments

Environments used for this experience must have the following configurations:

- **Get new features early** is set to **No**.
- **Add a Dataverse data store** is set to **Yes**.

## Tags

Use [tags](/en-us/microsoftteams/aa-cq-plan-templates-resources#tags) to pass dynamic transfer information from Teams to your Copilot Studio agent. By using tags, you can simplify and scale your agent. Tags help agents identify next steps and transfer targets, such as call queues and auto attendants, without hardcoding values in the agent.

## Create a Copilot Studio voice agent

1. Create and customize your voice agent. Learn more in [Voice overview](voice-overview).
2. Under **Settings**, select **Generative AI** &gt; **Orchestration**, and then select **classic orchestration**.

    Important

    [Generative orchestration](advanced-generative-actions) isn't supported. If you select this option, it might introduce performance problems and heavy latency, such as 5-6 second delays.

## Publish the voice agent

1. Go to **Settings** &gt; **Security** &gt; **Authentication**.
2. Set authentication to **No authentication**. This step is required to allow anyone to call your Teams Phone Agent and receive the Copilot Studio agent experience if invoked.
3. Select **Save**.
4. Go to **Channels** and select **Teams Phone Agent**.

    Note

    If you don't see this option, check that your environment is in a supported region and that your administrator didn't turn off the Teams Phone channel through the **Agent access channels** setting.
5. Select **Add channel** and wait until the confirmation message appears.
6. Select **Publish**.

    Tip

    If publishing doesn't work, you likely have a licensing issue.
7. Go to **Teams admin center** &gt; **Voice** &gt; **Templates & Resources** and select the **Agents and Queues** section. Your Copilot Studio agent should now be listed.

## Link your Copilot Studio agent to your Teams Phone Agent

Complete these steps after you publish your agent.

1. In Teams admin center, open your Teams Phone Agent.
2. Go to your call flow and select **Assign a dial key**.
3. Select **Agents and Queues** as your destination.
4. Enter a **Voice command** and **Description**.
5. Optionally, link a Tag Template.
6. Select the Copilot Studio agent you created.
7. Submit your changes.
8. Call your Teams Phone Agent to confirm that it transfers to your Copilot Studio agent.

## Use tags in Copilot Studio

After you set up your tag template in Teams admin center and attach it to your Copilot Studio agent in the menu options, configure your agent to act on the tag values.

1. Open your agent.
2. Go to **Topics** and select **Add a topic** &gt; **From blank**.
3. Add a trigger for **User says a phrase** and add the phrases that indicate the caller wants to transfer (for example, "transfer" or "escalate").

    Note

    If you don't see **User says a phrase**, make sure generative orchestration is turned off.
4. Select **+** under the trigger and select **Ask a question**.
5. Enter a question or statement such as "Choose your department."
6. For the options, add the tag names from your tag template. These options indicate where the call redirects.
7. Delete all the extra conditional branching steps that are automatically added after the question.
8. Select **+** after the question step and select **Send a message**.
9. In the text box, enter "You have chosen" and insert the variable `Var1 : choice` by selecting the **{x}** option.
10. Select **+** after the message step and select **Topic Management** &gt; **Transfer conversation**.
11. Set **Transfer type** to **Transfer to agent**.
12. In the text box, insert the variable `Var1 : choice` by selecting the **{x}** option.
13. Select **Save** and name your topic.
14. Publish your Copilot Studio agent again.

Your Copilot Studio agent can now transfer calls to the targets defined in your tag template.

## Best practices

- Because Copilot Studio agents are custom voice agents that your organization creates, thoroughly test the agent before deploying it to callers. Ensure it acts the way you expect and put the proper guardrails in place. How you build your agent significantly shapes the customer experience.
- Use **Classic orchestration** under **Settings** &gt; **Generative AI** &gt; **Orchestration** to avoid unexpected charges and reduce response latency.
- Scope your Copilot Studio agent to the specific processes it supports. Overly broad agents can produce unexpected responses.

## Related information

- [Integrate voice agents with Teams Phone Agent (Customer Conversation)](agents-experience/voice-teams-phone-agent-customer-conversation)
- [Voice overview](voice-overview)
- [Planning - Agents and Queues for Teams Phone Agent](/en-us/microsoftteams/aa-cq-plan-teams-phone-agent-agents-queues)