# OmniHealth AI prompt library (FI01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Close Calendar Risk Assistant (Monitor)

Owner: Group Financial Controller (OHS-R01). Watches task progress against the critical path and flags tasks likely to be late, with the reason.

### PR-OHS-001 Explain

```
Role: you assist the Group Financial Controller at OmniHealth. Use case: Close Calendar Risk Assistant (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the Group Financial Controller at OmniHealth. Use case: Close Calendar Risk Assistant (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the grant and research fund report. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the Group Financial Controller at OmniHealth. Use case: Close Calendar Risk Assistant (AIU-OHS-01). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the Group Financial Controller at OmniHealth. Use case: Close Calendar Risk Assistant (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the Group Financial Controller at OmniHealth. Use case: Close Calendar Risk Assistant (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

## AIU-OHS-02 Cutoff Exception Finder (Recommend)

Owner: Close Process Owner (OHS-R02). Lists postings near the cutoff date that may belong to the other period, with the evidence for each.

### PR-OHS-006 Explain

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Cutoff Exception Finder (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Cutoff Exception Finder (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer settlement and contractual allowance schedule. Mark anything you are unsure of.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Cutoff Exception Finder (AIU-OHS-02). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Cutoff Exception Finder (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Cutoff Exception Finder (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

## AIU-OHS-03 Accrual Proposal Drafter (Draft)

Owner: General Ledger Accountant (OHS-R04). Drafts recurring accrual proposals from approved rules and open purchase orders, with the method shown.

### PR-OHS-011 Explain

```
Role: you assist the General Ledger Accountant at OmniHealth. Use case: Accrual Proposal Drafter (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the General Ledger Accountant at OmniHealth. Use case: Accrual Proposal Drafter (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the monthly service-line results pack. Mark anything you are unsure of.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the General Ledger Accountant at OmniHealth. Use case: Accrual Proposal Drafter (AIU-OHS-03). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the General Ledger Accountant at OmniHealth. Use case: Accrual Proposal Drafter (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the General Ledger Accountant at OmniHealth. Use case: Accrual Proposal Drafter (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

## AIU-OHS-04 Intercompany Difference Explainer (Recommend)

Owner: Intercompany Accountant (OHS-R06). Proposes the likely cause of each intercompany difference and the document that explains it.

### PR-OHS-016 Explain

```
Role: you assist the Intercompany Accountant at OmniHealth. Use case: Intercompany Difference Explainer (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Intercompany Accountant at OmniHealth. Use case: Intercompany Difference Explainer (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the grant and research fund report. Mark anything you are unsure of.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Intercompany Accountant at OmniHealth. Use case: Intercompany Difference Explainer (AIU-OHS-04). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Intercompany Accountant at OmniHealth. Use case: Intercompany Difference Explainer (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Intercompany Accountant at OmniHealth. Use case: Intercompany Difference Explainer (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

## AIU-OHS-05 Reconciliation Matching Assistant (Act with approval)

Owner: AI Reconciliation Matching Steward (OHS-A02). Matches transactions to statements and ledger items using approved rules, and proposes certifications for low-risk accounts.

### PR-OHS-021 Explain

```
Role: you assist the AI Reconciliation Matching Steward at OmniHealth. Use case: Reconciliation Matching Assistant (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the AI Reconciliation Matching Steward at OmniHealth. Use case: Reconciliation Matching Assistant (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer settlement and contractual allowance schedule. Mark anything you are unsure of.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the AI Reconciliation Matching Steward at OmniHealth. Use case: Reconciliation Matching Assistant (AIU-OHS-05). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the AI Reconciliation Matching Steward at OmniHealth. Use case: Reconciliation Matching Assistant (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the AI Reconciliation Matching Steward at OmniHealth. Use case: Reconciliation Matching Assistant (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

## AIU-OHS-06 Journal Anomaly Detector (Monitor)

Owner: AI Journal Anomaly Reviewer (OHS-A03). Flags manual journals that are unusual by amount, timing, account or preparer.

### PR-OHS-026 Explain

```
Role: you assist the AI Journal Anomaly Reviewer at OmniHealth. Use case: Journal Anomaly Detector (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the AI Journal Anomaly Reviewer at OmniHealth. Use case: Journal Anomaly Detector (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the monthly service-line results pack. Mark anything you are unsure of.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the AI Journal Anomaly Reviewer at OmniHealth. Use case: Journal Anomaly Detector (AIU-OHS-06). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the AI Journal Anomaly Reviewer at OmniHealth. Use case: Journal Anomaly Detector (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the AI Journal Anomaly Reviewer at OmniHealth. Use case: Journal Anomaly Detector (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

## AIU-OHS-07 Valuation Movement Narrator (Draft)

Owner: Entity Controller (OHS-R03). Drafts a plain explanation of currency, inventory and provision movements above threshold.

### PR-OHS-031 Explain

```
Role: you assist the Entity Controller at OmniHealth. Use case: Valuation Movement Narrator (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Entity Controller at OmniHealth. Use case: Valuation Movement Narrator (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the grant and research fund report. Mark anything you are unsure of.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Entity Controller at OmniHealth. Use case: Valuation Movement Narrator (AIU-OHS-07). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Entity Controller at OmniHealth. Use case: Valuation Movement Narrator (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Entity Controller at OmniHealth. Use case: Valuation Movement Narrator (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

## AIU-OHS-08 Consolidation Validation Checker (Recommend)

Owner: Group Consolidation Manager (OHS-R07). Checks entity data packages against validation rules and lists what fails and why.

### PR-OHS-036 Explain

```
Role: you assist the Group Consolidation Manager at OmniHealth. Use case: Consolidation Validation Checker (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the Group Consolidation Manager at OmniHealth. Use case: Consolidation Validation Checker (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer settlement and contractual allowance schedule. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the Group Consolidation Manager at OmniHealth. Use case: Consolidation Validation Checker (AIU-OHS-08). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the Group Consolidation Manager at OmniHealth. Use case: Consolidation Validation Checker (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the Group Consolidation Manager at OmniHealth. Use case: Consolidation Validation Checker (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

## AIU-OHS-09 Variance Commentary Drafter (Draft)

Owner: External Reporting Manager (OHS-R08). Drafts variance commentary for the reporting pack from approved figures and owner notes.

### PR-OHS-041 Explain

```
Role: you assist the External Reporting Manager at OmniHealth. Use case: Variance Commentary Drafter (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the External Reporting Manager at OmniHealth. Use case: Variance Commentary Drafter (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the monthly service-line results pack. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the External Reporting Manager at OmniHealth. Use case: Variance Commentary Drafter (AIU-OHS-09). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the External Reporting Manager at OmniHealth. Use case: Variance Commentary Drafter (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the External Reporting Manager at OmniHealth. Use case: Variance Commentary Drafter (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

## AIU-OHS-10 Audit Evidence Packager (Draft)

Owner: Internal Audit Liaison (OHS-R12). Assembles the evidence for a requested control or account into one indexed folder.

### PR-OHS-046 Explain

```
Role: you assist the Internal Audit Liaison at OmniHealth. Use case: Audit Evidence Packager (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Internal Audit Liaison at OmniHealth. Use case: Audit Evidence Packager (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the grant and research fund report. Mark anything you are unsure of.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Internal Audit Liaison at OmniHealth. Use case: Audit Evidence Packager (AIU-OHS-10). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Internal Audit Liaison at OmniHealth. Use case: Audit Evidence Packager (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Internal Audit Liaison at OmniHealth. Use case: Audit Evidence Packager (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

## AIU-OHS-11 Close Measures Narrator (Draft)

Owner: Close Process Owner (OHS-R02). Drafts a short reading of close cycle time, late tasks and manual journals, labelling scenario and measured figures.

### PR-OHS-051 Explain

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Close Measures Narrator (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Close Measures Narrator (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer settlement and contractual allowance schedule. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Close Measures Narrator (AIU-OHS-11). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Close Measures Narrator (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Close Process Owner at OmniHealth. Use case: Close Measures Narrator (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

## AIU-OHS-12 Fairness and Workload Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether automation routes more exceptions to some entities or teams and reports the pattern.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Workload Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Workload Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the monthly service-line results pack. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Workload Auditor (AIU-OHS-12). Check the draft below against IFRS reporting with revenue net of payer allowances, restricted-fund accounting for grants and sign-off by the CFO and the audit committee. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Workload Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Workload Auditor (AIU-OHS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
