# OmniCapital AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OCF-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OCF-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniCapital. Use case: Capitalisation Classifier (AIU-OCF-01). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniCapital. Use case: Capitalisation Classifier (AIU-OCF-01). Using only the approved inputs below, draft the output for asset and wealth management entities for the capitalised software. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniCapital. Use case: Capitalisation Classifier (AIU-OCF-01). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniCapital. Use case: Capitalisation Classifier (AIU-OCF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniCapital. Use case: Capitalisation Classifier (AIU-OCF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OCF-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OCF-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OCF-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniCapital. Use case: Duplicate Asset Finder (AIU-OCF-02). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniCapital. Use case: Duplicate Asset Finder (AIU-OCF-02). Using only the approved inputs below, draft the output for insurance entities for the data centre hardware. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the Asset Master Data Steward at OmniCapital. Use case: Duplicate Asset Finder (AIU-OCF-02). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniCapital. Use case: Duplicate Asset Finder (AIU-OCF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniCapital. Use case: Duplicate Asset Finder (AIU-OCF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OCF-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OCF-R02). Lists capital receipts not yet capitalised at period end.

### PR-OCF-011 Explain

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Uncapitalised Receipt Watcher (AIU-OCF-03). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Uncapitalised Receipt Watcher (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking entities for the branch network buildings. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Uncapitalised Receipt Watcher (AIU-OCF-03). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Uncapitalised Receipt Watcher (AIU-OCF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Uncapitalised Receipt Watcher (AIU-OCF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OCF-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OCF-R03). Flags assets under construction with no recent postings.

### PR-OCF-016 Explain

```
Role: you assist the Capital Projects Controller at OmniCapital. Use case: Stale Project Watcher (AIU-OCF-04). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the Capital Projects Controller at OmniCapital. Use case: Stale Project Watcher (AIU-OCF-04). Using only the approved inputs below, draft the output for asset and wealth management entities for the capitalised software. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the Capital Projects Controller at OmniCapital. Use case: Stale Project Watcher (AIU-OCF-04). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniCapital. Use case: Stale Project Watcher (AIU-OCF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniCapital. Use case: Stale Project Watcher (AIU-OCF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OCF-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OCF-R02). Checks the depreciation run for errors and unusual changes.

### PR-OCF-021 Explain

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Depreciation Run Checker (AIU-OCF-05). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Depreciation Run Checker (AIU-OCF-05). Using only the approved inputs below, draft the output for insurance entities for the data centre hardware. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Depreciation Run Checker (AIU-OCF-05). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Depreciation Run Checker (AIU-OCF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Depreciation Run Checker (AIU-OCF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OCF-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OCF-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OCF-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Useful Life Reviewer (AIU-OCF-06). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Useful Life Reviewer (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking entities for the branch network buildings. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Useful Life Reviewer (AIU-OCF-06). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Useful Life Reviewer (AIU-OCF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Useful Life Reviewer (AIU-OCF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OCF-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OCF-R08). Flags signs of impairment from condition, usage and market data.

### PR-OCF-031 Explain

```
Role: you assist the Group Reporting Lead at OmniCapital. Use case: Impairment Signal Detector (AIU-OCF-07). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the Group Reporting Lead at OmniCapital. Use case: Impairment Signal Detector (AIU-OCF-07). Using only the approved inputs below, draft the output for asset and wealth management entities for the capitalised software. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the Group Reporting Lead at OmniCapital. Use case: Impairment Signal Detector (AIU-OCF-07). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniCapital. Use case: Impairment Signal Detector (AIU-OCF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniCapital. Use case: Impairment Signal Detector (AIU-OCF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OCF-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OCF-A03). Extracts term, payments and options from lease contracts for review.

### PR-OCF-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniCapital. Use case: Lease Term Extractor (AIU-OCF-08). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniCapital. Use case: Lease Term Extractor (AIU-OCF-08). Using only the approved inputs below, draft the output for insurance entities for the data centre hardware. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniCapital. Use case: Lease Term Extractor (AIU-OCF-08). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniCapital. Use case: Lease Term Extractor (AIU-OCF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniCapital. Use case: Lease Term Extractor (AIU-OCF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OCF-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OCF-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OCF-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniCapital. Use case: Verification Scan Matcher (AIU-OCF-09). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniCapital. Use case: Verification Scan Matcher (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking entities for the branch network buildings. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniCapital. Use case: Verification Scan Matcher (AIU-OCF-09). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniCapital. Use case: Verification Scan Matcher (AIU-OCF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniCapital. Use case: Verification Scan Matcher (AIU-OCF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OCF-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OCF-R02). Checks each disposal has its evidence attached.

### PR-OCF-046 Explain

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Disposal Evidence Checker (AIU-OCF-10). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Disposal Evidence Checker (AIU-OCF-10). Using only the approved inputs below, draft the output for asset and wealth management entities for the capitalised software. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Disposal Evidence Checker (AIU-OCF-10). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Disposal Evidence Checker (AIU-OCF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Asset Accountant at OmniCapital. Use case: Disposal Evidence Checker (AIU-OCF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OCF-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OCF-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OCF-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Asset Measures Narrator (AIU-OCF-11). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Asset Measures Narrator (AIU-OCF-11). Using only the approved inputs below, draft the output for insurance entities for the data centre hardware. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Asset Measures Narrator (AIU-OCF-11). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Asset Measures Narrator (AIU-OCF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniCapital. Use case: Asset Measures Narrator (AIU-OCF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OCF-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Site Fairness Auditor (AIU-OCF-12). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Site Fairness Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking entities for the branch network buildings. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Site Fairness Auditor (AIU-OCF-12). Check the draft below against IFRS asset and lease rules, software capitalisation rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Site Fairness Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Site Fairness Auditor (AIU-OCF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
