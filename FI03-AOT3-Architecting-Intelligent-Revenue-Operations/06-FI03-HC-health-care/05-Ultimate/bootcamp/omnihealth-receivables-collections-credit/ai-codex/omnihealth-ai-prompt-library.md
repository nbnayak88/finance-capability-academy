# OmniHealth AI prompt library (FI03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Credit Review Summariser (Draft)

Owner: Credit Analyst (OHS-R03). Summarises a customer's payment history, exposure and external signals for a credit review.

### PR-OHS-001 Explain

```
Role: you assist the Credit Analyst at OmniHealth. Use case: Credit Review Summariser (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the Credit Analyst at OmniHealth. Use case: Credit Review Summariser (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant drawdown. Mark anything you are unsure of.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the Credit Analyst at OmniHealth. Use case: Credit Review Summariser (AIU-OHS-01). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the Credit Analyst at OmniHealth. Use case: Credit Review Summariser (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the Credit Analyst at OmniHealth. Use case: Credit Review Summariser (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

## AIU-OHS-02 Cash Matching Assistant (Act with approval)

Owner: AI Cash Matching Owner (OHS-A01). Matches payments to invoices using remittance text and history, and proposes matches above a confidence level.

### PR-OHS-006 Explain

```
Role: you assist the AI Cash Matching Owner at OmniHealth. Use case: Cash Matching Assistant (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the AI Cash Matching Owner at OmniHealth. Use case: Cash Matching Assistant (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the patient self-pay statement run. Mark anything you are unsure of.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the AI Cash Matching Owner at OmniHealth. Use case: Cash Matching Assistant (AIU-OHS-02). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the AI Cash Matching Owner at OmniHealth. Use case: Cash Matching Assistant (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the AI Cash Matching Owner at OmniHealth. Use case: Cash Matching Assistant (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

## AIU-OHS-03 Payment Date Predictor (Recommend)

Owner: AI Payment Prediction Steward (OHS-A02). Predicts when each open invoice is likely to be paid, with the main reasons.

### PR-OHS-011 Explain

```
Role: you assist the AI Payment Prediction Steward at OmniHealth. Use case: Payment Date Predictor (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the AI Payment Prediction Steward at OmniHealth. Use case: Payment Date Predictor (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the AI Payment Prediction Steward at OmniHealth. Use case: Payment Date Predictor (AIU-OHS-03). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the AI Payment Prediction Steward at OmniHealth. Use case: Payment Date Predictor (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the AI Payment Prediction Steward at OmniHealth. Use case: Payment Date Predictor (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

## AIU-OHS-04 Collections Worklist Prioritiser (Recommend)

Owner: Collections Specialist (OHS-R05). Ranks accounts for today by amount, risk and predicted delay, and explains the ranking.

### PR-OHS-016 Explain

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Collections Worklist Prioritiser (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Collections Worklist Prioritiser (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant drawdown. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Collections Worklist Prioritiser (AIU-OHS-04). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Collections Worklist Prioritiser (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Collections Worklist Prioritiser (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

## AIU-OHS-05 Dunning Message Drafter (Draft)

Owner: AI Collections Message Reviewer (OHS-A03). Drafts reminders and letters in the customer's language and the agreed tone.

### PR-OHS-021 Explain

```
Role: you assist the AI Collections Message Reviewer at OmniHealth. Use case: Dunning Message Drafter (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the AI Collections Message Reviewer at OmniHealth. Use case: Dunning Message Drafter (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the patient self-pay statement run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the AI Collections Message Reviewer at OmniHealth. Use case: Dunning Message Drafter (AIU-OHS-05). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the AI Collections Message Reviewer at OmniHealth. Use case: Dunning Message Drafter (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the AI Collections Message Reviewer at OmniHealth. Use case: Dunning Message Drafter (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

## AIU-OHS-06 Dispute Reason Classifier (Recommend)

Owner: Dispute Resolution Coordinator (OHS-R06). Reads customer messages and suggests the dispute reason and the owner to route it to.

### PR-OHS-026 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Dispute Reason Classifier (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Dispute Reason Classifier (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Dispute Reason Classifier (AIU-OHS-06). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Dispute Reason Classifier (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Dispute Reason Classifier (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OHS-07 Deduction Validator (Recommend)

Owner: Dispute Resolution Coordinator (OHS-R06). Checks a customer deduction against agreements and proofs of delivery and says whether it looks valid.

### PR-OHS-031 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Deduction Validator (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Deduction Validator (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant drawdown. Mark anything you are unsure of.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Deduction Validator (AIU-OHS-07). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Deduction Validator (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniHealth. Use case: Deduction Validator (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OHS-08 Promise Follow-up Assistant (Monitor)

Owner: Collections Specialist (OHS-R05). Watches promise dates and tells the collector which promises were kept or broken.

### PR-OHS-036 Explain

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Promise Follow-up Assistant (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Promise Follow-up Assistant (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the patient self-pay statement run. Mark anything you are unsure of.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Promise Follow-up Assistant (AIU-OHS-08). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Promise Follow-up Assistant (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the Collections Specialist at OmniHealth. Use case: Promise Follow-up Assistant (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

## AIU-OHS-09 Write-off Evidence Packager (Draft)

Owner: Receivables Controls Lead (OHS-R09). Assembles the collection history and evidence for a proposed write-off.

### PR-OHS-041 Explain

```
Role: you assist the Receivables Controls Lead at OmniHealth. Use case: Write-off Evidence Packager (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the Receivables Controls Lead at OmniHealth. Use case: Write-off Evidence Packager (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the Receivables Controls Lead at OmniHealth. Use case: Write-off Evidence Packager (AIU-OHS-09). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the Receivables Controls Lead at OmniHealth. Use case: Write-off Evidence Packager (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the Receivables Controls Lead at OmniHealth. Use case: Write-off Evidence Packager (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

## AIU-OHS-10 Cash Forecast Narrator (Draft)

Owner: Cash Forecasting Analyst (OHS-R12). Drafts a short reading of expected receipts and the main risks, labelling scenario and measured figures.

### PR-OHS-046 Explain

```
Role: you assist the Cash Forecasting Analyst at OmniHealth. Use case: Cash Forecast Narrator (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Cash Forecasting Analyst at OmniHealth. Use case: Cash Forecast Narrator (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant drawdown. Mark anything you are unsure of.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Cash Forecasting Analyst at OmniHealth. Use case: Cash Forecast Narrator (AIU-OHS-10). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Cash Forecasting Analyst at OmniHealth. Use case: Cash Forecast Narrator (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Cash Forecasting Analyst at OmniHealth. Use case: Cash Forecast Narrator (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

## AIU-OHS-11 Customer Query Answerer (Draft)

Owner: Billing Lead (OHS-R07). Drafts answers to customer questions about invoices, balances and payments from system data.

### PR-OHS-051 Explain

```
Role: you assist the Billing Lead at OmniHealth. Use case: Customer Query Answerer (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Billing Lead at OmniHealth. Use case: Customer Query Answerer (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the patient self-pay statement run. Mark anything you are unsure of.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Billing Lead at OmniHealth. Use case: Customer Query Answerer (AIU-OHS-11). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Billing Lead at OmniHealth. Use case: Customer Query Answerer (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Billing Lead at OmniHealth. Use case: Customer Query Answerer (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

## AIU-OHS-12 Collections Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether scoring and collection rules pressure some customer groups more than others with similar risk.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Collections Fairness Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Collections Fairness Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Collections Fairness Auditor (AIU-OHS-12). Check the draft below against payer contract terms, patient hardship and fair-collection rules and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Collections Fairness Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Collections Fairness Auditor (AIU-OHS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
