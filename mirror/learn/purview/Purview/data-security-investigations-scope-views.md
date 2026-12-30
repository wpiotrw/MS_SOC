---
title: Group and view items in an investigation scope in Data Security Investigations | Microsoft Learn
description: Choose how you group and view content in Data Security Investigations investigation scopes, including specialized viewers to examine details about individual items.
canonicalUrl: https://learn.microsoft.com/en-us/purview/data-security-investigations-scope-views
platformId: 986723c7-4ac7-8712-969a-f7f9ed165245
---

# Group and view items in an investigation scope in Data Security Investigations

Data Security Investigations investigation scopes display content by using different grouping options. They include specialized viewers that you can use to examine details about individual items.

## Grouping

Use the **Group** control in the command bar of an investigation scope to view review content grouped by the following options:

- **Group by families**: All items related to a specific file are grouped together by using the same Group ID. For example, if you have a PowerPoint file in the investigation scope that includes embedded images or .zip files, these images and files are grouped with the PowerPoint file and shown as nested items with the file in the item list view. Microsoft 365 Copilot and Microsoft 365 Copilot Chat user prompts and responses are also grouped together by using the same Group ID when there are multiple prompts and responses associated with a file.
- **Group by conversations**: All email messages, Teams conversations, and Viva Engage conversations are grouped by using the same Thread ID and appear as nested items. Additionally, all associated content for these messages and conversations is also grouped together. For example, if you have an email conversation that includes several email messages, some of which include attachments and some that include embedded images, all of the email messages, attachments, and images are grouped together in the investigation scope list view under an applicable item.

## Source view

The **Source** viewer displays the richest view of a selected document. It supports hundreds of file types and is meant to display the truest to native experience possible. For Microsoft Office files, the viewer uses the web version of Office apps to display content such as document comments, Microsoft Teams chats, Excel formulas, hidden rows and columns, and PowerPoint notes.

## Plain text view

The **Plain text** viewer provides a view of the extracted text of a selected file. It ignores any embedded images and formatting but is useful if you're trying to understand the content quickly. A line counter makes it easier to reference specific portions of a document.

For image-based items, the evidence detail pane displays text extracted through Optical Character Recognition (OCR) alongside the original image. This view allows you to verify the accuracy of the text extraction and review content identified through OCR processing.

## Metadata view

The panel in the **Metadata** view displays various metadata associated with the selected document. Search for specific metadata by using the **Search metadata name** field.

## AI Summary view

Note

This viewer is only available for items returned as results when you use [Search with AI (preview)](data-security-investigations-ai#search-with-ai-preview).

The AI Summary viewer provides information about the relevance categorization for an item and provides an AI summary and explanation for the reasoning behind the categorization.