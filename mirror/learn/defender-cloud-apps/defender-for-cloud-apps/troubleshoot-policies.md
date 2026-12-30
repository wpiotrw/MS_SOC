---
title: Troubleshooting policies - Microsoft Defender for Cloud Apps | Microsoft Learn
description: This article describes the process for troubleshooting policy creation in Defender for Cloud Apps.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/troubleshoot-policies
platformId: 0ae393e0-91ae-ebe5-c717-0b30cabe6868
---

# Troubleshooting policies - Microsoft Defender for Cloud Apps

This article describes the process for troubleshooting policy creation in Microsoft Defender.

## Troubleshooting

The following chart has the description and resolution for errors you might see for policies.

| Error | Description | Resolution |
| --- | --- | --- |
| **The policy &lt;*name*&gt; was automatically disabled due to a configuration error** | If you get this error in Defender, it means that you need to fix the configuration of the indicated policy. When you create a Defender policy, you often make use of other objects created within Defender or the Security and Compliance Center such as IP tags or custom sensitive types. If the IP tag or custom sensitive type you used in the policy is deleted, the policy will automatically be disabled, and you'll receive this error. This message might also indicate a more general configuration error such as a filter that is too complex. | To restore the policy, edit the policy and fix every configuration error mentioned. This error usually means you need to remove any deleted objects from the policy filters and save the policy. |