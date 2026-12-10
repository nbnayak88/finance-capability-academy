# OmniForge AI prompt library (FI02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Supplier Bank Change Checker (Monitor)

Owner: Supplier Master Data Steward (OMF-R03). Compares a requested bank change with independent sources and past patterns, and flags risk with the reason.

### PR-OMF-001 Explain

```
Role: you assist the Supplier Master Data Steward at OmniForge. Use case: Supplier Bank Change Checker (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the Supplier Master Data Steward at OmniForge. Use case: Supplier Bank Change Checker (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals entities for the freight and logistics payment batch. Mark anything you are unsure of.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the Supplier Master Data Steward at OmniForge. Use case: Supplier Bank Change Checker (AIU-OMF-01). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the Supplier Master Data Steward at OmniForge. Use case: Supplier Bank Change Checker (AIU-OMF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the Supplier Master Data Steward at OmniForge. Use case: Supplier Bank Change Checker (AIU-OMF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

## AIU-OMF-02 Invoice Data Extractor (Draft)

Owner: AI Invoice Capture Owner (OMF-A01). Reads PDF and paper invoices and proposes header and line data, with a confidence level per field.

### PR-OMF-006 Explain

```
Role: you assist the AI Invoice Capture Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-02). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the AI Invoice Capture Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals entities for the raw-material supplier settlement. Mark anything you are unsure of.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the AI Invoice Capture Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-02). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the AI Invoice Capture Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the AI Invoice Capture Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

## AIU-OMF-03 Non-PO Coding Suggester (Recommend)

Owner: AI Matching and Coding Steward (OMF-A02). Suggests GL account, cost centre and tax code for non-PO invoices from approved history.

### PR-OMF-011 Explain

```
Role: you assist the AI Matching and Coding Steward at OmniForge. Use case: Non-PO Coding Suggester (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the AI Matching and Coding Steward at OmniForge. Use case: Non-PO Coding Suggester (AIU-OMF-03). Using only the approved inputs below, draft the output for cement and aggregates plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the AI Matching and Coding Steward at OmniForge. Use case: Non-PO Coding Suggester (AIU-OMF-03). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the AI Matching and Coding Steward at OmniForge. Use case: Non-PO Coding Suggester (AIU-OMF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the AI Matching and Coding Steward at OmniForge. Use case: Non-PO Coding Suggester (AIU-OMF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

## AIU-OMF-04 Match Exception Explainer (Recommend)

Owner: Invoice Processing Specialist (OMF-R04). Explains why an invoice failed matching and which document or person can resolve it.

### PR-OMF-016 Explain

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Match Exception Explainer (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Match Exception Explainer (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals entities for the freight and logistics payment batch. Mark anything you are unsure of.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Match Exception Explainer (AIU-OMF-04). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Match Exception Explainer (AIU-OMF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Match Exception Explainer (AIU-OMF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OMF-05 Duplicate Invoice Detector (Monitor)

Owner: AI Duplicate and Fraud Signal Reviewer (OMF-A03). Flags likely duplicate invoices across suppliers, references and amounts before payment.

### PR-OMF-021 Explain

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniForge. Use case: Duplicate Invoice Detector (AIU-OMF-05). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniForge. Use case: Duplicate Invoice Detector (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals entities for the raw-material supplier settlement. Mark anything you are unsure of.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniForge. Use case: Duplicate Invoice Detector (AIU-OMF-05). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniForge. Use case: Duplicate Invoice Detector (AIU-OMF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniForge. Use case: Duplicate Invoice Detector (AIU-OMF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

## AIU-OMF-06 Supplier Dispute Drafter (Draft)

Owner: Buyer and Category Manager (OMF-R05). Drafts a clear message to the supplier about a price or quantity difference, with the evidence attached.

### PR-OMF-026 Explain

```
Role: you assist the Buyer and Category Manager at OmniForge. Use case: Supplier Dispute Drafter (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the Buyer and Category Manager at OmniForge. Use case: Supplier Dispute Drafter (AIU-OMF-06). Using only the approved inputs below, draft the output for cement and aggregates plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the Buyer and Category Manager at OmniForge. Use case: Supplier Dispute Drafter (AIU-OMF-06). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the Buyer and Category Manager at OmniForge. Use case: Supplier Dispute Drafter (AIU-OMF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the Buyer and Category Manager at OmniForge. Use case: Supplier Dispute Drafter (AIU-OMF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

## AIU-OMF-07 Discount Opportunity Advisor (Recommend)

Owner: Treasury Cash Manager (OMF-R12). Lists invoices where an early-payment discount is worth more than the cash cost, with the figures.

### PR-OMF-031 Explain

```
Role: you assist the Treasury Cash Manager at OmniForge. Use case: Discount Opportunity Advisor (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the Treasury Cash Manager at OmniForge. Use case: Discount Opportunity Advisor (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals entities for the freight and logistics payment batch. Mark anything you are unsure of.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the Treasury Cash Manager at OmniForge. Use case: Discount Opportunity Advisor (AIU-OMF-07). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the Treasury Cash Manager at OmniForge. Use case: Discount Opportunity Advisor (AIU-OMF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the Treasury Cash Manager at OmniForge. Use case: Discount Opportunity Advisor (AIU-OMF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

## AIU-OMF-08 Approval Delay Assistant (Monitor)

Owner: Procure-to-Pay Process Owner (OMF-R02). Watches approvals near their due date and suggests reminders or substitutes.

### PR-OMF-036 Explain

```
Role: you assist the Procure-to-Pay Process Owner at OmniForge. Use case: Approval Delay Assistant (AIU-OMF-08). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Procure-to-Pay Process Owner at OmniForge. Use case: Approval Delay Assistant (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals entities for the raw-material supplier settlement. Mark anything you are unsure of.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Procure-to-Pay Process Owner at OmniForge. Use case: Approval Delay Assistant (AIU-OMF-08). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Procure-to-Pay Process Owner at OmniForge. Use case: Approval Delay Assistant (AIU-OMF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Procure-to-Pay Process Owner at OmniForge. Use case: Approval Delay Assistant (AIU-OMF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

## AIU-OMF-09 Tax Code Checker (Recommend)

Owner: Indirect Tax Specialist (OMF-R08). Checks tax codes and withholding on invoices against agreed rules and lists likely errors.

### PR-OMF-041 Explain

```
Role: you assist the Indirect Tax Specialist at OmniForge. Use case: Tax Code Checker (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the Indirect Tax Specialist at OmniForge. Use case: Tax Code Checker (AIU-OMF-09). Using only the approved inputs below, draft the output for cement and aggregates plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the Indirect Tax Specialist at OmniForge. Use case: Tax Code Checker (AIU-OMF-09). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the Indirect Tax Specialist at OmniForge. Use case: Tax Code Checker (AIU-OMF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the Indirect Tax Specialist at OmniForge. Use case: Tax Code Checker (AIU-OMF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

## AIU-OMF-10 Supplier Query Answerer (Draft)

Owner: Invoice Processing Specialist (OMF-R04). Drafts answers to supplier questions about invoice and payment status from system data.

### PR-OMF-046 Explain

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Supplier Query Answerer (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Supplier Query Answerer (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals entities for the freight and logistics payment batch. Mark anything you are unsure of.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Supplier Query Answerer (AIU-OMF-10). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Supplier Query Answerer (AIU-OMF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniForge. Use case: Supplier Query Answerer (AIU-OMF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OMF-11 Payables Measures Narrator (Draft)

Owner: Accounts Payable Manager (OMF-R01). Drafts a short reading of touchless rate, holds, discounts and late payments, labelling scenario and measured figures.

### PR-OMF-051 Explain

```
Role: you assist the Accounts Payable Manager at OmniForge. Use case: Payables Measures Narrator (AIU-OMF-11). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Accounts Payable Manager at OmniForge. Use case: Payables Measures Narrator (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals entities for the raw-material supplier settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Accounts Payable Manager at OmniForge. Use case: Payables Measures Narrator (AIU-OMF-11). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Accounts Payable Manager at OmniForge. Use case: Payables Measures Narrator (AIU-OMF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Accounts Payable Manager at OmniForge. Use case: Payables Measures Narrator (AIU-OMF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

## AIU-OMF-12 Supplier Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OMF-A04). Checks whether automation delays small or local suppliers more than others and reports the pattern.

### PR-OMF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Supplier Fairness Auditor (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Supplier Fairness Auditor (AIU-OMF-12). Using only the approved inputs below, draft the output for cement and aggregates plants for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Supplier Fairness Auditor (AIU-OMF-12). Check the draft below against index-linked pricing clauses, freight audit and dual approval for non-PO invoices above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Supplier Fairness Auditor (AIU-OMF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Supplier Fairness Auditor (AIU-OMF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
