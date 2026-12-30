---
title: Zero Trust with Microsoft Defender - Identity security in Microsoft Defender | Microsoft Learn
description: Learn how identity security in Microsoft Defender supports your Zero Trust strategy.
canonicalUrl: https://learn.microsoft.com/en-us/defender-for-identity/zero-trust
platformId: 193431c9-8f36-6591-5cf5-4e68acfc2fde
---

# Zero Trust with Microsoft Defender - Identity security in Microsoft Defender

[Zero Trust](/en-us/security/zero-trust/zero-trust-overview) is a security strategy for designing and implementing the following sets of security principles:

| Verify explicitly | Use least privilege access | Assume breach |
| --- | --- | --- |
| Always authenticate and authorize based on all available data points. | Limit user access with Just-In-Time and Just-Enough-Access (JIT/JEA), risk-based adaptive policies, and data protection. | Minimize blast radius and segment access. Verify end-to-end encryption and use analytics to get visibility, drive threat detection, and improve defenses. |

Identity security in Microsoft Defender is a primary component of a Zero Trust strategy. Defender uses Active Directory signals to detect sudden account changes like privilege escalation or high-risk lateral movement, and reports on easily exploited identity issues like unconstrained Kerberos delegation, for correction by the security team.

## Monitoring for Zero Trust

When monitoring for Zero Trust, review and mitigate open identity security alerts together with your other security operations. You might also want to use [advanced hunting queries in Microsoft Defender](/en-us/microsoft-365/security/defender/advanced-hunting-overview) to look for threats in identities, devices, and cloud apps.

Tip

Ingest your alerts into [Microsoft Sentinel with Microsoft Defender](/en-us/azure/sentinel/microsoft-365-defender-sentinel-integration), a cloud-native, security information event management (SIEM) and security orchestration automated response (SOAR) solution to provide your Security Operations Center (SOC) with a single pane of glass for monitoring security events in your enterprise.