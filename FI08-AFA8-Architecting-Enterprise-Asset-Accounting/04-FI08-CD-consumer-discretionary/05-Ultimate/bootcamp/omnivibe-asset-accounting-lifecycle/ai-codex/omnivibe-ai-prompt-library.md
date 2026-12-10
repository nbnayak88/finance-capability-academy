# OmniVibe AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OVC-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OVC-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniVibe. Use case: Capitalisation Classifier (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniVibe. Use case: Capitalisation Classifier (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the warehouse automation. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniVibe. Use case: Capitalisation Classifier (AIU-OVC-01). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniVibe. Use case: Capitalisation Classifier (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniVibe. Use case: Capitalisation Classifier (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OVC-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OVC-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OVC-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniVibe. Use case: Duplicate Asset Finder (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniVibe. Use case: Duplicate Asset Finder (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store leases. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Asset Master Data Steward at OmniVibe. Use case: Duplicate Asset Finder (AIU-OVC-02). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniVibe. Use case: Duplicate Asset Finder (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniVibe. Use case: Duplicate Asset Finder (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OVC-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OVC-R02). Lists capital receipts not yet capitalised at period end.

### PR-OVC-011 Explain

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Uncapitalised Receipt Watcher (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Uncapitalised Receipt Watcher (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the store fit-out programme. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Uncapitalised Receipt Watcher (AIU-OVC-03). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Uncapitalised Receipt Watcher (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Uncapitalised Receipt Watcher (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OVC-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OVC-R03). Flags assets under construction with no recent postings.

### PR-OVC-016 Explain

```
Role: you assist the Capital Projects Controller at OmniVibe. Use case: Stale Project Watcher (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Capital Projects Controller at OmniVibe. Use case: Stale Project Watcher (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the warehouse automation. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Capital Projects Controller at OmniVibe. Use case: Stale Project Watcher (AIU-OVC-04). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniVibe. Use case: Stale Project Watcher (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniVibe. Use case: Stale Project Watcher (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OVC-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OVC-R02). Checks the depreciation run for errors and unusual changes.

### PR-OVC-021 Explain

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Depreciation Run Checker (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Depreciation Run Checker (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store leases. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Depreciation Run Checker (AIU-OVC-05). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Depreciation Run Checker (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Depreciation Run Checker (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OVC-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OVC-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OVC-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Useful Life Reviewer (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Useful Life Reviewer (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the store fit-out programme. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Useful Life Reviewer (AIU-OVC-06). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Useful Life Reviewer (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Useful Life Reviewer (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OVC-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OVC-R08). Flags signs of impairment from condition, usage and market data.

### PR-OVC-031 Explain

```
Role: you assist the Group Reporting Lead at OmniVibe. Use case: Impairment Signal Detector (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Group Reporting Lead at OmniVibe. Use case: Impairment Signal Detector (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the warehouse automation. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Group Reporting Lead at OmniVibe. Use case: Impairment Signal Detector (AIU-OVC-07). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniVibe. Use case: Impairment Signal Detector (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniVibe. Use case: Impairment Signal Detector (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OVC-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OVC-A03). Extracts term, payments and options from lease contracts for review.

### PR-OVC-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniVibe. Use case: Lease Term Extractor (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniVibe. Use case: Lease Term Extractor (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store leases. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniVibe. Use case: Lease Term Extractor (AIU-OVC-08). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniVibe. Use case: Lease Term Extractor (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniVibe. Use case: Lease Term Extractor (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OVC-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OVC-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OVC-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniVibe. Use case: Verification Scan Matcher (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniVibe. Use case: Verification Scan Matcher (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the store fit-out programme. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniVibe. Use case: Verification Scan Matcher (AIU-OVC-09). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniVibe. Use case: Verification Scan Matcher (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniVibe. Use case: Verification Scan Matcher (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OVC-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OVC-R02). Checks each disposal has its evidence attached.

### PR-OVC-046 Explain

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Disposal Evidence Checker (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Disposal Evidence Checker (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the warehouse automation. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Disposal Evidence Checker (AIU-OVC-10). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Disposal Evidence Checker (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Asset Accountant at OmniVibe. Use case: Disposal Evidence Checker (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OVC-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OVC-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Asset Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Asset Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store leases. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Asset Measures Narrator (AIU-OVC-11). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Asset Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniVibe. Use case: Asset Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OVC-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Site Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Site Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the store fit-out programme. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Site Fairness Auditor (AIU-OVC-12). Check the draft below against IFRS 16 lease rules, fit-out capitalisation policy and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Site Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Site Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
