# OmniVerse AI prompt library (FI03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Credit Review Summariser (Draft)

Owner: Credit Analyst (OVE-R03). Summarises a customer's payment history, exposure and external signals for a credit review.

### PR-OVE-001 Explain

```
Role: you assist the Credit Analyst at OmniVerse. Use case: Credit Review Summariser (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Credit Analyst at OmniVerse. Use case: Credit Review Summariser (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the retail fuel card billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Credit Analyst at OmniVerse. Use case: Credit Review Summariser (AIU-OVE-01). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Credit Analyst at OmniVerse. Use case: Credit Review Summariser (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Credit Analyst at OmniVerse. Use case: Credit Review Summariser (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

## AIU-OVE-02 Cash Matching Assistant (Act with approval)

Owner: AI Cash Matching Owner (OVE-A01). Matches payments to invoices using remittance text and history, and proposes matches above a confidence level.

### PR-OVE-006 Explain

```
Role: you assist the AI Cash Matching Owner at OmniVerse. Use case: Cash Matching Assistant (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the AI Cash Matching Owner at OmniVerse. Use case: Cash Matching Assistant (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the wholesale gas and power settlement. Mark anything you are unsure of.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the AI Cash Matching Owner at OmniVerse. Use case: Cash Matching Assistant (AIU-OVE-02). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the AI Cash Matching Owner at OmniVerse. Use case: Cash Matching Assistant (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the AI Cash Matching Owner at OmniVerse. Use case: Cash Matching Assistant (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

## AIU-OVE-03 Payment Date Predictor (Recommend)

Owner: AI Payment Prediction Steward (OVE-A02). Predicts when each open invoice is likely to be paid, with the main reasons.

### PR-OVE-011 Explain

```
Role: you assist the AI Payment Prediction Steward at OmniVerse. Use case: Payment Date Predictor (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the AI Payment Prediction Steward at OmniVerse. Use case: Payment Date Predictor (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the AI Payment Prediction Steward at OmniVerse. Use case: Payment Date Predictor (AIU-OVE-03). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the AI Payment Prediction Steward at OmniVerse. Use case: Payment Date Predictor (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the AI Payment Prediction Steward at OmniVerse. Use case: Payment Date Predictor (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

## AIU-OVE-04 Collections Worklist Prioritiser (Recommend)

Owner: Collections Specialist (OVE-R05). Ranks accounts for today by amount, risk and predicted delay, and explains the ranking.

### PR-OVE-016 Explain

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Collections Worklist Prioritiser (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Collections Worklist Prioritiser (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the retail fuel card billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Collections Worklist Prioritiser (AIU-OVE-04). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Collections Worklist Prioritiser (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Collections Worklist Prioritiser (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

## AIU-OVE-05 Dunning Message Drafter (Draft)

Owner: AI Collections Message Reviewer (OVE-A03). Drafts reminders and letters in the customer's language and the agreed tone.

### PR-OVE-021 Explain

```
Role: you assist the AI Collections Message Reviewer at OmniVerse. Use case: Dunning Message Drafter (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the AI Collections Message Reviewer at OmniVerse. Use case: Dunning Message Drafter (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the wholesale gas and power settlement. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the AI Collections Message Reviewer at OmniVerse. Use case: Dunning Message Drafter (AIU-OVE-05). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the AI Collections Message Reviewer at OmniVerse. Use case: Dunning Message Drafter (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the AI Collections Message Reviewer at OmniVerse. Use case: Dunning Message Drafter (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

## AIU-OVE-06 Dispute Reason Classifier (Recommend)

Owner: Dispute Resolution Coordinator (OVE-R06). Reads customer messages and suggests the dispute reason and the owner to route it to.

### PR-OVE-026 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Dispute Reason Classifier (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Dispute Reason Classifier (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Dispute Reason Classifier (AIU-OVE-06). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Dispute Reason Classifier (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Dispute Reason Classifier (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OVE-07 Deduction Validator (Recommend)

Owner: Dispute Resolution Coordinator (OVE-R06). Checks a customer deduction against agreements and proofs of delivery and says whether it looks valid.

### PR-OVE-031 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Deduction Validator (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Deduction Validator (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the retail fuel card billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Deduction Validator (AIU-OVE-07). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Deduction Validator (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniVerse. Use case: Deduction Validator (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OVE-08 Promise Follow-up Assistant (Monitor)

Owner: Collections Specialist (OVE-R05). Watches promise dates and tells the collector which promises were kept or broken.

### PR-OVE-036 Explain

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Promise Follow-up Assistant (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Promise Follow-up Assistant (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the wholesale gas and power settlement. Mark anything you are unsure of.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Promise Follow-up Assistant (AIU-OVE-08). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Promise Follow-up Assistant (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Collections Specialist at OmniVerse. Use case: Promise Follow-up Assistant (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

## AIU-OVE-09 Write-off Evidence Packager (Draft)

Owner: Receivables Controls Lead (OVE-R09). Assembles the collection history and evidence for a proposed write-off.

### PR-OVE-041 Explain

```
Role: you assist the Receivables Controls Lead at OmniVerse. Use case: Write-off Evidence Packager (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Receivables Controls Lead at OmniVerse. Use case: Write-off Evidence Packager (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Receivables Controls Lead at OmniVerse. Use case: Write-off Evidence Packager (AIU-OVE-09). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Receivables Controls Lead at OmniVerse. Use case: Write-off Evidence Packager (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Receivables Controls Lead at OmniVerse. Use case: Write-off Evidence Packager (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

## AIU-OVE-10 Cash Forecast Narrator (Draft)

Owner: Cash Forecasting Analyst (OVE-R12). Drafts a short reading of expected receipts and the main risks, labelling scenario and measured figures.

### PR-OVE-046 Explain

```
Role: you assist the Cash Forecasting Analyst at OmniVerse. Use case: Cash Forecast Narrator (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Cash Forecasting Analyst at OmniVerse. Use case: Cash Forecast Narrator (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the retail fuel card billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Cash Forecasting Analyst at OmniVerse. Use case: Cash Forecast Narrator (AIU-OVE-10). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Cash Forecasting Analyst at OmniVerse. Use case: Cash Forecast Narrator (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Cash Forecasting Analyst at OmniVerse. Use case: Cash Forecast Narrator (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

## AIU-OVE-11 Customer Query Answerer (Draft)

Owner: Billing Lead (OVE-R07). Drafts answers to customer questions about invoices, balances and payments from system data.

### PR-OVE-051 Explain

```
Role: you assist the Billing Lead at OmniVerse. Use case: Customer Query Answerer (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Billing Lead at OmniVerse. Use case: Customer Query Answerer (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the wholesale gas and power settlement. Mark anything you are unsure of.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Billing Lead at OmniVerse. Use case: Customer Query Answerer (AIU-OVE-11). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Billing Lead at OmniVerse. Use case: Customer Query Answerer (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Billing Lead at OmniVerse. Use case: Customer Query Answerer (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

## AIU-OVE-12 Collections Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether scoring and collection rules pressure some customer groups more than others with similar risk.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Collections Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Collections Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Collections Fairness Auditor (AIU-OVE-12). Check the draft below against counterparty credit limits with collateral, energy-market settlement rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Collections Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Collections Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
