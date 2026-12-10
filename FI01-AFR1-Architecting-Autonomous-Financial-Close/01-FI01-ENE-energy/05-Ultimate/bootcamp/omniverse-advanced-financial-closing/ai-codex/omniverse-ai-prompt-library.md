# OmniVerse AI prompt library (FI01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Close Calendar Risk Assistant (Monitor)

Owner: Group Financial Controller (OVE-R01). Watches task progress against the critical path and flags tasks likely to be late, with the reason.

### PR-OVE-001 Explain

```
Role: you assist the Group Financial Controller at OmniVerse. Use case: Close Calendar Risk Assistant (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Group Financial Controller at OmniVerse. Use case: Close Calendar Risk Assistant (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the quarterly IFRS interim report. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Group Financial Controller at OmniVerse. Use case: Close Calendar Risk Assistant (AIU-OVE-01). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Group Financial Controller at OmniVerse. Use case: Close Calendar Risk Assistant (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Group Financial Controller at OmniVerse. Use case: Close Calendar Risk Assistant (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

## AIU-OVE-02 Cutoff Exception Finder (Recommend)

Owner: Close Process Owner (OVE-R02). Lists postings near the cutoff date that may belong to the other period, with the evidence for each.

### PR-OVE-006 Explain

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Cutoff Exception Finder (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Cutoff Exception Finder (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture partner billing statement. Mark anything you are unsure of.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Cutoff Exception Finder (AIU-OVE-02). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Cutoff Exception Finder (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Cutoff Exception Finder (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

## AIU-OVE-03 Accrual Proposal Drafter (Draft)

Owner: General Ledger Accountant (OVE-R04). Drafts recurring accrual proposals from approved rules and open purchase orders, with the method shown.

### PR-OVE-011 Explain

```
Role: you assist the General Ledger Accountant at OmniVerse. Use case: Accrual Proposal Drafter (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the General Ledger Accountant at OmniVerse. Use case: Accrual Proposal Drafter (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly group management pack. Mark anything you are unsure of.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the General Ledger Accountant at OmniVerse. Use case: Accrual Proposal Drafter (AIU-OVE-03). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the General Ledger Accountant at OmniVerse. Use case: Accrual Proposal Drafter (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the General Ledger Accountant at OmniVerse. Use case: Accrual Proposal Drafter (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

## AIU-OVE-04 Intercompany Difference Explainer (Recommend)

Owner: Intercompany Accountant (OVE-R06). Proposes the likely cause of each intercompany difference and the document that explains it.

### PR-OVE-016 Explain

```
Role: you assist the Intercompany Accountant at OmniVerse. Use case: Intercompany Difference Explainer (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Intercompany Accountant at OmniVerse. Use case: Intercompany Difference Explainer (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the quarterly IFRS interim report. Mark anything you are unsure of.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Intercompany Accountant at OmniVerse. Use case: Intercompany Difference Explainer (AIU-OVE-04). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Intercompany Accountant at OmniVerse. Use case: Intercompany Difference Explainer (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Intercompany Accountant at OmniVerse. Use case: Intercompany Difference Explainer (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

## AIU-OVE-05 Reconciliation Matching Assistant (Act with approval)

Owner: AI Reconciliation Matching Steward (OVE-A02). Matches transactions to statements and ledger items using approved rules, and proposes certifications for low-risk accounts.

### PR-OVE-021 Explain

```
Role: you assist the AI Reconciliation Matching Steward at OmniVerse. Use case: Reconciliation Matching Assistant (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the AI Reconciliation Matching Steward at OmniVerse. Use case: Reconciliation Matching Assistant (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture partner billing statement. Mark anything you are unsure of.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the AI Reconciliation Matching Steward at OmniVerse. Use case: Reconciliation Matching Assistant (AIU-OVE-05). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the AI Reconciliation Matching Steward at OmniVerse. Use case: Reconciliation Matching Assistant (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the AI Reconciliation Matching Steward at OmniVerse. Use case: Reconciliation Matching Assistant (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

## AIU-OVE-06 Journal Anomaly Detector (Monitor)

Owner: AI Journal Anomaly Reviewer (OVE-A03). Flags manual journals that are unusual by amount, timing, account or preparer.

### PR-OVE-026 Explain

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVerse. Use case: Journal Anomaly Detector (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVerse. Use case: Journal Anomaly Detector (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly group management pack. Mark anything you are unsure of.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVerse. Use case: Journal Anomaly Detector (AIU-OVE-06). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVerse. Use case: Journal Anomaly Detector (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVerse. Use case: Journal Anomaly Detector (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

## AIU-OVE-07 Valuation Movement Narrator (Draft)

Owner: Entity Controller (OVE-R03). Drafts a plain explanation of currency, inventory and provision movements above threshold.

### PR-OVE-031 Explain

```
Role: you assist the Entity Controller at OmniVerse. Use case: Valuation Movement Narrator (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Entity Controller at OmniVerse. Use case: Valuation Movement Narrator (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the quarterly IFRS interim report. Mark anything you are unsure of.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Entity Controller at OmniVerse. Use case: Valuation Movement Narrator (AIU-OVE-07). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Entity Controller at OmniVerse. Use case: Valuation Movement Narrator (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Entity Controller at OmniVerse. Use case: Valuation Movement Narrator (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

## AIU-OVE-08 Consolidation Validation Checker (Recommend)

Owner: Group Consolidation Manager (OVE-R07). Checks entity data packages against validation rules and lists what fails and why.

### PR-OVE-036 Explain

```
Role: you assist the Group Consolidation Manager at OmniVerse. Use case: Consolidation Validation Checker (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Group Consolidation Manager at OmniVerse. Use case: Consolidation Validation Checker (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture partner billing statement. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Group Consolidation Manager at OmniVerse. Use case: Consolidation Validation Checker (AIU-OVE-08). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Group Consolidation Manager at OmniVerse. Use case: Consolidation Validation Checker (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Group Consolidation Manager at OmniVerse. Use case: Consolidation Validation Checker (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

## AIU-OVE-09 Variance Commentary Drafter (Draft)

Owner: External Reporting Manager (OVE-R08). Drafts variance commentary for the reporting pack from approved figures and owner notes.

### PR-OVE-041 Explain

```
Role: you assist the External Reporting Manager at OmniVerse. Use case: Variance Commentary Drafter (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the External Reporting Manager at OmniVerse. Use case: Variance Commentary Drafter (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly group management pack. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the External Reporting Manager at OmniVerse. Use case: Variance Commentary Drafter (AIU-OVE-09). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the External Reporting Manager at OmniVerse. Use case: Variance Commentary Drafter (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the External Reporting Manager at OmniVerse. Use case: Variance Commentary Drafter (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

## AIU-OVE-10 Audit Evidence Packager (Draft)

Owner: Internal Audit Liaison (OVE-R12). Assembles the evidence for a requested control or account into one indexed folder.

### PR-OVE-046 Explain

```
Role: you assist the Internal Audit Liaison at OmniVerse. Use case: Audit Evidence Packager (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Internal Audit Liaison at OmniVerse. Use case: Audit Evidence Packager (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the quarterly IFRS interim report. Mark anything you are unsure of.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Internal Audit Liaison at OmniVerse. Use case: Audit Evidence Packager (AIU-OVE-10). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Internal Audit Liaison at OmniVerse. Use case: Audit Evidence Packager (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Internal Audit Liaison at OmniVerse. Use case: Audit Evidence Packager (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

## AIU-OVE-11 Close Measures Narrator (Draft)

Owner: Close Process Owner (OVE-R02). Drafts a short reading of close cycle time, late tasks and manual journals, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Close Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Close Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture partner billing statement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Close Measures Narrator (AIU-OVE-11). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Close Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Close Process Owner at OmniVerse. Use case: Close Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

## AIU-OVE-12 Fairness and Workload Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether automation routes more exceptions to some entities or teams and reports the pattern.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Workload Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Workload Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly group management pack. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Workload Auditor (AIU-OVE-12). Check the draft below against IFRS reporting with joint-arrangement accounting, commodity hedge accounting and group sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Workload Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Workload Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
