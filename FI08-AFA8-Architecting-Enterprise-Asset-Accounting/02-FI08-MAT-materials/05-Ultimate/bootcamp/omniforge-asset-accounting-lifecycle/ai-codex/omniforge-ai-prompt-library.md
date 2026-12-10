# OmniForge AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OMF-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OMF-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniForge. Use case: Capitalisation Classifier (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniForge. Use case: Capitalisation Classifier (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals entities for the mining equipment fleet. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniForge. Use case: Capitalisation Classifier (AIU-OMF-01). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniForge. Use case: Capitalisation Classifier (AIU-OMF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniForge. Use case: Capitalisation Classifier (AIU-OMF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OMF-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OMF-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OMF-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniForge. Use case: Duplicate Asset Finder (AIU-OMF-02). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniForge. Use case: Duplicate Asset Finder (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals entities for the furnace relining. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Asset Master Data Steward at OmniForge. Use case: Duplicate Asset Finder (AIU-OMF-02). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniForge. Use case: Duplicate Asset Finder (AIU-OMF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniForge. Use case: Duplicate Asset Finder (AIU-OMF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OMF-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OMF-R02). Lists capital receipts not yet capitalised at period end.

### PR-OMF-011 Explain

```
Role: you assist the Asset Accountant at OmniForge. Use case: Uncapitalised Receipt Watcher (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the Asset Accountant at OmniForge. Use case: Uncapitalised Receipt Watcher (AIU-OMF-03). Using only the approved inputs below, draft the output for cement and aggregates plants for the new kiln line. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the Asset Accountant at OmniForge. Use case: Uncapitalised Receipt Watcher (AIU-OMF-03). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the Asset Accountant at OmniForge. Use case: Uncapitalised Receipt Watcher (AIU-OMF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the Asset Accountant at OmniForge. Use case: Uncapitalised Receipt Watcher (AIU-OMF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OMF-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OMF-R03). Flags assets under construction with no recent postings.

### PR-OMF-016 Explain

```
Role: you assist the Capital Projects Controller at OmniForge. Use case: Stale Project Watcher (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the Capital Projects Controller at OmniForge. Use case: Stale Project Watcher (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals entities for the mining equipment fleet. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the Capital Projects Controller at OmniForge. Use case: Stale Project Watcher (AIU-OMF-04). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniForge. Use case: Stale Project Watcher (AIU-OMF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniForge. Use case: Stale Project Watcher (AIU-OMF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OMF-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OMF-R02). Checks the depreciation run for errors and unusual changes.

### PR-OMF-021 Explain

```
Role: you assist the Asset Accountant at OmniForge. Use case: Depreciation Run Checker (AIU-OMF-05). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the Asset Accountant at OmniForge. Use case: Depreciation Run Checker (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals entities for the furnace relining. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the Asset Accountant at OmniForge. Use case: Depreciation Run Checker (AIU-OMF-05). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the Asset Accountant at OmniForge. Use case: Depreciation Run Checker (AIU-OMF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the Asset Accountant at OmniForge. Use case: Depreciation Run Checker (AIU-OMF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OMF-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OMF-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OMF-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Useful Life Reviewer (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Useful Life Reviewer (AIU-OMF-06). Using only the approved inputs below, draft the output for cement and aggregates plants for the new kiln line. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Useful Life Reviewer (AIU-OMF-06). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Useful Life Reviewer (AIU-OMF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Useful Life Reviewer (AIU-OMF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OMF-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OMF-R08). Flags signs of impairment from condition, usage and market data.

### PR-OMF-031 Explain

```
Role: you assist the Group Reporting Lead at OmniForge. Use case: Impairment Signal Detector (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the Group Reporting Lead at OmniForge. Use case: Impairment Signal Detector (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals entities for the mining equipment fleet. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the Group Reporting Lead at OmniForge. Use case: Impairment Signal Detector (AIU-OMF-07). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniForge. Use case: Impairment Signal Detector (AIU-OMF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniForge. Use case: Impairment Signal Detector (AIU-OMF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OMF-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OMF-A03). Extracts term, payments and options from lease contracts for review.

### PR-OMF-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniForge. Use case: Lease Term Extractor (AIU-OMF-08). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniForge. Use case: Lease Term Extractor (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals entities for the furnace relining. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniForge. Use case: Lease Term Extractor (AIU-OMF-08). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniForge. Use case: Lease Term Extractor (AIU-OMF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniForge. Use case: Lease Term Extractor (AIU-OMF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OMF-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OMF-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OMF-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniForge. Use case: Verification Scan Matcher (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniForge. Use case: Verification Scan Matcher (AIU-OMF-09). Using only the approved inputs below, draft the output for cement and aggregates plants for the new kiln line. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniForge. Use case: Verification Scan Matcher (AIU-OMF-09). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniForge. Use case: Verification Scan Matcher (AIU-OMF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniForge. Use case: Verification Scan Matcher (AIU-OMF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OMF-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OMF-R02). Checks each disposal has its evidence attached.

### PR-OMF-046 Explain

```
Role: you assist the Asset Accountant at OmniForge. Use case: Disposal Evidence Checker (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Asset Accountant at OmniForge. Use case: Disposal Evidence Checker (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals entities for the mining equipment fleet. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Asset Accountant at OmniForge. Use case: Disposal Evidence Checker (AIU-OMF-10). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Asset Accountant at OmniForge. Use case: Disposal Evidence Checker (AIU-OMF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Asset Accountant at OmniForge. Use case: Disposal Evidence Checker (AIU-OMF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OMF-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OMF-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OMF-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Asset Measures Narrator (AIU-OMF-11). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Asset Measures Narrator (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals entities for the furnace relining. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Asset Measures Narrator (AIU-OMF-11). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Asset Measures Narrator (AIU-OMF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniForge. Use case: Asset Measures Narrator (AIU-OMF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OMF-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OMF-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OMF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Site Fairness Auditor (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Site Fairness Auditor (AIU-OMF-12). Using only the approved inputs below, draft the output for cement and aggregates plants for the new kiln line. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Site Fairness Auditor (AIU-OMF-12). Check the draft below against IFRS asset rules, component accounting and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Site Fairness Auditor (AIU-OMF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Site Fairness Auditor (AIU-OMF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
