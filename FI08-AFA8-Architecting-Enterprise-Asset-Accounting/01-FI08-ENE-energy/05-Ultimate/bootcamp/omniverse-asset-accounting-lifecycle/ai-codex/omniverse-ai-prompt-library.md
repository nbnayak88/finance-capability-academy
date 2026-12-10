# OmniVerse AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OVE-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OVE-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniVerse. Use case: Capitalisation Classifier (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniVerse. Use case: Capitalisation Classifier (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the decommissioning provision. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniVerse. Use case: Capitalisation Classifier (AIU-OVE-01). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniVerse. Use case: Capitalisation Classifier (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniVerse. Use case: Capitalisation Classifier (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OVE-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OVE-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OVE-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniVerse. Use case: Duplicate Asset Finder (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniVerse. Use case: Duplicate Asset Finder (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the refinery turnaround spend. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Asset Master Data Steward at OmniVerse. Use case: Duplicate Asset Finder (AIU-OVE-02). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniVerse. Use case: Duplicate Asset Finder (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniVerse. Use case: Duplicate Asset Finder (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OVE-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OVE-R02). Lists capital receipts not yet capitalised at period end.

### PR-OVE-011 Explain

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Uncapitalised Receipt Watcher (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Uncapitalised Receipt Watcher (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the new offshore platform. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Uncapitalised Receipt Watcher (AIU-OVE-03). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Uncapitalised Receipt Watcher (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Uncapitalised Receipt Watcher (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OVE-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OVE-R03). Flags assets under construction with no recent postings.

### PR-OVE-016 Explain

```
Role: you assist the Capital Projects Controller at OmniVerse. Use case: Stale Project Watcher (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Capital Projects Controller at OmniVerse. Use case: Stale Project Watcher (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the decommissioning provision. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Capital Projects Controller at OmniVerse. Use case: Stale Project Watcher (AIU-OVE-04). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniVerse. Use case: Stale Project Watcher (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniVerse. Use case: Stale Project Watcher (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OVE-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OVE-R02). Checks the depreciation run for errors and unusual changes.

### PR-OVE-021 Explain

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Depreciation Run Checker (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Depreciation Run Checker (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the refinery turnaround spend. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Depreciation Run Checker (AIU-OVE-05). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Depreciation Run Checker (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Depreciation Run Checker (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OVE-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OVE-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OVE-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Useful Life Reviewer (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Useful Life Reviewer (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the new offshore platform. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Useful Life Reviewer (AIU-OVE-06). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Useful Life Reviewer (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Useful Life Reviewer (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OVE-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OVE-R08). Flags signs of impairment from condition, usage and market data.

### PR-OVE-031 Explain

```
Role: you assist the Group Reporting Lead at OmniVerse. Use case: Impairment Signal Detector (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Group Reporting Lead at OmniVerse. Use case: Impairment Signal Detector (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the decommissioning provision. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Group Reporting Lead at OmniVerse. Use case: Impairment Signal Detector (AIU-OVE-07). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniVerse. Use case: Impairment Signal Detector (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniVerse. Use case: Impairment Signal Detector (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OVE-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OVE-A03). Extracts term, payments and options from lease contracts for review.

### PR-OVE-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniVerse. Use case: Lease Term Extractor (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniVerse. Use case: Lease Term Extractor (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the refinery turnaround spend. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniVerse. Use case: Lease Term Extractor (AIU-OVE-08). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniVerse. Use case: Lease Term Extractor (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniVerse. Use case: Lease Term Extractor (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OVE-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OVE-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OVE-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniVerse. Use case: Verification Scan Matcher (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniVerse. Use case: Verification Scan Matcher (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the new offshore platform. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniVerse. Use case: Verification Scan Matcher (AIU-OVE-09). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniVerse. Use case: Verification Scan Matcher (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniVerse. Use case: Verification Scan Matcher (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OVE-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OVE-R02). Checks each disposal has its evidence attached.

### PR-OVE-046 Explain

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Disposal Evidence Checker (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Disposal Evidence Checker (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the decommissioning provision. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Disposal Evidence Checker (AIU-OVE-10). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Disposal Evidence Checker (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Asset Accountant at OmniVerse. Use case: Disposal Evidence Checker (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OVE-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OVE-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Asset Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Asset Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the refinery turnaround spend. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Asset Measures Narrator (AIU-OVE-11). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Asset Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniVerse. Use case: Asset Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OVE-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Site Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Site Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the new offshore platform. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Site Fairness Auditor (AIU-OVE-12). Check the draft below against IFRS asset and impairment rules, decommissioning provision rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Site Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Site Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
