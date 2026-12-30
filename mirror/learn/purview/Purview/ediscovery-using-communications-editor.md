---
title: Use the communications editor | Microsoft Learn
description: Use the Communications Editor to change text and merge field variables when formatting your content.
canonicalUrl: https://learn.microsoft.com/en-us/purview/ediscovery-using-communications-editor
platformId: 7d660537-2059-7ca9-2a8a-b49cce9c607f
---

# Use the communications editor

Caution

Microsoft retired all classic eDiscovery experiences on August 31, 2025. This retirement includes classic [Content Search](ediscovery-content-search-overview), classic [eDiscovery (Standard)](ediscovery-standard-get-started), and classic [eDiscovery (Premium)](ediscovery-overview).

The guidance in this article only applies to organizations hosted in Microsoft 365 operated by 21Vianet (China). If your organization isn't hosted by 21Vianet, use the guidance for the [new eDiscovery experience](edisc) in the [Microsoft Purview portal](https://purview.microsoft.com).

As you define the content of your portal content, legal hold notifications, and related reminders/escalations, you can use the Communications Editor to format and dynamically customize your content.

## Rich text editor

The Communications Editor allows user to customize the text using the editor options. For example, users can change font types, create bulleted lists, highlight content, and more.

## Merge field variables

You can use email merge variables from the Communications Editor to embed customized custodian attributes into a communication's body text. When sent to the custodian, the merge field will be populated with the corresponding field. For example, when sent to custodian John Smith, the merge field [Custodian Name] would be translated with the corresponding name.

You can use email merge fields by selecting the **Merge field** icons on the top of the rich-text editor control. The placeholder will be added based off the location of the users' cursor.

### List of merge field variables

| Field name | Field details |
| --- | --- |
| Display Name | The custodian's first and last name. |
| Acknowledgment Link | A customized link to record each custodian's acknowledgment. |
| Portal Link | A customized link for the custodian's Microsoft Purview portal. |
| Issuing Officer | The email address of the specified issuing officer. |
| Issuing Date | The date that the notice was issued (UTC). |
|  |  |