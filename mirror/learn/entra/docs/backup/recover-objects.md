---
title: Recover objects using Microsoft Entra Backup and Recovery - Microsoft Entra | Microsoft Learn
description: Learn how to recover objects to a previous state using Microsoft Entra Backup and Recovery from difference reports or backups
canonicalUrl: https://learn.microsoft.com/en-us/entra/backup/recover-objects
platformId: 5ae35c05-ad20-3404-e914-52f79fc7d836
---

# Recover objects using Microsoft Entra Backup and Recovery - Microsoft Entra

Learn how to recover objects to a previously known-good state by using Microsoft Entra Backup and Recovery. Recovery includes restoring, soft-deleting, and updating supported objects and attributes.

Key details:

- A recovery ID identifies the recovery job.
- Backups are created automatically once per day. Only retained backups are available for recovery and for generating difference reports.
- Only one recovery runs at a time. If another job (recovery job or difference report) is already running, you must wait for it to complete or cancel it before starting a new one.
- **Recovery History** retains recovery details for seven days after the recovery completion date.
- Audit logs record all recovery actions.

## Prerequisites

The tenant must meet the [Backup and Recovery prerequisites](overview#prerequisites) for the selected plan. To recover objects, you need the **Microsoft Entra Backup Administrator** role.

For tenant-wide recovery planning, see [Prioritize recovery actions](../architecture/recoverability-tenant#prioritize-recovery-actions) and [Frequently asked questions about tenant recovery](../architecture/recoverability-tenant#frequently-asked-questions-about-tenant-recovery).

## Recover from a difference report

Use this method when you already created a difference report and reviewed the changes.

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least a **Microsoft Entra Backup Administrator**.
2. Go to **Backup and recovery** &gt; **Difference reports**. Select a completed difference report.

    Difference reports compare the selected backup with the current tenant state and show changed attributes and links.
3. After inspecting the objects listed in the difference report, select **Recover** to start recovery.

    ![Screenshot of the Recover from difference report dialog showing the list of objects that will be recovered, with the Recover button at the bottom.](media/recover-objects/recover-from-difference-report.png#lightbox)

    If you recover from a difference report that was created with scoping filters, recovery automatically uses the same scope and doesn't allow additional filtering. To recover a different set of objects, start from the backups page and run difference report to review changes.
4. (Optional) To recover a single high-priority object without initiating a full recovery job, open the object's changed attributes panel and select **Recover this object**.

    ![Screenshot of the View changed attributes panel for a user object, with a confirmation dialog asking to recover the specific object.](media/recover-objects/recover-single-object.png#lightbox)

    Difference reports are a point-in-time comparison. If objects are modified in the tenant after the report is created, those changes aren't reflected in the report. When you recover from a difference report, recovery applies to the tenant's most current state. This might result in a different set of changes than the difference report shows.

## Recover directly from a backup

Creating a difference report lets you preview changes before recovery. To skip this step, recover directly from a backup. Only retained backups are listed on the **Backups** page.

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least a **Microsoft Entra Backup Administrator**.
2. Go to **Backup and recovery** &gt; **Backups**. Select a backup and select **Recover backup**.

    ![Screenshot of the Backups page with a backup selected and the Recover backup button visible in the toolbar.](media/recover-objects/recover-backup-select.png#lightbox)
3. (Optional) Apply scoping filters to limit the objects included in recovery. Choose one of these options:

    - **Recover all objects in their previous state**: Recovers all supported objects in the tenant.
    - **Recover only certain types of objects**: Limits recovery to selected object types, such as Users or Conditional Access Policies.
    - **Recover only specific objects by their ID**: Limits recovery to specific objects by their object IDs. Enter up to 100 object IDs across different object types.
4. Select **Recover** to start the recovery job.

Warning

Recovery actions apply directly to your tenant and can't be undone automatically. Review changes in a difference report before starting recovery. The recovery job records all changes in audit logs.

## Cancel a recovery

Cancel a recovery job while it's running. Any recovery actions completed before cancellation remain in effect.

1. Go to **Backup and recovery** &gt; **Recovery History**.
2. Select the in-progress recovery job, and then select **Cancel**.

    ![Screenshot of the Recovery History page showing completed and in-progress recovery jobs, with the Cancel button visible in the toolbar.](media/recover-objects/cancel-recovery-job.png#lightbox)

Note

- Soft-deleted users, Microsoft 365 Groups, cloud security groups, application registrations, and service principals can be restored for 30 days. For more information, see [Soft deletion in Microsoft Entra Backup and Recovery](soft-deletion). Backup and Recovery restores supported properties and links from retained backups.
- Hard-deleted objects can't be recovered. [Configure Hard Deletion Protection](configure-hard-deletion-protection) to block permanent deletion of supported objects during the first seven days after they're soft deleted. You can also use Protected Actions to protect hard-deletion permissions.