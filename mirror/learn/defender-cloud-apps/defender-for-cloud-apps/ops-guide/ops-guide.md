---
title: Operational guide - Microsoft Defender for Cloud Apps | Microsoft Learn
description: This article provides operational recommendations to help security operations teams to plan and run security activities.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/ops-guide/ops-guide
platformId: 1eaf0c2b-c58c-8d9e-1e47-df27bb70411d
---

# Operational guide - Microsoft Defender for Cloud Apps

This section helps security operations center (SOC) teams and security administrators plan and run regular SaaS security activities in Microsoft Defender.

## Prerequisites

The activities in this article assume that you deployed Defender for Cloud Apps. For more information, see [Basic setup for Defender for Cloud Apps](../general-setup) and the [Defender for Cloud Apps Ninja training](https://aka.ms/MDCANinjaTraining).

## Activity reference

The following table lists activities that we recommend you perform regularly with Defender:

| Frequency | Activities |
| --- | --- |
| **Daily** | - [Review alerts and incidents](ops-guide-daily#review-alerts-and-incidents) - [Review threat detection data](ops-guide-daily#review-threat-detection-data) - [Review application governance](ops-guide-daily#review-application-governance) - [Review Conditional Access app control](ops-guide-daily#review-conditional-access-app-control) - [Review shadow IT - cloud discovery](ops-guide-daily#review-shadow-it---cloud-discovery) - [Review the cloud discovery dashboard](ops-guide-daily#review-the-cloud-discovery-dashboard) - [Review information protection](ops-guide-daily#review-information-protection) |
| **Weekly** | - [Review SaaS security posture management](ops-guide-weekly#review-saas-security-posture-management) - [Check app connectors, log collectors, and SIEM agent health](ops-guide-weekly#check-app-connectors-log-collectors-and-siem-agent-health) - [Track new changes in Microsoft Defender XDR](ops-guide-weekly#track-new-changes-in-microsoft-defender-xdr) - [Review the governance log](ops-guide-weekly#review-the-governance-log) |
| **Monthly** | - [Review policy assessments](ops-guide-monthly#review-policy-assessments) - [Review activity logs](ops-guide-monthly#review-activity-logs) |
| **Ad-hoc** | - [Review Microsoft service health](ops-guide-ad-hoc#review-microsoft-service-health) - [Run advanced hunting queries](ops-guide-ad-hoc#run-advanced-hunting-queries) - [Review file quarantines](ops-guide-ad-hoc#review-file-quarantines) - [Review app risk scores](ops-guide-ad-hoc#review-app-risk-scores) - [Delete cloud discovery data](ops-guide-ad-hoc#delete-cloud-discovery-data) - [Generate a cloud discovery executive report](ops-guide-ad-hoc#generate-a-cloud-discovery-executive-report) - [Generate a cloud discovery snapshot report](ops-guide-ad-hoc#generate-a-cloud-discovery-snapshot-report) |