---
title: Integrate Microsoft Defender for Cloud Apps with external security solutions - Microsoft Defender for Cloud Apps | Microsoft Learn
description: Integrate Microsoft Defender for Cloud Apps with third-party threat intelligence feeds, MDM/MTD solutions, and UEBA solutions to enrich investigations and apply device-aware session controls.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/additional-integrations
platformId: e28aedf9-f196-e954-8997-b2eaa5be6b10
---

# Integrate Microsoft Defender for Cloud Apps with external security solutions - Microsoft Defender for Cloud Apps

You can integrate the SaaS security capabilities in Microsoft Defender with your other security investments to leverage and enhance an integrated protection ecosystem. For example, you can integrate with external mobile device management solutions, UEBA solutions, and external threat intelligence feeds.

Defender's platform allows you to integrate with a wide variety of external security solutions, including:

- **Threat Intelligence (TI) feeds (Bring Your Own TI)** You can use the Defender for Cloud Apps [IP address range API](api-data-enrichment) to add new risky IP address ranges identified by third-party TI solutions. Once defined, IP address ranges allow you to tag, categorize, and customize how logs and alerts are displayed and investigated.
- **Mobile Device Management (MDM) / Mobile Threat Defense (MTD) solutions** Defender provides real-time, granular session controls. A critical factor in the assessment and protection of sessions is the device used by the user, which helps build a comprehensive identity. A device's management status can be identified either directly through the device management status in [Microsoft Entra ID](/en-us/azure/active-directory/conditional-access/overview), [Microsoft Intune](/en-us/mem/intune/protect/mobile-threat-defense), or more generically through the analysis of client certificates that allow integration with a variety of third-party MDM and MTD solutions.

    Defender can leverage signals from external MDM and MTD solutions to apply session controls based on a [device's management status](session-policy-aad).
- **UEBA solutions** You can use multiple UEBA solutions to cater for different workloads and scenarios, where each UEBA solution relies on multiple data sources to identify suspicious and anomalous user behavior. Additionally, external UEBA solutions can be integrated with Microsoft's security ecosystem through Microsoft Entra ID Protection.

    Once an external UEBA solution is integrated with Microsoft Entra ID Protection, policies can be used to identify risky users, apply adaptive controls, and automatically remediate dangerous users by setting the user's risk level to high. Once a user is set to high, the relevant policy actions are enforced, such as resetting a user's password, requiring MFA authentication, or forcing a user to use a managed device.

    Defender allows security teams to automatically or manually confirm a user as compromised to ensure fast remediation of compromised users.

    For more information, see [How does Microsoft Entra ID use my risk feedback](/en-us/azure/active-directory/identity-protection/howto-identity-protection-risk-feedback#how-does-azure-ad-use-my-risk-feedback).

## Get support

If you run into any problems, we're here to help. To get assistance or support for your product issue, please [open a support ticket](/en-us/defender-xdr/contact-defender-support).