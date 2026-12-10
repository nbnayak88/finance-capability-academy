# OmniGrid AI prompt library (FI01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Close Calendar Risk Assistant (Monitor)

Owner: Group Financial Controller (OGU-R01). Watches task progress against the critical path and flags tasks likely to be late, with the reason.

### PR-OGU-001 Explain

```
Role: you assist the Group Financial Controller at OmniGrid. Use case: Close Calendar Risk Assistant (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Group Financial Controller at OmniGrid. Use case: Close Calendar Risk Assistant (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the regulatory asset base and allowed-return schedule. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Group Financial Controller at OmniGrid. Use case: Close Calendar Risk Assistant (AIU-OGU-01). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Group Financial Controller at OmniGrid. Use case: Close Calendar Risk Assistant (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Group Financial Controller at OmniGrid. Use case: Close Calendar Risk Assistant (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

## AIU-OGU-02 Cutoff Exception Finder (Recommend)

Owner: Close Process Owner (OGU-R02). Lists postings near the cutoff date that may belong to the other period, with the evidence for each.

### PR-OGU-006 Explain

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Cutoff Exception Finder (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Cutoff Exception Finder (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the unbilled energy revenue estimate. Mark anything you are unsure of.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Cutoff Exception Finder (AIU-OGU-02). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Cutoff Exception Finder (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Cutoff Exception Finder (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

## AIU-OGU-03 Accrual Proposal Drafter (Draft)

Owner: General Ledger Accountant (OGU-R04). Drafts recurring accrual proposals from approved rules and open purchase orders, with the method shown.

### PR-OGU-011 Explain

```
Role: you assist the General Ledger Accountant at OmniGrid. Use case: Accrual Proposal Drafter (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the General Ledger Accountant at OmniGrid. Use case: Accrual Proposal Drafter (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly regulated business results pack. Mark anything you are unsure of.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the General Ledger Accountant at OmniGrid. Use case: Accrual Proposal Drafter (AIU-OGU-03). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the General Ledger Accountant at OmniGrid. Use case: Accrual Proposal Drafter (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the General Ledger Accountant at OmniGrid. Use case: Accrual Proposal Drafter (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

## AIU-OGU-04 Intercompany Difference Explainer (Recommend)

Owner: Intercompany Accountant (OGU-R06). Proposes the likely cause of each intercompany difference and the document that explains it.

### PR-OGU-016 Explain

```
Role: you assist the Intercompany Accountant at OmniGrid. Use case: Intercompany Difference Explainer (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Intercompany Accountant at OmniGrid. Use case: Intercompany Difference Explainer (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the regulatory asset base and allowed-return schedule. Mark anything you are unsure of.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Intercompany Accountant at OmniGrid. Use case: Intercompany Difference Explainer (AIU-OGU-04). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Intercompany Accountant at OmniGrid. Use case: Intercompany Difference Explainer (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Intercompany Accountant at OmniGrid. Use case: Intercompany Difference Explainer (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

## AIU-OGU-05 Reconciliation Matching Assistant (Act with approval)

Owner: AI Reconciliation Matching Steward (OGU-A02). Matches transactions to statements and ledger items using approved rules, and proposes certifications for low-risk accounts.

### PR-OGU-021 Explain

```
Role: you assist the AI Reconciliation Matching Steward at OmniGrid. Use case: Reconciliation Matching Assistant (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the AI Reconciliation Matching Steward at OmniGrid. Use case: Reconciliation Matching Assistant (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the unbilled energy revenue estimate. Mark anything you are unsure of.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the AI Reconciliation Matching Steward at OmniGrid. Use case: Reconciliation Matching Assistant (AIU-OGU-05). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the AI Reconciliation Matching Steward at OmniGrid. Use case: Reconciliation Matching Assistant (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the AI Reconciliation Matching Steward at OmniGrid. Use case: Reconciliation Matching Assistant (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

## AIU-OGU-06 Journal Anomaly Detector (Monitor)

Owner: AI Journal Anomaly Reviewer (OGU-A03). Flags manual journals that are unusual by amount, timing, account or preparer.

### PR-OGU-026 Explain

```
Role: you assist the AI Journal Anomaly Reviewer at OmniGrid. Use case: Journal Anomaly Detector (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the AI Journal Anomaly Reviewer at OmniGrid. Use case: Journal Anomaly Detector (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly regulated business results pack. Mark anything you are unsure of.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the AI Journal Anomaly Reviewer at OmniGrid. Use case: Journal Anomaly Detector (AIU-OGU-06). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the AI Journal Anomaly Reviewer at OmniGrid. Use case: Journal Anomaly Detector (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the AI Journal Anomaly Reviewer at OmniGrid. Use case: Journal Anomaly Detector (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

## AIU-OGU-07 Valuation Movement Narrator (Draft)

Owner: Entity Controller (OGU-R03). Drafts a plain explanation of currency, inventory and provision movements above threshold.

### PR-OGU-031 Explain

```
Role: you assist the Entity Controller at OmniGrid. Use case: Valuation Movement Narrator (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Entity Controller at OmniGrid. Use case: Valuation Movement Narrator (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the regulatory asset base and allowed-return schedule. Mark anything you are unsure of.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Entity Controller at OmniGrid. Use case: Valuation Movement Narrator (AIU-OGU-07). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Entity Controller at OmniGrid. Use case: Valuation Movement Narrator (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Entity Controller at OmniGrid. Use case: Valuation Movement Narrator (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

## AIU-OGU-08 Consolidation Validation Checker (Recommend)

Owner: Group Consolidation Manager (OGU-R07). Checks entity data packages against validation rules and lists what fails and why.

### PR-OGU-036 Explain

```
Role: you assist the Group Consolidation Manager at OmniGrid. Use case: Consolidation Validation Checker (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Group Consolidation Manager at OmniGrid. Use case: Consolidation Validation Checker (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the unbilled energy revenue estimate. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Group Consolidation Manager at OmniGrid. Use case: Consolidation Validation Checker (AIU-OGU-08). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Group Consolidation Manager at OmniGrid. Use case: Consolidation Validation Checker (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Group Consolidation Manager at OmniGrid. Use case: Consolidation Validation Checker (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

## AIU-OGU-09 Variance Commentary Drafter (Draft)

Owner: External Reporting Manager (OGU-R08). Drafts variance commentary for the reporting pack from approved figures and owner notes.

### PR-OGU-041 Explain

```
Role: you assist the External Reporting Manager at OmniGrid. Use case: Variance Commentary Drafter (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the External Reporting Manager at OmniGrid. Use case: Variance Commentary Drafter (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly regulated business results pack. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the External Reporting Manager at OmniGrid. Use case: Variance Commentary Drafter (AIU-OGU-09). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the External Reporting Manager at OmniGrid. Use case: Variance Commentary Drafter (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the External Reporting Manager at OmniGrid. Use case: Variance Commentary Drafter (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

## AIU-OGU-10 Audit Evidence Packager (Draft)

Owner: Internal Audit Liaison (OGU-R12). Assembles the evidence for a requested control or account into one indexed folder.

### PR-OGU-046 Explain

```
Role: you assist the Internal Audit Liaison at OmniGrid. Use case: Audit Evidence Packager (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Internal Audit Liaison at OmniGrid. Use case: Audit Evidence Packager (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the regulatory asset base and allowed-return schedule. Mark anything you are unsure of.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Internal Audit Liaison at OmniGrid. Use case: Audit Evidence Packager (AIU-OGU-10). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Internal Audit Liaison at OmniGrid. Use case: Audit Evidence Packager (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Internal Audit Liaison at OmniGrid. Use case: Audit Evidence Packager (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

## AIU-OGU-11 Close Measures Narrator (Draft)

Owner: Close Process Owner (OGU-R02). Drafts a short reading of close cycle time, late tasks and manual journals, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Close Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Close Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the unbilled energy revenue estimate. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Close Measures Narrator (AIU-OGU-11). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Close Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Close Process Owner at OmniGrid. Use case: Close Measures Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

## AIU-OGU-12 Fairness and Workload Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether automation routes more exceptions to some entities or teams and reports the pattern.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Workload Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Workload Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly regulated business results pack. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Workload Auditor (AIU-OGU-12). Check the draft below against IFRS reporting with regulatory ring-fencing, capital versus operating cost rules and sign-off by the CFO for each licensed entity. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Workload Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Workload Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
