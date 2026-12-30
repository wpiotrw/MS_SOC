---
title: Flowchart to determine when an item is retained or deleted | Microsoft Learn
description: Use a flowchart to determine the outcome when an item in Microsoft 365 has multiple retention policies or a retention label and retention policies
canonicalUrl: https://learn.microsoft.com/en-us/purview/retention-flowchart
platformId: 45a4a940-5d96-8584-d1e0-f9e9cc423a41
---

# Flowchart to determine when an item is retained or deleted

> 
> *[Microsoft Purview service description](/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description)*

Use the following flowchart to apply the [principles of retention](retention#the-principles-of-retention-or-what-takes-precedence) to an item to determine if the system will retain it or permanently delete it as a result of a retention label or retention policy.

This logic flow is used for an item when any of the following conditions apply:

- There's more than one retention policy applied
- There's a retention label and one or more retention policies
- The item isn't subject to [priority cleanup](priority-cleanup)

When an item is subject to an eDiscovery hold (or the older technologies of Litigation hold or In-Place Hold), unless it is also subject to priority cleanup, it is always retained before the decision flows for retention policies and a retention label.

If any of the terms used in this flowchart are unfamiliar to you, see [Learn about retention policies and retention labels](retention).

![Flowchart to determine when an item will be retained or permanently deleted.](media/retention-flowchart.svg)

Note

It's important to distinguish between the longest retention period for the item vs. the longest specified period in a retention policy or label. And similarly, between the shortest expiry date for the item vs. the shortest specified period in a retention policy.

For more information, see the explanation after the graphic in the [principles of retention](retention#the-principles-of-retention-or-what-takes-precedence) section.