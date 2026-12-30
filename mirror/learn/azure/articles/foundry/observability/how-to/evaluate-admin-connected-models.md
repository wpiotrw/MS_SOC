---
title: Use connected models in cloud evaluations - Microsoft Foundry | Microsoft Learn
description: Learn how to use connected models through an enterprise AI gateway as evaluators, targets, and simulators in Microsoft Foundry cloud evaluations.
canonicalUrl: https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluate-admin-connected-models
platformId: 91e6c5ea-0e7c-fdd3-716f-f9355e23b15c
---

# Use connected models in cloud evaluations - Microsoft Foundry

Connected models were previously called admin-connected models.

Connected models are models hosted behind an enterprise AI gateway, such as [Azure API Management](../../agents/how-to/ai-gateway) or a non-Azure AI model gateway, that an administrator connects to your Foundry project. You can use a connected model for cloud evaluation scenarios that accept a model deployment.

Foundry resolves the connection endpoint and authentication, including API key, managed identity, or OAuth 2.0 authentication. Your evaluation request simply references the connection and deployment and the service manages resolving the gateway endpoint resolution and authentication.

Important

Connected models require the connected deployment to expose the OpenAI **Chat Completions API**.

Note

Connected model support in cloud evaluation is in preview and might not be available in all regions.

## Prerequisites

- A [Foundry project](../../how-to/create-projects).
- **Foundry User** role on the Foundry project.
- For all evaluation role requirements, see [Set up permissions for evaluation workflows](evaluation-permissions).
- An administrator has created an Azure API Management or non-Azure AI model gateway connection on your Foundry resource and added the model under **Manage** &gt; **Resource details** &gt; **Connections**. For setup instructions, see [Bring your own model to Foundry Agent Service](../../agents/how-to/ai-gateway).
- The connection name and deployment name for a model that supports the OpenAI Chat Completions API.

## Before you run an evaluation

Before you evaluate a connected model, check that you can call it through your Foundry project. Follow the [connected-model verification steps](../../agents/how-to/ai-gateway#verify-the-deployment).

An evaluation uses the existing connection; it doesn't set up your gateway or change its upstream API route. If the call fails, check the connection's endpoint, authentication, model name, and API route before changing evaluation settings.

## Reference a connected model

Use the following format anywhere a supported evaluation scenario accepts a model deployment:

```text
<connection-name>/<deployment-name>
```

The deployment name is the model's **Name** in the connection settings, not its **Display name** in the portal. Use that name in evaluation requests. Don't replace it with the underlying model family name unless the two are the same.

The following table shows common evaluation surfaces and the field that accepts the reference:

| Scenario | Field |
| --- | --- |
| AI-assisted evaluator (judge) | `initialization_parameters.model` |
| Model target | `target.model` |
| Conversation simulation | `model_configuration.model` |

## Use a connected model as an evaluator judge model

Set `initialization_parameters.model` when you configure an AI-assisted evaluator. This example uses the connected model as the judge for the coherence evaluator:

# [Python](#tab/python)
```python
from azure.ai.projects.models import TestingCriterionAzureAIEvaluator

connected_model = "my-apim-connection/my-model-name"

testing_criteria = [
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="coherence",
        evaluator_name="builtin.coherence",
        initialization_parameters={"model": connected_model},
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{item.response}}",
        },
    ),
]
```

# [C#](#tab/csharp)
```csharp
string connectedModel = "my-apim-connection/gpt-4o";

object[] testingCriteria =
[
    new
    {
        type = "azure_ai_evaluator",
        name = "coherence",
        evaluator_name = "builtin.coherence",
        initialization_parameters = new { model = connectedModel },
        data_mapping = new
        {
            query = "{{item.query}}",
            response = "{{item.response}}"
        }
    }
];
```

# [JavaScript/TypeScript](#tab/javascript)
```typescript
const connectedModel = "my-apim-connection/gpt-4o";

const testingCriteria = [
    {
        type: "azure_ai_evaluator",
        name: "coherence",
        evaluator_name: "builtin.coherence",
        initialization_parameters: { model: connectedModel },
        data_mapping: {
            query: "{{item.query}}",
            response: "{{item.response}}",
        },
    },
];
```

---

- Reference: [`TestingCriterionAzureAIEvaluator`](/en-us/python/api/azure-ai-projects/azure.ai.projects.models.testingcriterionazureaievaluator) (Python)
- Reference: [OpenAI Evals API](https://platform.openai.com/docs/api-reference/evals) (`testing_criteria`, all languages)

### Use a reasoning judge

Some reasoning models don't accept `temperature` or `top_p`. The evaluation service uses the deployment name or connection details to recognize reasoning models and leave out these parameters.

If Foundry doesn't recognize your judge as a reasoning model, set `is_reasoning_model` to `true`. Add the flag to the evaluator's `initialization_parameters` when you create the evaluation.

The evaluator uses the flag to choose the judge's request parameters. The flag doesn't change your connection or gateway route. Don't add it to a direct Responses API request or a model target.

The following criteria configure a reasoning model as the coherence judge:

# [Python](#tab/python)
```python
from azure.ai.projects.models import TestingCriterionAzureAIEvaluator

testing_criteria = [
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="coherence",
        evaluator_name="builtin.coherence",
        initialization_parameters={
            "model": "my-apim-connection/my-reasoning-deployment",
            "is_reasoning_model": True,
        },
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{item.response}}",
        },
    ),
]
```

# [C#](#tab/csharp)
```csharp
object[] testingCriteria =
[
    new
    {
        type = "azure_ai_evaluator",
        name = "coherence",
        evaluator_name = "builtin.coherence",
        initialization_parameters = new
        {
            model = "my-apim-connection/my-reasoning-deployment",
            is_reasoning_model = true
        },
        data_mapping = new
        {
            query = "{{item.query}}",
            response = "{{item.response}}"
        }
    }
];
```

# [JavaScript/TypeScript](#tab/javascript)
```typescript
const testingCriteria = [
    {
        type: "azure_ai_evaluator",
        name: "coherence",
        evaluator_name: "builtin.coherence",
        initialization_parameters: {
            model: "my-apim-connection/my-reasoning-deployment",
            is_reasoning_model: true,
        },
        data_mapping: {
            query: "{{item.query}}",
            response: "{{item.response}}",
        },
    },
];
```

---

- Reference: [`TestingCriterionAzureAIEvaluator`](/en-us/python/api/azure-ai-projects/azure.ai.projects.models.testingcriterionazureaievaluator) (Python)
- Reference: [Create evaluation and run](cloud-evaluation-datasets#create-evaluation-and-run) (all languages)

## Use a connected model as a target

Set `target.model` to send each evaluation input to the connected model:

# [Python](#tab/python)
```python
connected_model = "my-apim-connection/my-model-name"

target = {
    "type": "azure_ai_model",
    "model": connected_model,
    "sampling_params": {
        "top_p": 1.0,
        "max_completion_tokens": 2048,
    },
}
```

# [C#](#tab/csharp)
```csharp
string connectedModel = "my-apim-connection/gpt-4o";

object target = new
{
    type = "azure_ai_model",
    model = connectedModel,
    sampling_params = new
    {
        top_p = 1.0f,
        max_completion_tokens = 2048
    }
};
```

# [JavaScript/TypeScript](#tab/javascript)
```typescript
const connectedModel = "my-apim-connection/gpt-4o";

const target = {
    type: "azure_ai_model",
    model: connectedModel,
    sampling_params: {
        top_p: 1.0,
        max_completion_tokens: 2048,
    },
};
```

---

- Reference: [OpenAI Evals API](https://platform.openai.com/docs/api-reference/evals) (`data_source.target`, all languages)

The model you use as a target might require different sampling parameters. Check your model's requirements before sending `sampling_params`.

Use this target with the [model target evaluation flow described in Run evaluations in the cloud](cloud-evaluation-targets#evaluate-a-model-target).

## Use other evaluation scenarios

Other model-based scenarios in [Run evaluations in the cloud by using the Microsoft Foundry SDK](cloud-evaluation) work similarly with connected models. Wherever the scenario accepts a supported model deployment, replace the deployment name with `<connection-name>/<deployment-name>`. For example, conversation simulation accepts this reference in `model_configuration.model`.

Keep the Foundry project endpoint unchanged, and don't add the gateway endpoint or credentials to the evaluation request. Foundry resolves those values from the connected model connection.

Note

Connected models aren't available for synthetic data generation.

## Troubleshoot connected-model evaluations

Choose the check that matches the failure:

- **A direct model call fails.** Check the connection's endpoint, API route, authentication, and model name in the [connected-model setup guide](../../agents/how-to/ai-gateway). Fix the connection before changing evaluation settings.
- **Direct calls work, but the judge rejects `temperature` or `top_p`.** Check the model reference in `initialization_parameters.model`. If the judge is a reasoning model, set `is_reasoning_model` to `true` in its `initialization_parameters`. Keep this flag in the evaluation configuration, not in requests sent directly to your gateway.
- **Direct calls work, but the model target fails.** Check `target.model`, then remove or change unsupported `sampling_params`. Don't add the judge's reasoning flag to the target.