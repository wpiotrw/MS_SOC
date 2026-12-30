---
title: contentManagementRepository resource type - Microsoft Graph beta | Microsoft Learn
description: Represents a connected source-control repository that delivers security content as code in the caller's tenant.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/security-contentmanagement-contentmanagementrepository?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: ca37a3e8-3e9c-b9ea-031c-3ef838ef88a4
---

# contentManagementRepository resource type - Microsoft Graph beta

Namespace: microsoft.graph.security.contentManagement

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

Represents a connected source-control repository that delivers security content as code in the caller's tenant.

Inherits from [microsoft.graph.entity](entity).

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [List repositories](../contentmanagementroot-list-repositories) | [microsoft.graph.security.contentManagement.contentManagementRepository](security-contentmanagement-contentmanagementrepository) collection | List connected repositories. |
| [Get contentManagementRepository](../security-contentmanagement-contentmanagementrepository-get) | [microsoft.graph.security.contentManagement.contentManagementRepository](security-contentmanagement-contentmanagementrepository) | Get one connection by its identifier. |
| [contentManagementRepository: connect](../security-contentmanagement-contentmanagementrepository-connect) | [microsoft.graph.security.contentManagement.contentManagementRepository](security-contentmanagement-contentmanagementrepository) | Connect a source-control repository. |
| [contentManagementRepository: discoverAvailableRepositories](../security-contentmanagement-contentmanagementrepository-discoveravailablerepositories) | [microsoft.graph.security.contentManagement.discoveredRepository](security-contentmanagement-discoveredrepository) collection | Discover up to 200 accessible candidate repositories. |
| [contentManagementRepository: modify](../security-contentmanagement-contentmanagementrepository-modify) | [microsoft.graph.security.contentManagement.contentManagementRepository](security-contentmanagement-contentmanagementrepository) | Modify a connected repository. |
| [contentManagementRepository: disconnect](../security-contentmanagement-contentmanagementrepository-disconnect) | [microsoft.graph.security.contentManagement.repositoryDisconnectResult](security-contentmanagement-repositorydisconnectresult) | Disconnect and report any cleanup warning. |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| contentTypes | [microsoft.graph.security.contentManagement.repositoryContentType](enums-security-contentmanagement#repositorycontenttype-values) collection | Content kinds this repository is configured to deploy. The possible values are: `customDetection`, `unknownFutureValue`, `defenderWorkbook`, `defenderAutomationRule`, `defenderAutomationPlaybook`, `defenderAutomationIntegration`. Use the `Prefer: include-unknown-enum-members` request header to get the following value or values in this evolvable enum: `defenderWorkbook`, `defenderAutomationRule`, `defenderAutomationPlaybook`, `defenderAutomationIntegration`. |
| deploymentIdentity | [microsoft.graph.security.contentManagement.deploymentIdentity](security-contentmanagement-deploymentidentity) | Bring-your-own deployment identity used for deployment. Optional; when omitted the platform-managed identity path is used. Provide a service principal or a managed identity. Immutable after connecting. |
| deploymentScope | [microsoft.graph.security.contentManagement.deploymentScope](security-contentmanagement-deploymentscope) | Optional Azure deployment scope, immutable after connecting the repository. |
| description | String | Optional description of the connection. |
| displayName | String | Human-readable name of the connection. Supports `$filter` (`eq`, `ne`) and `$orderby`. |
| id | String | A unique identifier for this resource. Inherited from [entity](entity). Supports `$filter` (`eq`, `ne`). |
| lastDeploymentInfo | [microsoft.graph.security.contentManagement.repositoryDeploymentInfo](security-contentmanagement-repositorydeploymentinfo) | Status of the most recent deployment from this repository. Read-only. |
| pullRequest | [microsoft.graph.security.contentManagement.repositoryPullRequest](security-contentmanagement-repositorypullrequest) | The setup pull request opened for this connection, when applicable. Read-only. |
| repoType | [microsoft.graph.security.contentManagement.repositoryType](enums-security-contentmanagement#repositorytype-values) | Source-control provider for this repository. Immutable after connecting. Supports `$filter` (`eq`, `ne`). The possible values are: `gitHub`, `azureDevOps`, `unknownFutureValue`. |
| servicePrincipal | [microsoft.graph.security.contentManagement.repositoryServicePrincipal](security-contentmanagement-repositoryserviceprincipal) | Service principal / managed identity used by the connection. Read-only. |
| sourceLocation | [microsoft.graph.security.contentManagement.repositorySettings](security-contentmanagement-repositorysettings) | Location of the source repository (URL and branch). |
| systemData | [microsoft.graph.security.contentManagement.systemData](security-contentmanagement-systemdata) | Creation and last modification provenance. Read-only. |
| workloadIdentityFederation | [microsoft.graph.security.contentManagement.repositoryWorkloadIdentityFederation](security-contentmanagement-repositoryworkloadidentityfederation) | Workload identity federation details for the connection, when configured. Read-only. |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.security.contentManagement.contentManagementRepository",
  "id": "String (identifier)",
  "displayName": "String",
  "description": "String",
  "repoType": "String",
  "contentTypes": [
    "String"
  ],
  "sourceLocation": {
    "@odata.type": "microsoft.graph.security.contentManagement.repositorySettings"
  },
  "deploymentScope": {
    "@odata.type": "microsoft.graph.security.contentManagement.deploymentScope"
  },
  "deploymentIdentity": {
    "@odata.type": "microsoft.graph.security.contentManagement.deploymentIdentity"
  },
  "servicePrincipal": {
    "@odata.type": "microsoft.graph.security.contentManagement.repositoryServicePrincipal"
  },
  "workloadIdentityFederation": {
    "@odata.type": "microsoft.graph.security.contentManagement.repositoryWorkloadIdentityFederation"
  },
  "lastDeploymentInfo": {
    "@odata.type": "microsoft.graph.security.contentManagement.repositoryDeploymentInfo"
  },
  "pullRequest": {
    "@odata.type": "microsoft.graph.security.contentManagement.repositoryPullRequest"
  },
  "systemData": {
    "@odata.type": "microsoft.graph.security.contentManagement.systemData"
  }
}
```