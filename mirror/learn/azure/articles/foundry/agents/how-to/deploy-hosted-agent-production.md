---
title: Promote hosted agents to production with the Azure Developer CLI - Microsoft Foundry | Microsoft Learn
description: Promote Microsoft Foundry hosted agents across development, test, and production, then test a new version in production before you switch the endpoint to it with azd.
canonicalUrl: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/deploy-hosted-agent-production
platformId: f906c012-609c-5b53-2f2f-d970adca37c0
---

# Promote hosted agents to production with the Azure Developer CLI - Microsoft Foundry

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

Release your Microsoft Foundry hosted agent through development, test, and production environments with the Azure Developer CLI (`azd`). After validating a release in test, deploy it to production, test the new version while the previous version keeps serving the endpoint, and then switch the endpoint to the new version. If you find a problem, switch the endpoint back to the previous version.

This article builds on [Set up CI/CD for hosted agents](set-up-ci-cd-cli). It extends your existing pipeline with source-code deployment across environments and a controlled production rollout. The Bash commands work in GitHub Actions jobs and Azure DevOps pipeline stages.

Use `azd` to manage deployment and endpoint updates. Without it, you need to manage the Azure resources and deployment operations yourself through the portal, SDKs, or REST APIs.

## Promote releases across environments

Extend your single-environment CI/CD setup to promote releases from development to test, then to production. Use the same source revision in each environment. Bind each environment to a separate existing Foundry project. Environment names alone don't isolate Azure resources.

Note

Package and deploy the source code separately for each environment instead of sharing one build artifact. Promote the tested source revision and dependency files. An unchanged deployment can reuse an existing agent version.

### Configure each environment

Keep your existing source-code agent configuration in `azure.yaml`. Use `${FOUNDRY_PROJECT_ENDPOINT}` for the project service's `endpoint`, and environment-variable references for model deployment and connection names. See [Azure YAML configuration](../concepts/azure-yaml-reference).

1. From the directory containing `azure.yaml`, create any missing environments. Skip environments you already configured, and use each target project's subscription and region:

    ```bash
    azd env new development --subscription "<dev-subscription-id>" \
      --location "<dev-region>" --no-prompt
    azd env new test --subscription "<test-subscription-id>" \
      --location "<test-region>" --no-prompt
    azd env new production --subscription "<prod-subscription-id>" \
      --location "<prod-region>" --no-prompt
    ```

    Reference: [azd env new](/en-us/azure/developer/azure-developer-cli/reference#azd-env-new).
2. Run this block for `development`, `test`, and `production`, replacing the values for each target. Keep any additional model, connection, and runtime settings specific to that environment:

    ```bash
    TARGET_ENV="test"
    
    azd env set AZURE_TENANT_ID "<tenant-id>" -e "$TARGET_ENV"
    azd env set AZURE_RESOURCE_GROUP "<resource-group>" -e "$TARGET_ENV"
    azd env set AZURE_AI_PROJECT_ID "<project-resource-id>" -e "$TARGET_ENV"
    azd env set FOUNDRY_PROJECT_ENDPOINT "<project-endpoint>" -e "$TARGET_ENV"
    azd env set AZURE_AI_MODEL_DEPLOYMENT_NAME "<model-name>" -e "$TARGET_ENV"
    ```

    Reference: [azd env set](/en-us/azure/developer/azure-developer-cli/reference#azd-env-set).

    Use the full project ARM resource ID and its matching endpoint. Each project needs its own dependencies and deployment permissions; switching environments doesn't copy these resources or permissions.

### Deploy and test the release

Use the following sequence in either CI/CD provider. Replace `my-agent` with your service name; these examples use the Responses protocol.

1. Deploy and test in `development`:

    ```bash
    TARGET_ENV="development"
    azd deploy my-agent -e "$TARGET_ENV" --no-prompt
    azd ai agent show my-agent -e "$TARGET_ENV" --output json --no-prompt
    azd ai agent invoke my-agent "<feature-test-prompt>" \
      -e "$TARGET_ENV" --protocol responses \
      --new-session --new-conversation --no-prompt
    ```

    Reference: [azd deploy](/en-us/azure/developer/azure-developer-cli/reference#azd-deploy), [Invoke a hosted agent](invoke-hosted-agent).

    Confirm that the agent returns the expected result, and record the source commit.
2. Check out the same commit in the test job or stage. Repeat the commands with `TARGET_ENV="test"`, then run your regression and integration tests. If code or dependencies change, repeat both environments' checks.
3. After approval, use the same commit in the production job or stage. Follow Roll out a production version before deploying to keep the stable version serving traffic.

### Apply the stages in your pipeline

Extend your existing pipeline with the sequence above:

- **GitHub Actions:** Use dependent jobs for development, test, and production. Scope variables and secrets to each GitHub environment, and configure [environment protection rules](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) for production approval.
- **Azure DevOps:** Use dependent stages with deployment jobs targeting development, test, and production environments. Scope variables and service connections to the appropriate stage, and configure [approvals and checks](/en-us/azure/devops/pipelines/process/approvals) on the production environment.

For either provider, configure the selected `azd` environment on each runner or build agent; local `.azure` settings aren't transferred automatically. Serialize production deployments and route changes, and require approval before you switch the endpoint to the candidate.

## Roll out a production version

An agent endpoint serves one version at a time: its version selector routes 100% of traffic to that version. Splitting traffic between versions isn't supported. An endpoint update with two version selection rules, or with a rule below 100%, fails with HTTP `400`. To release a new version, keep the stable version serving the endpoint, test the candidate directly with `--version`, and then switch the endpoint to the candidate through `agentEndpoint.versionSelector` and `azd ai agent endpoint update`.

Use an isolated production checkout for the following routing edits. Keep the source revision approved in test unchanged, and retain the production routing configuration with your release records. Don't apply production version numbers to development or test.

### Keep the stable version serving traffic

Before deploying the candidate, identify the current production routing configuration:

```bash
azd ai agent endpoint show my-agent -e production --output json --no-prompt
```

Reference: [Agent CLI commands](https://github.com/Azure/azure-dev/tree/main/cli/azd/extensions/azure.ai.agents).

Record the stable version and the existing endpoint settings. The following examples use stable version `1` and candidate version `2`. Replace them with the actual versions in your production project, not the version numbers from test.

1. Add or update this block under `services.my-agent` in the production checkout's `azure.yaml`. Keep the rest of the service configuration, including any endpoint protocols and authorization settings:

    ```yaml
    agentEndpoint:
      versionSelector:
        versionSelectionRules:
          - type: FixedRatio
            agentVersion: "1"
            trafficPercentage: 100
    ```
2. Apply the stable route and read it back:

    ```bash
    azd ai agent endpoint update my-agent -e production --no-prompt
    azd ai agent endpoint show my-agent -e production --output json --no-prompt
    ```

    Confirm that `version_selection_rules` assigns 100% to the stable version. Do this before deploying new code, and keep this block in place during deployment.

### Deploy the candidate

Deploy the approved source revision while keeping the stable route configured:

```bash
azd deploy my-agent -e production --no-prompt
azd ai agent show my-agent -e production --output json --no-prompt
azd ai agent endpoint show my-agent -e production --output json --no-prompt
```

Confirm that the candidate is active, record its production version number, and verify that the endpoint still points to the stable version. The following examples assume the new version is `2`.

### Test the candidate version

Use `--version` to select the candidate and start a fresh session and conversation for the test. Send a read-only prompt that exercises the new feature:

```bash
azd ai agent invoke my-agent "<candidate-feature-test-prompt>" \
  -e production --protocol responses --version 2 \
  --new-session --new-conversation --no-prompt
```

Inspect the response and confirm the new behavior against your expected result. To run end-to-end checks from your application's test client, [create a session that starts on the candidate](manage-hosted-sessions#create-a-session-explicitly-advanced) and send the test requests with that session ID. The session stays on the candidate only while its compute is running. After the session goes idle and its compute is deprovisioned, the next request resumes it on the version that the endpoint resolves, which is the stable version. Don't leave a gap between test requests that's longer than the idle timeout (15 minutes by default), or create a new session for each test run. Requests to the production agent endpoint that don't use such a session are served by the stable version. Review errors, latency, and response quality before you approve the switch.

For an agent that uses the Invocations protocol, supply a payload that matches its handler:

```bash
azd ai agent invoke my-agent --input-file candidate-test.json \
  -e production --protocol invocations --version 2 --new-session --no-prompt
```

Create `candidate-test.json` from a known, read-only request for your agent and check the returned result. The `--version` flag selects the version for the session; it doesn't change which version the endpoint serves.

### Switch to the candidate or return to the stable version

After testing succeeds, switch the endpoint to the candidate by replacing the selection rule:

```yaml
agentEndpoint:
  versionSelector:
    versionSelectionRules:
      - type: FixedRatio
        agentVersion: "2"
        trafficPercentage: 100
```

Apply and verify the switch. Endpoint updates change routing without creating another agent version:

```bash
azd ai agent endpoint update my-agent -e production --no-prompt
azd ai agent endpoint show my-agent -e production --output json --no-prompt
```

If a check fails after the switch, replace the rule with the stable version at 100%:

```yaml
agentEndpoint:
  versionSelector:
    versionSelectionRules:
      - type: FixedRatio
        agentVersion: "1"
        trafficPercentage: 100
```

Run the same endpoint update and show commands to apply and verify the return to the stable version. This operation doesn't rebuild code or create another version. Retain the working stable version until the release is accepted.

Save the final routing configuration with the production release settings. Use it as the starting point for the next deployment, so a later pipeline run doesn't reapply an outdated route.