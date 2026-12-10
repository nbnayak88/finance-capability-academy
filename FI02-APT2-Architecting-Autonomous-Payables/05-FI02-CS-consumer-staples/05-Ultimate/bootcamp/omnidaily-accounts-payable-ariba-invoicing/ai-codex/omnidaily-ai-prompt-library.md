# OmniDaily AI prompt library (FI02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Supplier Bank Change Checker (Monitor)

Owner: Supplier Master Data Steward (ODG-R03). Compares a requested bank change with independent sources and past patterns, and flags risk with the reason.

### PR-ODG-001 Explain

```
Role: you assist the Supplier Master Data Steward at OmniDaily. Use case: Supplier Bank Change Checker (AIU-ODG-01). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Supplier Master Data Steward at OmniDaily. Use case: Supplier Bank Change Checker (AIU-ODG-01). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the co-packer and ingredient supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Supplier Master Data Steward at OmniDaily. Use case: Supplier Bank Change Checker (AIU-ODG-01). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Supplier Master Data Steward at OmniDaily. Use case: Supplier Bank Change Checker (AIU-ODG-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Supplier Master Data Steward at OmniDaily. Use case: Supplier Bank Change Checker (AIU-ODG-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

## AIU-ODG-02 Invoice Data Extractor (Draft)

Owner: AI Invoice Capture Owner (ODG-A01). Reads PDF and paper invoices and proposes header and line data, with a confidence level per field.

### PR-ODG-006 Explain

```
Role: you assist the AI Invoice Capture Owner at OmniDaily. Use case: Invoice Data Extractor (AIU-ODG-02). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the AI Invoice Capture Owner at OmniDaily. Use case: Invoice Data Extractor (AIU-ODG-02). Using only the approved inputs below, draft the output for home and personal care entities for the retailer trade-claim settlement. Mark anything you are unsure of.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the AI Invoice Capture Owner at OmniDaily. Use case: Invoice Data Extractor (AIU-ODG-02). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the AI Invoice Capture Owner at OmniDaily. Use case: Invoice Data Extractor (AIU-ODG-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the AI Invoice Capture Owner at OmniDaily. Use case: Invoice Data Extractor (AIU-ODG-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

## AIU-ODG-03 Non-PO Coding Suggester (Recommend)

Owner: AI Matching and Coding Steward (ODG-A02). Suggests GL account, cost centre and tax code for non-PO invoices from approved history.

### PR-ODG-011 Explain

```
Role: you assist the AI Matching and Coding Steward at OmniDaily. Use case: Non-PO Coding Suggester (AIU-ODG-03). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the AI Matching and Coding Steward at OmniDaily. Use case: Non-PO Coding Suggester (AIU-ODG-03). Using only the approved inputs below, draft the output for food and beverage plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the AI Matching and Coding Steward at OmniDaily. Use case: Non-PO Coding Suggester (AIU-ODG-03). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the AI Matching and Coding Steward at OmniDaily. Use case: Non-PO Coding Suggester (AIU-ODG-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the AI Matching and Coding Steward at OmniDaily. Use case: Non-PO Coding Suggester (AIU-ODG-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

## AIU-ODG-04 Match Exception Explainer (Recommend)

Owner: Invoice Processing Specialist (ODG-R04). Explains why an invoice failed matching and which document or person can resolve it.

### PR-ODG-016 Explain

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Match Exception Explainer (AIU-ODG-04). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Match Exception Explainer (AIU-ODG-04). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the co-packer and ingredient supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Match Exception Explainer (AIU-ODG-04). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Match Exception Explainer (AIU-ODG-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Match Exception Explainer (AIU-ODG-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-ODG-05 Duplicate Invoice Detector (Monitor)

Owner: AI Duplicate and Fraud Signal Reviewer (ODG-A03). Flags likely duplicate invoices across suppliers, references and amounts before payment.

### PR-ODG-021 Explain

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniDaily. Use case: Duplicate Invoice Detector (AIU-ODG-05). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniDaily. Use case: Duplicate Invoice Detector (AIU-ODG-05). Using only the approved inputs below, draft the output for home and personal care entities for the retailer trade-claim settlement. Mark anything you are unsure of.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniDaily. Use case: Duplicate Invoice Detector (AIU-ODG-05). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniDaily. Use case: Duplicate Invoice Detector (AIU-ODG-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniDaily. Use case: Duplicate Invoice Detector (AIU-ODG-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

## AIU-ODG-06 Supplier Dispute Drafter (Draft)

Owner: Buyer and Category Manager (ODG-R05). Drafts a clear message to the supplier about a price or quantity difference, with the evidence attached.

### PR-ODG-026 Explain

```
Role: you assist the Buyer and Category Manager at OmniDaily. Use case: Supplier Dispute Drafter (AIU-ODG-06). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Buyer and Category Manager at OmniDaily. Use case: Supplier Dispute Drafter (AIU-ODG-06). Using only the approved inputs below, draft the output for food and beverage plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Buyer and Category Manager at OmniDaily. Use case: Supplier Dispute Drafter (AIU-ODG-06). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Buyer and Category Manager at OmniDaily. Use case: Supplier Dispute Drafter (AIU-ODG-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Buyer and Category Manager at OmniDaily. Use case: Supplier Dispute Drafter (AIU-ODG-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

## AIU-ODG-07 Discount Opportunity Advisor (Recommend)

Owner: Treasury Cash Manager (ODG-R12). Lists invoices where an early-payment discount is worth more than the cash cost, with the figures.

### PR-ODG-031 Explain

```
Role: you assist the Treasury Cash Manager at OmniDaily. Use case: Discount Opportunity Advisor (AIU-ODG-07). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the Treasury Cash Manager at OmniDaily. Use case: Discount Opportunity Advisor (AIU-ODG-07). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the co-packer and ingredient supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the Treasury Cash Manager at OmniDaily. Use case: Discount Opportunity Advisor (AIU-ODG-07). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the Treasury Cash Manager at OmniDaily. Use case: Discount Opportunity Advisor (AIU-ODG-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the Treasury Cash Manager at OmniDaily. Use case: Discount Opportunity Advisor (AIU-ODG-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

## AIU-ODG-08 Approval Delay Assistant (Monitor)

Owner: Procure-to-Pay Process Owner (ODG-R02). Watches approvals near their due date and suggests reminders or substitutes.

### PR-ODG-036 Explain

```
Role: you assist the Procure-to-Pay Process Owner at OmniDaily. Use case: Approval Delay Assistant (AIU-ODG-08). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Procure-to-Pay Process Owner at OmniDaily. Use case: Approval Delay Assistant (AIU-ODG-08). Using only the approved inputs below, draft the output for home and personal care entities for the retailer trade-claim settlement. Mark anything you are unsure of.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Procure-to-Pay Process Owner at OmniDaily. Use case: Approval Delay Assistant (AIU-ODG-08). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Procure-to-Pay Process Owner at OmniDaily. Use case: Approval Delay Assistant (AIU-ODG-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Procure-to-Pay Process Owner at OmniDaily. Use case: Approval Delay Assistant (AIU-ODG-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

## AIU-ODG-09 Tax Code Checker (Recommend)

Owner: Indirect Tax Specialist (ODG-R08). Checks tax codes and withholding on invoices against agreed rules and lists likely errors.

### PR-ODG-041 Explain

```
Role: you assist the Indirect Tax Specialist at OmniDaily. Use case: Tax Code Checker (AIU-ODG-09). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Indirect Tax Specialist at OmniDaily. Use case: Tax Code Checker (AIU-ODG-09). Using only the approved inputs below, draft the output for food and beverage plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Indirect Tax Specialist at OmniDaily. Use case: Tax Code Checker (AIU-ODG-09). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Indirect Tax Specialist at OmniDaily. Use case: Tax Code Checker (AIU-ODG-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Indirect Tax Specialist at OmniDaily. Use case: Tax Code Checker (AIU-ODG-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

## AIU-ODG-10 Supplier Query Answerer (Draft)

Owner: Invoice Processing Specialist (ODG-R04). Drafts answers to supplier questions about invoice and payment status from system data.

### PR-ODG-046 Explain

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Supplier Query Answerer (AIU-ODG-10). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Supplier Query Answerer (AIU-ODG-10). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the co-packer and ingredient supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Supplier Query Answerer (AIU-ODG-10). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Supplier Query Answerer (AIU-ODG-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniDaily. Use case: Supplier Query Answerer (AIU-ODG-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-ODG-11 Payables Measures Narrator (Draft)

Owner: Accounts Payable Manager (ODG-R01). Drafts a short reading of touchless rate, holds, discounts and late payments, labelling scenario and measured figures.

### PR-ODG-051 Explain

```
Role: you assist the Accounts Payable Manager at OmniDaily. Use case: Payables Measures Narrator (AIU-ODG-11). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Accounts Payable Manager at OmniDaily. Use case: Payables Measures Narrator (AIU-ODG-11). Using only the approved inputs below, draft the output for home and personal care entities for the retailer trade-claim settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Accounts Payable Manager at OmniDaily. Use case: Payables Measures Narrator (AIU-ODG-11). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Accounts Payable Manager at OmniDaily. Use case: Payables Measures Narrator (AIU-ODG-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Accounts Payable Manager at OmniDaily. Use case: Payables Measures Narrator (AIU-ODG-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

## AIU-ODG-12 Supplier Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether automation delays small or local suppliers more than others and reports the pattern.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Supplier Fairness Auditor (AIU-ODG-12). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Supplier Fairness Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for food and beverage plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Supplier Fairness Auditor (AIU-ODG-12). Check the draft below against trade-promotion claim validation, ingredient contract pricing and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Supplier Fairness Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Supplier Fairness Auditor (AIU-ODG-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
