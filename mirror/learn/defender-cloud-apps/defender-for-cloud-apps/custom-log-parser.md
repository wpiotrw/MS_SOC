---
title: Use a custom log parser - Microsoft Defender for Cloud Apps | Microsoft Learn
description: This article provides information about how to use the custom log parser to upload logs for devices that aren't supported to Defender for Cloud Apps.
canonicalUrl: https://learn.microsoft.com/en-us/defender-cloud-apps/custom-log-parser
platformId: 5da656c3-98bb-c7a7-74eb-52f1456dd84f
---

# Use a custom log parser - Microsoft Defender for Cloud Apps

The SaaS security capabilities in Microsoft Defender enable you to configure a custom parser to match and process the format of your logs so that they can be used for cloud discovery. Typically you would use a custom parser if the firewall or device is not explicitly supported by Defender. This can be a CSV parser or a custom key value parser.

The custom parser enables you to use logs from unsupported firewalls by following this process.

**To configure a custom parser**:

1. In the Microsoft Defender Portal, under **Cloud Apps**, select **Cloud Discovery** &gt; **Actions** &gt; **Create Cloud Discovery snapshot report**. For example:

    ![Screenshot of the Create new snapshot report option.](media/create-new-snapshot-report.png)
2. Enter a **Report name** and a **Description**
3. Under **Source**, scroll all the way down and select **Custom log format...**. For example:

    ![Screenshot of the Create new cloud discovery snapshot report dialog.](media/custom-log-upload.png)
4. Collect logs from your firewall and proxy, through which users in your organization access the Internet. Make sure to gather logs during times of peak traffic that are representative of all user activity in your organization.
5. Open the logs you want to process in a text editor. Review their format, making sure that the column names in the log correspond to the fields in the **Custom log format** dialog.

    Required fields are marked in the **Custom log format** dialog with an asterisk (\*), and must be present in the logs in the same sequence as presented in the **Custom log format** dialog. Logs are processed only if the required fields are found in the log. Extra fields, which aren't used by Defender, are discarded.
6. In the **Custom log format** dialog, fill in the fields based on your data to delineate which columns in the data correlate to specific fields in Defender for Cloud Apps. You may have to modify column names in your log file to correlate properly.

    Note

    The fields are case-sensitive. Make sure you spell and type the names of the columns identically in Defender and in the log file. Also, make sure that the date format you choose is identical.

    For example, the following images show a sample log file opened in a text editor, and the corresponding **Custom log format** dialog, populated.

    ![Screenshot of a log file opened in a text editor.](media/log-data.png)

    ![Screenshot of the Custom log format dialog, with populated values.](media/custom-log-parser.png)
7. Select **Save**. The custom log format your configured will be saved as the default custom parser. You can edit it at any time by selecting **Edit**.
8. Under **Upload traffic logs**, select the log file you modified and select **Upload logs** to upload it. You can upload up to 20 files at once. Compressed and zipped files are also supported.

After the upload completes, a status message shows at the top right-corner of your screen, letting you know that your log was successfully uploaded.

It'll take some time for your logs to be parsed and analyzed. A notification banner shows in the status bar at the top of the **Cloud Discovery &gt; Dashboard** tab, showing you the processing status of your log files. For example:

![Screenshot of a processing log file menu bar.](media/processing-log-file-menu-bar.png)

When the processing of your log files is complete, you'll receive an email to notify you that it's done.

View the report either by selecting the link in the status bar, or select **Settings** &gt; **Cloud Apps** &gt; **Cloud Discovery** &gt; **Snapshot reports**. Select your snapshot report to open it. For example:

![Screenshot of a the Snapshot reports page.](media/snapshot-report-management.png)