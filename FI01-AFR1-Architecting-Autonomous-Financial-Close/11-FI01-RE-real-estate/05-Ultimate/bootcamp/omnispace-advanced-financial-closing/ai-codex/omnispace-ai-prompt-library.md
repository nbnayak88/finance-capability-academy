# OmniSpace AI prompt library (FI01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Close Calendar Risk Assistant (Monitor)

Owner: Group Financial Controller (OSP-R01). Watches task progress against the critical path and flags tasks likely to be late, with the reason.

### PR-OSP-001 Explain

```
Role: you assist the Group Financial Controller at OmniSpace. Use case: Close Calendar Risk Assistant (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Group Financial Controller at OmniSpace. Use case: Close Calendar Risk Assistant (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the investment property valuation report. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Group Financial Controller at OmniSpace. Use case: Close Calendar Risk Assistant (AIU-OSP-01). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Group Financial Controller at OmniSpace. Use case: Close Calendar Risk Assistant (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Group Financial Controller at OmniSpace. Use case: Close Calendar Risk Assistant (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

## AIU-OSP-02 Cutoff Exception Finder (Recommend)

Owner: Close Process Owner (OSP-R02). Lists postings near the cutoff date that may belong to the other period, with the evidence for each.

### PR-OSP-006 Explain

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Cutoff Exception Finder (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Cutoff Exception Finder (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the rent roll and lease incentive schedule. Mark anything you are unsure of.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Cutoff Exception Finder (AIU-OSP-02). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Cutoff Exception Finder (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Cutoff Exception Finder (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

## AIU-OSP-03 Accrual Proposal Drafter (Draft)

Owner: General Ledger Accountant (OSP-R04). Drafts recurring accrual proposals from approved rules and open purchase orders, with the method shown.

### PR-OSP-011 Explain

```
Role: you assist the General Ledger Accountant at OmniSpace. Use case: Accrual Proposal Drafter (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the General Ledger Accountant at OmniSpace. Use case: Accrual Proposal Drafter (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly property results pack. Mark anything you are unsure of.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the General Ledger Accountant at OmniSpace. Use case: Accrual Proposal Drafter (AIU-OSP-03). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the General Ledger Accountant at OmniSpace. Use case: Accrual Proposal Drafter (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the General Ledger Accountant at OmniSpace. Use case: Accrual Proposal Drafter (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

## AIU-OSP-04 Intercompany Difference Explainer (Recommend)

Owner: Intercompany Accountant (OSP-R06). Proposes the likely cause of each intercompany difference and the document that explains it.

### PR-OSP-016 Explain

```
Role: you assist the Intercompany Accountant at OmniSpace. Use case: Intercompany Difference Explainer (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Intercompany Accountant at OmniSpace. Use case: Intercompany Difference Explainer (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the investment property valuation report. Mark anything you are unsure of.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Intercompany Accountant at OmniSpace. Use case: Intercompany Difference Explainer (AIU-OSP-04). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Intercompany Accountant at OmniSpace. Use case: Intercompany Difference Explainer (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Intercompany Accountant at OmniSpace. Use case: Intercompany Difference Explainer (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

## AIU-OSP-05 Reconciliation Matching Assistant (Act with approval)

Owner: AI Reconciliation Matching Steward (OSP-A02). Matches transactions to statements and ledger items using approved rules, and proposes certifications for low-risk accounts.

### PR-OSP-021 Explain

```
Role: you assist the AI Reconciliation Matching Steward at OmniSpace. Use case: Reconciliation Matching Assistant (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Reconciliation Matching Steward at OmniSpace. Use case: Reconciliation Matching Assistant (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the rent roll and lease incentive schedule. Mark anything you are unsure of.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Reconciliation Matching Steward at OmniSpace. Use case: Reconciliation Matching Assistant (AIU-OSP-05). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Reconciliation Matching Steward at OmniSpace. Use case: Reconciliation Matching Assistant (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Reconciliation Matching Steward at OmniSpace. Use case: Reconciliation Matching Assistant (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

## AIU-OSP-06 Journal Anomaly Detector (Monitor)

Owner: AI Journal Anomaly Reviewer (OSP-A03). Flags manual journals that are unusual by amount, timing, account or preparer.

### PR-OSP-026 Explain

```
Role: you assist the AI Journal Anomaly Reviewer at OmniSpace. Use case: Journal Anomaly Detector (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the AI Journal Anomaly Reviewer at OmniSpace. Use case: Journal Anomaly Detector (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly property results pack. Mark anything you are unsure of.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the AI Journal Anomaly Reviewer at OmniSpace. Use case: Journal Anomaly Detector (AIU-OSP-06). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the AI Journal Anomaly Reviewer at OmniSpace. Use case: Journal Anomaly Detector (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the AI Journal Anomaly Reviewer at OmniSpace. Use case: Journal Anomaly Detector (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

## AIU-OSP-07 Valuation Movement Narrator (Draft)

Owner: Entity Controller (OSP-R03). Drafts a plain explanation of currency, inventory and provision movements above threshold.

### PR-OSP-031 Explain

```
Role: you assist the Entity Controller at OmniSpace. Use case: Valuation Movement Narrator (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Entity Controller at OmniSpace. Use case: Valuation Movement Narrator (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the investment property valuation report. Mark anything you are unsure of.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Entity Controller at OmniSpace. Use case: Valuation Movement Narrator (AIU-OSP-07). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Entity Controller at OmniSpace. Use case: Valuation Movement Narrator (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Entity Controller at OmniSpace. Use case: Valuation Movement Narrator (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

## AIU-OSP-08 Consolidation Validation Checker (Recommend)

Owner: Group Consolidation Manager (OSP-R07). Checks entity data packages against validation rules and lists what fails and why.

### PR-OSP-036 Explain

```
Role: you assist the Group Consolidation Manager at OmniSpace. Use case: Consolidation Validation Checker (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Group Consolidation Manager at OmniSpace. Use case: Consolidation Validation Checker (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the rent roll and lease incentive schedule. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Group Consolidation Manager at OmniSpace. Use case: Consolidation Validation Checker (AIU-OSP-08). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Group Consolidation Manager at OmniSpace. Use case: Consolidation Validation Checker (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Group Consolidation Manager at OmniSpace. Use case: Consolidation Validation Checker (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

## AIU-OSP-09 Variance Commentary Drafter (Draft)

Owner: External Reporting Manager (OSP-R08). Drafts variance commentary for the reporting pack from approved figures and owner notes.

### PR-OSP-041 Explain

```
Role: you assist the External Reporting Manager at OmniSpace. Use case: Variance Commentary Drafter (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the External Reporting Manager at OmniSpace. Use case: Variance Commentary Drafter (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly property results pack. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the External Reporting Manager at OmniSpace. Use case: Variance Commentary Drafter (AIU-OSP-09). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the External Reporting Manager at OmniSpace. Use case: Variance Commentary Drafter (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the External Reporting Manager at OmniSpace. Use case: Variance Commentary Drafter (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

## AIU-OSP-10 Audit Evidence Packager (Draft)

Owner: Internal Audit Liaison (OSP-R12). Assembles the evidence for a requested control or account into one indexed folder.

### PR-OSP-046 Explain

```
Role: you assist the Internal Audit Liaison at OmniSpace. Use case: Audit Evidence Packager (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Internal Audit Liaison at OmniSpace. Use case: Audit Evidence Packager (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the investment property valuation report. Mark anything you are unsure of.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Internal Audit Liaison at OmniSpace. Use case: Audit Evidence Packager (AIU-OSP-10). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Internal Audit Liaison at OmniSpace. Use case: Audit Evidence Packager (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Internal Audit Liaison at OmniSpace. Use case: Audit Evidence Packager (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

## AIU-OSP-11 Close Measures Narrator (Draft)

Owner: Close Process Owner (OSP-R02). Drafts a short reading of close cycle time, late tasks and manual journals, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Close Measures Narrator (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Close Measures Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the rent roll and lease incentive schedule. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Close Measures Narrator (AIU-OSP-11). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Close Measures Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Close Process Owner at OmniSpace. Use case: Close Measures Narrator (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

## AIU-OSP-12 Fairness and Workload Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether automation routes more exceptions to some entities or teams and reports the pattern.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Workload Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Workload Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly property results pack. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Workload Auditor (AIU-OSP-12). Check the draft below against IFRS 16 lessor accounting, investment property at fair value under IAS 40 and sign-off by the CFO and the valuation committee. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Workload Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Workload Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
