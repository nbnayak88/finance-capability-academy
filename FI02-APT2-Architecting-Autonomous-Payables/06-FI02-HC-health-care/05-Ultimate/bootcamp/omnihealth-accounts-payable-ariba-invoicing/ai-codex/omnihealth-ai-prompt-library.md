# OmniHealth AI prompt library (FI02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Supplier Bank Change Checker (Monitor)

Owner: Supplier Master Data Steward (OHS-R03). Compares a requested bank change with independent sources and past patterns, and flags risk with the reason.

### PR-OHS-001 Explain

```
Role: you assist the Supplier Master Data Steward at OmniHealth. Use case: Supplier Bank Change Checker (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the Supplier Master Data Steward at OmniHealth. Use case: Supplier Bank Change Checker (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the Supplier Master Data Steward at OmniHealth. Use case: Supplier Bank Change Checker (AIU-OHS-01). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the Supplier Master Data Steward at OmniHealth. Use case: Supplier Bank Change Checker (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the Supplier Master Data Steward at OmniHealth. Use case: Supplier Bank Change Checker (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

## AIU-OHS-02 Invoice Data Extractor (Draft)

Owner: AI Invoice Capture Owner (OHS-A01). Reads PDF and paper invoices and proposes header and line data, with a confidence level per field.

### PR-OHS-006 Explain

```
Role: you assist the AI Invoice Capture Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the AI Invoice Capture Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the medical supplies and implant settlement. Mark anything you are unsure of.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the AI Invoice Capture Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-02). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the AI Invoice Capture Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the AI Invoice Capture Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

## AIU-OHS-03 Non-PO Coding Suggester (Recommend)

Owner: AI Matching and Coding Steward (OHS-A02). Suggests GL account, cost centre and tax code for non-PO invoices from approved history.

### PR-OHS-011 Explain

```
Role: you assist the AI Matching and Coding Steward at OmniHealth. Use case: Non-PO Coding Suggester (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the AI Matching and Coding Steward at OmniHealth. Use case: Non-PO Coding Suggester (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the AI Matching and Coding Steward at OmniHealth. Use case: Non-PO Coding Suggester (AIU-OHS-03). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the AI Matching and Coding Steward at OmniHealth. Use case: Non-PO Coding Suggester (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the AI Matching and Coding Steward at OmniHealth. Use case: Non-PO Coding Suggester (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

## AIU-OHS-04 Match Exception Explainer (Recommend)

Owner: Invoice Processing Specialist (OHS-R04). Explains why an invoice failed matching and which document or person can resolve it.

### PR-OHS-016 Explain

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Match Exception Explainer (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Match Exception Explainer (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Match Exception Explainer (AIU-OHS-04). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Match Exception Explainer (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Match Exception Explainer (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OHS-05 Duplicate Invoice Detector (Monitor)

Owner: AI Duplicate and Fraud Signal Reviewer (OHS-A03). Flags likely duplicate invoices across suppliers, references and amounts before payment.

### PR-OHS-021 Explain

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniHealth. Use case: Duplicate Invoice Detector (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniHealth. Use case: Duplicate Invoice Detector (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the medical supplies and implant settlement. Mark anything you are unsure of.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniHealth. Use case: Duplicate Invoice Detector (AIU-OHS-05). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniHealth. Use case: Duplicate Invoice Detector (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniHealth. Use case: Duplicate Invoice Detector (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

## AIU-OHS-06 Supplier Dispute Drafter (Draft)

Owner: Buyer and Category Manager (OHS-R05). Drafts a clear message to the supplier about a price or quantity difference, with the evidence attached.

### PR-OHS-026 Explain

```
Role: you assist the Buyer and Category Manager at OmniHealth. Use case: Supplier Dispute Drafter (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Buyer and Category Manager at OmniHealth. Use case: Supplier Dispute Drafter (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Buyer and Category Manager at OmniHealth. Use case: Supplier Dispute Drafter (AIU-OHS-06). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Buyer and Category Manager at OmniHealth. Use case: Supplier Dispute Drafter (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Buyer and Category Manager at OmniHealth. Use case: Supplier Dispute Drafter (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

## AIU-OHS-07 Discount Opportunity Advisor (Recommend)

Owner: Treasury Cash Manager (OHS-R12). Lists invoices where an early-payment discount is worth more than the cash cost, with the figures.

### PR-OHS-031 Explain

```
Role: you assist the Treasury Cash Manager at OmniHealth. Use case: Discount Opportunity Advisor (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Treasury Cash Manager at OmniHealth. Use case: Discount Opportunity Advisor (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Treasury Cash Manager at OmniHealth. Use case: Discount Opportunity Advisor (AIU-OHS-07). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Treasury Cash Manager at OmniHealth. Use case: Discount Opportunity Advisor (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Treasury Cash Manager at OmniHealth. Use case: Discount Opportunity Advisor (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

## AIU-OHS-08 Approval Delay Assistant (Monitor)

Owner: Procure-to-Pay Process Owner (OHS-R02). Watches approvals near their due date and suggests reminders or substitutes.

### PR-OHS-036 Explain

```
Role: you assist the Procure-to-Pay Process Owner at OmniHealth. Use case: Approval Delay Assistant (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the Procure-to-Pay Process Owner at OmniHealth. Use case: Approval Delay Assistant (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the medical supplies and implant settlement. Mark anything you are unsure of.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the Procure-to-Pay Process Owner at OmniHealth. Use case: Approval Delay Assistant (AIU-OHS-08). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the Procure-to-Pay Process Owner at OmniHealth. Use case: Approval Delay Assistant (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the Procure-to-Pay Process Owner at OmniHealth. Use case: Approval Delay Assistant (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

## AIU-OHS-09 Tax Code Checker (Recommend)

Owner: Indirect Tax Specialist (OHS-R08). Checks tax codes and withholding on invoices against agreed rules and lists likely errors.

### PR-OHS-041 Explain

```
Role: you assist the Indirect Tax Specialist at OmniHealth. Use case: Tax Code Checker (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the Indirect Tax Specialist at OmniHealth. Use case: Tax Code Checker (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the Indirect Tax Specialist at OmniHealth. Use case: Tax Code Checker (AIU-OHS-09). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the Indirect Tax Specialist at OmniHealth. Use case: Tax Code Checker (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the Indirect Tax Specialist at OmniHealth. Use case: Tax Code Checker (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

## AIU-OHS-10 Supplier Query Answerer (Draft)

Owner: Invoice Processing Specialist (OHS-R04). Drafts answers to supplier questions about invoice and payment status from system data.

### PR-OHS-046 Explain

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Supplier Query Answerer (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Supplier Query Answerer (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the research grant supplier payments. Mark anything you are unsure of.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Supplier Query Answerer (AIU-OHS-10). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Supplier Query Answerer (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniHealth. Use case: Supplier Query Answerer (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OHS-11 Payables Measures Narrator (Draft)

Owner: Accounts Payable Manager (OHS-R01). Drafts a short reading of touchless rate, holds, discounts and late payments, labelling scenario and measured figures.

### PR-OHS-051 Explain

```
Role: you assist the Accounts Payable Manager at OmniHealth. Use case: Payables Measures Narrator (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Accounts Payable Manager at OmniHealth. Use case: Payables Measures Narrator (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the medical supplies and implant settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Accounts Payable Manager at OmniHealth. Use case: Payables Measures Narrator (AIU-OHS-11). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Accounts Payable Manager at OmniHealth. Use case: Payables Measures Narrator (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Accounts Payable Manager at OmniHealth. Use case: Payables Measures Narrator (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

## AIU-OHS-12 Supplier Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether automation delays small or local suppliers more than others and reports the pattern.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Supplier Fairness Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Supplier Fairness Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Supplier Fairness Auditor (AIU-OHS-12). Check the draft below against consignment billing after use, grant-funding restrictions and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Supplier Fairness Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Supplier Fairness Auditor (AIU-OHS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
