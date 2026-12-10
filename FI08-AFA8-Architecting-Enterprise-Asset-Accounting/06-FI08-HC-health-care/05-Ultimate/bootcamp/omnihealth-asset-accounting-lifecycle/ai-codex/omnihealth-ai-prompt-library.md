# OmniHealth AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OHS-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OHS-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniHealth. Use case: Capitalisation Classifier (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniHealth. Use case: Capitalisation Classifier (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the medical equipment leases. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniHealth. Use case: Capitalisation Classifier (AIU-OHS-01). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniHealth. Use case: Capitalisation Classifier (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniHealth. Use case: Capitalisation Classifier (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OHS-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OHS-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OHS-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniHealth. Use case: Duplicate Asset Finder (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniHealth. Use case: Duplicate Asset Finder (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the hospital building works. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the Asset Master Data Steward at OmniHealth. Use case: Duplicate Asset Finder (AIU-OHS-02). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniHealth. Use case: Duplicate Asset Finder (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniHealth. Use case: Duplicate Asset Finder (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OHS-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OHS-R02). Lists capital receipts not yet capitalised at period end.

### PR-OHS-011 Explain

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Uncapitalised Receipt Watcher (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Uncapitalised Receipt Watcher (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the new MRI scanner. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Uncapitalised Receipt Watcher (AIU-OHS-03). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Uncapitalised Receipt Watcher (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Uncapitalised Receipt Watcher (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OHS-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OHS-R03). Flags assets under construction with no recent postings.

### PR-OHS-016 Explain

```
Role: you assist the Capital Projects Controller at OmniHealth. Use case: Stale Project Watcher (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Capital Projects Controller at OmniHealth. Use case: Stale Project Watcher (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the medical equipment leases. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Capital Projects Controller at OmniHealth. Use case: Stale Project Watcher (AIU-OHS-04). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniHealth. Use case: Stale Project Watcher (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniHealth. Use case: Stale Project Watcher (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OHS-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OHS-R02). Checks the depreciation run for errors and unusual changes.

### PR-OHS-021 Explain

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Depreciation Run Checker (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Depreciation Run Checker (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the hospital building works. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Depreciation Run Checker (AIU-OHS-05). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Depreciation Run Checker (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Depreciation Run Checker (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OHS-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OHS-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OHS-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Useful Life Reviewer (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Useful Life Reviewer (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the new MRI scanner. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Useful Life Reviewer (AIU-OHS-06). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Useful Life Reviewer (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Useful Life Reviewer (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OHS-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OHS-R08). Flags signs of impairment from condition, usage and market data.

### PR-OHS-031 Explain

```
Role: you assist the Group Reporting Lead at OmniHealth. Use case: Impairment Signal Detector (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Group Reporting Lead at OmniHealth. Use case: Impairment Signal Detector (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the medical equipment leases. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Group Reporting Lead at OmniHealth. Use case: Impairment Signal Detector (AIU-OHS-07). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniHealth. Use case: Impairment Signal Detector (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniHealth. Use case: Impairment Signal Detector (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OHS-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OHS-A03). Extracts term, payments and options from lease contracts for review.

### PR-OHS-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniHealth. Use case: Lease Term Extractor (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniHealth. Use case: Lease Term Extractor (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the hospital building works. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniHealth. Use case: Lease Term Extractor (AIU-OHS-08). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniHealth. Use case: Lease Term Extractor (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniHealth. Use case: Lease Term Extractor (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OHS-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OHS-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OHS-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniHealth. Use case: Verification Scan Matcher (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniHealth. Use case: Verification Scan Matcher (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the new MRI scanner. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniHealth. Use case: Verification Scan Matcher (AIU-OHS-09). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniHealth. Use case: Verification Scan Matcher (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniHealth. Use case: Verification Scan Matcher (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OHS-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OHS-R02). Checks each disposal has its evidence attached.

### PR-OHS-046 Explain

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Disposal Evidence Checker (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Disposal Evidence Checker (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the medical equipment leases. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Disposal Evidence Checker (AIU-OHS-10). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Disposal Evidence Checker (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Asset Accountant at OmniHealth. Use case: Disposal Evidence Checker (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OHS-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OHS-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OHS-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Asset Measures Narrator (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Asset Measures Narrator (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the hospital building works. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Asset Measures Narrator (AIU-OHS-11). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Asset Measures Narrator (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniHealth. Use case: Asset Measures Narrator (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OHS-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Site Fairness Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Site Fairness Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the new MRI scanner. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Site Fairness Auditor (AIU-OHS-12). Check the draft below against IFRS asset and lease rules, grant accounting rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Site Fairness Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Site Fairness Auditor (AIU-OHS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
