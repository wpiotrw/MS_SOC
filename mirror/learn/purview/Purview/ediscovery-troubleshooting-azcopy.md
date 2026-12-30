---
title: Troubleshoot AzCopy in eDiscovery (Premium) | Microsoft Learn
description: Troubleshoot errors for Azure AzCopy when loading non-Office 365 data for error remediation in eDiscovery (Premium).
canonicalUrl: https://learn.microsoft.com/en-us/purview/ediscovery-troubleshooting-azcopy
platformId: ca943ddb-7675-4178-8986-37b237d90083
---

# Troubleshoot AzCopy in eDiscovery (Premium)

Caution

Microsoft retired all classic eDiscovery experiences on August 31, 2025. This retirement includes classic [Content Search](ediscovery-content-search-overview), classic [eDiscovery (Standard)](ediscovery-standard-get-started), and classic [eDiscovery (Premium)](ediscovery-overview).

The guidance in this article only applies to organizations hosted in Microsoft 365 operated by 21Vianet (China). If your organization isn't hosted by 21Vianet, use the guidance for the [new eDiscovery experience](edisc) in the [Microsoft Purview portal](https://purview.microsoft.com).

When loading non-Microsoft 365 data or documents for error remediation in Microsoft Purview eDiscovery (Premium), the user interface supplies an Azure AzCopy command that contains parameters with the location of where the files that you want to upload are stored and the Azure storage location that the files will be uploaded to. To upload your documents, you copy this command and then run it in a Command Prompt on your local computer.

Usually the command that's provided works when you run it. However, there may be cases when the command that's displayed won't run successfully. Here's a few possible reasons.

## The supported version of AzCopy isn't installed on the local computer

You should use the latest version of AzCopy to load non-Microsoft 365 data in eDiscovery (Premium). To install the latest version, see [Get started with AzCopy](/en-us/azure/storage/common/storage-use-azcopy-v10).

## AzCopy isn't installed on the local computer or it's not installed in the default location

If AzCopy isn't installed or it's installed in a location other than the default install location (which is `%ProgramFiles(x86)%`), you may receive the following error when you run the AzCopy command:

> 
> The system cannot find the path specified.

If AzCopy isn't installed on the local computer, see [Get started with AzCopy](/en-us/azure/storage/common/storage-use-azcopy-v10). Be sure to install it in the default location.

If AzCopy is installed, but it's installed in a location different than the default location, you can copy the command, paste it to a text file, and then change the path to the location where AzCopy is installed. For example, if Azcopy is located in `%ProgramFiles%`, then you can change the first part of the command from `%ProgramFiles(x86)%\Microsoft SDKs\Azure\AzCopy.exe` to `%ProgramFiles%\Microsoft SDKs\Azure\AzCopy`. After you make this change, copy it from the text file, and then run it a Command Prompt.

Tip

If AzCopy is installed in a location other then the default install location, consider uninstalling it and then re-installing it in the default location. This will help prevent this issue in the future.