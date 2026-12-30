---
title: Use the Microsoft Graph security automation playbooks API (preview) - Microsoft Graph beta | Microsoft Learn
description: Manage generated security playbooks and run them against alerts or cases.
canonicalUrl: https://learn.microsoft.com/en-us/graph/api/resources/security-automation-playbooks-overview?view=graph-rest-beta
monikers:
- graph-rest-beta
platformId: 85b18637-cfa6-b642-a5fd-98ffd45026dc
---

# Use the Microsoft Graph security automation playbooks API (preview) - Microsoft Graph beta

Namespace: microsoft.graph.security.automation

Important

APIs under the `/beta` version in Microsoft Graph are subject to change. Use of these APIs in production applications is not supported. To determine whether an API is available in v1.0, use the **Version** selector.

This API supports only generated security playbooks. It doesn't support Azure Logic Apps playbooks.

Run a triage playbook for a high-severity alert, or create a reusable playbook for a standard case investigation. A [playbook](security-automation-playbook) stores the script and the kind of security resource it accepts. An [execution](security-automation-playbookexecution) tracks one run of that script against a specific alert or case.

To run a playbook now, choose a specific alert or case. To start a playbook automatically when an event matches your conditions, use a security automation rule.

## Run a triage playbook for an alert

Use [List playbooks](../security-automationroot-list-playbooks) to find your triage playbook with `input` set to `alert`. Put its `id` in the request URL and the ID of the alert you want to triage in `target.resourceId`. The request identifies the alert, not a severity condition.

To start an execution, use `AutomationPlaybooks.ReadWriteExecutions.All`, the least-privileged permission for this operation. If your app also manages playbooks, it can use `AutomationPlaybooks.ReadWrite.All` to start and read executions. Both permissions support application and delegated access. With delegated access, the signed-in user must also meet the Microsoft Defender unified RBAC requirements described in [Execute playbook](../security-automation-playbook-post-executions).

```http
POST https://graph.microsoft.com/beta/security/automation/playbooks/{playbookId}/executions
Content-Type: application/json

{
  "target": {
    "resourceType": "alert",
    "resourceId": "{alertId}"
  }
}
```

`202 Accepted` means the request was accepted, not that the playbook succeeded. Send a `GET` request to the URL in the `Location` response header, which has the following form:

```http
GET https://graph.microsoft.com/beta/security/automation/playbooks/{playbookId}/executions/{playbookExecutionId}
```

In the response, `running` means the playbook is still running; `succeeded` means it finished successfully.

To see execution metadata, add `$select=status,result` to the GET request. The `result` property is `null` if it isn't available yet and doesn't contain the script output. See [Execute playbook](../security-automation-playbook-post-executions) and [Get playbookExecution](../security-automation-playbookexecution-get) for the full requests and responses.

## Create a reusable playbook for incident cases

Set `input` to `incidentCase` when you create the playbook. You can't change the input type later. This example uses a minimal script to show how to save a case playbook; replace it with your investigation logic before using it.

```http
POST https://graph.microsoft.com/beta/security/automation/playbooks
Content-Type: application/json

{
  "displayName": "Start a standard case investigation",
  "input": "incidentCase",
  "script": "from main import PlaybookInfrastructure\n\nclass Playbook(PlaybookInfrastructure):\n    def execute_playbook(self, inputEntity) -> None:\n        print(\"Case investigation example\")",
  "status": "active"
}
```

`201 Created` means Microsoft Graph saved the playbook and returned its ID. It doesn't mean the script ran or a case changed. See [Create a playbook](../security-automationroot-post-playbooks) for the full response.

When you're ready to [start an execution](../security-automation-playbook-post-executions), use the saved playbook ID in the execution request URL. You set the playbook's `input` to `incidentCase` when you saved it; to run it against a specific case, set `target.resourceType` to `case`:

```json
{
  "target": { "resourceType": "case", "resourceId": "{caseId}" }
}
```

## Manage playbooks

- [List playbooks](../security-automationroot-list-playbooks) to find a playbook by its metadata. [Get a playbook](../security-automation-playbook-get) by ID to read its script, test script, or documentation.
- [Create or update a playbook](../security-automation-playbook-update) to make a small edit, such as a rename, or create a playbook with an ID you choose.
- [Delete a playbook](../security-automation-playbook-delete) to prevent new executions.

## Scope and limitations

Deleting a playbook doesn't change the URL of a previously created execution that is still retained. You can get that execution by ID while it's retained.