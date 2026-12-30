---
title: How Microsoft Defender protects your SailPoint Identity Security Cloud accounts - Identity security in Microsoft Defender | Microsoft Learn
description: Learn how Microsoft Defender for Identity protect your SailPoint Identity Security Cloud and what the integration enables.
canonicalUrl: https://learn.microsoft.com/en-us/defender-for-identity/sail-point-overview
platformId: fe57c712-4e4f-3c85-06e2-ab3268ddbf4a
---

# How Microsoft Defender protects your SailPoint Identity Security Cloud accounts - Identity security in Microsoft Defender

Microsoft Defender helps protect your on-premises Active Directory and Microsoft Entra ID environments from advanced threats. Connecting SailPoint Identity Security Cloud with Microsoft Defender gives you the ability to detect, investigate, and respond to identity-based threats in both cloud and on-premises infrastructures.

## What you can do after connecting SailPoint Identity Security Cloud to Microsoft Defender for Identity

After you connect SailPoint Identity Security Cloud, Microsoft Defender for Identity provides the following capabilities:

| Capability | Description |
| --- | --- |
| View SailPoint accounts in the identity inventory | - Adds SailPoint Identity Security Cloud accounts into the identity inventory and correlates them with identities from on-premises, Active Directory and Microsoft Entra ID. |
| Improve SailPoint security posture | Evaluates SailPoint Identity Security Cloud accounts for security risks such as stale privileged accounts and excessive privileged role assignments, and generates posture recommendations. Example recommendations include:  - Change password for SailPoint Identity Security Cloud privileged user accounts- Remove stale SailPoint Identity Security Cloud privileged accounts - Limit the number of SailPoint Identity Security Cloud accounts with system admin role - High number of SailPoint Identity Security Cloud accounts with a privileged role assigned  - Assign multifactor authentication for SailPoint privileged user accounts |
| Use advanced hunting to investigate SailPoint identities and their related activities | The [IdentityInfo](/en-us/defender-xdr/advanced-hunting-identityinfo-table) and the [IdentityEvents](/en-us/defender-xdr/advanced-hunting-identityevents-table) advanced hunting tables include inventory and event data from SailPoint Identity Security Cloud for investigation. |
| Take remediation actions | If an identity is determined to be at risk, the following remediation actions can be taken from within the Microsoft Defender portal: - Disable user in SailPoint Identity Security Cloud  - Enable user in SailPoint Identity Security Cloud |