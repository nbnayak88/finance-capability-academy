# OmniVibe AI prompt library (FI02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Supplier Bank Change Checker (Monitor)

Owner: Supplier Master Data Steward (OVC-R03). Compares a requested bank change with independent sources and past patterns, and flags risk with the reason.

### PR-OVC-001 Explain

```
Role: you assist the Supplier Master Data Steward at OmniVibe. Use case: Supplier Bank Change Checker (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Supplier Master Data Steward at OmniVibe. Use case: Supplier Bank Change Checker (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the franchise fee and royalty statement. Mark anything you are unsure of.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Supplier Master Data Steward at OmniVibe. Use case: Supplier Bank Change Checker (AIU-OVC-01). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Supplier Master Data Steward at OmniVibe. Use case: Supplier Bank Change Checker (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Supplier Master Data Steward at OmniVibe. Use case: Supplier Bank Change Checker (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

## AIU-OVC-02 Invoice Data Extractor (Draft)

Owner: AI Invoice Capture Owner (OVC-A01). Reads PDF and paper invoices and proposes header and line data, with a confidence level per field.

### PR-OVC-006 Explain

```
Role: you assist the AI Invoice Capture Owner at OmniVibe. Use case: Invoice Data Extractor (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the AI Invoice Capture Owner at OmniVibe. Use case: Invoice Data Extractor (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the marketplace seller settlement. Mark anything you are unsure of.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the AI Invoice Capture Owner at OmniVibe. Use case: Invoice Data Extractor (AIU-OVC-02). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the AI Invoice Capture Owner at OmniVibe. Use case: Invoice Data Extractor (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the AI Invoice Capture Owner at OmniVibe. Use case: Invoice Data Extractor (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

## AIU-OVC-03 Non-PO Coding Suggester (Recommend)

Owner: AI Matching and Coding Steward (OVC-A02). Suggests GL account, cost centre and tax code for non-PO invoices from approved history.

### PR-OVC-011 Explain

```
Role: you assist the AI Matching and Coding Steward at OmniVibe. Use case: Non-PO Coding Suggester (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the AI Matching and Coding Steward at OmniVibe. Use case: Non-PO Coding Suggester (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the weekly merchandise supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the AI Matching and Coding Steward at OmniVibe. Use case: Non-PO Coding Suggester (AIU-OVC-03). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the AI Matching and Coding Steward at OmniVibe. Use case: Non-PO Coding Suggester (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the AI Matching and Coding Steward at OmniVibe. Use case: Non-PO Coding Suggester (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

## AIU-OVC-04 Match Exception Explainer (Recommend)

Owner: Invoice Processing Specialist (OVC-R04). Explains why an invoice failed matching and which document or person can resolve it.

### PR-OVC-016 Explain

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Match Exception Explainer (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Match Exception Explainer (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the franchise fee and royalty statement. Mark anything you are unsure of.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Match Exception Explainer (AIU-OVC-04). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Match Exception Explainer (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Match Exception Explainer (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OVC-05 Duplicate Invoice Detector (Monitor)

Owner: AI Duplicate and Fraud Signal Reviewer (OVC-A03). Flags likely duplicate invoices across suppliers, references and amounts before payment.

### PR-OVC-021 Explain

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVibe. Use case: Duplicate Invoice Detector (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVibe. Use case: Duplicate Invoice Detector (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the marketplace seller settlement. Mark anything you are unsure of.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVibe. Use case: Duplicate Invoice Detector (AIU-OVC-05). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVibe. Use case: Duplicate Invoice Detector (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVibe. Use case: Duplicate Invoice Detector (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

## AIU-OVC-06 Supplier Dispute Drafter (Draft)

Owner: Buyer and Category Manager (OVC-R05). Drafts a clear message to the supplier about a price or quantity difference, with the evidence attached.

### PR-OVC-026 Explain

```
Role: you assist the Buyer and Category Manager at OmniVibe. Use case: Supplier Dispute Drafter (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Buyer and Category Manager at OmniVibe. Use case: Supplier Dispute Drafter (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the weekly merchandise supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Buyer and Category Manager at OmniVibe. Use case: Supplier Dispute Drafter (AIU-OVC-06). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Buyer and Category Manager at OmniVibe. Use case: Supplier Dispute Drafter (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Buyer and Category Manager at OmniVibe. Use case: Supplier Dispute Drafter (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

## AIU-OVC-07 Discount Opportunity Advisor (Recommend)

Owner: Treasury Cash Manager (OVC-R12). Lists invoices where an early-payment discount is worth more than the cash cost, with the figures.

### PR-OVC-031 Explain

```
Role: you assist the Treasury Cash Manager at OmniVibe. Use case: Discount Opportunity Advisor (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Treasury Cash Manager at OmniVibe. Use case: Discount Opportunity Advisor (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the franchise fee and royalty statement. Mark anything you are unsure of.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Treasury Cash Manager at OmniVibe. Use case: Discount Opportunity Advisor (AIU-OVC-07). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Treasury Cash Manager at OmniVibe. Use case: Discount Opportunity Advisor (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Treasury Cash Manager at OmniVibe. Use case: Discount Opportunity Advisor (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

## AIU-OVC-08 Approval Delay Assistant (Monitor)

Owner: Procure-to-Pay Process Owner (OVC-R02). Watches approvals near their due date and suggests reminders or substitutes.

### PR-OVC-036 Explain

```
Role: you assist the Procure-to-Pay Process Owner at OmniVibe. Use case: Approval Delay Assistant (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Procure-to-Pay Process Owner at OmniVibe. Use case: Approval Delay Assistant (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the marketplace seller settlement. Mark anything you are unsure of.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Procure-to-Pay Process Owner at OmniVibe. Use case: Approval Delay Assistant (AIU-OVC-08). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Procure-to-Pay Process Owner at OmniVibe. Use case: Approval Delay Assistant (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Procure-to-Pay Process Owner at OmniVibe. Use case: Approval Delay Assistant (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

## AIU-OVC-09 Tax Code Checker (Recommend)

Owner: Indirect Tax Specialist (OVC-R08). Checks tax codes and withholding on invoices against agreed rules and lists likely errors.

### PR-OVC-041 Explain

```
Role: you assist the Indirect Tax Specialist at OmniVibe. Use case: Tax Code Checker (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Indirect Tax Specialist at OmniVibe. Use case: Tax Code Checker (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the weekly merchandise supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Indirect Tax Specialist at OmniVibe. Use case: Tax Code Checker (AIU-OVC-09). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Indirect Tax Specialist at OmniVibe. Use case: Tax Code Checker (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Indirect Tax Specialist at OmniVibe. Use case: Tax Code Checker (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

## AIU-OVC-10 Supplier Query Answerer (Draft)

Owner: Invoice Processing Specialist (OVC-R04). Drafts answers to supplier questions about invoice and payment status from system data.

### PR-OVC-046 Explain

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Supplier Query Answerer (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Supplier Query Answerer (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the franchise fee and royalty statement. Mark anything you are unsure of.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Supplier Query Answerer (AIU-OVC-10). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Supplier Query Answerer (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniVibe. Use case: Supplier Query Answerer (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OVC-11 Payables Measures Narrator (Draft)

Owner: Accounts Payable Manager (OVC-R01). Drafts a short reading of touchless rate, holds, discounts and late payments, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Accounts Payable Manager at OmniVibe. Use case: Payables Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Accounts Payable Manager at OmniVibe. Use case: Payables Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the marketplace seller settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Accounts Payable Manager at OmniVibe. Use case: Payables Measures Narrator (AIU-OVC-11). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Accounts Payable Manager at OmniVibe. Use case: Payables Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Accounts Payable Manager at OmniVibe. Use case: Payables Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

## AIU-OVC-12 Supplier Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether automation delays small or local suppliers more than others and reports the pattern.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Supplier Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Supplier Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the weekly merchandise supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Supplier Fairness Auditor (AIU-OVC-12). Check the draft below against retail terms with chargebacks, rebate offsets and dual approval for supplier payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Supplier Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Supplier Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
