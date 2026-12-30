---
title: Let users reset their own passwords | Microsoft Learn
description: Learn how you can set a policy in the Microsoft 365 admin center to allow users to reset their own passwords using the self-service password reset tool.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-365/identity/let-users-reset-passwords?view=o365-worldwide
monikers:
- o365-21vianet
- o365-worldwide
platformId: 84b9f02b-638b-e7cb-264a-73d4b758cf74
---

# Let users reset their own passwords

Check out all of our small business content on [Small business help & learning](https://go.microsoft.com/fwlink/?linkid=2224585).

Check out [Microsoft 365 small business video help](https://go.microsoft.com/fwlink/?linkid=2197659) on YouTube.

This article is for people who set password expiration policy for a business, school, or nonprofit. You can let people use the [self-service password reset tool](https://go.microsoft.com/fwlink/p/?LinkId=522677) so you don't have to reset passwords for them. Less work for you!

To complete these steps, you must be a [password administrator](../admin-center/about-admin-roles).

## Before you begin

- Self-service password reset is included with any Microsoft 365 business, education, or nonprofit paid plan. It doesn't work with Microsoft 365 trial.
- Self-service password reset uses Azure. There's no extra charge to turn on self-service password reset.
- If you're using Active Directory on premises, you can set up self-service password reset, but it requires a paid subscription to Microsoft Entra ID P1 or P2.

## Watch: Let users reset their own passwords

Check out this video and others on our [YouTube channel](https://go.microsoft.com/fwlink/?linkid=2198214).

## Steps: Let people reset their own passwords

1. In the [Microsoft 365 admin center](https://admin.cloud.microsoft/), in the left navigation pane, select **Settings** &gt; **Org settings**, and then select the **Security & privacy** tab. (Or, use this link to open that tab: [Security & privacy](https://go.microsoft.com/fwlink/p/?linkid=2072756)).
2. Select **Self-service password reset**, and then select **Go to the Azure portal to turn on self-service password reset**.

    [![Screenshot showing self-service password reset flyout.](media/let-users-reset-passwords/self-service-password-reset.png)](media/let-users-reset-passwords/self-service-password-reset.png#lightbox)

    This option takes you to the Password reset page in the Microsoft Entra admin center.
3. On the **Password reset | Properties** page, select an option, such as **All** or **Selected**.

    [![Screenshot showing password reset properties options.](media/let-users-reset-passwords/password-reset-properties.png)](media/let-users-reset-passwords/password-reset-properties.png#lightbox)

    If you choose **Selected**, specify groups to enable self-service password reset.
4. Select **Save**.
5. To specify authentication methods for users, see [Manage authentication methods for Microsoft Entra ID](/en-us/entra/identity/authentication/concept-authentication-methods-manage).