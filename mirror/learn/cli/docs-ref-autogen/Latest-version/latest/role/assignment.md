---
layout: Reference
monikers:
- azure-cli-latest
defaultMoniker: azure-cli-latest
versioningType: Ranged
title: az role assignment | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/cli/azure/role/assignment?view=azure-cli-latest
config_moniker_range: azure-cli-latest
uid: az_role_assignment
breadcrumb_path: /cli/azure/breadcrumb/toc.json
feedback_system: OpenSource
feedback_product_url: https://github.com/Azure/azure-cli/issues/new/choose
feedback_help_link_url: https://techcommunity.microsoft.com/t5/azure/ct-p/Azure
feedback_help_link_type: ask-the-community
keywords: azure, cli, command line
author: akashdubey-ms
ms.author: akashdubey
ms.manager: akashdubey
ms.date: 2026-06-26T00:00:00.0000000Z
ms.devlang: azurecli
ms.service: azure-resource-manager
uhfHeaderId: Azure
devlang: azurecli
ms.topic: generated-reference
locale: en-us
document_id: 24dc5571-ae3d-696c-f579-ef5a019faace
document_version_independent_id: 4c84a29a-1e66-1f87-caab-4f0766208762
original_content_git_url: https://github.com/MicrosoftDocs/azure-docs-cli/blob/live/docs-ref-autogen/Latest-version/latest/role/assignment.yml
default_moniker: azure-cli-latest
site_name: Docs
depot_name: Azure.azure-cli-docs
page_type: azure-cli
page_kind: group
interactive_type: azurecli
toc_rel: ../command/toc.json
asset_id: role/assignment
moniker_range_name: 222556dbd796e16164f44898973c0b99
monikers:
- azure-cli-latest
item_type: Content
source_path: docs-ref-autogen/Latest-version/latest/role/assignment.yml
platformId: 1d373a0d-a354-4d00-9c97-110d944fdcc8
---

# az role assignment

Manage role assignments.

## Commands

| Name | Description | Type | Status |
| --- | --- | --- | --- |
| [az role assignment create](assignment#az-role-assignment-create) | Create a new role assignment for a user, group, or service principal. | Core | GA |
| [az role assignment delete](assignment#az-role-assignment-delete) | Delete role assignments. | Core | GA |
| [az role assignment list](assignment#az-role-assignment-list) | List role assignments. | Core | GA |
| [az role assignment list-changelogs](assignment#az-role-assignment-list-changelogs) | List changelogs for role assignments. | Core | GA |
| [az role assignment update](assignment#az-role-assignment-update) | Update an existing role assignment for a user, group, or service principal. | Core | GA |

## az role assignment create

Create a new role assignment for a user, group, or service principal.

```azurecli
az role assignment create --role
                          --scope
                          [--acquire-policy-token]
                          [--assignee]
                          [--assignee-object-id]
                          [--assignee-principal-type {ForeignGroup, Group, ServicePrincipal, User}]
                          [--change-reference]
                          [--condition]
                          [--condition-version]
                          [--description]
                          [--name]
```

### Examples

Create role assignment to grant the specified assignee the Reader role on an Azure virtual machine.

```azurecli
az role assignment create --assignee sp_name --role Reader --scope /subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/MyResourceGroup/providers/Microsoft.Compute/virtualMachines/MyVm
```

Create role assignment for an assignee with description and condition.

```azurecli
az role assignment create --role Owner --scope /subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/MyResourceGroup/providers/Microsoft.Storage/storageAccounts/MyStorageAccount --assignee "John.Doe@Contoso.com" --description "Role assignment foo to check on bar" --condition "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:Name] stringEquals 'foo'" --condition-version "2.0"
```

Create role assignment with your own assignment name.

```azurecli
az role assignment create --assignee-object-id 00000000-0000-0000-0000-000000000000 --assignee-principal-type ServicePrincipal --role Reader --scope /subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/MyResourceGroup --name 00000000-0000-0000-0000-000000000000
```

### Required Parameters

--role

Role name or id.

--scope

Scope at which the role assignment or definition applies to, e.g., /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333, /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333/resourceGroups/myGroup, or /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333/resourceGroups/myGroup/providers/Microsoft.Compute/virtualMachines/myVM.

### Optional Parameters

The following parameters are optional, but depending on the context, one or more might become required for the command to execute successfully.

--acquire-policy-token

Acquiring an Azure Policy token automatically for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

--assignee

Represent a user, group, or service principal. supported format: object id, user sign-in name, or service principal name.

--assignee-object-id

The assignee's object ID (also known as principal ID). Use this argument instead of '--assignee' to bypass Microsoft Graph query in case the logged-in account has no permission or the machine has no network access to query Microsoft Graph.

--assignee-principal-type

Use with --assignee-object-id to avoid errors caused by propagation latency in Microsoft Graph.

| Property | Value |
| --- | --- |
| Accepted values: | ForeignGroup, Group, ServicePrincipal, User |

--change-reference

The related change reference ID for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

--condition

Preview

Condition under which the user can be granted permission.

--condition-version

Preview

Version of the condition syntax. If --condition is specified without --condition-version, default to 2.0.

--description

Preview

Description of role assignment.

--name -n

A GUID for the role assignment. It must be unique and different for each role assignment. If omitted, a new GUID is generated.

 Global Parameters 

--debug

Increase logging verbosity to show all debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

--help -h

Show this help message and exit.

--only-show-errors

Only show errors, suppressing warnings.

| Property | Value |
| --- | --- |
| Default value: | False |

--output -o

Output format.

| Property | Value |
| --- | --- |
| Default value: | json |
| Accepted values: | json, jsonc, none, table, tsv, yaml, yamlc |

--query

JMESPath query string. See http://jmespath.org/ for more information and examples.

--subscription

Name or ID of subscription. You can configure the default subscription using `az account set -s NAME_OR_ID`.

--verbose

Increase logging verbosity. Use --debug for full debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

## az role assignment delete

Delete role assignments.

This command deletes all role assignments that satisfy the provided query condition. Before running this command, it is highly recommended to run `az role assignment list` first with the same arguments to see which role assignments will be deleted.

```azurecli
az role assignment delete [--acquire-policy-token]
                          [--assignee]
                          [--assignee-object-id]
                          [--change-reference]
                          [--ids]
                          [--include-inherited]
                          [--resource-group]
                          [--role]
                          [--scope]
                          [--yes]
```

### Examples

Delete all role assignments with "Reader" role at the subscription scope.

```azurecli
az role assignment delete --role Reader --scope /subscriptions/00000000-0000-0000-0000-000000000000
```

Delete all role assignments of an assignee at the subscription scope.

```azurecli
az role assignment delete --assignee 00000000-0000-0000-0000-000000000000 --scope /subscriptions/00000000-0000-0000-0000-000000000000
```

Delete all role assignments of an assignee (with its object ID) at the subscription scope.

```azurecli
az role assignment delete --assignee-object-id 00000000-0000-0000-0000-000000000000 --scope /subscriptions/00000000-0000-0000-0000-000000000000
```

### Optional Parameters

The following parameters are optional, but depending on the context, one or more might become required for the command to execute successfully.

--acquire-policy-token

Acquiring an Azure Policy token automatically for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

--assignee

Represent a user, group, or service principal. supported format: object id, user sign-in name, or service principal name.

--assignee-object-id

The assignee's object ID (also known as principal ID). Use this argument instead of '--assignee' to bypass Microsoft Graph query in case the logged-in account has no permission or the machine has no network access to query Microsoft Graph.

--change-reference

The related change reference ID for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

--ids

Space-separated role assignment ids.

--include-inherited

Include assignments applied on parent scopes.

| Property | Value |
| --- | --- |
| Default value: | False |

--resource-group -g

Use it only if the role or assignment was added at the level of a resource group.

--role

Role name or id.

--scope

Scope at which the role assignment or definition applies to, e.g., /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333, /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333/resourceGroups/myGroup, or /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333/resourceGroups/myGroup/providers/Microsoft.Compute/virtualMachines/myVM.

--yes -y

Currently no-op.

 Global Parameters 

--debug

Increase logging verbosity to show all debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

--help -h

Show this help message and exit.

--only-show-errors

Only show errors, suppressing warnings.

| Property | Value |
| --- | --- |
| Default value: | False |

--output -o

Output format.

| Property | Value |
| --- | --- |
| Default value: | json |
| Accepted values: | json, jsonc, none, table, tsv, yaml, yamlc |

--query

JMESPath query string. See http://jmespath.org/ for more information and examples.

--subscription

Name or ID of subscription. You can configure the default subscription using `az account set -s NAME_OR_ID`.

--verbose

Increase logging verbosity. Use --debug for full debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

## az role assignment list

List role assignments.

By default, only assignments scoped to subscription will be displayed. To view assignments scoped by resource or group, use `--all`.

```azurecli
az role assignment list [--all]
                        [--assignee]
                        [--assignee-object-id]
                        [--fill-principal-name {false, true}]
                        [--fill-role-definition-name {false, true}]
                        [--include-groups]
                        [--include-inherited]
                        [--resource-group]
                        [--role]
                        [--scope]
```

### Examples

List role assignments at the subscription scope.

```azurecli
az role assignment list --scope /subscriptions/00000000-0000-0000-0000-000000000000
```

List role assignments at the subscription scope, without filling roleDefinitionName property.

```azurecli
az role assignment list --scope /subscriptions/00000000-0000-0000-0000-000000000000 --fill-role-definition-name false
```

List role assignments with "Reader" role at the subscription scope.

```azurecli
az role assignment list --role Reader --scope /subscriptions/00000000-0000-0000-0000-000000000000
```

List role assignments of an assignee at the subscription scope.

```azurecli
az role assignment list --assignee 00000000-0000-0000-0000-000000000000 --scope /subscriptions/00000000-0000-0000-0000-000000000000
```

List role assignments of an assignee (with its object ID) at the subscription scope, without filling principalName property. This command does not query Microsoft Graph.

```azurecli
az role assignment list --assignee-object-id 00000000-0000-0000-0000-000000000000 --scope /subscriptions/00000000-0000-0000-0000-000000000000 --fill-principal-name false
```

### Optional Parameters

The following parameters are optional, but depending on the context, one or more might become required for the command to execute successfully.

--all

Show all assignments under the current subscription.

| Property | Value |
| --- | --- |
| Default value: | False |

--assignee

Represent a user, group, or service principal. supported format: object id, user sign-in name, or service principal name.

--assignee-object-id

The assignee's object ID (also known as principal ID). Use this argument instead of '--assignee' to bypass Microsoft Graph query in case the logged-in account has no permission or the machine has no network access to query Microsoft Graph.

--fill-principal-name

Query Microsoft Graph to get the assignee's userPrincipalName (for user), servicePrincipalNames (for service principal) or displayName (for group), then fill principalName property with it. If the logged-in account has no permission or the machine has no network access to query Microsoft Graph, set this flag to false to avoid warning or error.

| Property | Value |
| --- | --- |
| Default value: | True |
| Accepted values: | false, true |

--fill-role-definition-name

Fill roleDefinitionName property in addition to roleDefinitionId. This operation is expensive. If you encounter performance issue, set this flag to false.

| Property | Value |
| --- | --- |
| Default value: | True |
| Accepted values: | false, true |

--include-groups

Include extra assignments to the groups of which the user is a member (transitively).

| Property | Value |
| --- | --- |
| Default value: | False |

--include-inherited

Include assignments applied on parent scopes.

| Property | Value |
| --- | --- |
| Default value: | False |

--resource-group -g

Use it only if the role or assignment was added at the level of a resource group.

--role

Role name or id.

--scope

Scope at which the role assignment or definition applies to, e.g., /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333, /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333/resourceGroups/myGroup, or /subscriptions/0b1f6471-1bf0-4dda-aec3-111122223333/resourceGroups/myGroup/providers/Microsoft.Compute/virtualMachines/myVM.

 Global Parameters 

--debug

Increase logging verbosity to show all debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

--help -h

Show this help message and exit.

--only-show-errors

Only show errors, suppressing warnings.

| Property | Value |
| --- | --- |
| Default value: | False |

--output -o

Output format.

| Property | Value |
| --- | --- |
| Default value: | json |
| Accepted values: | json, jsonc, none, table, tsv, yaml, yamlc |

--query

JMESPath query string. See http://jmespath.org/ for more information and examples.

--subscription

Name or ID of subscription. You can configure the default subscription using `az account set -s NAME_OR_ID`.

--verbose

Increase logging verbosity. Use --debug for full debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

## az role assignment list-changelogs

List changelogs for role assignments.

```azurecli
az role assignment list-changelogs [--acquire-policy-token]
                                   [--change-reference]
                                   [--end-time]
                                   [--start-time]
```

### Optional Parameters

The following parameters are optional, but depending on the context, one or more might become required for the command to execute successfully.

--acquire-policy-token

Acquiring an Azure Policy token automatically for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

--change-reference

The related change reference ID for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

--end-time

The end time of the query in the format of %Y-%m-%dT%H:%M:%SZ, e.g. 2000-12-31T12:59:59Z. Defaults to the current time.

--start-time

The start time of the query in the format of %Y-%m-%dT%H:%M:%SZ, e.g. 2000-12-31T12:59:59Z. Defaults to 1 Hour prior to the current time.

 Global Parameters 

--debug

Increase logging verbosity to show all debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

--help -h

Show this help message and exit.

--only-show-errors

Only show errors, suppressing warnings.

| Property | Value |
| --- | --- |
| Default value: | False |

--output -o

Output format.

| Property | Value |
| --- | --- |
| Default value: | json |
| Accepted values: | json, jsonc, none, table, tsv, yaml, yamlc |

--query

JMESPath query string. See http://jmespath.org/ for more information and examples.

--subscription

Name or ID of subscription. You can configure the default subscription using `az account set -s NAME_OR_ID`.

--verbose

Increase logging verbosity. Use --debug for full debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

## az role assignment update

Update an existing role assignment for a user, group, or service principal.

```azurecli
az role assignment update --role-assignment
                          [--acquire-policy-token]
                          [--change-reference]
```

### Examples

Update a role assignment from a JSON file.

```azurecli
az role assignment update --role-assignment assignment.json
```

Update a role assignment from a JSON string. (Bash)

```azurecli
az role assignment update --role-assignment '{
    "canDelegate": null,
    "condition": "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:Name] stringEquals '"'"'foo'"'"'",
    "conditionVersion": "2.0",
    "description": "Role assignment foo to check on bar",
    "id": "/subscriptions/00000001-0000-0000-0000-000000000000/resourceGroups/rg1/providers/Microsoft.Authorization/roleAssignments/3eabdd43-375b-4dbd-8dc4-04acd15ce56b",
    "name": "3eabdd43-375b-4dbd-8dc4-04acd15ce56b",
    "principalId": "00000002-0000-0000-0000-000000000000",
    "principalType": "User",
    "resourceGroup": "rg1",
    "roleDefinitionId": "/subscriptions/00000001-0000-0000-0000-000000000000/providers/Microsoft.Authorization/roleDefinitions/acdd72a7-3385-48ef-bd42-f606fba81ae7",
    "scope": "/subscriptions/00000001-0000-0000-0000-000000000000/resourceGroups/rg1",
    "type": "Microsoft.Authorization/roleAssignments"
}'
```

### Required Parameters

--role-assignment

Description of an existing role assignment as JSON, or a path to a file containing a JSON description.

### Optional Parameters

The following parameters are optional, but depending on the context, one or more might become required for the command to execute successfully.

--acquire-policy-token

Acquiring an Azure Policy token automatically for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

--change-reference

The related change reference ID for this resource operation.

| Property | Value |
| --- | --- |
| Parameter group: | Global Policy Arguments |

 Global Parameters 

--debug

Increase logging verbosity to show all debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

--help -h

Show this help message and exit.

--only-show-errors

Only show errors, suppressing warnings.

| Property | Value |
| --- | --- |
| Default value: | False |

--output -o

Output format.

| Property | Value |
| --- | --- |
| Default value: | json |
| Accepted values: | json, jsonc, none, table, tsv, yaml, yamlc |

--query

JMESPath query string. See http://jmespath.org/ for more information and examples.

--subscription

Name or ID of subscription. You can configure the default subscription using `az account set -s NAME_OR_ID`.

--verbose

Increase logging verbosity. Use --debug for full debug logs.

| Property | Value |
| --- | --- |
| Default value: | False |

---

## Other Supported Versions

- [azure-cli-lts-2017-03-09-profile](https://learn.microsoft.com/en-us/cli/azure/role/assignment?view=azure-cli-lts-2017-03-09-profile&accept=text/markdown)
- [azure-cli-lts-2018-03-01-hybrid](https://learn.microsoft.com/en-us/cli/azure/role/assignment?view=azure-cli-lts-2018-03-01-hybrid&accept=text/markdown)
- [azure-cli-lts-2019-03-01-hybrid](https://learn.microsoft.com/en-us/cli/azure/role/assignment?view=azure-cli-lts-2019-03-01-hybrid&accept=text/markdown)
- [azure-cli-lts-2020-09-01-hybrid](https://learn.microsoft.com/en-us/cli/azure/role/assignment?view=azure-cli-lts-2020-09-01-hybrid&accept=text/markdown)
- [azure-cli-lts](https://learn.microsoft.com/en-us/cli/azure/role/assignment?view=azure-cli-lts&accept=text/markdown)
- [azure-cli-preview](https://learn.microsoft.com/en-us/cli/azure/role/assignment?view=azure-cli-preview&accept=text/markdown)
