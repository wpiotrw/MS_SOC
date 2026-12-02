---
layout: Conceptual
title: Azure DevOps Roadmap | Microsoft Learn
canonicalUrl: https://learn.microsoft.com/en-us/azure/devops/release-notes/features-timeline
feedback_system: Standard
ms.subservice: azure-devops-release-notes
uhfHeaderId: MSDocsHeader-AzureDevOps
ms.topic: article
breadcrumb_path: breadcrumb/toc.json
author: gloridelmorales
ms.author: glmorale
ms.manager: rajr
ms.service: azure-devops
ms.version: ALM
MSHAttr.msprod: ms.prod:devops
ms.prodfamily: ALM
ms.date: 2026-11-06T00:00:00.0000000Z
description: Azure DevOps feature roadmap
locale: en-us
document_id: e61b1168-7210-3d5f-78d6-27f4c0e41e2f
document_version_independent_id: 43c8e2b3-76fb-cfcc-024b-fe54348245c8
original_content_git_url: https://github.com/MicrosoftDocs/azure-devops-docs-pr/blob/live/release-notes/features-timeline.md
site_name: Docs
depot_name: MSDN.azure-devops-release-notes
page_type: conceptual
toc_rel: toc.json
pdf_url_template: https://learn.microsoft.com/pdfstore/en-us/MSDN.azure-devops-release-notes/{branchName}{pdfName}
feedback_product_url: ''
feedback_help_link_type: ''
feedback_help_link_url: ''
asset_id: features-timeline
moniker_range_name: 
monikers: []
item_type: Content
source_path: release-notes/features-timeline.md
cmProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/5bd2b3fa-c186-4b92-a3c8-09f22a249d37
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/46e3c7c4-fe77-4a6e-b40a-44c569819fa5
- https://authoring-docs-microsoft.poolparty.biz/devrel/9bdc1705-9b40-49d6-8377-caa0b71fda66
spProducts:
- https://authoring-docs-microsoft.poolparty.biz/devrel/7eba7926-b7b2-4a7a-bf89-e6ac53b3e7f6
- https://microsoft-devrel.poolparty.biz/DevRelOfferingOntology/d0c6fab8-2d7d-4bb0-bf40-589e08d7c132
- https://authoring-docs-microsoft.poolparty.biz/devrel/686ed158-d915-41e9-9760-efa46ba88f6d
platformId: 74bf63d8-6062-86eb-9f33-59fb41378b21
---

# Azure DevOps Roadmap | Microsoft Learn

| [What's New](https://aka.ms/azuredevops/releasenotes) | [Developer Community](https://developercommunity.visualstudio.com/spaces/21/index.html) | [DevOps Blog](https://devblogs.microsoft.com/devops/) | [Documentation](/en-us/azure/devops/?view=azure-devops&amp;preserve-view=true) |

## Product roadmap

This feature list is a peek into our roadmap. It identifies some of the significant features we're currently working on and a rough timeframe for when you can expect to see them. It isn't comprehensive but is intended to provide some visibility into key investments. At the top you'll find a list of our large multi-quarter initiatives and the features that they break down into. Further down you'll find the full list of significant features we have planned.

Each feature is linked to an article where you can learn more about a particular item. These features and dates are the current plans and are subject to change. The Timeframe columns reflect when we expect the feature to be available.

## Initiatives

### Copilot code reviews for Azure DevOps

Copilot Code Reviews for Azure DevOps brings AI-assisted pull request reviews to Azure Repos. During review, Copilot analyzes pull request changes and posts comments with potential issues and suggested improvements so teams can identify problems earlier and strengthen code quality before merge. The experience is designed for organizations that continue to build on Azure Repos.

To learn more, see [Copilot code reviews for Azure Repos](https://devblogs.microsoft.com/devops/copilot-code-reviews-for-azure-repos-public-preview/).

| Feature | Quarter |
| --- | --- |
| [Copilot Code Reviews for Azure Repos (public preview)](https://devblogs.microsoft.com/devops/copilot-code-reviews-for-azure-repos-public-preview/) | ![Done](roadmap/2023/media/checkmark.png) 2026 Q3 |
| [Automatically resolve comments when applying suggestions](/en-us/azure/devops/release-notes/2026/sprint-281-update#resolve-comments-when-applying-suggestions) | ![Done](roadmap/2023/media/checkmark.png)2026 Q4 |
| [Copilot Code Review configuration changes in the audit log](/en-us/azure/devops/release-notes/2026/sprint-281-update#audit-log-events-for-copilot-code-review) | ![Done](roadmap/2023/media/checkmark.png)2026 Q4 |
| [Organization controls for enabling Copilot code reviews in projects](/en-us/azure/devops/release-notes/roadmap/2027/repos/copilot-code-review-project-controls) | 2027 Q1 |
| [Exclude files and folders from Copilot code reviews](/en-us/azure/devops/release-notes/roadmap/2027/repos/copilot-code-review-file-exclusions) | 2027 Q1 |
| [Allow Copilot to approve pull requests](/en-us/azure/devops/release-notes/roadmap/2027/repos/copilot-pull-request-approval) | 2027 Q1 |

### GitHub Advanced Security for Azure DevOps

GitHub Advanced Security for Azure DevOps (GHAzDO) brings additional security features to Azure DevOps under an additional license. Any project collection administrator can now enable Advanced Security for their organization, projects and repos from the Project Settings or Organization Settings.

The main capabilities of GitHub Advanced Security for Azure DevOps are:

- *Secret Scanning:* Detect and remediate plaintext secrets in your git repositories. If push protection is enabled, it also detects and blocks secrets before they are pushed to your repositories.
- *Code Scanning:* Search for potential security vulnerabilities and coding errors in your code using CodeQL or a third-party tool.
- *Dependency Scanning:* Detect and alert when your code depends on a package that is insecure and receive straightforward remediation guidance.

You can learn more about how to configure GitHub Advanced Security for Azure DevOps in our [documentation](/en-us/azure/devops/repos/security/configure-github-advanced-security-features).

Upcoming capabilities we expect to deliver include:

| Feature | Quarter |
| --- | --- |
| [Malware alerts for dependency scanning](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/malware-alerts) | ![Done](roadmap/2023/media/checkmark.png)2026 Q3 |
| [Dependency scanning ecosystem improvements](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/dependency-scanning-ecosystem-improvements) | ![Done](roadmap/2023/media/checkmark.png)2026 Q3 |
| [Copilot Autofix for dependency scanning alerts (public preview)](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/autofix-dependency-scanning) | 2026 Q4 |
| [Copilot Autofix for code scanning alerts (public preview)](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/copilot-autofix) | 2026 Q4 |
| [CodeQL default setup runs on pull request trigger](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/codeql-default) | 2026 Q4 |
| [Support for custom pool selection for Copilot Autofix](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/custom-pool-selection) | 2026 Q4 |
| [Batch alert selection for Copilot Autofix](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/batch-alert) | 2026 Q4 |
| Copilot Autofix for Code Security alerts (GA) | 2026 Q4 |
| [Code-to-cloud integration with Defender for Cloud](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/code-to-cloud) | Future |
| [AI security detections for non-CodeQL supported languages](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/security-detections) | Future |

### Minimizing the risks associated with credential theft

Azure DevOps supports many different authentication mechanisms, including basic authentication, personal access tokens (PATs), SSH, and Microsoft Entra ID (formerly Azure Active Directory) access tokens. These mechanisms aren't created equally from a security perspective, especially when it comes to the potential for credential theft. For example, unintended leakage of credentials like PATs can let malicious actors into Azure DevOps organizations where they can gain access to critical assets like source code, pivot toward supply chain attacks, or even pivot toward compromising production infrastructure. To minimize the risks of credential theft, we'll focus our efforts in the upcoming quarters in the following areas:

- Enable administrators to improve authentication security through control plane policies.
- Reducing the need for PATs and other stealable secrets by adding support for more secure alternatives.
- Deepening Azure DevOps' integration with Microsoft Entra ID to better support its various security features.
- Avoiding the need to store production secrets in Azure Pipelines service connections.

| Feature | Quarter |
| --- | --- |
| [Workload identity federation Azure DevOps issuer retirement](/en-us/azure/devops/release-notes/roadmap/wif-azdo-issuer-retirement) | 2027 Q2 |
| [Continuous access evaluation](/en-us/azure/devops/release-notes/roadmap/2025/continuous-access-evaluation) | Future |
| [Using device bound Entra tokens in Azure DevOps](/en-us/azure/devops/release-notes/roadmap/2025/proof-of-possession) | Future |
| [Workload identity federation Azure DevOps issuer retirement for multi-tenant applications](/en-us/azure/devops/release-notes/roadmap/wif-azdo-issuer-retirement-mta) | Future |

### Migrate to Managed DevOps Pools

Managed DevOps Pools is an evolution of Azure DevOps Virtual Machine Scale Set agent pools. It provides better pool scalability and reliability, simplifies pool management, and allows you to use the VM images from Microsoft-hosted agents on custom Azure VMs. You can read more about Managed DevOps Pools [here](https://aka.ms/mdp-docs). Features to support new scenarios will be added to Managed DevOps Pools and not Virtual Machine Scale Set pools. Managed DevOps Pools is generally available, so you can migrate your Virtual Machine Scale Set pools to Managed DevOps Pools and use them for production workflows, wherever possible.

You'll find the detailed roadmap [here](/en-us/azure/devops/managed-devops-pools/features-timeline?view=azure-devops&amp;preserve-view=true).

### YAML and release pipelines feature parity

For the past several years, all our pipelines investments have been in the area of YAML pipelines. Furthermore, all our security improvements have been for YAML pipelines. For example, with YAML pipelines, the control over [protected resources](/en-us/azure/devops/pipelines/security/resources) (e.g., repositories, service connections, etc.) is in the hands of the resource owners as opposed to pipeline authors. The [job access tokens](/en-us/azure/devops/pipelines/process/access-tokens#scoped-build-identities) that are used in YAML pipelines are scoped to specific repositories that are specified in the YAML file. These are just two examples of security features that are available for YAML pipelines. For these reasons, we recommend using YAML pipelines over classic. Adoption of YAML over classic has been significant for builds (CI). However, many customers have continued to use classic release management pipelines over YAML for releases (CD). The primary reason for this is the lack of parity in various CD features between the two solutions. Over the past year, we addressed several gaps in this area, notably in **Checks**. Checks are the primary mechanism in YAML pipelines to gate promotion of a build from one stage to another. We'll continue to address gaps in other areas over the next year. Our focus will be on user experiences, traceability, and environments.

| Feature | Quarter |
| --- | --- |
| [Stage-level traceability](/en-us/azure/devops/release-notes/roadmap/2024/stage-traceability) | 2027 Q1 |
| [On-demand out of order execution of stages](/en-us/azure/devops/release-notes/roadmap/2025/on-demand-execution) | 2027 Q1 |
| [Service connections in checks](/en-us/azure/devops/release-notes/roadmap/2022/service-connections-in-checks) | Future |
| [Checks extensibility](/en-us/azure/devops/release-notes/roadmap/2022/checks-extensibility) | Future |

## All features

## Azure DevOps Services

| Timeframe | Feature | Area |
| --- | --- | --- |
| **2026 Q4** | [MCP Server, elicitation support for organization and project selection](/en-us/azure/devops/release-notes/roadmap/2026/azure-devops-mcp-server-elicitation) | General |
| [Copilot Autofix for dependency scanning alerts (public preview)](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/autofix-dependency-scanning) | GitHub Advanced Security for Azure DevOps |
| [Copilot Autofix for code scanning alerts (public preview)](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/copilot-autofix) | GitHub Advanced Security for Azure DevOps |
| [CodeQL default setup runs on pull request trigger](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/codeql-default) | GitHub Advanced Security for Azure DevOps |
| [Support for custom pool selection for Copilot Autofix](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/custom-pool-selection) | GitHub Advanced Security for Azure DevOps |
| [Batch alert selection for Copilot Autofix](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/batch-alert) | GitHub Advanced Security for Azure DevOps |
| Copilot Autofix for Code Security alerts (GA) | GitHub Advanced Security for Azure DevOps |
| [Download multiple attachments from work item](/en-us/azure/devops/release-notes/roadmap/2026/boards/bulk-attachment-actions) | Boards |
| [Choose where to add new work items](/en-us/azure/devops/release-notes/roadmap/2026/boards/new-work-item-placement) | Boards |
| [Exclude work items with tag filters](/en-us/azure/devops/release-notes/roadmap/2026/boards/exclusion-filtering) | Boards |
| [Improvements to Copilot Code Review (Public Preview)](/en-us/azure/devops/release-notes/roadmap/2026/repos/copilot-code-reviews-azure-repos) | Repos |
| [Pull request commenter filtering](/en-us/azure/devops/release-notes/roadmap/2026/repos/pull-request-commenter-filtering) | Repos |
| [GitHub-hosted agent sizes](/en-us/azure/devops/release-notes/roadmap/large-agents) | Pipelines |
| [Control access to GitHub repositories](/en-us/azure/devops/release-notes/roadmap/control-access-to-github-repos) | Pipelines |
| [Stage-level traceability](/en-us/azure/devops/release-notes/roadmap/2024/stage-traceability) | Pipelines |
| [Support for JavaScript (Playwright) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-playwright) | Test Plans |
| [Replace existing Wiki editor with Monaco Editor](/en-us/azure/devops/release-notes/roadmap/2026/wiki-monaco-editor) | Wiki |
| **2027 Q1** | [Work item Import/Export to Microsoft Excel](/en-us/azure/devops/release-notes/roadmap/2026/boards/import-export-excel) | Boards |
| [Organization controls for enabling Copilot code reviews in projects](/en-us/azure/devops/release-notes/roadmap/2027/repos/copilot-code-review-project-controls) | Repos |
| [Exclude files and folders from Copilot code reviews](/en-us/azure/devops/release-notes/roadmap/2027/repos/copilot-code-review-file-exclusions) | Repos |
| [Allow Copilot to approve pull requests](/en-us/azure/devops/release-notes/roadmap/2027/repos/copilot-pull-request-approval) | Repos |
| **Future** | [Auditing GA](/en-us/azure/devops/release-notes/roadmap/auditing-ga) | General |
| [Move your organization to a different geography (geo move)](/en-us/azure/devops/release-notes/roadmap/geo-move) | General |
| [Policies to disable authentication methods](/en-us/azure/devops/release-notes/roadmap/disable-alternate-auth-policy) | General |
| [PR search](/en-us/azure/devops/release-notes/roadmap/2024/pr-search) | General |
| [AI security detections for non-CodeQL supported languages](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/security-detections) | GitHub Advanced Security for Azure DevOps |
| [Code-to-cloud integration with Defender for Cloud](/en-us/azure/devops/release-notes/roadmap/2026/ghazdo/code-to-cloud) | GitHub Advanced Security for Azure DevOps |
| [Report YAML stage status in deployment control on work items](/en-us/azure/devops/release-notes/roadmap/2024/boards-yaml-stage-status-on-work-item) | Boards |
| [Ability to run tasks on next available Node version, if targetedversion is not available](/en-us/azure/devops/release-notes/roadmap/2022/pick-next-runner) | Pipelines |
| [In the Box tasks support Node.js 24](/en-us/azure/devops/release-notes/roadmap/2026/in-the-box-tasks) | Pipelines |
| [Retire Node 6, 10 and 16 from the Agent](/en-us/azure/devops/release-notes/roadmap/2026/retire-node-6) | Pipelines |
| [Improve the Reliability and Performance of the Azure Test Plans' Browser Extensions](/en-us/azure/devops/release-notes/roadmap/2026/testplans/TFE-Improved-Reliability) | Test Plans |
| [Seamless build pipeline integration for Test Case Run](/en-us/azure/devops/release-notes/roadmap/2025/testplans/seamless-build-pipelines) | Test Plans |
| [Support for Java (Playwright) in Azure Test Plan](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-java-playwright) | Test Plans |
| [Support for Python (UnitTest & Robot) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-unittest-robot) | Test Plans |
| [Support for PHP (PHPUnit & Pest) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-phpunit-pest) | Test Plans |
| [Customizable flaky test detection logic](/en-us/azure/devops/release-notes/roadmap/2025/testplans/customizable-flaky-test) | Test Plans |
| [Package promote task in Azure Pipelines](/en-us/azure/devops/release-notes/roadmap/package-promote-task) | Artifacts |
| [Deprecate old Azure Artifacts tasks in Azure Pipelines and default to new, auth-only tasks](/en-us/azure/devops/release-notes/roadmap/deprecate-old-azure-artifacts) | Artifacts |

## Azure DevOps Server

| Timeframe | Feature | Area |
| --- | --- | --- |
 **Future** | [Policies to disable authentication methods](/en-us/azure/devops/release-notes/roadmap/disable-alternate-auth-policy) | General || [Substring search](/en-us/azure/devops/release-notes/roadmap/2023/substring-search) | General |
| [Commits search](/en-us/azure/devops/release-notes/roadmap/2023/commits-search) | General |
| [PR search](/en-us/azure/devops/release-notes/roadmap/2024/pr-search) | General |
| [New Boards Hub](/en-us/azure/devops/release-notes/2024/sprint-237-update#new-boards-hub-on-by-default) | Boards |
| [Markdown editor for work item multi-line fields](/en-us/azure/devops/release-notes/roadmap/2023/work-item-support-for-markdown) | Boards |
| [Stop shipping Node 6 and Node 10 runners with the agent](/en-us/azure/devops/release-notes/roadmap/2022/remove-node-6) | Pipelines |
| [Support Pipelines App with GitHub Enterprise](/en-us/azure/devops/release-notes/roadmap/support-pipelines-app) | Pipelines |
| [Service connections in checks](/en-us/azure/devops/release-notes/roadmap/2022/service-connections-in-checks) | Pipelines |
| [Checks extensibility](/en-us/azure/devops/release-notes/roadmap/2022/checks-extensibility) | Pipelines |
| [Package promote task in Azure Pipelines](/en-us/azure/devops/release-notes/roadmap/package-promote-task) | Artifacts |
| [Deprecate old Azure Artifacts tasks in Azure Pipelines and default to new, auth-only tasks](/en-us/azure/devops/release-notes/roadmap/deprecate-old-azure-artifacts) | Artifacts |
| [Dashboard Global Parameter](/en-us/azure/devops/release-notes/roadmap/2024/dashboard-global-parameter) | Reporting |
| [Dashboard Template](/en-us/azure/devops/release-notes/roadmap/2024/dashboard-template) | Reporting |
| [Seamless build pipeline integration for Test Case Run](/en-us/azure/devops/release-notes/roadmap/2025/testplans/seamless-build-pipelines) | Test Plans |
| [Advanced Test Case result history](/en-us/azure/devops/release-notes/roadmap/2025/testplans/advanced-test-result) | Test Plans |
| [Latest Test Outcome in Requirements](/en-us/azure/devops/release-notes/roadmap/2025/testplans/recent-test-result) | Test Plans |
| [Direct link from Test Plan work item to Test Plans page](/en-us/azure/devops/release-notes/roadmap/2025/testplans/direct-link-from-test-plan) | Test Plans |
| [Auto-pause manual test case run](/en-us/azure/devops/release-notes/roadmap/2025/testplans/auto-pause-manual-test) | Test Plans |
| [Resume paused test cases on by default](/en-us/azure/devops/release-notes/roadmap/2025/testplans/resume-paused-test-cases) | Test Plans |
| [Undo test step in web and desktop runner](/en-us/azure/devops/release-notes/roadmap/2025/testplans/undo-test-step) | Test Plans |
| [Export test cases with custom columns in XLSX](/en-us/azure/devops/release-notes/roadmap/2025/testplans/export-test-cases) | Test Plans |
| [Restore deleted test plans and test suites using REST API](/en-us/azure/devops/release-notes/roadmap/2025/testplans/restore-deleted-test-plans) | Test Plans |
| [View Test Case State in Execute Tab](/en-us/azure/devops/release-notes/roadmap/2025/testplans/view-state-execute-tab) | Test Plans |
| [New Test Plans directory](/en-us/azure/devops/release-notes/roadmap/2025/testplans/new-test-plans-directory) | Test Plans |
| [New Test Run experience](/en-us/azure/devops/release-notes/roadmap/2025/testplans/new-test-run-experience) | Test Plans |
| [Enhanced Test Point Result Panel](/en-us/azure/devops/release-notes/roadmap/2025/testplans/enhanced-test-point) | Test Plans |
| [Support for Java (JUnit) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-junit) | Test Plans |
| [Support for JavaScript (Jest) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-jest) | Test Plans |
| [Support for Python (UnitTest & Robot) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-unittest-robot) | Test Plans |
| [Support for JavaScript (Playwright) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-playwright) | Test Plans |
| [Support for PHP (PHPUnit & Pest) in Azure Test Plans](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-phpunit-pest) | Test Plans |
| [Support for Java (Playwright) in Azure Test Plan](/en-us/azure/devops/release-notes/roadmap/2025/testplans/support-for-java-playwright) | Test Plans |
| [Customizable flaky test detection logic](/en-us/azure/devops/release-notes/roadmap/2025/testplans/customizable-flaky-test) | Test Plans |

## How to provide feedback

We would love to hear what you think about these features. Report any problems or suggest a feature through [Developer Community](https://developercommunity.visualstudio.com/spaces/21/index.html).

![Make a suggestion](media/help-make-a-suggestion.png)

You can also get advice and your questions answered by the community on [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-devops).