---
title: Work with communications in eDiscovery (Premium) | Microsoft Learn
description: eDiscovery (Premium) makes it easy to manage the legal hold notification workflow around notifying custodians in legal investigations.
canonicalUrl: https://learn.microsoft.com/en-us/purview/ediscovery-managing-custodian-communications
platformId: ee10ca7d-00f9-d87e-3e79-3efdc43c06f4
---

# Work with communications in eDiscovery (Premium)

Caution

Microsoft retired all classic eDiscovery experiences on August 31, 2025. This retirement includes classic [Content Search](ediscovery-content-search-overview), classic [eDiscovery (Standard)](ediscovery-standard-get-started), and classic [eDiscovery (Premium)](ediscovery-overview).

The guidance in this article only applies to organizations hosted in Microsoft 365 operated by 21Vianet (China). If your organization isn't hosted by 21Vianet, use the guidance for the [new eDiscovery experience](edisc) in the [Microsoft Purview portal](https://purview.microsoft.com).

Microsoft Purview eDiscovery (Premium) allows legal departments to simplify their processes around tracking and distributing legal hold notifications. The custodian communications tool enables legal departments to manage and automate the entire legal hold process, from initial notifications, to reminders, and to escalations, all in one location.

## What is a legal hold notification?

A legal hold (also known as a *litigation hold*) notice is a notification sent from an organization’s legal department to employees, contingent staff, or custodians of data that may be relevant to a legal investigation. These notifications instruct custodians to preserve electronically stored information and any content that may be relevant to an active or impending legal matter. Legal teams must know that each custodian has received, read, understood, and has agreed to comply with the given instructions.

## The legal hold notification process

An organization has a duty to preserve relevant information when it learns about an impending litigation or regulatory investigation. To comply with the preservation requirements of an investigation, the organization should immediately inform potential custodians about their duty to preserve relevant information.

With eDiscovery (Premium), legal teams can create and customize their legal hold notification workflow. The custodian communications tool lets legal teams configure the following notices and workflows:

1. **Issuance notice:** A legal hold notice is issued (or initiated) by a notification from the legal department to custodians who may have relevant information about the case matter. This notice instructs the custodians to preserve any information that may be needed for discovery.
2. **Re-Issuance notice:** During a case, custodians may be required to preserve more content (or less content) than was previously requested. For this scenario, you can update the existing hold notice and reissue it to custodians.
3. **Release notice:** Once a matter is resolved and the custodian is no longer subject to a preservation requirement, the custodian can be released from the case. Additionally, you can notify the custodian that they’re no longer required to preserve content, and provide instructions about how to resume their normal work activity and their data.
4. **Reminders and escalations:** In some instances, just issuing a notice isn't enough to satisfy legal discovery requirements. With each notification, legal teams can schedule a set of reminder and escalation workflows to automatically follow up with unresponsive custodians.

    - **Reminders:** After a legal hold notice has been issued or reissued to a set of custodians, an organization can set up reminders to alert unresponsive custodians.
    - **Escalations:** In some cases, if a custodian remains unresponsive even after a set of reminders over a period of time, the legal team can set up an escalation workflow to notify unresponsive custodians and their manager.

For more information about managing the custodian communication process, see the following:

- [Create a legal hold notice](ediscovery-create-hold-notification)
- [Use the communications editor](ediscovery-using-communications-editor)
- [Manage hold notifications](ediscovery-manage-hold-notifications)
- [Acknowledge a hold notification](ediscovery-acknowledge-hold-notification)