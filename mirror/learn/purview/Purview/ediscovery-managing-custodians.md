---
title: Work with custodians in eDiscovery (Premium) | Microsoft Learn
description: Learn how to use the custodian management tool in eDiscovery (Premium) to manage data for a legal case.
canonicalUrl: https://learn.microsoft.com/en-us/purview/ediscovery-managing-custodians
platformId: 762c2e24-591d-bb6a-f2d4-c0e66124327c
---

# Work with custodians in eDiscovery (Premium)

Caution

Microsoft retired all classic eDiscovery experiences on August 31, 2025. This retirement includes classic [Content Search](ediscovery-content-search-overview), classic [eDiscovery (Standard)](ediscovery-standard-get-started), and classic [eDiscovery (Premium)](ediscovery-overview).

The guidance in this article only applies to organizations hosted in Microsoft 365 operated by 21Vianet (China). If your organization isn't hosted by 21Vianet, use the guidance for the [new eDiscovery experience](edisc) in the [Microsoft Purview portal](https://purview.microsoft.com).

When an organization responds to a legal investigation, the workflow around identifying, preserving, and collecting potentially relevant content is based on the people in the organization who are the custodians of relevant data. In eDiscovery, these individuals are called *data custodians* (or just *custodians*) and are defined as "persons having administrative control of a document or electronic file." For example, the custodian of an email message could be the owner of the mailbox that contains the relevant message.

Additionally, there might be content located in mailboxes and sites that aren't associated with a custodian but that's relevant to the case. Content locations where case custodians don't have administrative control but might be owners of relevant data, are known as *non-custodial data sources*.

In an eDiscovery (Premium) case, legal teams can add individuals in their organization as custodians, and identify and preserve custodial data sources such as Exchange mailboxes, OneDrive accounts, and SharePoint and Teams sites. They can also identify and preserve non-custodial data sources. By using the built-in custodian and data source management tool in eDiscovery (Premium), organizations can secure electronically stored information from inadvertent (or intentional) deletion. This tool lets you eliminate the time-consuming and error-prone process of manually having to perform the legal hold processes.

For more information about working with custodians, see the following articles:

- [Add custodians to a case](ediscovery-add-custodians-to-case)
- [Bulk-add custodians to a case](ediscovery-bulk-add-custodians)
- [Manage custodians in a case](ediscovery-manage-new-custodians)
- [View custodian activity](ediscovery-view-custodian-activity)
- [Add non-custodial data sources to a case](ediscovery-non-custodial-data-sources)