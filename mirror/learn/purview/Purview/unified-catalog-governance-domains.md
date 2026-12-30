---
title: Governance Domains in Unified Catalog | Microsoft Learn
description: Understand governance domains in Microsoft Purview Unified Catalog and how they help you describe and govern your data estate.
canonicalUrl: https://learn.microsoft.com/en-us/purview/unified-catalog-governance-domains
platformId: 76dc4d5d-5914-8171-883d-8bba0514c1b9
---

# Governance Domains in Unified Catalog

Important

**Retirement of Microsoft Purview data governance capabilities only**

Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**

Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.

For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).

A governance domain in Microsoft Purview Unified Catalog provides context for your data assets and makes it easier to scale data governance practices.

Data ownership is a central aspect of data governance. Controlling access and data use are core tenets of any successful governance program. Often, IT teams store and maintain data assets even though business teams own and use the data. That creates a gap between how data should be discovered and maintained and the teams that actually use it. Unified Catalog helps bridge that gap, but business owners still need clear context about their data assets and repeatable ways to scale governance across a growing data estate.

To address these needs, Unified Catalog introduces governance domains.

## Overview and elements

At its simplest, a governance domain is a boundary that enables the common governance, ownership, and discovery of [data products](unified-catalog-data-products) and business concepts like [glossary terms](unified-catalog-glossary-terms), [objectives and key results (OKRs)](unified-catalog-okrs), or [critical data](unified-catalog-critical-data-elements). The goal is to empower a governance domain owner to manage their data products and concepts, and establish rules for their access, use, and distribution. With this goal in mind, you could establish many kinds of governance domains:

- Fundamental business areas, such as human resources, sales, finance, and supply chain.
- Overarching subject areas, such as product and parties.
- Boundaries based on organizational functions, such as customer experience, cloud supply chain, and business intelligence.

In Microsoft Purview, governance domains are flexible so your organization can build the boundaries that make the most sense for your data. But once you've created them, how do they provide context or assist with data governance?

### The parts of a governance domain: business concepts

A governance domain has a name and description, which helps users quickly understand what parts of your organization the governance domain represents. The domain also has owners who govern and maintain the domain and its assets.

Governance domains also contain the following business concepts:

- [Data products](unified-catalog-data-products): Packaged sets of data assets (tables, files, Power BI reports) grouped for discovery and reuse.
- [Glossary terms](unified-catalog-glossary-terms): Business terms that provide context and can carry access and data-handling policies that determine how data should be managed and discovered.
- [Objectives and key results (OKRs)](unified-catalog-okrs): Metrics that describe the value of your data with measurable values and goals.
- [Critical data elements (preview)](unified-catalog-critical-data-elements): Logical groupings of important columns (for example, mapping "CustID" and "CID" to a single "Customer ID" concept) that require elevated governance.

### Types of governance domains

These are the supported out-of-the-box governance domain types:

- Functional unit: Organizations or business units, such as sales, marketing, or finance.
- Line of business: Products or services being sold, such as Xbox, Office, or Azure, and different markets or subsidiaries.
- Data domain: Key organization-wide entities, such as customers or employees.
- Regulatory: Compliance-related domains such as GDPR, SOX, or HIPAA.
- Project: Collaborative programs across the organization.

## How governance domains provide business context

Governance domains provide context for your data products, which are combinations of files, tables, reports, and other assets, by defining an overarching category for them. For example, someone who needs supply delivery schedules can limit their search to the Supply Chain domain instead of scanning the entire catalog.

Each governance domain can define OKRs to describe the business value of its data products and set measurable goals. Domain owners can prioritize data products based on those goals so users understand how data supports organizational strategy.

This structure provides familiar landmarks for business users and lets domain owners tailor and scale governance as the data estate grows.

## How governance domains scale data governance

In a flat catalog, governing each asset individually is costly and unsustainable. Governance domains provide boundaries where policies can be applied broadly to data products.

The key to propagating governance policies is the use of [glossary terms](unified-catalog-glossary-terms). Glossary terms provide business-context labels that improve discovery. Glossary terms are defined within a governance domain and can be applied to any data product in that governance domain

Data owners and data stewards don't have to traverse an entire data estate to maintain governance. They can apply terms across a governance domain they understand and know that when these terms are attached to a data product, the right policies will automatically fall into place. As an example: In the Human Resources governance domain, the "Feedback Results" term denotes returned company-wide feedback queries that are considered sensitive. A designated review team evaluates access requests. A data access policy on the Feedback Results term is applied automatically to any data product labeled with that term when users request access.

Governance domain owners and data stewards define policies once and rely on terms to propagate those practices across the data estate, ensuring consistent enforcement even as new assets are added.

Governance domains use existing business context to make data more discoverable and consistently governed as it grows.