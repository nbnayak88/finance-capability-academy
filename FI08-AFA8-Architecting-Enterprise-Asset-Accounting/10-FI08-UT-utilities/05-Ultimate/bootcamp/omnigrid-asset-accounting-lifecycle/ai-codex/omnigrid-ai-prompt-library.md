# OmniGrid AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OGU-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OGU-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniGrid. Use case: Capitalisation Classifier (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniGrid. Use case: Capitalisation Classifier (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the meter replacement programme. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniGrid. Use case: Capitalisation Classifier (AIU-OGU-01). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniGrid. Use case: Capitalisation Classifier (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniGrid. Use case: Capitalisation Classifier (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OGU-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OGU-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OGU-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniGrid. Use case: Duplicate Asset Finder (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniGrid. Use case: Duplicate Asset Finder (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the new wind farm. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Asset Master Data Steward at OmniGrid. Use case: Duplicate Asset Finder (AIU-OGU-02). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniGrid. Use case: Duplicate Asset Finder (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniGrid. Use case: Duplicate Asset Finder (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OGU-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OGU-R02). Lists capital receipts not yet capitalised at period end.

### PR-OGU-011 Explain

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Uncapitalised Receipt Watcher (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Uncapitalised Receipt Watcher (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the transmission network. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Uncapitalised Receipt Watcher (AIU-OGU-03). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Uncapitalised Receipt Watcher (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Uncapitalised Receipt Watcher (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OGU-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OGU-R03). Flags assets under construction with no recent postings.

### PR-OGU-016 Explain

```
Role: you assist the Capital Projects Controller at OmniGrid. Use case: Stale Project Watcher (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Capital Projects Controller at OmniGrid. Use case: Stale Project Watcher (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the meter replacement programme. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Capital Projects Controller at OmniGrid. Use case: Stale Project Watcher (AIU-OGU-04). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniGrid. Use case: Stale Project Watcher (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniGrid. Use case: Stale Project Watcher (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OGU-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OGU-R02). Checks the depreciation run for errors and unusual changes.

### PR-OGU-021 Explain

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Depreciation Run Checker (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Depreciation Run Checker (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the new wind farm. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Depreciation Run Checker (AIU-OGU-05). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Depreciation Run Checker (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Depreciation Run Checker (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OGU-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OGU-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OGU-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Useful Life Reviewer (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Useful Life Reviewer (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the transmission network. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Useful Life Reviewer (AIU-OGU-06). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Useful Life Reviewer (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Useful Life Reviewer (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OGU-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OGU-R08). Flags signs of impairment from condition, usage and market data.

### PR-OGU-031 Explain

```
Role: you assist the Group Reporting Lead at OmniGrid. Use case: Impairment Signal Detector (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Group Reporting Lead at OmniGrid. Use case: Impairment Signal Detector (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the meter replacement programme. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Group Reporting Lead at OmniGrid. Use case: Impairment Signal Detector (AIU-OGU-07). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniGrid. Use case: Impairment Signal Detector (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniGrid. Use case: Impairment Signal Detector (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OGU-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OGU-A03). Extracts term, payments and options from lease contracts for review.

### PR-OGU-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniGrid. Use case: Lease Term Extractor (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniGrid. Use case: Lease Term Extractor (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the new wind farm. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniGrid. Use case: Lease Term Extractor (AIU-OGU-08). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniGrid. Use case: Lease Term Extractor (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniGrid. Use case: Lease Term Extractor (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OGU-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OGU-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OGU-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniGrid. Use case: Verification Scan Matcher (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniGrid. Use case: Verification Scan Matcher (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the transmission network. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniGrid. Use case: Verification Scan Matcher (AIU-OGU-09). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniGrid. Use case: Verification Scan Matcher (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniGrid. Use case: Verification Scan Matcher (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OGU-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OGU-R02). Checks each disposal has its evidence attached.

### PR-OGU-046 Explain

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Disposal Evidence Checker (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Disposal Evidence Checker (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the meter replacement programme. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Disposal Evidence Checker (AIU-OGU-10). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Disposal Evidence Checker (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Asset Accountant at OmniGrid. Use case: Disposal Evidence Checker (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OGU-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OGU-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Asset Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Asset Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the new wind farm. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Asset Measures Narrator (AIU-OGU-11). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Asset Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniGrid. Use case: Asset Measures Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OGU-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Site Fairness Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Site Fairness Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the transmission network. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Site Fairness Auditor (AIU-OGU-12). Check the draft below against IFRS asset rules, regulatory asset base rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Site Fairness Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Site Fairness Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
