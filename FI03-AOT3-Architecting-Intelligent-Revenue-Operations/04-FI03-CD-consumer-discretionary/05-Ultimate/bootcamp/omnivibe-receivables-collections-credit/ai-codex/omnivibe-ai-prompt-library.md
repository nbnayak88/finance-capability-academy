# OmniVibe AI prompt library (FI03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Credit Review Summariser (Draft)

Owner: Credit Analyst (OVC-R03). Summarises a customer's payment history, exposure and external signals for a credit review.

### PR-OVC-001 Explain

```
Role: you assist the Credit Analyst at OmniVibe. Use case: Credit Review Summariser (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Credit Analyst at OmniVibe. Use case: Credit Review Summariser (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the wholesale partner statement run. Mark anything you are unsure of.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Credit Analyst at OmniVibe. Use case: Credit Review Summariser (AIU-OVC-01). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Credit Analyst at OmniVibe. Use case: Credit Review Summariser (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Credit Analyst at OmniVibe. Use case: Credit Review Summariser (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

## AIU-OVC-02 Cash Matching Assistant (Act with approval)

Owner: AI Cash Matching Owner (OVC-A01). Matches payments to invoices using remittance text and history, and proposes matches above a confidence level.

### PR-OVC-006 Explain

```
Role: you assist the AI Cash Matching Owner at OmniVibe. Use case: Cash Matching Assistant (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the AI Cash Matching Owner at OmniVibe. Use case: Cash Matching Assistant (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the franchise royalty collection. Mark anything you are unsure of.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the AI Cash Matching Owner at OmniVibe. Use case: Cash Matching Assistant (AIU-OVC-02). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the AI Cash Matching Owner at OmniVibe. Use case: Cash Matching Assistant (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the AI Cash Matching Owner at OmniVibe. Use case: Cash Matching Assistant (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

## AIU-OVC-03 Payment Date Predictor (Recommend)

Owner: AI Payment Prediction Steward (OVC-A02). Predicts when each open invoice is likely to be paid, with the main reasons.

### PR-OVC-011 Explain

```
Role: you assist the AI Payment Prediction Steward at OmniVibe. Use case: Payment Date Predictor (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the AI Payment Prediction Steward at OmniVibe. Use case: Payment Date Predictor (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the weekly marketplace payout reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the AI Payment Prediction Steward at OmniVibe. Use case: Payment Date Predictor (AIU-OVC-03). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the AI Payment Prediction Steward at OmniVibe. Use case: Payment Date Predictor (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the AI Payment Prediction Steward at OmniVibe. Use case: Payment Date Predictor (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

## AIU-OVC-04 Collections Worklist Prioritiser (Recommend)

Owner: Collections Specialist (OVC-R05). Ranks accounts for today by amount, risk and predicted delay, and explains the ranking.

### PR-OVC-016 Explain

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Collections Worklist Prioritiser (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Collections Worklist Prioritiser (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the wholesale partner statement run. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Collections Worklist Prioritiser (AIU-OVC-04). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Collections Worklist Prioritiser (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Collections Worklist Prioritiser (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

## AIU-OVC-05 Dunning Message Drafter (Draft)

Owner: AI Collections Message Reviewer (OVC-A03). Drafts reminders and letters in the customer's language and the agreed tone.

### PR-OVC-021 Explain

```
Role: you assist the AI Collections Message Reviewer at OmniVibe. Use case: Dunning Message Drafter (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Collections Message Reviewer at OmniVibe. Use case: Dunning Message Drafter (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the franchise royalty collection. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Collections Message Reviewer at OmniVibe. Use case: Dunning Message Drafter (AIU-OVC-05). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Collections Message Reviewer at OmniVibe. Use case: Dunning Message Drafter (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Collections Message Reviewer at OmniVibe. Use case: Dunning Message Drafter (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

## AIU-OVC-06 Dispute Reason Classifier (Recommend)

Owner: Dispute Resolution Coordinator (OVC-R06). Reads customer messages and suggests the dispute reason and the owner to route it to.

### PR-OVC-026 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Dispute Reason Classifier (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Dispute Reason Classifier (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the weekly marketplace payout reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Dispute Reason Classifier (AIU-OVC-06). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Dispute Reason Classifier (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Dispute Reason Classifier (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OVC-07 Deduction Validator (Recommend)

Owner: Dispute Resolution Coordinator (OVC-R06). Checks a customer deduction against agreements and proofs of delivery and says whether it looks valid.

### PR-OVC-031 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Deduction Validator (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Deduction Validator (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the wholesale partner statement run. Mark anything you are unsure of.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Deduction Validator (AIU-OVC-07). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Deduction Validator (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniVibe. Use case: Deduction Validator (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OVC-08 Promise Follow-up Assistant (Monitor)

Owner: Collections Specialist (OVC-R05). Watches promise dates and tells the collector which promises were kept or broken.

### PR-OVC-036 Explain

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Promise Follow-up Assistant (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Promise Follow-up Assistant (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the franchise royalty collection. Mark anything you are unsure of.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Promise Follow-up Assistant (AIU-OVC-08). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Promise Follow-up Assistant (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Collections Specialist at OmniVibe. Use case: Promise Follow-up Assistant (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

## AIU-OVC-09 Write-off Evidence Packager (Draft)

Owner: Receivables Controls Lead (OVC-R09). Assembles the collection history and evidence for a proposed write-off.

### PR-OVC-041 Explain

```
Role: you assist the Receivables Controls Lead at OmniVibe. Use case: Write-off Evidence Packager (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Receivables Controls Lead at OmniVibe. Use case: Write-off Evidence Packager (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the weekly marketplace payout reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Receivables Controls Lead at OmniVibe. Use case: Write-off Evidence Packager (AIU-OVC-09). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Receivables Controls Lead at OmniVibe. Use case: Write-off Evidence Packager (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Receivables Controls Lead at OmniVibe. Use case: Write-off Evidence Packager (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

## AIU-OVC-10 Cash Forecast Narrator (Draft)

Owner: Cash Forecasting Analyst (OVC-R12). Drafts a short reading of expected receipts and the main risks, labelling scenario and measured figures.

### PR-OVC-046 Explain

```
Role: you assist the Cash Forecasting Analyst at OmniVibe. Use case: Cash Forecast Narrator (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Cash Forecasting Analyst at OmniVibe. Use case: Cash Forecast Narrator (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the wholesale partner statement run. Mark anything you are unsure of.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Cash Forecasting Analyst at OmniVibe. Use case: Cash Forecast Narrator (AIU-OVC-10). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Cash Forecasting Analyst at OmniVibe. Use case: Cash Forecast Narrator (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Cash Forecasting Analyst at OmniVibe. Use case: Cash Forecast Narrator (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

## AIU-OVC-11 Customer Query Answerer (Draft)

Owner: Billing Lead (OVC-R07). Drafts answers to customer questions about invoices, balances and payments from system data.

### PR-OVC-051 Explain

```
Role: you assist the Billing Lead at OmniVibe. Use case: Customer Query Answerer (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Billing Lead at OmniVibe. Use case: Customer Query Answerer (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the franchise royalty collection. Mark anything you are unsure of.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Billing Lead at OmniVibe. Use case: Customer Query Answerer (AIU-OVC-11). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Billing Lead at OmniVibe. Use case: Customer Query Answerer (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Billing Lead at OmniVibe. Use case: Customer Query Answerer (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

## AIU-OVC-12 Collections Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether scoring and collection rules pressure some customer groups more than others with similar risk.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Collections Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Collections Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the weekly marketplace payout reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Collections Fairness Auditor (AIU-OVC-12). Check the draft below against marketplace settlement terms, franchise agreements and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Collections Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Collections Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
