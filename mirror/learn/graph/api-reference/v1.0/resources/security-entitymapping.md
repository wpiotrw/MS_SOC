---
title: entityMapping resource type - Microsoft Graph v1.0 | Microsoft Learn
description: Represent an abstract base type for mappings that translate detection query columns into alert entities.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/security-entitymapping?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: 8c93c0f0-699c-1676-6686-179f4c924974
---

# entityMapping resource type - Microsoft Graph v1.0

Namespace: microsoft.graph.security

This type is abstract and can't be instantiated directly. It's the base type for the following entity mapping types:

- [accountEntityMapping](security-accountentitymapping)
- [amazonResourceEntityMapping](security-amazonresourceentitymapping)
- [azureResourceEntityMapping](security-azureresourceentitymapping)
- [cloudApplicationEntityMapping](security-cloudapplicationentitymapping)
- [dnsEntityMapping](security-dnsentitymapping)
- [fileEntityMapping](security-fileentitymapping)
- [googleCloudResourceEntityMapping](security-googlecloudresourceentitymapping)
- [hostEntityMapping](security-hostentitymapping)
- [ipEntityMapping](security-ipentitymapping)
- [mailboxEntityMapping](security-mailboxentitymapping)
- [mailClusterEntityMapping](security-mailclusterentitymapping)
- [mailMessageEntityMapping](security-mailmessageentitymapping)
- [oAuthApplicationEntityMapping](security-oauthapplicationentitymapping)
- [processEntityMapping](security-processentitymapping)
- [registryValueEntityMapping](security-registryvalueentitymapping)
- [securityGroupEntityMapping](security-securitygroupentitymapping)
- [urlEntityMapping](security-urlentitymapping)

## Properties

None.

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.security.entityMapping"
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/security-entitymapping?view=graph-rest-beta&accept=text/markdown)
