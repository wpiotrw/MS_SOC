---
title: Set policy timeframes in Insider Risk Management | Microsoft Learn
description: Learn about the Policy timeframes settings in Microsoft Purview Insider Risk Management.
canonicalUrl: https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-policy-timeframes
platformId: b657b927-6ea5-56cf-e8bc-7842e020968f
---

# Set policy timeframes in Insider Risk Management

Important

[Microsoft Purview Insider Risk Management](insider-risk-management) correlates various signals to identify potential malicious or inadvertent insider risks, such as IP theft, data leakage, and security violations. Insider Risk Management enables customers to create policies to manage security and compliance. Built with privacy by design, users are pseudonymized by default, and role-based access controls and audit logs are in place to help ensure user-level privacy.

Policy timeframes in Microsoft Purview Insider Risk Management let you set past and future review periods that start after policy matches events and activities for the Insider Risk Management policy templates. Depending on the policy template you choose, you can set the following policy timeframes:

- **Activation window**: Available for all policy templates, *Activation window* is the number of days that the window activates **after** a triggering event. The window activates for 1 to 30 days after a triggering event occurs for any user assigned to the policy. For example, you configure an Insider Risk Management policy and set *Activation window* to 30 days. Several months pass since you configured the policy, and a triggering event occurs for one of the users included in the policy. The triggering event activates *Activation window* and the policy is active for that user for 30 days after the triggering event occurred.
- **Past activity detection**: Available for all policy templates, *Past activity detection* is the number of days that the window activates **before** a triggering event. For activities in the audit log, the window activates for 0 to 90 days before a triggering event occurs for any user assigned to the policy. For example, you configure an Insider Risk Management policy and set *Past activity detection* to 90 days. Several months pass since you configured the policy, and a triggering event occurs for one of the users included in the policy. The triggering event activates *Past activity detection* and the policy gathers historic activities for that user for 90 days prior to the triggering event.

    Note

    For email activities, the past activity detection period is 10 days.

## Group membership changes during the activation window

Removing a user from a security group included in a policy might not immediately stop risk scoring for that user. Membership changes can take time to process. Until the service processes the change, activities can continue to receive risk scores and contribute to alerts.

Once the service determines that the user is no longer included in the policy, scoring and alerting stop for that policy. New activities no longer generate or update alerts for that policy.

The service continues to collect and store activities for the remainder of the user's existing activation window. These activities can appear in Activity Explorer. Group removal doesn't automatically remove existing alerts or their previously captured data.

An exception applies to these policy templates when the user's account has already been deleted:

- *Data theft by departing users*
- *Security policy violations by departing users*

For these deleted accounts, the service can't verify whether the user is still included in the policy. Monitoring continues during the remaining activation window. Activities received during that window can still result in alerts.

## Configure policy timeframes

1. In Insider Risk Management settings, select **Policy timeframes**.
2. Move the slider for **Activation window** and **Past activity detection** to the number of days that you want.

    ![Screenshot of the Insider Risk Management policy timeframes settings page showing the Activation window and Past activity detection sliders.](media/insider-risk-settings-timeframes.png)