# OmniDaily AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (ODG-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-ODG-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniDaily. Use case: Capitalisation Classifier (AIU-ODG-01). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniDaily. Use case: Capitalisation Classifier (AIU-ODG-01). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the factory leases. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniDaily. Use case: Capitalisation Classifier (AIU-ODG-01). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniDaily. Use case: Capitalisation Classifier (AIU-ODG-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniDaily. Use case: Capitalisation Classifier (AIU-ODG-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-ODG-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (ODG-R05). Flags assets that look like duplicates by description, serial or location.

### PR-ODG-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniDaily. Use case: Duplicate Asset Finder (AIU-ODG-02). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniDaily. Use case: Duplicate Asset Finder (AIU-ODG-02). Using only the approved inputs below, draft the output for home and personal care entities for the cold storage fleet. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Asset Master Data Steward at OmniDaily. Use case: Duplicate Asset Finder (AIU-ODG-02). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniDaily. Use case: Duplicate Asset Finder (AIU-ODG-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniDaily. Use case: Duplicate Asset Finder (AIU-ODG-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-ODG-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (ODG-R02). Lists capital receipts not yet capitalised at period end.

### PR-ODG-011 Explain

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Uncapitalised Receipt Watcher (AIU-ODG-03). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Uncapitalised Receipt Watcher (AIU-ODG-03). Using only the approved inputs below, draft the output for food and beverage plants for the new packaging line. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Uncapitalised Receipt Watcher (AIU-ODG-03). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Uncapitalised Receipt Watcher (AIU-ODG-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Uncapitalised Receipt Watcher (AIU-ODG-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-ODG-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (ODG-R03). Flags assets under construction with no recent postings.

### PR-ODG-016 Explain

```
Role: you assist the Capital Projects Controller at OmniDaily. Use case: Stale Project Watcher (AIU-ODG-04). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Capital Projects Controller at OmniDaily. Use case: Stale Project Watcher (AIU-ODG-04). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the factory leases. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Capital Projects Controller at OmniDaily. Use case: Stale Project Watcher (AIU-ODG-04). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniDaily. Use case: Stale Project Watcher (AIU-ODG-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniDaily. Use case: Stale Project Watcher (AIU-ODG-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-ODG-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (ODG-R02). Checks the depreciation run for errors and unusual changes.

### PR-ODG-021 Explain

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Depreciation Run Checker (AIU-ODG-05). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Depreciation Run Checker (AIU-ODG-05). Using only the approved inputs below, draft the output for home and personal care entities for the cold storage fleet. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Depreciation Run Checker (AIU-ODG-05). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Depreciation Run Checker (AIU-ODG-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Depreciation Run Checker (AIU-ODG-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-ODG-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (ODG-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-ODG-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Useful Life Reviewer (AIU-ODG-06). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Useful Life Reviewer (AIU-ODG-06). Using only the approved inputs below, draft the output for food and beverage plants for the new packaging line. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Useful Life Reviewer (AIU-ODG-06). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Useful Life Reviewer (AIU-ODG-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Useful Life Reviewer (AIU-ODG-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-ODG-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (ODG-R08). Flags signs of impairment from condition, usage and market data.

### PR-ODG-031 Explain

```
Role: you assist the Group Reporting Lead at OmniDaily. Use case: Impairment Signal Detector (AIU-ODG-07). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the Group Reporting Lead at OmniDaily. Use case: Impairment Signal Detector (AIU-ODG-07). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the factory leases. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the Group Reporting Lead at OmniDaily. Use case: Impairment Signal Detector (AIU-ODG-07). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniDaily. Use case: Impairment Signal Detector (AIU-ODG-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniDaily. Use case: Impairment Signal Detector (AIU-ODG-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-ODG-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (ODG-A03). Extracts term, payments and options from lease contracts for review.

### PR-ODG-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniDaily. Use case: Lease Term Extractor (AIU-ODG-08). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniDaily. Use case: Lease Term Extractor (AIU-ODG-08). Using only the approved inputs below, draft the output for home and personal care entities for the cold storage fleet. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniDaily. Use case: Lease Term Extractor (AIU-ODG-08). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniDaily. Use case: Lease Term Extractor (AIU-ODG-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniDaily. Use case: Lease Term Extractor (AIU-ODG-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-ODG-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (ODG-A02). Matches site scans or photos to asset records and lists items not found.

### PR-ODG-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniDaily. Use case: Verification Scan Matcher (AIU-ODG-09). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniDaily. Use case: Verification Scan Matcher (AIU-ODG-09). Using only the approved inputs below, draft the output for food and beverage plants for the new packaging line. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniDaily. Use case: Verification Scan Matcher (AIU-ODG-09). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniDaily. Use case: Verification Scan Matcher (AIU-ODG-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniDaily. Use case: Verification Scan Matcher (AIU-ODG-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-ODG-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (ODG-R02). Checks each disposal has its evidence attached.

### PR-ODG-046 Explain

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Disposal Evidence Checker (AIU-ODG-10). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Disposal Evidence Checker (AIU-ODG-10). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the factory leases. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Disposal Evidence Checker (AIU-ODG-10). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Disposal Evidence Checker (AIU-ODG-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Asset Accountant at OmniDaily. Use case: Disposal Evidence Checker (AIU-ODG-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-ODG-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (ODG-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-ODG-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Asset Measures Narrator (AIU-ODG-11). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Asset Measures Narrator (AIU-ODG-11). Using only the approved inputs below, draft the output for home and personal care entities for the cold storage fleet. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Asset Measures Narrator (AIU-ODG-11). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Asset Measures Narrator (AIU-ODG-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniDaily. Use case: Asset Measures Narrator (AIU-ODG-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-ODG-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Site Fairness Auditor (AIU-ODG-12). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Site Fairness Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for food and beverage plants for the new packaging line. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Site Fairness Auditor (AIU-ODG-12). Check the draft below against IFRS asset and lease rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Site Fairness Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Site Fairness Auditor (AIU-ODG-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
