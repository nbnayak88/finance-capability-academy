# OmniSpace AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OSP-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OSP-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniSpace. Use case: Capitalisation Classifier (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniSpace. Use case: Capitalisation Classifier (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the tenant improvements. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniSpace. Use case: Capitalisation Classifier (AIU-OSP-01). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniSpace. Use case: Capitalisation Classifier (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniSpace. Use case: Capitalisation Classifier (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OSP-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OSP-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OSP-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniSpace. Use case: Duplicate Asset Finder (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniSpace. Use case: Duplicate Asset Finder (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the development projects. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Asset Master Data Steward at OmniSpace. Use case: Duplicate Asset Finder (AIU-OSP-02). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniSpace. Use case: Duplicate Asset Finder (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniSpace. Use case: Duplicate Asset Finder (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OSP-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OSP-R02). Lists capital receipts not yet capitalised at period end.

### PR-OSP-011 Explain

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Uncapitalised Receipt Watcher (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Uncapitalised Receipt Watcher (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the investment properties. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Uncapitalised Receipt Watcher (AIU-OSP-03). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Uncapitalised Receipt Watcher (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Uncapitalised Receipt Watcher (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OSP-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OSP-R03). Flags assets under construction with no recent postings.

### PR-OSP-016 Explain

```
Role: you assist the Capital Projects Controller at OmniSpace. Use case: Stale Project Watcher (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Capital Projects Controller at OmniSpace. Use case: Stale Project Watcher (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the tenant improvements. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Capital Projects Controller at OmniSpace. Use case: Stale Project Watcher (AIU-OSP-04). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniSpace. Use case: Stale Project Watcher (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniSpace. Use case: Stale Project Watcher (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OSP-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OSP-R02). Checks the depreciation run for errors and unusual changes.

### PR-OSP-021 Explain

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Depreciation Run Checker (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Depreciation Run Checker (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the development projects. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Depreciation Run Checker (AIU-OSP-05). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Depreciation Run Checker (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Depreciation Run Checker (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OSP-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OSP-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OSP-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Useful Life Reviewer (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Useful Life Reviewer (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the investment properties. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Useful Life Reviewer (AIU-OSP-06). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Useful Life Reviewer (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Useful Life Reviewer (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OSP-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OSP-R08). Flags signs of impairment from condition, usage and market data.

### PR-OSP-031 Explain

```
Role: you assist the Group Reporting Lead at OmniSpace. Use case: Impairment Signal Detector (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Group Reporting Lead at OmniSpace. Use case: Impairment Signal Detector (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the tenant improvements. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Group Reporting Lead at OmniSpace. Use case: Impairment Signal Detector (AIU-OSP-07). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniSpace. Use case: Impairment Signal Detector (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniSpace. Use case: Impairment Signal Detector (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OSP-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OSP-A03). Extracts term, payments and options from lease contracts for review.

### PR-OSP-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniSpace. Use case: Lease Term Extractor (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniSpace. Use case: Lease Term Extractor (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the development projects. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniSpace. Use case: Lease Term Extractor (AIU-OSP-08). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniSpace. Use case: Lease Term Extractor (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniSpace. Use case: Lease Term Extractor (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OSP-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OSP-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OSP-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniSpace. Use case: Verification Scan Matcher (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniSpace. Use case: Verification Scan Matcher (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the investment properties. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniSpace. Use case: Verification Scan Matcher (AIU-OSP-09). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniSpace. Use case: Verification Scan Matcher (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniSpace. Use case: Verification Scan Matcher (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OSP-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OSP-R02). Checks each disposal has its evidence attached.

### PR-OSP-046 Explain

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Disposal Evidence Checker (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Disposal Evidence Checker (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the tenant improvements. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Disposal Evidence Checker (AIU-OSP-10). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Disposal Evidence Checker (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Asset Accountant at OmniSpace. Use case: Disposal Evidence Checker (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OSP-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OSP-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Asset Measures Narrator (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Asset Measures Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the development projects. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Asset Measures Narrator (AIU-OSP-11). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Asset Measures Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniSpace. Use case: Asset Measures Narrator (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OSP-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Site Fairness Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Site Fairness Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the investment properties. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Site Fairness Auditor (AIU-OSP-12). Check the draft below against IFRS investment property rules, development capitalisation and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Site Fairness Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Site Fairness Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
