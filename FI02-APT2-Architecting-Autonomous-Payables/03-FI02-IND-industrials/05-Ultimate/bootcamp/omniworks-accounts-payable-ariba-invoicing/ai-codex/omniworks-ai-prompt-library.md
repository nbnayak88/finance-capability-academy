# OmniWorks AI prompt library (FI02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Supplier Bank Change Checker (Monitor)

Owner: Supplier Master Data Steward (OW-R03). Compares a requested bank change with independent sources and past patterns, and flags risk with the reason.

### PR-OW-001 Explain

```
Role: you assist the Supplier Master Data Steward at OmniWorks. Use case: Supplier Bank Change Checker (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the Supplier Master Data Steward at OmniWorks. Use case: Supplier Bank Change Checker (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the cross-border supplier payment batch in euro and rupee. Mark anything you are unsure of.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the Supplier Master Data Steward at OmniWorks. Use case: Supplier Bank Change Checker (AIU-OW-01). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the Supplier Master Data Steward at OmniWorks. Use case: Supplier Bank Change Checker (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the Supplier Master Data Steward at OmniWorks. Use case: Supplier Bank Change Checker (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

## AIU-OW-02 Invoice Data Extractor (Draft)

Owner: AI Invoice Capture Owner (OW-A01). Reads PDF and paper invoices and proposes header and line data, with a confidence level per field.

### PR-OW-006 Explain

```
Role: you assist the AI Invoice Capture Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the AI Invoice Capture Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the subcontractor milestone payment. Mark anything you are unsure of.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the AI Invoice Capture Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-02). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the AI Invoice Capture Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the AI Invoice Capture Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

## AIU-OW-03 Non-PO Coding Suggester (Recommend)

Owner: AI Matching and Coding Steward (OW-A02). Suggests GL account, cost centre and tax code for non-PO invoices from approved history.

### PR-OW-011 Explain

```
Role: you assist the AI Matching and Coding Steward at OmniWorks. Use case: Non-PO Coding Suggester (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the AI Matching and Coding Steward at OmniWorks. Use case: Non-PO Coding Suggester (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the AI Matching and Coding Steward at OmniWorks. Use case: Non-PO Coding Suggester (AIU-OW-03). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the AI Matching and Coding Steward at OmniWorks. Use case: Non-PO Coding Suggester (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the AI Matching and Coding Steward at OmniWorks. Use case: Non-PO Coding Suggester (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

## AIU-OW-04 Match Exception Explainer (Recommend)

Owner: Invoice Processing Specialist (OW-R04). Explains why an invoice failed matching and which document or person can resolve it.

### PR-OW-016 Explain

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Match Exception Explainer (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Match Exception Explainer (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the cross-border supplier payment batch in euro and rupee. Mark anything you are unsure of.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Match Exception Explainer (AIU-OW-04). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Match Exception Explainer (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Match Exception Explainer (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OW-05 Duplicate Invoice Detector (Monitor)

Owner: AI Duplicate and Fraud Signal Reviewer (OW-A03). Flags likely duplicate invoices across suppliers, references and amounts before payment.

### PR-OW-021 Explain

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniWorks. Use case: Duplicate Invoice Detector (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniWorks. Use case: Duplicate Invoice Detector (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the subcontractor milestone payment. Mark anything you are unsure of.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniWorks. Use case: Duplicate Invoice Detector (AIU-OW-05). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniWorks. Use case: Duplicate Invoice Detector (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniWorks. Use case: Duplicate Invoice Detector (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

## AIU-OW-06 Supplier Dispute Drafter (Draft)

Owner: Buyer and Category Manager (OW-R05). Drafts a clear message to the supplier about a price or quantity difference, with the evidence attached.

### PR-OW-026 Explain

```
Role: you assist the Buyer and Category Manager at OmniWorks. Use case: Supplier Dispute Drafter (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Buyer and Category Manager at OmniWorks. Use case: Supplier Dispute Drafter (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Buyer and Category Manager at OmniWorks. Use case: Supplier Dispute Drafter (AIU-OW-06). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Buyer and Category Manager at OmniWorks. Use case: Supplier Dispute Drafter (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Buyer and Category Manager at OmniWorks. Use case: Supplier Dispute Drafter (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

## AIU-OW-07 Discount Opportunity Advisor (Recommend)

Owner: Treasury Cash Manager (OW-R12). Lists invoices where an early-payment discount is worth more than the cash cost, with the figures.

### PR-OW-031 Explain

```
Role: you assist the Treasury Cash Manager at OmniWorks. Use case: Discount Opportunity Advisor (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the Treasury Cash Manager at OmniWorks. Use case: Discount Opportunity Advisor (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the cross-border supplier payment batch in euro and rupee. Mark anything you are unsure of.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the Treasury Cash Manager at OmniWorks. Use case: Discount Opportunity Advisor (AIU-OW-07). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the Treasury Cash Manager at OmniWorks. Use case: Discount Opportunity Advisor (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the Treasury Cash Manager at OmniWorks. Use case: Discount Opportunity Advisor (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

## AIU-OW-08 Approval Delay Assistant (Monitor)

Owner: Procure-to-Pay Process Owner (OW-R02). Watches approvals near their due date and suggests reminders or substitutes.

### PR-OW-036 Explain

```
Role: you assist the Procure-to-Pay Process Owner at OmniWorks. Use case: Approval Delay Assistant (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Procure-to-Pay Process Owner at OmniWorks. Use case: Approval Delay Assistant (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the subcontractor milestone payment. Mark anything you are unsure of.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Procure-to-Pay Process Owner at OmniWorks. Use case: Approval Delay Assistant (AIU-OW-08). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Procure-to-Pay Process Owner at OmniWorks. Use case: Approval Delay Assistant (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Procure-to-Pay Process Owner at OmniWorks. Use case: Approval Delay Assistant (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

## AIU-OW-09 Tax Code Checker (Recommend)

Owner: Indirect Tax Specialist (OW-R08). Checks tax codes and withholding on invoices against agreed rules and lists likely errors.

### PR-OW-041 Explain

```
Role: you assist the Indirect Tax Specialist at OmniWorks. Use case: Tax Code Checker (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Indirect Tax Specialist at OmniWorks. Use case: Tax Code Checker (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Indirect Tax Specialist at OmniWorks. Use case: Tax Code Checker (AIU-OW-09). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Indirect Tax Specialist at OmniWorks. Use case: Tax Code Checker (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Indirect Tax Specialist at OmniWorks. Use case: Tax Code Checker (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

## AIU-OW-10 Supplier Query Answerer (Draft)

Owner: Invoice Processing Specialist (OW-R04). Drafts answers to supplier questions about invoice and payment status from system data.

### PR-OW-046 Explain

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Supplier Query Answerer (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Supplier Query Answerer (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the cross-border supplier payment batch in euro and rupee. Mark anything you are unsure of.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Supplier Query Answerer (AIU-OW-10). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Supplier Query Answerer (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniWorks. Use case: Supplier Query Answerer (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OW-11 Payables Measures Narrator (Draft)

Owner: Accounts Payable Manager (OW-R01). Drafts a short reading of touchless rate, holds, discounts and late payments, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Accounts Payable Manager at OmniWorks. Use case: Payables Measures Narrator (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Accounts Payable Manager at OmniWorks. Use case: Payables Measures Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the subcontractor milestone payment. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Accounts Payable Manager at OmniWorks. Use case: Payables Measures Narrator (AIU-OW-11). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Accounts Payable Manager at OmniWorks. Use case: Payables Measures Narrator (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Accounts Payable Manager at OmniWorks. Use case: Payables Measures Narrator (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

## AIU-OW-12 Supplier Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether automation delays small or local suppliers more than others and reports the pattern.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Supplier Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Supplier Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Supplier Fairness Auditor (AIU-OW-12). Check the draft below against milestone acceptance before payment, retention rules on project subcontracts and dual approval for cross-border payments. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Supplier Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Supplier Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
