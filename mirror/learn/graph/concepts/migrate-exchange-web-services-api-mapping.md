---
layout: Conceptual
title: Exchange Web Services (EWS) to Microsoft Graph API mappings - Microsoft Graph | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/graph/migrate-exchange-web-services-api-mapping
feedback_system: Standard
feedback_product_url: https://developer.microsoft.com/graph/support
breadcrumb_path: /graph/concepts/breadcrumb/toc.json
author: sumithra-maran
ms.author: MSGraphDocsVteam
uhfHeaderId: MSDocsHeader-MSGraph
ms.suite: microsoft-graph
ms.subservice: exchange
toc_preview: true
recommendations: false
ms.service: microsoft-graph
ms.topic: article
description: This article lists the Microsoft Graph APIs that map to Exchange Web Services (EWS) APIs.
ms.localizationpriority: medium
doc_type: conceptualPageType
ms.date: 2024-11-07T00:00:00.0000000Z
locale: en-us
document_id: f715707f-2c5d-1aef-ca38-20ffcdf8f482
document_version_independent_id: f715707f-2c5d-1aef-ca38-20ffcdf8f482
original_content_git_url: https://github.com/microsoftgraph/microsoft-graph-docs/blob/live/concepts/migrate-exchange-web-services-api-mapping.md
site_name: Docs
depot_name: MSDN.microsoft-graph-docs
page_type: conceptual
toc_rel: toc.json
feedback_help_link_type: ''
feedback_help_link_url: ''
asset_id: migrate-exchange-web-services-api-mapping
moniker_range_name: 
monikers: []
item_type: Content
source_path: concepts/migrate-exchange-web-services-api-mapping.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/5fc61396-d075-4560-aece-fdbda73d243f
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/ad9437c1-8cda-4537-ad69-b4b263652e13
platformId: db443a0f-0d5e-bb7a-9c47-9972708399e6
---

# Exchange Web Services (EWS) to Microsoft Graph API mappings - Microsoft Graph | Microsoft Learn

This article lists the Microsoft Graph APIs that map to Exchange Web Services (EWS) APIs.

## Utility APIs

| EWS API | Microsoft Graph API |
| --- | --- |
| [ConvertId](/en-us/exchange/client-developer/web-service-reference/convertid-operation) | [Translate Exchange IDs](/en-us/graph/api/user-translateexchangeids) |
| [ResolveNames](/en-us/exchange/client-developer/web-service-reference/resolvenames-operation) | [List people](/en-us/graph/api/user-list-people) |
| [GetServerTimeZones](/en-us/exchange/client-developer/web-service-reference/getservertimezones-operation) | [Get time zone choices](/en-us/graph/api/outlookuser-supportedtimezones) |
| [GetUserPhoto](/en-us/exchange/client-developer/web-service-reference/getuserphoto-operation) | [Get profile photo](/en-us/graph/api/profilephoto-get)[Update profile photo](/en-us/graph/api/profilephoto-update)[Delete profile photo](/en-us/graph/api/profilephoto-delete) |

## Mail APIs

### Messages

| EWS API | Microsoft Graph API |
| --- | --- |
| [CreateItem](/en-us/exchange/client-developer/web-service-reference/createitem-operation) | [Create message](/en-us/graph/api/user-post-messages) |
| [CopyItem](/en-us/exchange/client-developer/web-service-reference/copyitem-operation) | [Copy message](/en-us/graph/api/message-copy) |
| [DeleteItem](/en-us/exchange/client-developer/web-service-reference/deleteitem-operation) | [Delete message](/en-us/graph/api/message-delete) |
| [FindItem](/en-us/exchange/client-developer/web-service-reference/finditem-operation) | [List messages](/en-us/graph/api/user-list-messages) |
| [GetItem](/en-us/exchange/client-developer/web-service-reference/getitem-operation) | [Get message](/en-us/graph/api/message-get) |
| [MoveItem](/en-us/exchange/client-developer/web-service-reference/moveitem-operation) | [Move message](/en-us/graph/api/message-move) |
| [SendItem](/en-us/exchange/client-developer/web-service-reference/senditem-operation) | [Send message](/en-us/graph/api/message-send) or [Send mail](/en-us/graph/api/user-sendmail) |
| [UpdateItem](/en-us/exchange/client-developer/web-service-reference/updateitem-operation) | [Update message](/en-us/graph/api/message-update) |

### Folders

| EWS API | Microsoft Graph API |
| --- | --- |
| [CreateFolder](/en-us/exchange/client-developer/web-service-reference/createfolder-operation) | [Create mail folder](/en-us/graph/api/user-post-mailfolders) |
| [CopyFolder](/en-us/exchange/client-developer/web-service-reference/copyfolder-operation) | [Copy mail folder](/en-us/graph/api/mailfolder-copy) |
| [DeleteFolder](/en-us/exchange/client-developer/web-service-reference/deletefolder-operation) | [Delete mail folder](/en-us/graph/api/mailfolder-delete) |
| [GetFolder](/en-us/exchange/client-developer/web-service-reference/getfolder-operation) | [Get mail folder](/en-us/graph/api/mailfolder-get) |
| [MoveFolder](/en-us/exchange/client-developer/web-service-reference/movefolder-operation) | [Move mail folder](/en-us/graph/api/mailfolder-move) |
| [UpdateFolder](/en-us/exchange/client-developer/web-service-reference/updatefolder-operation) | [Update mail folder](/en-us/graph/api/mailfolder-update) |

### Attachments

| EWS API | Microsoft Graph API |
| --- | --- |
| [CreateAttachment](/en-us/exchange/client-developer/web-service-reference/createattachment-operation) | [Add attachment](/en-us/graph/api/message-post-attachments) |
| [GetAttachment](/en-us/exchange/client-developer/web-service-reference/getattachment-operation) | [Get attachment](/en-us/graph/api/attachment-get) |
| [DeleteAttachment](/en-us/exchange/client-developer/web-service-reference/deleteattachment-operation) | [Delete attachment](/en-us/graph/api/attachment-delete) |

### Rules

| EWS API | Microsoft Graph API |
| --- | --- |
| [GetInboxRules](/en-us/exchange/client-developer/web-service-reference/getinboxrules-operation) | [List rules](/en-us/graph/api/mailfolder-list-messagerules) |
| [UpdateInboxRules](/en-us/exchange/client-developer/web-service-reference/updateinboxrules-operation) | [Create rule](/en-us/graph/api/mailfolder-post-messagerules)[Update rule](/en-us/graph/api/messagerule-update)[Delete rule](/en-us/graph/api/messagerule-delete) |

### MailTips

| EWS API | Microsoft Graph API |
| --- | --- |
| [GetMailTips](/en-us/exchange/client-developer/web-service-reference/getmailtips-operation) | [Get MailTips](/en-us/graph/api/user-getmailtips) |

### Out of Office (OOF) settings

| EWS API | Microsoft Graph API |
| --- | --- |
| [GetUserOofSettings](/en-us/exchange/client-developer/web-service-reference/getuseroofsettings-operation) | [Get user mailbox settings](/en-us/graph/api/user-get-mailboxsettings) |
| [SetUserOofSettings](/en-us/exchange/client-developer/web-service-reference/setuseroofsettings-operation) | [Update user mailbox settings](/en-us/graph/api/user-update-mailboxsettings) |

### Notifications

Note

Microsoft Graph only requires a subscription for push notifications. If you are currently using [EWS pull notifications](/en-us/exchange/client-developer/exchange-web-services/how-to-pull-notifications-about-mailbox-events-by-using-ews-in-exchange), see [Get messages delta](/en-us/graph/api/message-delta).

| EWS API | Microsoft Graph API |
| --- | --- |
| [GetEvents](/en-us/exchange/client-developer/web-service-reference/getevents-operation) | [Get messages delta](/en-us/graph/api/message-delta) |
| [Subscribe](/en-us/exchange/client-developer/web-service-reference/subscribe-operation) (Push notifications) | [Create subscription](/en-us/graph/api/subscription-post-subscriptions) |
| [Unsubscribe](/en-us/exchange/client-developer/web-service-reference/unsubscribe-operation) (Push notifications) | [Delete subscription](/en-us/graph/api/subscription-delete) |

### Synchronization

| EWS API | Microsoft Graph API |
| --- | --- |
| [SyncFolderHierarchy](/en-us/exchange/client-developer/web-service-reference/syncfolderhierarchy-operation) | [Get mail folder delta](/en-us/graph/api/mailfolder-delta) |
| [SyncFolderItems](/en-us/exchange/client-developer/web-service-reference/syncfolderitems-operation) | [Get messages delta](/en-us/graph/api/message-delta) |

## Calendar APIs

### Availability

| EWS API | Microsoft Graph API |
| --- | --- |
| [GetUserAvailability](/en-us/exchange/client-developer/web-service-reference/getuseravailability-operation)FindAvailableMeetingTimes | [Get free/busy schedule](/en-us/graph/api/calendar-getschedule) |

### Reminders

| EWS API | Microsoft Graph API |
| --- | --- |
| [GetReminders](/en-us/exchange/client-developer/web-service-reference/getreminders-operation) | [Reminder view](/en-us/graph/api/user-reminderview) |
| [PerformReminderAction](/en-us/exchange/client-developer/web-service-reference/performreminderaction-operation) | [Dismiss reminder](/en-us/graph/api/event-dismissreminder)[Snooze reminder](/en-us/graph/api/event-snoozereminder) |

### Permissions

| EWS API | Microsoft Graph API |
| --- | --- |
| [GetReminders](/en-us/exchange/client-developer/web-service-reference/getreminders-operation) | [Reminder view](/en-us/graph/api/user-reminderview) |
| [PerformReminderAction](/en-us/exchange/client-developer/web-service-reference/performreminderaction-operation) | [Dismiss reminder](/en-us/graph/api/event-dismissreminder)[Snooze reminder](/en-us/graph/api/event-snoozereminder) |
| CreateSharingPermission,GetSharingPermission | [Calendar owner: Get sharing or delegation information and permissions](outlook-share-or-delegate-calendar#calendar-owner-get-sharing-or-delegation-information-and-permissions) |
| UpdateSharingPermission | [Get calendar information about sharees and delegates, and update individual permissions](outlook-share-or-delegate-calendar#get-calendar-information-about-sharees-and-delegates-and-update-individual-permissions) |
| DeleteSharingPermission | [Delete a sharee or delegate of a calendar](outlook-share-or-delegate-calendar#delete-a-sharee-or-delegate-of-a-calendar) |
| GetSharingPermissionInfo | [Calendar owner: Get properties of a shared or delegated calendar](outlook-share-or-delegate-calendar#get-properties-of-a-shared-or-delegated-calendar) |

### Invitations

| EWS API | Microsoft Graph API |
| --- | --- |
| ActivateSharingInvitation | [Share or delegate a calendar in Outlook](/en-us/graph/outlook-share-or-delegate-calendar) |
| GetSharingInvitation | [Sharee: Get a shared calendar or its events directly from calendar owner's mailbox](outlook-get-shared-events-calendars#sharee-get-a-shared-calendar-or-its-events-directly-from-calendar-owners-mailbox) |
| DeleteSharingInvitation | [Calendar owner: Update permissions for an existing sharee or delegate on a calendar](outlook-share-or-delegate-calendar#calendar-owner-update-permissions-for-an-existing-sharee-or-delegate-on-a-calendar) |
| CreateSharingInvitation | [Create Outlook events in a shared or delegated calendar](outlook-create-event-in-shared-delegated-calendar#step-2-adele-creates-and-sends-an-invitation-on-alex-behalf) |

### Shared Information

| EWS API | Microsoft Graph API |
| --- | --- |
| GetCalendarSharedInformation,GetConsumerCalendarSharedInformation | [List calendars](/en-us/graph/api/user-list-calendars) |

## Groups APIs

| EWS API | Microsoft Graph API |
| --- | --- |
| GetUserUnifiedGroups | [List memberof](/en-us/graph/api/user-list-memberof) |
| GetUnifiedGroupsSettings | [groupSetting](/en-us/graph/api/resources/groupsetting) |
| GetUnifiedGroupDetails | [Get group](/en-us/graph/api/group-get) |
| GetUnifiedGroupMembers | [List members](/en-us/graph/api/group-list-members) |
| GetUnifiedGroupUnseenCount | [Get group](/en-us/graph/api/group-get) |
| SetUnifiedGroupMembershipState | [Add/remove member/owner](/en-us/graph/api/resources/group) |
| FindUnifiedGroups | [List groups](/en-us/graph/api/group-list) |
| SetUnifiedGroupUserSubscribeState | [Subscribe/unsubscribeByMail](/en-us/graph/api/group-subscribebymail) |
| UpdateUnifiedGroup | [Update group](/en-us/graph/api/group-update) |
| CreateUnifiedGroup | [Create group](/en-us/graph/api/group-post-groups) |
| RemoveUnifiedGroup | [Delete group](/en-us/graph/api/group-delete) |
| SetUnifiedGroupFavoriteState | [Group addFavorite](/en-us/graph/api/group-addfavorite) |
| JoinPrivateUnifiedGroup | [Subscribe/unsubscribeByMail](/en-us/graph/api/group-subscribebymail) |
| GetDlMembersForUnifiedGroup | [List group members](/en-us/graph/api/group-list-members) |