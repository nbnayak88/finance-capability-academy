# OmniConnect AI prompt library (FI03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Credit Review Summariser (Draft)

Owner: Credit Analyst (OCN-R03). Summarises a customer's payment history, exposure and external signals for a credit review.

### PR-OCN-001 Explain

```
Role: you assist the Credit Analyst at OmniConnect. Use case: Credit Review Summariser (AIU-OCN-01). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Credit Analyst at OmniConnect. Use case: Credit Review Summariser (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity entities for the advertising agency receivable run. Mark anything you are unsure of.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Credit Analyst at OmniConnect. Use case: Credit Review Summariser (AIU-OCN-01). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Credit Analyst at OmniConnect. Use case: Credit Review Summariser (AIU-OCN-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Credit Analyst at OmniConnect. Use case: Credit Review Summariser (AIU-OCN-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: set or change a credit limit. Summary only; the analyst decides the limit.

Human check: Credit Analyst reviews the output before any use.

## AIU-OCN-02 Cash Matching Assistant (Act with approval)

Owner: AI Cash Matching Owner (OCN-A01). Matches payments to invoices using remittance text and history, and proposes matches above a confidence level.

### PR-OCN-006 Explain

```
Role: you assist the AI Cash Matching Owner at OmniConnect. Use case: Cash Matching Assistant (AIU-OCN-02). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the AI Cash Matching Owner at OmniConnect. Use case: Cash Matching Assistant (AIU-OCN-02). Using only the approved inputs below, draft the output for media and content entities for the enterprise connectivity collection. Mark anything you are unsure of.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the AI Cash Matching Owner at OmniConnect. Use case: Cash Matching Assistant (AIU-OCN-02). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the AI Cash Matching Owner at OmniConnect. Use case: Cash Matching Assistant (AIU-OCN-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the AI Cash Matching Owner at OmniConnect. Use case: Cash Matching Assistant (AIU-OCN-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a match below the agreed confidence. Rules approved by the owner; low-confidence items go to a person.

Human check: AI Cash Matching Owner reviews the output before any use.

## AIU-OCN-03 Payment Date Predictor (Recommend)

Owner: AI Payment Prediction Steward (OCN-A02). Predicts when each open invoice is likely to be paid, with the main reasons.

### PR-OCN-011 Explain

```
Role: you assist the AI Payment Prediction Steward at OmniConnect. Use case: Payment Date Predictor (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the AI Payment Prediction Steward at OmniConnect. Use case: Payment Date Predictor (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and fixed network entities for the monthly consumer billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the AI Payment Prediction Steward at OmniConnect. Use case: Payment Date Predictor (AIU-OCN-03). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the AI Payment Prediction Steward at OmniConnect. Use case: Payment Date Predictor (AIU-OCN-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the AI Payment Prediction Steward at OmniConnect. Use case: Payment Date Predictor (AIU-OCN-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a collection strategy on its own. Predictions inform the worklist; collectors decide the action.

Human check: AI Payment Prediction Steward reviews the output before any use.

## AIU-OCN-04 Collections Worklist Prioritiser (Recommend)

Owner: Collections Specialist (OCN-R05). Ranks accounts for today by amount, risk and predicted delay, and explains the ranking.

### PR-OCN-016 Explain

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Collections Worklist Prioritiser (AIU-OCN-04). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Collections Worklist Prioritiser (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity entities for the advertising agency receivable run. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Collections Worklist Prioritiser (AIU-OCN-04). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Collections Worklist Prioritiser (AIU-OCN-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Collections Worklist Prioritiser (AIU-OCN-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer automatically. Collectors choose who to contact.

Human check: Collections Specialist reviews the output before any use.

## AIU-OCN-05 Dunning Message Drafter (Draft)

Owner: AI Collections Message Reviewer (OCN-A03). Drafts reminders and letters in the customer's language and the agreed tone.

### PR-OCN-021 Explain

```
Role: you assist the AI Collections Message Reviewer at OmniConnect. Use case: Dunning Message Drafter (AIU-OCN-05). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the AI Collections Message Reviewer at OmniConnect. Use case: Dunning Message Drafter (AIU-OCN-05). Using only the approved inputs below, draft the output for media and content entities for the enterprise connectivity collection. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the AI Collections Message Reviewer at OmniConnect. Use case: Dunning Message Drafter (AIU-OCN-05). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the AI Collections Message Reviewer at OmniConnect. Use case: Dunning Message Drafter (AIU-OCN-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the AI Collections Message Reviewer at OmniConnect. Use case: Dunning Message Drafter (AIU-OCN-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. A person approves each template and edits individual messages.

Human check: AI Collections Message Reviewer reviews the output before any use.

## AIU-OCN-06 Dispute Reason Classifier (Recommend)

Owner: Dispute Resolution Coordinator (OCN-R06). Reads customer messages and suggests the dispute reason and the owner to route it to.

### PR-OCN-026 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Dispute Reason Classifier (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Dispute Reason Classifier (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and fixed network entities for the monthly consumer billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Dispute Reason Classifier (AIU-OCN-06). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Dispute Reason Classifier (AIU-OCN-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Dispute Reason Classifier (AIU-OCN-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: accept or reject a dispute. The coordinator confirms the reason and routing.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OCN-07 Deduction Validator (Recommend)

Owner: Dispute Resolution Coordinator (OCN-R06). Checks a customer deduction against agreements and proofs of delivery and says whether it looks valid.

### PR-OCN-031 Explain

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Deduction Validator (AIU-OCN-07). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Deduction Validator (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity entities for the advertising agency receivable run. Mark anything you are unsure of.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Deduction Validator (AIU-OCN-07). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Deduction Validator (AIU-OCN-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the Dispute Resolution Coordinator at OmniConnect. Use case: Deduction Validator (AIU-OCN-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write off a deduction. A person decides; validation never posts.

Human check: Dispute Resolution Coordinator reviews the output before any use.

## AIU-OCN-08 Promise Follow-up Assistant (Monitor)

Owner: Collections Specialist (OCN-R05). Watches promise dates and tells the collector which promises were kept or broken.

### PR-OCN-036 Explain

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Promise Follow-up Assistant (AIU-OCN-08). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Promise Follow-up Assistant (AIU-OCN-08). Using only the approved inputs below, draft the output for media and content entities for the enterprise connectivity collection. Mark anything you are unsure of.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Promise Follow-up Assistant (AIU-OCN-08). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Promise Follow-up Assistant (AIU-OCN-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Collections Specialist at OmniConnect. Use case: Promise Follow-up Assistant (AIU-OCN-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: restart dunning on its own. Alerts only; the collector decides the next step.

Human check: Collections Specialist reviews the output before any use.

## AIU-OCN-09 Write-off Evidence Packager (Draft)

Owner: Receivables Controls Lead (OCN-R09). Assembles the collection history and evidence for a proposed write-off.

### PR-OCN-041 Explain

```
Role: you assist the Receivables Controls Lead at OmniConnect. Use case: Write-off Evidence Packager (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the Receivables Controls Lead at OmniConnect. Use case: Write-off Evidence Packager (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and fixed network entities for the monthly consumer billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the Receivables Controls Lead at OmniConnect. Use case: Write-off Evidence Packager (AIU-OCN-09). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the Receivables Controls Lead at OmniConnect. Use case: Write-off Evidence Packager (AIU-OCN-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the Receivables Controls Lead at OmniConnect. Use case: Write-off Evidence Packager (AIU-OCN-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a write-off. Packages only; the approver decides.

Human check: Receivables Controls Lead reviews the output before any use.

## AIU-OCN-10 Cash Forecast Narrator (Draft)

Owner: Cash Forecasting Analyst (OCN-R12). Drafts a short reading of expected receipts and the main risks, labelling scenario and measured figures.

### PR-OCN-046 Explain

```
Role: you assist the Cash Forecasting Analyst at OmniConnect. Use case: Cash Forecast Narrator (AIU-OCN-10). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Cash Forecasting Analyst at OmniConnect. Use case: Cash Forecast Narrator (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity entities for the advertising agency receivable run. Mark anything you are unsure of.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Cash Forecasting Analyst at OmniConnect. Use case: Cash Forecast Narrator (AIU-OCN-10). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Cash Forecasting Analyst at OmniConnect. Use case: Cash Forecast Narrator (AIU-OCN-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Cash Forecasting Analyst at OmniConnect. Use case: Cash Forecast Narrator (AIU-OCN-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a forecast without review. Uses supplied figures only; a person checks before use.

Human check: Cash Forecasting Analyst reviews the output before any use.

## AIU-OCN-11 Customer Query Answerer (Draft)

Owner: Billing Lead (OCN-R07). Drafts answers to customer questions about invoices, balances and payments from system data.

### PR-OCN-051 Explain

```
Role: you assist the Billing Lead at OmniConnect. Use case: Customer Query Answerer (AIU-OCN-11). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the Billing Lead at OmniConnect. Use case: Customer Query Answerer (AIU-OCN-11). Using only the approved inputs below, draft the output for media and content entities for the enterprise connectivity collection. Mark anything you are unsure of.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the Billing Lead at OmniConnect. Use case: Customer Query Answerer (AIU-OCN-11). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the Billing Lead at OmniConnect. Use case: Customer Query Answerer (AIU-OCN-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the Billing Lead at OmniConnect. Use case: Customer Query Answerer (AIU-OCN-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a credit or a due-date change. Uses system data only; a person sends.

Human check: Billing Lead reviews the output before any use.

## AIU-OCN-12 Collections Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A04). Checks whether scoring and collection rules pressure some customer groups more than others with similar risk.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Collections Fairness Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Collections Fairness Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and fixed network entities for the monthly consumer billing cycle. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Collections Fairness Auditor (AIU-OCN-12). Check the draft below against consumer protection rules on billing and collection, service-credit terms and dual approval for write-offs above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Collections Fairness Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Collections Fairness Auditor (AIU-OCN-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
