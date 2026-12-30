---
title: lifecyclePolicySubjectCompliance resource type - Microsoft Graph v1.0 | Microsoft Learn
description: Represents the policy-specific compliance state for a subject.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/identitygovernance-lifecyclepolicysubjectcompliance?view=graph-rest-1.0
monikers:
- graph-rest-1.0
platformId: a2799f30-7e8b-3e6c-00c1-34260f2b16ed
---

# lifecyclePolicySubjectCompliance resource type - Microsoft Graph v1.0

Namespace: microsoft.graph.identityGovernance

Represents the policy-specific compliance state for a subject. Returned in the **compliance** property of a [lifecyclePolicySubjectReport](identitygovernance-lifecyclepolicysubjectreport).

## Methods

None.

## Properties

| Property | Type | Description |
| --- | --- | --- |
| evaluatedDateTime | DateTimeOffset | The date and time when the subject's compliance was evaluated. |
| status | microsoft.graph.identityGovernance.lifecyclePolicyComplianceStatus | The subject's compliance status. The possible values are: `notEvaluated`, `compliant`, `nonCompliant`, `unknownFutureValue`, `warning`. Use the `Prefer: include-unknown-enum-members` request header to get the `warning` value in this evolvable enum. |

## Relationships

None.

## JSON representation

The following JSON representation shows the resource type.

```json
{
  "@odata.type": "#microsoft.graph.identityGovernance.lifecyclePolicySubjectCompliance",
  "evaluatedDateTime": "String (timestamp)",
  "status": "String"
}
```

---

## Other Supported Versions

- [graph-rest-beta](https://learn.microsoft.com/en-us/graph/api/resources/identitygovernance-lifecyclepolicysubjectcompliance?view=graph-rest-beta&accept=text/markdown)
