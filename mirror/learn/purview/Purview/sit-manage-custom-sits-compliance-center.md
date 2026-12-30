---
title: Manage custom sensitive information types | Microsoft Learn
description: Learn how to modify, and remove custom sensitive information types.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-manage-custom-sits-compliance-center
platformId: d29d19f1-e26b-488d-8fd2-e728019ad945
---

# Manage custom sensitive information types

This article walks you through the steps to modify and remove an existing custom sensitive information type.

## Modify custom sensitive information types

To modify a custom sensitive information type, perform the following steps:

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com) &gt; **Information Protection** &gt; **Classifiers** &gt; **Sensitive info types** and choose the sensitive information type from the list that you want to modify.
2. Choose **Edit**.
3. You can add other patterns, with unique primary and supporting elements, confidence levels, character proximity, and [**additional checks**](sit-regex-validators-additional-checks#sensitive-information-type-additional-checks) or edit/remove the existing ones.

## Delete custom sensitive information types

Note

You can only remove custom sensitive information types; you can't remove built-in sensitive information types.

Important

Before your remove a custom sensitive information type, verify that no DLP policies or Exchange mail flow rules (also known as *transport rules*) still reference the custom sensitive information type that you plan to remove.

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com) &gt; **Information Protection** &gt; **Classifiers** &gt; **Sensitive info types** and choose the sensitive information type that you want to delete.