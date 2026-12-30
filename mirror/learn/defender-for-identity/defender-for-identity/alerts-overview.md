---
title: Security alerts - Identity security in Microsoft Defender | Microsoft Learn
description: This article provides a list of the security alerts issued by Microsoft Defender for Identity.
canonicalUrl: https://learn.microsoft.com/en-us/defender-for-identity/alerts-overview
platformId: 793c3823-d342-1bf3-0b44-2533e46e06f7
---

# Security alerts - Identity security in Microsoft Defender

## What are identity security alerts?

Microsoft Defender's identity security alerts provide information about suspicious activities and the actors and computers involved in each threat. Alert evidence lists contain direct links to the involved users and computers, to help make your investigations easy and direct.

Note

Defender for Identity isn't designed to serve as an auditing or logging solution that captures every single operation or activity on the servers where the sensor is installed. It only captures the data required for its detection and recommendation mechanisms.

The Identity alerts page gives you cross-domain signal enrichment and automated identity response capabilities. In [Microsoft Defender](/en-us/microsoft-365/security/defender/microsoft-365-defender), identity security alerts are correlated with signals from other security capabilities. These enhanced alerts are consistent with alert formats from [email security](/en-us/microsoft-365/security/office-365-security) and [endpoint security](/en-us/microsoft-365/security/defender-endpoint).

These identity security alerts trigger [Microsoft Defender automated investigation and response (AIR)](/en-us/microsoft-365/security/defender/m365d-autoir) capabilities, including automatically remediating alerts and the mitigation of tools and processes that can contribute to the suspicious activity.

Identity security alerts currently appear in two different layouts in the Microsoft Defender portal. While the alert views might show different information, all alerts are based on detections from Defender for Identity sensors. The differences in layout and information shown are part of an ongoing transition to a unified alerting experience in Defender.

Note

Classic and Defender-format alerts aren't tied to sensor version. A v2.x or v3.x sensor can contribute data to alerts in either format, depending on the **Detection source** shown on the alert.

During the transition to the Defender-format alert experience, some detections might appear in both the classic alert list and the Defender-format alert list with different names. Use **Detection source** to confirm which format generated the alert.

Tuning is format-specific. Exclusions configured under **Settings** &gt; **Identities** &gt; **Excluded entities** apply to Defender for Identity detection exclusions. Defender-format alerts should be tuned with [Microsoft Defender alert tuning rules](/en-us/defender-xdr/alert-tuning).

To learn more about how to understand the structure, and common components of identity security alerts, see [View and manage alerts](understanding-security-alerts).

For information about **True positive (TP)**, **Benign true positive (B-TP)**, and **False positive (FP)**, see [security alert classifications](understanding-security-alerts#classify-security-alerts).

## Alerts categories

The alerts are divided into categories based on the phases seen in a typical cyber-attack kill chain. The categories differ slightly depending on whether the alert uses the classic or Defender format. The differences are part of an ongoing transition to a unified alerting experience in Defender.

For example, there are categories for:

- Reconnaissance and discovery alerts
- Persistence and privilege escalation alerts
- Credential access alerts
- Lateral movement alerts

For detailed information about each alert see:

- [Classic identity security alerts](alerts-mdi-classic)
- [Defender-format identity security alerts](alerts-xdr)