---
title: Review simulation results for auto-labeling policies in Microsoft Purview | Microsoft Learn
description: Learn how to review Microsoft Purview auto-labeling simulation results and decide whether a policy is ready for enforcement.
canonicalUrl: https://learn.microsoft.com/en-us/purview/auto-label-simulation-results
platformId: cd2eacb4-6a4b-7261-2998-0fc0d3554d98
---

# Review simulation results for auto-labeling policies in Microsoft Purview

Before you enforce an auto-labeling policy, run it in simulation mode. Simulation reports policy matches without applying or removing labels. Review the match results and source distribution to decide whether the policy is ready for enforcement.

This article describes the newer simulation overview page. Available fields and review options can vary by portal experience. To review policy results after you turn on a policy, see [Monitor your auto-labeling policy](apply-sensitivity-label-automatically#monitoring-your-auto-labeling-policy).

For existing SharePoint and OneDrive files, simulation uses available classification results. Restarting simulation reevaluates policy matches; it doesn't itself reclassify the content after a SIT change. See [Auto-labeling classification and simulation concepts](auto-label-classification-simulation) to distinguish direct SIT tests, classification refresh, and enforcement.

Important

Before you begin, make sure that you have the required roles and permissions. For more information, see [Policy-level labeling activity for SharePoint and OneDrive](apply-sensitivity-label-automatically#policy-level-labeling-activity-for-sharepoint-and-onedrive).

To view matched text in a file on **Items to review**, you also need the **Data Classification Content Viewer** role.

## Review the simulation overview

Make sure the policy is running in simulation mode and has started evaluating the configured locations. Then follow these steps:

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com/).
2. Select **Solutions** &gt; **Information Protection** &gt; **Policies** &gt; **Auto-labeling policies**.
3. Select the name of a policy that is running in simulation mode.
4. In the policy details panel, select **Summary** &gt; **View details** to open the **Simulation overview** page.

On the **Simulation overview** page, the following key metrics about the policy are available:

| Field | Description |
| --- | --- |
| **Label** | The sensitivity label that the policy applies to matched items. |
| **Status** | Simulation status: **Simulation in progress**, **Simulation almost complete**, **Simulation complete**, **Simulation expiring soon**, **Expired**, **Policy can't be published**, or **Simulation failed**. If a failure banner is displayed, review it for more information. |
| **Duration** | The length of time the simulation has been running in days and hours. |
| **Matched items** | The number of items that matched the policy conditions. A count marked **(partial)** includes only available workload results, not a complete total across all configured workloads. See Failed simulations and partial results. |
| **Sample items** | When displayed, the number of sampled items available for review. Samples are retained for 30 days. See Preserve results before editing or rerunning. |
| **Policy matches per rule** | Shows details about the policy rules and their matches:  - **Total Rules:** the number of rules in the policy, not the number of rules with matches.  - **Total Matches:** the number of items that matched rules. - **Rule name:** the name of the rule in the policy.  - **Matches:** the number of items that matched this rule.  - **Location:** The workload where matches occurred (Exchange, SharePoint, or OneDrive).  Use the per-rule match counts to identify which rules matched and whether each rule produces the expected results. |
| **Matches by source** | A donut chart showing matches distributed across workloads, with an item count and percentage for each of the following workloads:  - **Exchange**: Email messages that matched the policy. Matched Exchange items are based on sampled data and might not represent all mailboxes in the policy scope.  - **SharePoint**: Files in SharePoint sites that matched.  - **OneDrive**: Files in OneDrive accounts that matched. |
| **Sensitive info types** | This table lists the sensitive information types (SITs) detected across the matched items and the number of matches for each type. Use it to identify which SITs produce the most matches. |
| **Configuration details** | Shows the policy's locations, exclusions, and rule configuration. Review these details alongside the match results to check the policy scope. |
| **Review sample items** | Select **Review sample items**, when displayed, to open **Items to review**. For each item, you can:  - Preview the file or email content, where supported and with the required permissions.  - View properties such as the file location, modified date, and detected SITs.  - Read a **Contextual summary**, in supported portal experiences, that explains why the item matched. Viewing matched content requires the **Data Classification Content Viewer** role. |

Note

The **Matched items** count is an **estimate**, not a count of successfully labeled files. Enforcement results can differ because files or classification results change, other active policies affect the outcome, or labeling fails. For details, see [Simulation doesn't guarantee enforcement](auto-label-classification-simulation#simulation-doesnt-guarantee-enforcement).

## Failed simulations and partial results

In portal experiences that display simulation failure messages, **Simulation couldn't be started** means that the request to start a simulation job failed. **Simulation failed** means that a job encountered an error while running. Neither message means that the policy completed simulation with no matches.

Valid results from other workloads can remain available. For example, Exchange can show matches while SharePoint and OneDrive show **Not available**. A count such as **100 (partial)** includes only the available results. Check **Matches by source** and the information icon beside a partial count, when displayed, to understand which results are included. **Not available** isn't a zero-match result.

Before selecting **Restart simulation** in the page header, preserve any available results you need for comparison. Restarting tries the simulation again; it doesn't guarantee a fix. Review the new run's status and workload results before deciding whether the policy is ready to turn on.

For the error messages, recovery steps, and information to collect if a failure persists, see [Simulation failed or couldn't be started](/en-us/troubleshoot/microsoft-365/purview/sensitivity-labels/troubleshoot-auto-labeling-policies#simulation-failed-or-couldnt-be-started). Simulation failures are separate from failures to apply or remove labels after a policy is turned on.

## Preserve results before editing or rerunning

Before you edit an auto-labeling policy or restart simulation, export any available results that you need for later comparison. Check the exported file before you make changes.

Don't assume that sample retention guarantees access to results from earlier runs in the policy view or export. Export-size limits are separate from prior-run availability. Don't rely on filters or a larger export limit to recover results that are no longer available.