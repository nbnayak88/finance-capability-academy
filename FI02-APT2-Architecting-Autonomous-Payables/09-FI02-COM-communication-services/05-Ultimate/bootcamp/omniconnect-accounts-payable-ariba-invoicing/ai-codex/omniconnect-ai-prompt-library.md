# OmniConnect AI prompt library (FI02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Supplier Bank Change Checker (Monitor)

Owner: Supplier Master Data Steward (OCN-R03). Compares a requested bank change with independent sources and past patterns, and flags risk with the reason.

### PR-OCN-001 Explain

```
Role: you assist the Supplier Master Data Steward at OmniConnect. Use case: Supplier Bank Change Checker (AIU-OCN-01). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Supplier Master Data Steward at OmniConnect. Use case: Supplier Bank Change Checker (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content rights payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Supplier Master Data Steward at OmniConnect. Use case: Supplier Bank Change Checker (AIU-OCN-01). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Supplier Master Data Steward at OmniConnect. Use case: Supplier Bank Change Checker (AIU-OCN-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Supplier Master Data Steward at OmniConnect. Use case: Supplier Bank Change Checker (AIU-OCN-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

## AIU-OCN-02 Invoice Data Extractor (Draft)

Owner: AI Invoice Capture Owner (OCN-A01). Reads PDF and paper invoices and proposes header and line data, with a confidence level per field.

### PR-OCN-006 Explain

```
Role: you assist the AI Invoice Capture Owner at OmniConnect. Use case: Invoice Data Extractor (AIU-OCN-02). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the AI Invoice Capture Owner at OmniConnect. Use case: Invoice Data Extractor (AIU-OCN-02). Using only the approved inputs below, draft the output for media and content entities for the network and tower lease settlement. Mark anything you are unsure of.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the AI Invoice Capture Owner at OmniConnect. Use case: Invoice Data Extractor (AIU-OCN-02). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the AI Invoice Capture Owner at OmniConnect. Use case: Invoice Data Extractor (AIU-OCN-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the AI Invoice Capture Owner at OmniConnect. Use case: Invoice Data Extractor (AIU-OCN-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

## AIU-OCN-03 Non-PO Coding Suggester (Recommend)

Owner: AI Matching and Coding Steward (OCN-A02). Suggests GL account, cost centre and tax code for non-PO invoices from approved history.

### PR-OCN-011 Explain

```
Role: you assist the AI Matching and Coding Steward at OmniConnect. Use case: Non-PO Coding Suggester (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the AI Matching and Coding Steward at OmniConnect. Use case: Non-PO Coding Suggester (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and fixed network entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the AI Matching and Coding Steward at OmniConnect. Use case: Non-PO Coding Suggester (AIU-OCN-03). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the AI Matching and Coding Steward at OmniConnect. Use case: Non-PO Coding Suggester (AIU-OCN-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the AI Matching and Coding Steward at OmniConnect. Use case: Non-PO Coding Suggester (AIU-OCN-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

## AIU-OCN-04 Match Exception Explainer (Recommend)

Owner: Invoice Processing Specialist (OCN-R04). Explains why an invoice failed matching and which document or person can resolve it.

### PR-OCN-016 Explain

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Match Exception Explainer (AIU-OCN-04). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Match Exception Explainer (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content rights payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Match Exception Explainer (AIU-OCN-04). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Match Exception Explainer (AIU-OCN-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Match Exception Explainer (AIU-OCN-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OCN-05 Duplicate Invoice Detector (Monitor)

Owner: AI Duplicate and Fraud Signal Reviewer (OCN-A03). Flags likely duplicate invoices across suppliers, references and amounts before payment.

### PR-OCN-021 Explain

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniConnect. Use case: Duplicate Invoice Detector (AIU-OCN-05). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniConnect. Use case: Duplicate Invoice Detector (AIU-OCN-05). Using only the approved inputs below, draft the output for media and content entities for the network and tower lease settlement. Mark anything you are unsure of.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniConnect. Use case: Duplicate Invoice Detector (AIU-OCN-05). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniConnect. Use case: Duplicate Invoice Detector (AIU-OCN-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniConnect. Use case: Duplicate Invoice Detector (AIU-OCN-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

## AIU-OCN-06 Supplier Dispute Drafter (Draft)

Owner: Buyer and Category Manager (OCN-R05). Drafts a clear message to the supplier about a price or quantity difference, with the evidence attached.

### PR-OCN-026 Explain

```
Role: you assist the Buyer and Category Manager at OmniConnect. Use case: Supplier Dispute Drafter (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Buyer and Category Manager at OmniConnect. Use case: Supplier Dispute Drafter (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and fixed network entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Buyer and Category Manager at OmniConnect. Use case: Supplier Dispute Drafter (AIU-OCN-06). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Buyer and Category Manager at OmniConnect. Use case: Supplier Dispute Drafter (AIU-OCN-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Buyer and Category Manager at OmniConnect. Use case: Supplier Dispute Drafter (AIU-OCN-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

## AIU-OCN-07 Discount Opportunity Advisor (Recommend)

Owner: Treasury Cash Manager (OCN-R12). Lists invoices where an early-payment discount is worth more than the cash cost, with the figures.

### PR-OCN-031 Explain

```
Role: you assist the Treasury Cash Manager at OmniConnect. Use case: Discount Opportunity Advisor (AIU-OCN-07). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the Treasury Cash Manager at OmniConnect. Use case: Discount Opportunity Advisor (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content rights payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the Treasury Cash Manager at OmniConnect. Use case: Discount Opportunity Advisor (AIU-OCN-07). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the Treasury Cash Manager at OmniConnect. Use case: Discount Opportunity Advisor (AIU-OCN-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the Treasury Cash Manager at OmniConnect. Use case: Discount Opportunity Advisor (AIU-OCN-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

## AIU-OCN-08 Approval Delay Assistant (Monitor)

Owner: Procure-to-Pay Process Owner (OCN-R02). Watches approvals near their due date and suggests reminders or substitutes.

### PR-OCN-036 Explain

```
Role: you assist the Procure-to-Pay Process Owner at OmniConnect. Use case: Approval Delay Assistant (AIU-OCN-08). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Procure-to-Pay Process Owner at OmniConnect. Use case: Approval Delay Assistant (AIU-OCN-08). Using only the approved inputs below, draft the output for media and content entities for the network and tower lease settlement. Mark anything you are unsure of.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Procure-to-Pay Process Owner at OmniConnect. Use case: Approval Delay Assistant (AIU-OCN-08). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Procure-to-Pay Process Owner at OmniConnect. Use case: Approval Delay Assistant (AIU-OCN-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Procure-to-Pay Process Owner at OmniConnect. Use case: Approval Delay Assistant (AIU-OCN-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

## AIU-OCN-09 Tax Code Checker (Recommend)

Owner: Indirect Tax Specialist (OCN-R08). Checks tax codes and withholding on invoices against agreed rules and lists likely errors.

### PR-OCN-041 Explain

```
Role: you assist the Indirect Tax Specialist at OmniConnect. Use case: Tax Code Checker (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the Indirect Tax Specialist at OmniConnect. Use case: Tax Code Checker (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and fixed network entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the Indirect Tax Specialist at OmniConnect. Use case: Tax Code Checker (AIU-OCN-09). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the Indirect Tax Specialist at OmniConnect. Use case: Tax Code Checker (AIU-OCN-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the Indirect Tax Specialist at OmniConnect. Use case: Tax Code Checker (AIU-OCN-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

## AIU-OCN-10 Supplier Query Answerer (Draft)

Owner: Invoice Processing Specialist (OCN-R04). Drafts answers to supplier questions about invoice and payment status from system data.

### PR-OCN-046 Explain

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Supplier Query Answerer (AIU-OCN-10). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Supplier Query Answerer (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content rights payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Supplier Query Answerer (AIU-OCN-10). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Supplier Query Answerer (AIU-OCN-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniConnect. Use case: Supplier Query Answerer (AIU-OCN-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OCN-11 Payables Measures Narrator (Draft)

Owner: Accounts Payable Manager (OCN-R01). Drafts a short reading of touchless rate, holds, discounts and late payments, labelling scenario and measured figures.

### PR-OCN-051 Explain

```
Role: you assist the Accounts Payable Manager at OmniConnect. Use case: Payables Measures Narrator (AIU-OCN-11). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the Accounts Payable Manager at OmniConnect. Use case: Payables Measures Narrator (AIU-OCN-11). Using only the approved inputs below, draft the output for media and content entities for the network and tower lease settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the Accounts Payable Manager at OmniConnect. Use case: Payables Measures Narrator (AIU-OCN-11). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the Accounts Payable Manager at OmniConnect. Use case: Payables Measures Narrator (AIU-OCN-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the Accounts Payable Manager at OmniConnect. Use case: Payables Measures Narrator (AIU-OCN-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

## AIU-OCN-12 Supplier Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A04). Checks whether automation delays small or local suppliers more than others and reports the pattern.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Supplier Fairness Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Supplier Fairness Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and fixed network entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Supplier Fairness Auditor (AIU-OCN-12). Check the draft below against lease and rights contract terms, usage evidence for royalty invoices and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Supplier Fairness Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Supplier Fairness Auditor (AIU-OCN-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
