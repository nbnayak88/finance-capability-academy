# OmniWorks AI prompt library (FI03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Credit Review Summariser (Draft)

Owner: Credit Analyst (OW-R03). Summarises a customer's payment history, exposure and external signals for a credit review.

### PR-OW-001 Explain

```
Role: you assist the Credit Analyst at OmniWorks. Use case: Credit Review Summariser (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the Credit Analyst at OmniWorks. Use case: Credit Review Summariser (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the aftermarket service contract invoicing. Mark anything you are unsure of.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the Credit Analyst at OmniWorks. Use case: Credit Review Summariser (AIU-OW-01). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the Credit Analyst at OmniWorks. Use case: Credit Review Summariser (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the Credit Analyst at OmniWorks. Use case: Credit Review Summariser (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

## AIU-OW-02 Cash Matching Assistant (Act with approval)

Owner: AI Cash Matching Owner (OW-A01). Matches payments to invoices using remittance text and history, and proposes matches above a confidence level.

### PR-OW-006 Explain

```
Role: you assist the AI Cash Matching Owner at OmniWorks. Use case: Cash Matching Assistant (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the AI Cash Matching Owner at OmniWorks. Use case: Cash Matching Assistant (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project milestone billing and collection. Mark anything you are unsure of.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the AI Cash Matching Owner at OmniWorks. Use case: Cash Matching Assistant (AIU-OW-02). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the AI Cash Matching Owner at OmniWorks. Use case: Cash Matching Assistant (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the AI Cash Matching Owner at OmniWorks. Use case: Cash Matching Assistant (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

## AIU-OW-03 Payment Date Predictor (Recommend)

Owner: AI Payment Prediction Steward (OW-A02). Predicts when each open invoice is likely to be paid, with the main reasons.

### PR-OW-011 Explain

```
Role: you assist the AI Payment Prediction Steward at OmniWorks. Use case: Payment Date Predictor (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the AI Payment Prediction Steward at OmniWorks. Use case: Payment Date Predictor (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the AI Payment Prediction Steward at OmniWorks. Use case: Payment Date Predictor (AIU-OW-03). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the AI Payment Prediction Steward at OmniWorks. Use case: Payment Date Predictor (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the AI Payment Prediction Steward at OmniWorks. Use case: Payment Date Predictor (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

## AIU-OW-04 Collections Worklist Prioritiser (Recommend)

Owner: Collections Specialist (OW-R05). Ranks accounts for today by amount, risk and predicted delay, and explains the ranking.

### PR-OW-016 Explain

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Collections Worklist Prioritiser (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Collections Worklist Prioritiser (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the aftermarket service contract invoicing. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Collections Worklist Prioritiser (AIU-OW-04). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Collections Worklist Prioritiser (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Collections Worklist Prioritiser (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

## AIU-OW-05 Dunning Message Drafter (Draft)

Owner: AI Collections Message Reviewer (OW-A03). Drafts reminders and letters in the customer's language and the agreed tone.

### PR-OW-021 Explain

```
Role: you assist the AI Collections Message Reviewer at OmniWorks. Use case: Dunning Message Drafter (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the AI Collections Message Reviewer at OmniWorks. Use case: Dunning Message Drafter (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project milestone billing and collection. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the AI Collections Message Reviewer at OmniWorks. Use case: Dunning Message Drafter (AIU-OW-05). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the AI Collections Message Reviewer at OmniWorks. Use case: Dunning Message Drafter (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the AI Collections Message Reviewer at OmniWorks. Use case: Dunning Message Drafter (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

## AIU-OW-06 Dispute Reason Classifier (Recommend)

Owner: Dispute Resolution Coordinator (OW-R06). Reads customer messages and suggests the dispute reason and the owner to route it to.

### PR-OW-026 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Dispute Reason Classifier (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Dispute Reason Classifier (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Dispute Reason Classifier (AIU-OW-06). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Dispute Reason Classifier (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Dispute Reason Classifier (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OW-07 Deduction Validator (Recommend)

Owner: Dispute Resolution Coordinator (OW-R06). Checks a customer deduction against agreements and proofs of delivery and says whether it looks valid.

### PR-OW-031 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Deduction Validator (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Deduction Validator (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the aftermarket service contract invoicing. Mark anything you are unsure of.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Deduction Validator (AIU-OW-07). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Deduction Validator (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniWorks. Use case: Deduction Validator (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OW-08 Promise Follow-up Assistant (Monitor)

Owner: Collections Specialist (OW-R05). Watches promise dates and tells the collector which promises were kept or broken.

### PR-OW-036 Explain

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Promise Follow-up Assistant (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Promise Follow-up Assistant (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project milestone billing and collection. Mark anything you are unsure of.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Promise Follow-up Assistant (AIU-OW-08). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Promise Follow-up Assistant (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Collections Specialist at OmniWorks. Use case: Promise Follow-up Assistant (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

## AIU-OW-09 Write-off Evidence Packager (Draft)

Owner: Receivables Controls Lead (OW-R09). Assembles the collection history and evidence for a proposed write-off.

### PR-OW-041 Explain

```
Role: you assist the Receivables Controls Lead at OmniWorks. Use case: Write-off Evidence Packager (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Receivables Controls Lead at OmniWorks. Use case: Write-off Evidence Packager (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Receivables Controls Lead at OmniWorks. Use case: Write-off Evidence Packager (AIU-OW-09). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Receivables Controls Lead at OmniWorks. Use case: Write-off Evidence Packager (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Receivables Controls Lead at OmniWorks. Use case: Write-off Evidence Packager (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

## AIU-OW-10 Cash Forecast Narrator (Draft)

Owner: Cash Forecasting Analyst (OW-R12). Drafts a short reading of expected receipts and the main risks, labelling scenario and measured figures.

### PR-OW-046 Explain

```
Role: you assist the Cash Forecasting Analyst at OmniWorks. Use case: Cash Forecast Narrator (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Cash Forecasting Analyst at OmniWorks. Use case: Cash Forecast Narrator (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the aftermarket service contract invoicing. Mark anything you are unsure of.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Cash Forecasting Analyst at OmniWorks. Use case: Cash Forecast Narrator (AIU-OW-10). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Cash Forecasting Analyst at OmniWorks. Use case: Cash Forecast Narrator (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Cash Forecasting Analyst at OmniWorks. Use case: Cash Forecast Narrator (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

## AIU-OW-11 Customer Query Answerer (Draft)

Owner: Billing Lead (OW-R07). Drafts answers to customer questions about invoices, balances and payments from system data.

### PR-OW-051 Explain

```
Role: you assist the Billing Lead at OmniWorks. Use case: Customer Query Answerer (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Billing Lead at OmniWorks. Use case: Customer Query Answerer (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project milestone billing and collection. Mark anything you are unsure of.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Billing Lead at OmniWorks. Use case: Customer Query Answerer (AIU-OW-11). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Billing Lead at OmniWorks. Use case: Customer Query Answerer (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Billing Lead at OmniWorks. Use case: Customer Query Answerer (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

## AIU-OW-12 Collections Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether scoring and collection rules pressure some customer groups more than others with similar risk.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Collections Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Collections Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly customer statement run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Collections Fairness Auditor (AIU-OW-12). Check the draft below against project retention and milestone acceptance, cross-currency settlement and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Collections Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Collections Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
