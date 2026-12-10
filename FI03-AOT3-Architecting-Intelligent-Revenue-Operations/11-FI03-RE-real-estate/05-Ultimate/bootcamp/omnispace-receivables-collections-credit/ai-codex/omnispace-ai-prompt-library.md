# OmniSpace AI prompt library (FI03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Credit Review Summariser (Draft)

Owner: Credit Analyst (OSP-R03). Summarises a customer's payment history, exposure and external signals for a credit review.

### PR-OSP-001 Explain

```
Role: you assist the Credit Analyst at OmniSpace. Use case: Credit Review Summariser (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Credit Analyst at OmniSpace. Use case: Credit Review Summariser (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the development sale completion receipts. Mark anything you are unsure of.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Credit Analyst at OmniSpace. Use case: Credit Review Summariser (AIU-OSP-01). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Credit Analyst at OmniSpace. Use case: Credit Review Summariser (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Credit Analyst at OmniSpace. Use case: Credit Review Summariser (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

## AIU-OSP-02 Cash Matching Assistant (Act with approval)

Owner: AI Cash Matching Owner (OSP-A01). Matches payments to invoices using remittance text and history, and proposes matches above a confidence level.

### PR-OSP-006 Explain

```
Role: you assist the AI Cash Matching Owner at OmniSpace. Use case: Cash Matching Assistant (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the AI Cash Matching Owner at OmniSpace. Use case: Cash Matching Assistant (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the service-charge reconciliation and collection. Mark anything you are unsure of.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the AI Cash Matching Owner at OmniSpace. Use case: Cash Matching Assistant (AIU-OSP-02). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the AI Cash Matching Owner at OmniSpace. Use case: Cash Matching Assistant (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the AI Cash Matching Owner at OmniSpace. Use case: Cash Matching Assistant (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

## AIU-OSP-03 Payment Date Predictor (Recommend)

Owner: AI Payment Prediction Steward (OSP-A02). Predicts when each open invoice is likely to be paid, with the main reasons.

### PR-OSP-011 Explain

```
Role: you assist the AI Payment Prediction Steward at OmniSpace. Use case: Payment Date Predictor (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the AI Payment Prediction Steward at OmniSpace. Use case: Payment Date Predictor (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly tenant rent run. Mark anything you are unsure of.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the AI Payment Prediction Steward at OmniSpace. Use case: Payment Date Predictor (AIU-OSP-03). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the AI Payment Prediction Steward at OmniSpace. Use case: Payment Date Predictor (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the AI Payment Prediction Steward at OmniSpace. Use case: Payment Date Predictor (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

## AIU-OSP-04 Collections Worklist Prioritiser (Recommend)

Owner: Collections Specialist (OSP-R05). Ranks accounts for today by amount, risk and predicted delay, and explains the ranking.

### PR-OSP-016 Explain

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Collections Worklist Prioritiser (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Collections Worklist Prioritiser (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the development sale completion receipts. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Collections Worklist Prioritiser (AIU-OSP-04). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Collections Worklist Prioritiser (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Collections Worklist Prioritiser (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

## AIU-OSP-05 Dunning Message Drafter (Draft)

Owner: AI Collections Message Reviewer (OSP-A03). Drafts reminders and letters in the customer's language and the agreed tone.

### PR-OSP-021 Explain

```
Role: you assist the AI Collections Message Reviewer at OmniSpace. Use case: Dunning Message Drafter (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Collections Message Reviewer at OmniSpace. Use case: Dunning Message Drafter (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the service-charge reconciliation and collection. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Collections Message Reviewer at OmniSpace. Use case: Dunning Message Drafter (AIU-OSP-05). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Collections Message Reviewer at OmniSpace. Use case: Dunning Message Drafter (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Collections Message Reviewer at OmniSpace. Use case: Dunning Message Drafter (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

## AIU-OSP-06 Dispute Reason Classifier (Recommend)

Owner: Dispute Resolution Coordinator (OSP-R06). Reads customer messages and suggests the dispute reason and the owner to route it to.

### PR-OSP-026 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Dispute Reason Classifier (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Dispute Reason Classifier (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly tenant rent run. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Dispute Reason Classifier (AIU-OSP-06). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Dispute Reason Classifier (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Dispute Reason Classifier (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OSP-07 Deduction Validator (Recommend)

Owner: Dispute Resolution Coordinator (OSP-R06). Checks a customer deduction against agreements and proofs of delivery and says whether it looks valid.

### PR-OSP-031 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Deduction Validator (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Deduction Validator (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the development sale completion receipts. Mark anything you are unsure of.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Deduction Validator (AIU-OSP-07). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Deduction Validator (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniSpace. Use case: Deduction Validator (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OSP-08 Promise Follow-up Assistant (Monitor)

Owner: Collections Specialist (OSP-R05). Watches promise dates and tells the collector which promises were kept or broken.

### PR-OSP-036 Explain

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Promise Follow-up Assistant (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Promise Follow-up Assistant (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the service-charge reconciliation and collection. Mark anything you are unsure of.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Promise Follow-up Assistant (AIU-OSP-08). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Promise Follow-up Assistant (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Collections Specialist at OmniSpace. Use case: Promise Follow-up Assistant (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

## AIU-OSP-09 Write-off Evidence Packager (Draft)

Owner: Receivables Controls Lead (OSP-R09). Assembles the collection history and evidence for a proposed write-off.

### PR-OSP-041 Explain

```
Role: you assist the Receivables Controls Lead at OmniSpace. Use case: Write-off Evidence Packager (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Receivables Controls Lead at OmniSpace. Use case: Write-off Evidence Packager (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly tenant rent run. Mark anything you are unsure of.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Receivables Controls Lead at OmniSpace. Use case: Write-off Evidence Packager (AIU-OSP-09). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Receivables Controls Lead at OmniSpace. Use case: Write-off Evidence Packager (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Receivables Controls Lead at OmniSpace. Use case: Write-off Evidence Packager (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

## AIU-OSP-10 Cash Forecast Narrator (Draft)

Owner: Cash Forecasting Analyst (OSP-R12). Drafts a short reading of expected receipts and the main risks, labelling scenario and measured figures.

### PR-OSP-046 Explain

```
Role: you assist the Cash Forecasting Analyst at OmniSpace. Use case: Cash Forecast Narrator (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Cash Forecasting Analyst at OmniSpace. Use case: Cash Forecast Narrator (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the development sale completion receipts. Mark anything you are unsure of.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Cash Forecasting Analyst at OmniSpace. Use case: Cash Forecast Narrator (AIU-OSP-10). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Cash Forecasting Analyst at OmniSpace. Use case: Cash Forecast Narrator (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Cash Forecasting Analyst at OmniSpace. Use case: Cash Forecast Narrator (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

## AIU-OSP-11 Customer Query Answerer (Draft)

Owner: Billing Lead (OSP-R07). Drafts answers to customer questions about invoices, balances and payments from system data.

### PR-OSP-051 Explain

```
Role: you assist the Billing Lead at OmniSpace. Use case: Customer Query Answerer (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Billing Lead at OmniSpace. Use case: Customer Query Answerer (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the service-charge reconciliation and collection. Mark anything you are unsure of.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Billing Lead at OmniSpace. Use case: Customer Query Answerer (AIU-OSP-11). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Billing Lead at OmniSpace. Use case: Customer Query Answerer (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Billing Lead at OmniSpace. Use case: Customer Query Answerer (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

## AIU-OSP-12 Collections Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether scoring and collection rules pressure some customer groups more than others with similar risk.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Collections Fairness Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Collections Fairness Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the monthly tenant rent run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Collections Fairness Auditor (AIU-OSP-12). Check the draft below against lease terms, rent deposit and guarantee rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Collections Fairness Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Collections Fairness Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
