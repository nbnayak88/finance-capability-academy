# OmniTech AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OTS-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OTS-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OTS-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniTech. Use case: Capitalisation Classifier (AIU-OTS-01). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OTS-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniTech. Use case: Capitalisation Classifier (AIU-OTS-01). Using only the approved inputs below, draft the output for hardware and partner resale entities for the office leases. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OTS-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniTech. Use case: Capitalisation Classifier (AIU-OTS-01). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OTS-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniTech. Use case: Capitalisation Classifier (AIU-OTS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OTS-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniTech. Use case: Capitalisation Classifier (AIU-OTS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OTS-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OTS-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OTS-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniTech. Use case: Duplicate Asset Finder (AIU-OTS-02). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OTS-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniTech. Use case: Duplicate Asset Finder (AIU-OTS-02). Using only the approved inputs below, draft the output for managed services entities for the server fleet. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OTS-008 Check

```
Role: you assist the Asset Master Data Steward at OmniTech. Use case: Duplicate Asset Finder (AIU-OTS-02). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OTS-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniTech. Use case: Duplicate Asset Finder (AIU-OTS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OTS-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniTech. Use case: Duplicate Asset Finder (AIU-OTS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OTS-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OTS-R02). Lists capital receipts not yet capitalised at period end.

### PR-OTS-011 Explain

```
Role: you assist the Asset Accountant at OmniTech. Use case: Uncapitalised Receipt Watcher (AIU-OTS-03). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-012 Draft

```
Role: you assist the Asset Accountant at OmniTech. Use case: Uncapitalised Receipt Watcher (AIU-OTS-03). Using only the approved inputs below, draft the output for software subscription entities for the capitalised development costs. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-013 Check

```
Role: you assist the Asset Accountant at OmniTech. Use case: Uncapitalised Receipt Watcher (AIU-OTS-03). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-014 Explain a result

```
Role: you assist the Asset Accountant at OmniTech. Use case: Uncapitalised Receipt Watcher (AIU-OTS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-015 Escalate

```
Role: you assist the Asset Accountant at OmniTech. Use case: Uncapitalised Receipt Watcher (AIU-OTS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OTS-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OTS-R03). Flags assets under construction with no recent postings.

### PR-OTS-016 Explain

```
Role: you assist the Capital Projects Controller at OmniTech. Use case: Stale Project Watcher (AIU-OTS-04). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OTS-017 Draft

```
Role: you assist the Capital Projects Controller at OmniTech. Use case: Stale Project Watcher (AIU-OTS-04). Using only the approved inputs below, draft the output for hardware and partner resale entities for the office leases. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OTS-018 Check

```
Role: you assist the Capital Projects Controller at OmniTech. Use case: Stale Project Watcher (AIU-OTS-04). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OTS-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniTech. Use case: Stale Project Watcher (AIU-OTS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OTS-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniTech. Use case: Stale Project Watcher (AIU-OTS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OTS-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OTS-R02). Checks the depreciation run for errors and unusual changes.

### PR-OTS-021 Explain

```
Role: you assist the Asset Accountant at OmniTech. Use case: Depreciation Run Checker (AIU-OTS-05). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-022 Draft

```
Role: you assist the Asset Accountant at OmniTech. Use case: Depreciation Run Checker (AIU-OTS-05). Using only the approved inputs below, draft the output for managed services entities for the server fleet. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-023 Check

```
Role: you assist the Asset Accountant at OmniTech. Use case: Depreciation Run Checker (AIU-OTS-05). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-024 Explain a result

```
Role: you assist the Asset Accountant at OmniTech. Use case: Depreciation Run Checker (AIU-OTS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-025 Escalate

```
Role: you assist the Asset Accountant at OmniTech. Use case: Depreciation Run Checker (AIU-OTS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OTS-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OTS-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OTS-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Useful Life Reviewer (AIU-OTS-06). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Useful Life Reviewer (AIU-OTS-06). Using only the approved inputs below, draft the output for software subscription entities for the capitalised development costs. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-028 Check

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Useful Life Reviewer (AIU-OTS-06). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Useful Life Reviewer (AIU-OTS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Useful Life Reviewer (AIU-OTS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OTS-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OTS-R08). Flags signs of impairment from condition, usage and market data.

### PR-OTS-031 Explain

```
Role: you assist the Group Reporting Lead at OmniTech. Use case: Impairment Signal Detector (AIU-OTS-07). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OTS-032 Draft

```
Role: you assist the Group Reporting Lead at OmniTech. Use case: Impairment Signal Detector (AIU-OTS-07). Using only the approved inputs below, draft the output for hardware and partner resale entities for the office leases. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OTS-033 Check

```
Role: you assist the Group Reporting Lead at OmniTech. Use case: Impairment Signal Detector (AIU-OTS-07). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OTS-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniTech. Use case: Impairment Signal Detector (AIU-OTS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OTS-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniTech. Use case: Impairment Signal Detector (AIU-OTS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OTS-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OTS-A03). Extracts term, payments and options from lease contracts for review.

### PR-OTS-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniTech. Use case: Lease Term Extractor (AIU-OTS-08). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OTS-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniTech. Use case: Lease Term Extractor (AIU-OTS-08). Using only the approved inputs below, draft the output for managed services entities for the server fleet. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OTS-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniTech. Use case: Lease Term Extractor (AIU-OTS-08). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OTS-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniTech. Use case: Lease Term Extractor (AIU-OTS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OTS-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniTech. Use case: Lease Term Extractor (AIU-OTS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OTS-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OTS-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OTS-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniTech. Use case: Verification Scan Matcher (AIU-OTS-09). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OTS-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniTech. Use case: Verification Scan Matcher (AIU-OTS-09). Using only the approved inputs below, draft the output for software subscription entities for the capitalised development costs. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OTS-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniTech. Use case: Verification Scan Matcher (AIU-OTS-09). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OTS-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniTech. Use case: Verification Scan Matcher (AIU-OTS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OTS-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniTech. Use case: Verification Scan Matcher (AIU-OTS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OTS-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OTS-R02). Checks each disposal has its evidence attached.

### PR-OTS-046 Explain

```
Role: you assist the Asset Accountant at OmniTech. Use case: Disposal Evidence Checker (AIU-OTS-10). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-047 Draft

```
Role: you assist the Asset Accountant at OmniTech. Use case: Disposal Evidence Checker (AIU-OTS-10). Using only the approved inputs below, draft the output for hardware and partner resale entities for the office leases. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-048 Check

```
Role: you assist the Asset Accountant at OmniTech. Use case: Disposal Evidence Checker (AIU-OTS-10). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-049 Explain a result

```
Role: you assist the Asset Accountant at OmniTech. Use case: Disposal Evidence Checker (AIU-OTS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OTS-050 Escalate

```
Role: you assist the Asset Accountant at OmniTech. Use case: Disposal Evidence Checker (AIU-OTS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OTS-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OTS-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OTS-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Asset Measures Narrator (AIU-OTS-11). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Asset Measures Narrator (AIU-OTS-11). Using only the approved inputs below, draft the output for managed services entities for the server fleet. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-053 Check

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Asset Measures Narrator (AIU-OTS-11). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Asset Measures Narrator (AIU-OTS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OTS-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniTech. Use case: Asset Measures Narrator (AIU-OTS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OTS-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OTS-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OTS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Site Fairness Auditor (AIU-OTS-12). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Site Fairness Auditor (AIU-OTS-12). Using only the approved inputs below, draft the output for software subscription entities for the capitalised development costs. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Site Fairness Auditor (AIU-OTS-12). Check the draft below against IFRS development cost rules, lease rules and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Site Fairness Auditor (AIU-OTS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Site Fairness Auditor (AIU-OTS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
