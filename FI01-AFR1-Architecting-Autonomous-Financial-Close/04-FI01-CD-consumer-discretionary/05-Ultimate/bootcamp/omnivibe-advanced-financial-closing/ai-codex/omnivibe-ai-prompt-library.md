# OmniVibe AI prompt library (FI01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Close Calendar Risk Assistant (Monitor)

Owner: Group Financial Controller (OVC-R01). Watches task progress against the critical path and flags tasks likely to be late, with the reason.

### PR-OVC-001 Explain

```
Role: you assist the Group Financial Controller at OmniVibe. Use case: Close Calendar Risk Assistant (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Group Financial Controller at OmniVibe. Use case: Close Calendar Risk Assistant (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the gift-card and loyalty liability schedule. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Group Financial Controller at OmniVibe. Use case: Close Calendar Risk Assistant (AIU-OVC-01). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Group Financial Controller at OmniVibe. Use case: Close Calendar Risk Assistant (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Group Financial Controller at OmniVibe. Use case: Close Calendar Risk Assistant (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline or reassign a task. Reads task status only; the controller decides any change.

Human check: Group Financial Controller reviews the output before any use.

## AIU-OVC-02 Cutoff Exception Finder (Recommend)

Owner: Close Process Owner (OVC-R02). Lists postings near the cutoff date that may belong to the other period, with the evidence for each.

### PR-OVC-006 Explain

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Cutoff Exception Finder (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Cutoff Exception Finder (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the monthly store profitability pack. Mark anything you are unsure of.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Cutoff Exception Finder (AIU-OVC-02). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Cutoff Exception Finder (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Cutoff Exception Finder (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post, reverse or move a document. Read-only on documents; every item is reviewed by an accountant.

Human check: Close Process Owner reviews the output before any use.

## AIU-OVC-03 Accrual Proposal Drafter (Draft)

Owner: General Ledger Accountant (OVC-R04). Drafts recurring accrual proposals from approved rules and open purchase orders, with the method shown.

### PR-OVC-011 Explain

```
Role: you assist the General Ledger Accountant at OmniVibe. Use case: Accrual Proposal Drafter (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the General Ledger Accountant at OmniVibe. Use case: Accrual Proposal Drafter (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the weekly sales and margin flash. Mark anything you are unsure of.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the General Ledger Accountant at OmniVibe. Use case: Accrual Proposal Drafter (AIU-OVC-03). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the General Ledger Accountant at OmniVibe. Use case: Accrual Proposal Drafter (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the General Ledger Accountant at OmniVibe. Use case: Accrual Proposal Drafter (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an accrual. Uses approved rules and source data only; the accountant posts after review.

Human check: General Ledger Accountant reviews the output before any use.

## AIU-OVC-04 Intercompany Difference Explainer (Recommend)

Owner: Intercompany Accountant (OVC-R06). Proposes the likely cause of each intercompany difference and the document that explains it.

### PR-OVC-016 Explain

```
Role: you assist the Intercompany Accountant at OmniVibe. Use case: Intercompany Difference Explainer (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Intercompany Accountant at OmniVibe. Use case: Intercompany Difference Explainer (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the gift-card and loyalty liability schedule. Mark anything you are unsure of.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Intercompany Accountant at OmniVibe. Use case: Intercompany Difference Explainer (AIU-OVC-04). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Intercompany Accountant at OmniVibe. Use case: Intercompany Difference Explainer (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Intercompany Accountant at OmniVibe. Use case: Intercompany Difference Explainer (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a settlement or adjust one side. Both entity owners agree before any posting.

Human check: Intercompany Accountant reviews the output before any use.

## AIU-OVC-05 Reconciliation Matching Assistant (Act with approval)

Owner: AI Reconciliation Matching Steward (OVC-A02). Matches transactions to statements and ledger items using approved rules, and proposes certifications for low-risk accounts.

### PR-OVC-021 Explain

```
Role: you assist the AI Reconciliation Matching Steward at OmniVibe. Use case: Reconciliation Matching Assistant (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Reconciliation Matching Steward at OmniVibe. Use case: Reconciliation Matching Assistant (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the monthly store profitability pack. Mark anything you are unsure of.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Reconciliation Matching Steward at OmniVibe. Use case: Reconciliation Matching Assistant (AIU-OVC-05). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Reconciliation Matching Steward at OmniVibe. Use case: Reconciliation Matching Assistant (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Reconciliation Matching Steward at OmniVibe. Use case: Reconciliation Matching Assistant (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: certify an account without approval. Rules are approved by the steward; every certification is signed by a person.

Human check: AI Reconciliation Matching Steward reviews the output before any use.

## AIU-OVC-06 Journal Anomaly Detector (Monitor)

Owner: AI Journal Anomaly Reviewer (OVC-A03). Flags manual journals that are unusual by amount, timing, account or preparer.

### PR-OVC-026 Explain

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVibe. Use case: Journal Anomaly Detector (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVibe. Use case: Journal Anomaly Detector (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the weekly sales and margin flash. Mark anything you are unsure of.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVibe. Use case: Journal Anomaly Detector (AIU-OVC-06). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVibe. Use case: Journal Anomaly Detector (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the AI Journal Anomaly Reviewer at OmniVibe. Use case: Journal Anomaly Detector (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block, reverse or approve a journal. Alerts only; the controls lead decides on follow-up.

Human check: AI Journal Anomaly Reviewer reviews the output before any use.

## AIU-OVC-07 Valuation Movement Narrator (Draft)

Owner: Entity Controller (OVC-R03). Drafts a plain explanation of currency, inventory and provision movements above threshold.

### PR-OVC-031 Explain

```
Role: you assist the Entity Controller at OmniVibe. Use case: Valuation Movement Narrator (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Entity Controller at OmniVibe. Use case: Valuation Movement Narrator (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the gift-card and loyalty liability schedule. Mark anything you are unsure of.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Entity Controller at OmniVibe. Use case: Valuation Movement Narrator (AIU-OVC-07). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Entity Controller at OmniVibe. Use case: Valuation Movement Narrator (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Entity Controller at OmniVibe. Use case: Valuation Movement Narrator (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a valuation. Uses supplied figures only; the controller edits and approves.

Human check: Entity Controller reviews the output before any use.

## AIU-OVC-08 Consolidation Validation Checker (Recommend)

Owner: Group Consolidation Manager (OVC-R07). Checks entity data packages against validation rules and lists what fails and why.

### PR-OVC-036 Explain

```
Role: you assist the Group Consolidation Manager at OmniVibe. Use case: Consolidation Validation Checker (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Group Consolidation Manager at OmniVibe. Use case: Consolidation Validation Checker (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the monthly store profitability pack. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Group Consolidation Manager at OmniVibe. Use case: Consolidation Validation Checker (AIU-OVC-08). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Group Consolidation Manager at OmniVibe. Use case: Consolidation Validation Checker (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Group Consolidation Manager at OmniVibe. Use case: Consolidation Validation Checker (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject an entity's data. The consolidation manager decides; checks never change data.

Human check: Group Consolidation Manager reviews the output before any use.

## AIU-OVC-09 Variance Commentary Drafter (Draft)

Owner: External Reporting Manager (OVC-R08). Drafts variance commentary for the reporting pack from approved figures and owner notes.

### PR-OVC-041 Explain

```
Role: you assist the External Reporting Manager at OmniVibe. Use case: Variance Commentary Drafter (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the External Reporting Manager at OmniVibe. Use case: Variance Commentary Drafter (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the weekly sales and margin flash. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the External Reporting Manager at OmniVibe. Use case: Variance Commentary Drafter (AIU-OVC-09). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the External Reporting Manager at OmniVibe. Use case: Variance Commentary Drafter (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the External Reporting Manager at OmniVibe. Use case: Variance Commentary Drafter (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary without review. Every sentence cites its figure; the reporting manager approves.

Human check: External Reporting Manager reviews the output before any use.

## AIU-OVC-10 Audit Evidence Packager (Draft)

Owner: Internal Audit Liaison (OVC-R12). Assembles the evidence for a requested control or account into one indexed folder.

### PR-OVC-046 Explain

```
Role: you assist the Internal Audit Liaison at OmniVibe. Use case: Audit Evidence Packager (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Internal Audit Liaison at OmniVibe. Use case: Audit Evidence Packager (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the gift-card and loyalty liability schedule. Mark anything you are unsure of.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Internal Audit Liaison at OmniVibe. Use case: Audit Evidence Packager (AIU-OVC-10). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Internal Audit Liaison at OmniVibe. Use case: Audit Evidence Packager (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Internal Audit Liaison at OmniVibe. Use case: Audit Evidence Packager (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: share evidence outside the audit workspace. Packages only; the liaison releases the folder.

Human check: Internal Audit Liaison reviews the output before any use.

## AIU-OVC-11 Close Measures Narrator (Draft)

Owner: Close Process Owner (OVC-R02). Drafts a short reading of close cycle time, late tasks and manual journals, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Close Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Close Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the monthly store profitability pack. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Close Measures Narrator (AIU-OVC-11). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Close Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Close Process Owner at OmniVibe. Use case: Close Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Close Process Owner reviews the output before any use.

## AIU-OVC-12 Fairness and Workload Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether automation routes more exceptions to some entities or teams and reports the pattern.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Workload Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Workload Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the weekly sales and margin flash. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Workload Auditor (AIU-OVC-12). Check the draft below against IFRS 15 revenue with returns and loyalty deferral, gift-card breakage estimates and brand-level sign-off by the CFO. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Workload Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Workload Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
