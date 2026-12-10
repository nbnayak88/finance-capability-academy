# OmniDaily AI prompt library (FI03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Credit Review Summariser (Draft)

Owner: Credit Analyst (ODG-R03). Summarises a customer's payment history, exposure and external signals for a credit review.

### PR-ODG-001 Explain

```
Role: you assist the Credit Analyst at OmniDaily. Use case: Credit Review Summariser (AIU-ODG-01). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Credit Analyst at OmniDaily. Use case: Credit Review Summariser (AIU-ODG-01). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade deduction settlement. Mark anything you are unsure of.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Credit Analyst at OmniDaily. Use case: Credit Review Summariser (AIU-ODG-01). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Credit Analyst at OmniDaily. Use case: Credit Review Summariser (AIU-ODG-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Credit Analyst at OmniDaily. Use case: Credit Review Summariser (AIU-ODG-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

## AIU-ODG-02 Cash Matching Assistant (Act with approval)

Owner: AI Cash Matching Owner (ODG-A01). Matches payments to invoices using remittance text and history, and proposes matches above a confidence level.

### PR-ODG-006 Explain

```
Role: you assist the AI Cash Matching Owner at OmniDaily. Use case: Cash Matching Assistant (AIU-ODG-02). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the AI Cash Matching Owner at OmniDaily. Use case: Cash Matching Assistant (AIU-ODG-02). Using only the approved inputs below, draft the output for home and personal care entities for the distributor credit review. Mark anything you are unsure of.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the AI Cash Matching Owner at OmniDaily. Use case: Cash Matching Assistant (AIU-ODG-02). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the AI Cash Matching Owner at OmniDaily. Use case: Cash Matching Assistant (AIU-ODG-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the AI Cash Matching Owner at OmniDaily. Use case: Cash Matching Assistant (AIU-ODG-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

## AIU-ODG-03 Payment Date Predictor (Recommend)

Owner: AI Payment Prediction Steward (ODG-A02). Predicts when each open invoice is likely to be paid, with the main reasons.

### PR-ODG-011 Explain

```
Role: you assist the AI Payment Prediction Steward at OmniDaily. Use case: Payment Date Predictor (AIU-ODG-03). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the AI Payment Prediction Steward at OmniDaily. Use case: Payment Date Predictor (AIU-ODG-03). Using only the approved inputs below, draft the output for food and beverage plants for the weekly retailer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the AI Payment Prediction Steward at OmniDaily. Use case: Payment Date Predictor (AIU-ODG-03). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the AI Payment Prediction Steward at OmniDaily. Use case: Payment Date Predictor (AIU-ODG-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the AI Payment Prediction Steward at OmniDaily. Use case: Payment Date Predictor (AIU-ODG-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

## AIU-ODG-04 Collections Worklist Prioritiser (Recommend)

Owner: Collections Specialist (ODG-R05). Ranks accounts for today by amount, risk and predicted delay, and explains the ranking.

### PR-ODG-016 Explain

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Collections Worklist Prioritiser (AIU-ODG-04). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Collections Worklist Prioritiser (AIU-ODG-04). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade deduction settlement. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Collections Worklist Prioritiser (AIU-ODG-04). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Collections Worklist Prioritiser (AIU-ODG-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Collections Worklist Prioritiser (AIU-ODG-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

## AIU-ODG-05 Dunning Message Drafter (Draft)

Owner: AI Collections Message Reviewer (ODG-A03). Drafts reminders and letters in the customer's language and the agreed tone.

### PR-ODG-021 Explain

```
Role: you assist the AI Collections Message Reviewer at OmniDaily. Use case: Dunning Message Drafter (AIU-ODG-05). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the AI Collections Message Reviewer at OmniDaily. Use case: Dunning Message Drafter (AIU-ODG-05). Using only the approved inputs below, draft the output for home and personal care entities for the distributor credit review. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the AI Collections Message Reviewer at OmniDaily. Use case: Dunning Message Drafter (AIU-ODG-05). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the AI Collections Message Reviewer at OmniDaily. Use case: Dunning Message Drafter (AIU-ODG-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the AI Collections Message Reviewer at OmniDaily. Use case: Dunning Message Drafter (AIU-ODG-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

## AIU-ODG-06 Dispute Reason Classifier (Recommend)

Owner: Dispute Resolution Coordinator (ODG-R06). Reads customer messages and suggests the dispute reason and the owner to route it to.

### PR-ODG-026 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Dispute Reason Classifier (AIU-ODG-06). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Dispute Reason Classifier (AIU-ODG-06). Using only the approved inputs below, draft the output for food and beverage plants for the weekly retailer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Dispute Reason Classifier (AIU-ODG-06). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Dispute Reason Classifier (AIU-ODG-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Dispute Reason Classifier (AIU-ODG-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-ODG-07 Deduction Validator (Recommend)

Owner: Dispute Resolution Coordinator (ODG-R06). Checks a customer deduction against agreements and proofs of delivery and says whether it looks valid.

### PR-ODG-031 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Deduction Validator (AIU-ODG-07). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Deduction Validator (AIU-ODG-07). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade deduction settlement. Mark anything you are unsure of.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Deduction Validator (AIU-ODG-07). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Deduction Validator (AIU-ODG-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniDaily. Use case: Deduction Validator (AIU-ODG-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-ODG-08 Promise Follow-up Assistant (Monitor)

Owner: Collections Specialist (ODG-R05). Watches promise dates and tells the collector which promises were kept or broken.

### PR-ODG-036 Explain

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Promise Follow-up Assistant (AIU-ODG-08). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Promise Follow-up Assistant (AIU-ODG-08). Using only the approved inputs below, draft the output for home and personal care entities for the distributor credit review. Mark anything you are unsure of.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Promise Follow-up Assistant (AIU-ODG-08). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Promise Follow-up Assistant (AIU-ODG-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Collections Specialist at OmniDaily. Use case: Promise Follow-up Assistant (AIU-ODG-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

## AIU-ODG-09 Write-off Evidence Packager (Draft)

Owner: Receivables Controls Lead (ODG-R09). Assembles the collection history and evidence for a proposed write-off.

### PR-ODG-041 Explain

```
Role: you assist the Receivables Controls Lead at OmniDaily. Use case: Write-off Evidence Packager (AIU-ODG-09). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Receivables Controls Lead at OmniDaily. Use case: Write-off Evidence Packager (AIU-ODG-09). Using only the approved inputs below, draft the output for food and beverage plants for the weekly retailer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Receivables Controls Lead at OmniDaily. Use case: Write-off Evidence Packager (AIU-ODG-09). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Receivables Controls Lead at OmniDaily. Use case: Write-off Evidence Packager (AIU-ODG-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Receivables Controls Lead at OmniDaily. Use case: Write-off Evidence Packager (AIU-ODG-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

## AIU-ODG-10 Cash Forecast Narrator (Draft)

Owner: Cash Forecasting Analyst (ODG-R12). Drafts a short reading of expected receipts and the main risks, labelling scenario and measured figures.

### PR-ODG-046 Explain

```
Role: you assist the Cash Forecasting Analyst at OmniDaily. Use case: Cash Forecast Narrator (AIU-ODG-10). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Cash Forecasting Analyst at OmniDaily. Use case: Cash Forecast Narrator (AIU-ODG-10). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade deduction settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Cash Forecasting Analyst at OmniDaily. Use case: Cash Forecast Narrator (AIU-ODG-10). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Cash Forecasting Analyst at OmniDaily. Use case: Cash Forecast Narrator (AIU-ODG-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Cash Forecasting Analyst at OmniDaily. Use case: Cash Forecast Narrator (AIU-ODG-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

## AIU-ODG-11 Customer Query Answerer (Draft)

Owner: Billing Lead (ODG-R07). Drafts answers to customer questions about invoices, balances and payments from system data.

### PR-ODG-051 Explain

```
Role: you assist the Billing Lead at OmniDaily. Use case: Customer Query Answerer (AIU-ODG-11). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Billing Lead at OmniDaily. Use case: Customer Query Answerer (AIU-ODG-11). Using only the approved inputs below, draft the output for home and personal care entities for the distributor credit review. Mark anything you are unsure of.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Billing Lead at OmniDaily. Use case: Customer Query Answerer (AIU-ODG-11). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Billing Lead at OmniDaily. Use case: Customer Query Answerer (AIU-ODG-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Billing Lead at OmniDaily. Use case: Customer Query Answerer (AIU-ODG-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

## AIU-ODG-12 Collections Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether scoring and collection rules pressure some customer groups more than others with similar risk.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Collections Fairness Auditor (AIU-ODG-12). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Collections Fairness Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for food and beverage plants for the weekly retailer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Collections Fairness Auditor (AIU-ODG-12). Check the draft below against trade terms with deduction validation, distributor credit limits and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Collections Fairness Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Collections Fairness Auditor (AIU-ODG-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
