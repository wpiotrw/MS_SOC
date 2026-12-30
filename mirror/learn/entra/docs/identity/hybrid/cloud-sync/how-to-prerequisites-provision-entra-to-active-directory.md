---
title: Microsoft Entra prerequisites for AD (Preview) - Microsoft Entra ID | Microsoft Learn
description: Prerequisites and license requirements for provisioning users and groups from Microsoft Entra ID to on-premises Active Directory with Microsoft Entra Cloud Sync.
canonicalUrl: https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-prerequisites-provision-entra-to-active-directory
platformId: c707526a-c9c5-d92b-af00-b2d487c0999b
---

# Microsoft Entra prerequisites for AD (Preview) - Microsoft Entra ID

This article lists the prerequisites and license requirements for provisioning **users and groups** from Microsoft Entra ID to on-premises Active Directory Domain Services (AD DS) by using Microsoft Entra Cloud Sync. Complete these items before you [configure provisioning](how-to-configure-entra-to-active-directory).

## License requirements

Provisioning to Active Directory uses a configuration-based licensing model.

| Configuration | License required |
| --- | --- |
| **Existing configurations** (created before general availability) | No license change is required. These configurations continue to run under their existing Microsoft Entra ID P1 licensing. |
| First **2** new configurations per tenant | Microsoft Entra ID P1. |
| **More than 2** new configurations per tenant (3–20) | Microsoft Entra ID Governance. |

Note

A maximum of **20** configurations (domains) can be configured per tenant. To find the right license for your requirements, see [Compare generally available features of Microsoft Entra ID](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing).

## General requirements

- Microsoft Entra account with at least a [Hybrid Identity Administrator](../../role-based-access-control/permissions-reference#hybrid-identity-administrator) role.
- On-premises AD DS schema with the *msDS-ExternalDirectoryObjectId* attribute, which is available in Windows Server 2016 and later.
- Provisioning agent with build version [1.1.2334.0](reference-version-history#1123340) or later.

Note

The permissions to the service account are assigned during clean install only. If you're upgrading from the previous version, permissions need to be assigned manually by using PowerShell:

```powershell
$credential = Get-Credential
Set-AADCloudSyncPermissions -PermissionType UserGroupCreateDelete -TargetDomain "FQDN of domain" -EACredential $credential
```

If the permissions are set manually, assign Read, Write, Create, and Delete all properties for all descendant Groups and User objects. These permissions aren't applied to AdminSDHolder objects by default. For more information, see [Microsoft Entra provisioning agent gMSA PowerShell cmdlets](how-to-gmsa-cmdlets#grant-permissions-to-a-specific-domain).

The provisioning agent and the sync client also have their own requirements:

- Install the provisioning agent on a domain-joined server. We recommend Windows Server 2025 or Windows Server 2022. You can use older Windows Server versions that are in extended support, but support for this configuration might require a [paid support program](/en-us/lifecycle/policies/fixed#extended-support).
- The provisioning agent must be able to communicate with one or more domain controllers on ports TCP/389 (Lightweight Directory Access Protocol, or LDAP) and TCP/3268 (Global Catalog).
    - Global Catalog lookup is required to filter out invalid membership references.
- Microsoft Entra Connect Sync with build version [2.2.8.0](../connect/reference-connect-version-history#2280)or later.
    - Required to support on-premises user membership synchronized using Microsoft Entra Connect Sync.
    - Required to synchronize `AD DS:user:objectGUID` to `AAD DS:user:onPremisesObjectIdentifier`.

## User provisioning prerequisites (preview)

Choose the authentication path that your applications require. For Kerberos applications that support passwordless authentication, configure the passwordless method your organization uses. For applications that collect the user's AD password, such as LDAP bind applications, complete the password writeback prerequisites.

For Windows Hello for Business, configure [cloud Kerberos trust](/en-us/windows/security/identity-protection/hello-for-business/deploy/hybrid-cloud-kerberos-trust). For FIDO2 security keys, follow [Passwordless security key sign-in to on-premises resources](../../authentication/howto-authentication-passwordless-security-key-on-premises). Microsoft Entra ID issues a partial TGT that the client exchanges with an on-premises domain controller for a full AD TGT.

## Password writeback prerequisites

If your users access applications that authenticate against AD with a password, such as LDAP bind applications, configure password writeback in addition to user provisioning.

Before you enable password writeback:

- Complete the [cloud sync password writeback prerequisites](../../authentication/tutorial-enable-cloud-sync-sspr-writeback#prerequisites) for the Microsoft Entra ID to AD flow.
- Ensure that the provisioning agent's service account has the [permissions required for password writeback](../../authentication/tutorial-enable-cloud-sync-sspr-writeback#troubleshooting). Permissions to create and update user objects don't replace password writeback permissions.
- Confirm that the user accounts are successfully provisioned to AD before you validate password writeback.

Enabling self-service password reset (SSPR) and registering users for SSPR aren't prerequisites for UPAD password writeback. If you want users to reset their own passwords through SSPR, [enable SSPR](../../authentication/tutorial-enable-sspr#enable-self-service-password-reset) and meet its requirements for those users.

For setup and validation, see [Password writeback for cloud-managed users provisioned to AD](how-to-configure-password-writeback).

## More information

Consider the following points when you provision to AD DS:

- Group membership written to AD DS includes only members that have an AD DS account. Those members can be on-premises synchronized users, cloud-managed users that Cloud Sync provisions to AD DS because they're in scope of user provisioning, or other cloud-created security groups. A cloud-managed user that has no AD DS account is skipped.
- On-premises synchronized users must have the *onPremisesObjectIdentifier* attribute set on their account.
- The *onPremisesObjectIdentifier* must match a corresponding *objectGUID* in the target AD DS environment.
- An on-premises user *objectGUID* attribute can be synchronized to a cloud user *onPremisesObjectIdentifier* attribute by using either sync client.
- Only global Microsoft Entra ID tenants can provision from Microsoft Entra ID to AD DS. Tenants such as B2C aren't supported.
- The provisioning job runs on a recurring schedule.

Note

The preview of Group Writeback v2 in Microsoft Entra Connect Sync is deprecated and no longer supported. If you use Group Writeback v2, move your sync client to Microsoft Entra Cloud Sync. If you provision Microsoft 365 groups to AD DS, you can keep using Group Writeback v1.