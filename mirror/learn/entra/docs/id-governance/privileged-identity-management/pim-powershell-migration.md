---
title: PIM PowerShell for Azure resources migration guidance - Microsoft Entra ID Governance | Microsoft Learn
description: The following documentation provides guidance for Privileged Identity Management (PIM) PowerShell migration.
canonicalUrl: https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-powershell-migration
platformId: a7e769be-8fb4-1f7d-e5d5-93f3102afcac
---

# PIM PowerShell for Azure resources migration guidance - Microsoft Entra ID Governance

## Overview

The following table provides guidance on using the new PowerShell cmdlets in the newer Azure PowerShell module.

## New cmdlets in the Azure PowerShell module

| Old AzureADPreview cmd | New Az cmd equivalent | Description |
| --- | --- | --- |
| Get-AzureADMSPrivilegedResource | [Get-AzResource](/en-us/powershell/module/az.resources/get-azresource) | Get resources |
| Get-AzureADMSPrivilegedRoleDefinition | [Get-AzRoleDefinition](/en-us/powershell/module/az.resources/get-azroledefinition) | Get role definitions |
| Get-AzureADMSPrivilegedRoleSetting | [Get-AzRoleManagementPolicy](/en-us/powershell/module/az.resources/get-azrolemanagementpolicy) | Get the specified role management policy for a resource scope |
| Set-AzureADMSPrivilegedRoleSetting | [Update-AzRoleManagementPolicy](/en-us/powershell/module/az.resources/update-azrolemanagementpolicy) | Update a rule defined for a role management policy |
| Open-AzureADMSPrivilegedRoleAssignmentRequest | [New-AzRoleAssignmentScheduleRequest](/en-us/powershell/module/az.resources/new-azroleassignmentschedulerequest) | Used for Assignment RequestsCreate role assignment schedule request |
| Open-AzureADMSPrivilegedRoleAssignmentRequest | [New-AzRoleEligibilityScheduleRequest](/en-us/powershell/module/az.resources/new-azroleeligibilityschedulerequest) | Used for Eligibility RequestsCreate role eligibility schedule request |