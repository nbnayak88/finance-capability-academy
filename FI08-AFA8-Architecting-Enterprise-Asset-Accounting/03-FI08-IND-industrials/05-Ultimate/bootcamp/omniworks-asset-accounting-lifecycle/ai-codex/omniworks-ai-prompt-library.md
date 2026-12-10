# OmniWorks AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OW-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OW-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniWorks. Use case: Capitalisation Classifier (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniWorks. Use case: Capitalisation Classifier (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee intercompany equipment transfer. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniWorks. Use case: Capitalisation Classifier (AIU-OW-01). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniWorks. Use case: Capitalisation Classifier (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniWorks. Use case: Capitalisation Classifier (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OW-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OW-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OW-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniWorks. Use case: Duplicate Asset Finder (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniWorks. Use case: Duplicate Asset Finder (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the tooling and moulds. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Asset Master Data Steward at OmniWorks. Use case: Duplicate Asset Finder (AIU-OW-02). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniWorks. Use case: Duplicate Asset Finder (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniWorks. Use case: Duplicate Asset Finder (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OW-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OW-R02). Lists capital receipts not yet capitalised at period end.

### PR-OW-011 Explain

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Uncapitalised Receipt Watcher (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Uncapitalised Receipt Watcher (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the new assembly line. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Uncapitalised Receipt Watcher (AIU-OW-03). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Uncapitalised Receipt Watcher (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Uncapitalised Receipt Watcher (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OW-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OW-R03). Flags assets under construction with no recent postings.

### PR-OW-016 Explain

```
Role: you assist the Capital Projects Controller at OmniWorks. Use case: Stale Project Watcher (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the Capital Projects Controller at OmniWorks. Use case: Stale Project Watcher (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee intercompany equipment transfer. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the Capital Projects Controller at OmniWorks. Use case: Stale Project Watcher (AIU-OW-04). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniWorks. Use case: Stale Project Watcher (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniWorks. Use case: Stale Project Watcher (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OW-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OW-R02). Checks the depreciation run for errors and unusual changes.

### PR-OW-021 Explain

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Depreciation Run Checker (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Depreciation Run Checker (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the tooling and moulds. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Depreciation Run Checker (AIU-OW-05). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Depreciation Run Checker (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Depreciation Run Checker (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OW-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OW-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OW-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Useful Life Reviewer (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Useful Life Reviewer (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the new assembly line. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Useful Life Reviewer (AIU-OW-06). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Useful Life Reviewer (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Useful Life Reviewer (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OW-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OW-R08). Flags signs of impairment from condition, usage and market data.

### PR-OW-031 Explain

```
Role: you assist the Group Reporting Lead at OmniWorks. Use case: Impairment Signal Detector (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the Group Reporting Lead at OmniWorks. Use case: Impairment Signal Detector (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee intercompany equipment transfer. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the Group Reporting Lead at OmniWorks. Use case: Impairment Signal Detector (AIU-OW-07). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniWorks. Use case: Impairment Signal Detector (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniWorks. Use case: Impairment Signal Detector (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OW-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OW-A03). Extracts term, payments and options from lease contracts for review.

### PR-OW-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniWorks. Use case: Lease Term Extractor (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniWorks. Use case: Lease Term Extractor (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the tooling and moulds. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniWorks. Use case: Lease Term Extractor (AIU-OW-08). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniWorks. Use case: Lease Term Extractor (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniWorks. Use case: Lease Term Extractor (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OW-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OW-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OW-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniWorks. Use case: Verification Scan Matcher (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniWorks. Use case: Verification Scan Matcher (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the new assembly line. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniWorks. Use case: Verification Scan Matcher (AIU-OW-09). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniWorks. Use case: Verification Scan Matcher (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniWorks. Use case: Verification Scan Matcher (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OW-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OW-R02). Checks each disposal has its evidence attached.

### PR-OW-046 Explain

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Disposal Evidence Checker (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Disposal Evidence Checker (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee intercompany equipment transfer. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Disposal Evidence Checker (AIU-OW-10). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Disposal Evidence Checker (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Asset Accountant at OmniWorks. Use case: Disposal Evidence Checker (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OW-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OW-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Asset Measures Narrator (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Asset Measures Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the tooling and moulds. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Asset Measures Narrator (AIU-OW-11). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Asset Measures Narrator (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniWorks. Use case: Asset Measures Narrator (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OW-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Site Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Site Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the new assembly line. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Site Fairness Auditor (AIU-OW-12). Check the draft below against IFRS and Indian accounting rules, transfer value rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Site Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Site Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
