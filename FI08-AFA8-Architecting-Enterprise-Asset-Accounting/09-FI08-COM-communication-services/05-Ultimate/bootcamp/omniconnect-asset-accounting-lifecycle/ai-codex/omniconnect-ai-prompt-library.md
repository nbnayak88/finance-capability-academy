# OmniConnect AI prompt library (FI08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Capitalisation Classifier (Recommend)

Owner: AI Capitalisation Checker Owner (OCN-A01). Suggests whether a purchase is capital or expense and the asset class, with reasons.

### PR-OCN-001 Explain

```
Role: you assist the AI Capitalisation Checker Owner at OmniConnect. Use case: Capitalisation Classifier (AIU-OCN-01). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the AI Capitalisation Checker Owner at OmniConnect. Use case: Capitalisation Classifier (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity entities for the spectrum licences. Mark anything you are unsure of.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the AI Capitalisation Checker Owner at OmniConnect. Use case: Capitalisation Classifier (AIU-OCN-01). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the AI Capitalisation Checker Owner at OmniConnect. Use case: Capitalisation Classifier (AIU-OCN-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the AI Capitalisation Checker Owner at OmniConnect. Use case: Capitalisation Classifier (AIU-OCN-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create an asset. The accountant decides.

Human check: AI Capitalisation Checker Owner reviews the output before any use.

## AIU-OCN-02 Duplicate Asset Finder (Monitor)

Owner: Asset Master Data Steward (OCN-R05). Flags assets that look like duplicates by description, serial or location.

### PR-OCN-006 Explain

```
Role: you assist the Asset Master Data Steward at OmniConnect. Use case: Duplicate Asset Finder (AIU-OCN-02). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the Asset Master Data Steward at OmniConnect. Use case: Duplicate Asset Finder (AIU-OCN-02). Using only the approved inputs below, draft the output for media and content entities for the fibre roll-out. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the Asset Master Data Steward at OmniConnect. Use case: Duplicate Asset Finder (AIU-OCN-02). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the Asset Master Data Steward at OmniConnect. Use case: Duplicate Asset Finder (AIU-OCN-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the Asset Master Data Steward at OmniConnect. Use case: Duplicate Asset Finder (AIU-OCN-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete assets. Reports only.

Human check: Asset Master Data Steward reviews the output before any use.

## AIU-OCN-03 Uncapitalised Receipt Watcher (Monitor)

Owner: Asset Accountant (OCN-R02). Lists capital receipts not yet capitalised at period end.

### PR-OCN-011 Explain

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Uncapitalised Receipt Watcher (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Uncapitalised Receipt Watcher (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and fixed network entities for the network towers. Mark anything you are unsure of.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Uncapitalised Receipt Watcher (AIU-OCN-03). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Uncapitalised Receipt Watcher (AIU-OCN-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Uncapitalised Receipt Watcher (AIU-OCN-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a capitalisation. Alerts only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OCN-04 Stale Project Watcher (Monitor)

Owner: Capital Projects Controller (OCN-R03). Flags assets under construction with no recent postings.

### PR-OCN-016 Explain

```
Role: you assist the Capital Projects Controller at OmniConnect. Use case: Stale Project Watcher (AIU-OCN-04). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Capital Projects Controller at OmniConnect. Use case: Stale Project Watcher (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity entities for the spectrum licences. Mark anything you are unsure of.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Capital Projects Controller at OmniConnect. Use case: Stale Project Watcher (AIU-OCN-04). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Capital Projects Controller at OmniConnect. Use case: Stale Project Watcher (AIU-OCN-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Capital Projects Controller at OmniConnect. Use case: Stale Project Watcher (AIU-OCN-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: settle a project. Alerts only; the owner explains.

Human check: Capital Projects Controller reviews the output before any use.

## AIU-OCN-05 Depreciation Run Checker (Monitor)

Owner: Asset Accountant (OCN-R02). Checks the depreciation run for errors and unusual changes.

### PR-OCN-021 Explain

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Depreciation Run Checker (AIU-OCN-05). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Depreciation Run Checker (AIU-OCN-05). Using only the approved inputs below, draft the output for media and content entities for the fibre roll-out. Mark anything you are unsure of.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Depreciation Run Checker (AIU-OCN-05). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Depreciation Run Checker (AIU-OCN-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Depreciation Run Checker (AIU-OCN-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun depreciation. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OCN-06 Useful Life Reviewer (Recommend)

Owner: Head of Fixed Assets (OCN-R01). Compares useful lives with actual replacement history and suggests reviews.

### PR-OCN-026 Explain

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Useful Life Reviewer (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Useful Life Reviewer (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and fixed network entities for the network towers. Mark anything you are unsure of.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Useful Life Reviewer (AIU-OCN-06). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Useful Life Reviewer (AIU-OCN-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Useful Life Reviewer (AIU-OCN-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a useful life. The head decides.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OCN-07 Impairment Signal Detector (Monitor)

Owner: Group Reporting Lead (OCN-R08). Flags signs of impairment from condition, usage and market data.

### PR-OCN-031 Explain

```
Role: you assist the Group Reporting Lead at OmniConnect. Use case: Impairment Signal Detector (AIU-OCN-07). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the Group Reporting Lead at OmniConnect. Use case: Impairment Signal Detector (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity entities for the spectrum licences. Mark anything you are unsure of.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the Group Reporting Lead at OmniConnect. Use case: Impairment Signal Detector (AIU-OCN-07). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the Group Reporting Lead at OmniConnect. Use case: Impairment Signal Detector (AIU-OCN-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the Group Reporting Lead at OmniConnect. Use case: Impairment Signal Detector (AIU-OCN-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an impairment. Alerts only.

Human check: Group Reporting Lead reviews the output before any use.

## AIU-OCN-08 Lease Term Extractor (Draft)

Owner: AI Lease Contract Reviewer (OCN-A03). Extracts term, payments and options from lease contracts for review.

### PR-OCN-036 Explain

```
Role: you assist the AI Lease Contract Reviewer at OmniConnect. Use case: Lease Term Extractor (AIU-OCN-08). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the AI Lease Contract Reviewer at OmniConnect. Use case: Lease Term Extractor (AIU-OCN-08). Using only the approved inputs below, draft the output for media and content entities for the fibre roll-out. Mark anything you are unsure of.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the AI Lease Contract Reviewer at OmniConnect. Use case: Lease Term Extractor (AIU-OCN-08). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the AI Lease Contract Reviewer at OmniConnect. Use case: Lease Term Extractor (AIU-OCN-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the AI Lease Contract Reviewer at OmniConnect. Use case: Lease Term Extractor (AIU-OCN-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create a lease record. The lease accountant checks.

Human check: AI Lease Contract Reviewer reviews the output before any use.

## AIU-OCN-09 Verification Scan Matcher (Monitor)

Owner: AI Asset Verification Steward (OCN-A02). Matches site scans or photos to asset records and lists items not found.

### PR-OCN-041 Explain

```
Role: you assist the AI Asset Verification Steward at OmniConnect. Use case: Verification Scan Matcher (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the AI Asset Verification Steward at OmniConnect. Use case: Verification Scan Matcher (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and fixed network entities for the network towers. Mark anything you are unsure of.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the AI Asset Verification Steward at OmniConnect. Use case: Verification Scan Matcher (AIU-OCN-09). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the AI Asset Verification Steward at OmniConnect. Use case: Verification Scan Matcher (AIU-OCN-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the AI Asset Verification Steward at OmniConnect. Use case: Verification Scan Matcher (AIU-OCN-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an asset. A person confirms on site.

Human check: AI Asset Verification Steward reviews the output before any use.

## AIU-OCN-10 Disposal Evidence Checker (Monitor)

Owner: Asset Accountant (OCN-R02). Checks each disposal has its evidence attached.

### PR-OCN-046 Explain

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Disposal Evidence Checker (AIU-OCN-10). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Disposal Evidence Checker (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity entities for the spectrum licences. Mark anything you are unsure of.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Disposal Evidence Checker (AIU-OCN-10). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Disposal Evidence Checker (AIU-OCN-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Asset Accountant at OmniConnect. Use case: Disposal Evidence Checker (AIU-OCN-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a disposal. Reports only.

Human check: Asset Accountant reviews the output before any use.

## AIU-OCN-11 Asset Measures Narrator (Draft)

Owner: Head of Fixed Assets (OCN-R01). Drafts a reading of unsettled projects, verification and close time, labelling scenario and measured figures.

### PR-OCN-051 Explain

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Asset Measures Narrator (AIU-OCN-11). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Asset Measures Narrator (AIU-OCN-11). Using only the approved inputs below, draft the output for media and content entities for the fibre roll-out. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Asset Measures Narrator (AIU-OCN-11). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Asset Measures Narrator (AIU-OCN-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the Head of Fixed Assets at OmniConnect. Use case: Asset Measures Narrator (AIU-OCN-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Fixed Assets reviews the output before any use.

## AIU-OCN-12 Site Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A04). Checks whether verification and scan checks treat some sites less fairly than others.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Site Fairness Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Site Fairness Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and fixed network entities for the network towers. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Site Fairness Auditor (AIU-OCN-12). Check the draft below against IFRS asset, intangible and lease rules, and capital approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Site Fairness Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Site Fairness Auditor (AIU-OCN-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
