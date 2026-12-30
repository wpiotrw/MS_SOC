---
title: tenantGovernancePolicyTemplate resource type - Microsoft Graph v1.0 | Microsoft Learn
description: Represents a policy template that defines the configuration for governance relationships.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/tenantgovernanceservices-tenantgovernancepolicytemplate?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 828ed964-ed8b-517b-993c-011749adff7e
---

# tenantGovernancePolicyTemplate resource type - Microsoft Graph v1.0

Namespace: microsoft.graph

Represents a policy template that defines the configuration for governance relationships, including delegated administration role assignments and multi-tenant applications to provision. Policy templates are used when creating [governanceRequest](tenantgovernanceservices-governancerequest) objects and are stored as [snapshots](tenantgovernanceservices-relationshippolicy) in established [governanceRelationship](tenantgovernanceservices-governancerelationship) objects.

The system provides a default policy template with the ID `default`. This template serves as a reusable configuration that is applied when governance relationships are automatically created for add-on tenants. The default template cannot be deleted.

## Methods

| Method | Return type | Description |
| --- | --- | --- |
| [List](../tenantgovernanceservices-list-governancepolicytemplates) | [microsoft.graph.tenantGovernancePolicyTemplate](tenantgovernanceservices-tenantgovernancepolicytemplate) collection | Get a list of the [tenantGovernancePolicyTemplate](tenantgovernanceservices-tenantgovernancepolicytemplate) objects and their properties. |
| [Create](../tenantgovernanceservices-post-governancepolicytemplates) | [microsoft.graph.tenantGovernancePolicyTemplate](tenantgovernanceservices-tenantgovernancepolicytemplate) | Create a new governance policy template. |
| [Get](../tenantgovernanceservices-governancepolicytemplate-get) | [microsoft.graph.tenantGovernancePolicyTemplate](tenantgovernanceservices-tenantgovernancepolicytemplate) | Read the properties of a [tenantGovernancePolicyTemplate](tenantgovernanceservices-tenantgovernancepolicytemplate) object, including the system-provided default template. |
| [Update](../tenantgovernanceservices-governancepolicytemplate-update) | [microsoft.graph.tenantGovernancePolicyTemplate](tenantgovernanceservices-tenantgovernancepolicytemplate) | Update the properties of a governance policy template, including the system-provided default template. |
| [Delete](../tenantgovernanceservices-delete-governancepolicytemplates) | None | Delete a governance policy template. |

## Properties

| Property | Type | Description |
| --- | --- | --- |
| createdDateTime | DateTimeOffset | The date and time when the template was created. The timestamp type represents date and time information using ISO 8601 format and is always in UTC. Supports `$filter` (`lt`, `le`, `gt`, `ge`, `eq`, `ne`) and `$orderBy`. |
| delegatedAdministrationRoleAssignments | [microsoft.graph.delegatedAdministrationRoleAssignment](tenantgovernanceservices-delegatedadministrationroleassignment) collection | A collection of delegated administration role assignments to be applied in the governed tenant when the governance relationship is established. |
| description | String | A description of the policy template. Supports `$filter` (`eq`, `ne`) and `$orderBy`. |
| displayName | String | The display name of the policy template. Supports `$filter` (`eq`, `ne`) and `$orderBy`. |
| governedTenantCanTerminate | Boolean | Not implemented. |
| id | String | The unique identifier for the policy template. Is `default` for the default template. Supports `$filter` (`eq`, `ne`) and `$orderBy`. |
| lastModifiedDateTime | DateTimeOffset | The date and time when the template was last modified. The timestamp type represents date and time information using ISO 8601 format and is always in UTC. Supports `$filter` (`lt`, `le`, `gt`, `ge`, `eq`, `ne`) and `$orderBy`. |
| multiTenantApplicationsToProvision | [microsoft.graph.multiTenantApplicationsToProvision](tenantgovernanceservices-multitenantapplicationstoprovision) collection | A collection of multi-tenant applications to be provisioned in the governed tenant when the governance relationship is established. |
| version | String | The version of the policy template. Version count increased by 1 when updated. Supports `$filter` (`lt`, `le`, `gt`, `ge`, `eq`, `ne`) and `$orderBy`. |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.tenantGovernancePolicyTemplate",
  "id": "String (identifier)",
  "displayName": "String",
  "description": "String",
  "governedTenantCanTerminate": "Boolean",
  "createdDateTime": "String (timestamp)",
  "lastModifiedDateTime": "String (timestamp)",
  "version": "String",
  "multiTenantApplicationsToProvision": [
    {
      "@odata.type": "microsoft.graph.multiTenantApplicationsToProvision"
    }
  ],
  "delegatedAdministrationRoleAssignments": [
    {
      "@odata.type": "microsoft.graph.delegatedAdministrationRoleAssignment"
    }
  ]
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/tenantgovernanceservices-tenantgovernancepolicytemplate?view=graph-rest-beta&accept=text/markdown)
