# OmniVerse AI prompt library (FI02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Supplier Bank Change Checker (Monitor)

Owner: Supplier Master Data Steward (OVE-R03). Compares a requested bank change with independent sources and past patterns, and flags risk with the reason.

### PR-OVE-001 Explain

```
Role: you assist the Supplier Master Data Steward at OmniVerse. Use case: Supplier Bank Change Checker (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Supplier Master Data Steward at OmniVerse. Use case: Supplier Bank Change Checker (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the contractor payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Supplier Master Data Steward at OmniVerse. Use case: Supplier Bank Change Checker (AIU-OVE-01). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Supplier Master Data Steward at OmniVerse. Use case: Supplier Bank Change Checker (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Supplier Master Data Steward at OmniVerse. Use case: Supplier Bank Change Checker (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or approve a bank account. Reads requests only; the steward completes the call-back and decides.

Human check: Supplier Master Data Steward reviews the output before any use.

## AIU-OVE-02 Invoice Data Extractor (Draft)

Owner: AI Invoice Capture Owner (OVE-A01). Reads PDF and paper invoices and proposes header and line data, with a confidence level per field.

### PR-OVE-006 Explain

```
Role: you assist the AI Invoice Capture Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the AI Invoice Capture Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture cash-call settlement. Mark anything you are unsure of.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the AI Invoice Capture Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-02). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the AI Invoice Capture Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the AI Invoice Capture Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or release an invoice. Every low-confidence field is confirmed by a person before posting.

Human check: AI Invoice Capture Owner reviews the output before any use.

## AIU-OVE-03 Non-PO Coding Suggester (Recommend)

Owner: AI Matching and Coding Steward (OVE-A02). Suggests GL account, cost centre and tax code for non-PO invoices from approved history.

### PR-OVE-011 Explain

```
Role: you assist the AI Matching and Coding Steward at OmniVerse. Use case: Non-PO Coding Suggester (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the AI Matching and Coding Steward at OmniVerse. Use case: Non-PO Coding Suggester (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the AI Matching and Coding Steward at OmniVerse. Use case: Non-PO Coding Suggester (AIU-OVE-03). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the AI Matching and Coding Steward at OmniVerse. Use case: Non-PO Coding Suggester (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the AI Matching and Coding Steward at OmniVerse. Use case: Non-PO Coding Suggester (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve an invoice or change a budget. The approver accepts or edits every suggestion.

Human check: AI Matching and Coding Steward reviews the output before any use.

## AIU-OVE-04 Match Exception Explainer (Recommend)

Owner: Invoice Processing Specialist (OVE-R04). Explains why an invoice failed matching and which document or person can resolve it.

### PR-OVE-016 Explain

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Match Exception Explainer (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Match Exception Explainer (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the contractor payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Match Exception Explainer (AIU-OVE-04). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Match Exception Explainer (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Match Exception Explainer (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a hold or change a tolerance. Explanations only; the specialist or buyer decides.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OVE-05 Duplicate Invoice Detector (Monitor)

Owner: AI Duplicate and Fraud Signal Reviewer (OVE-A03). Flags likely duplicate invoices across suppliers, references and amounts before payment.

### PR-OVE-021 Explain

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVerse. Use case: Duplicate Invoice Detector (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVerse. Use case: Duplicate Invoice Detector (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture cash-call settlement. Mark anything you are unsure of.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVerse. Use case: Duplicate Invoice Detector (AIU-OVE-05). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVerse. Use case: Duplicate Invoice Detector (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the AI Duplicate and Fraud Signal Reviewer at OmniVerse. Use case: Duplicate Invoice Detector (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or cancel an invoice. Alerts only; a person confirms each duplicate.

Human check: AI Duplicate and Fraud Signal Reviewer reviews the output before any use.

## AIU-OVE-06 Supplier Dispute Drafter (Draft)

Owner: Buyer and Category Manager (OVE-R05). Drafts a clear message to the supplier about a price or quantity difference, with the evidence attached.

### PR-OVE-026 Explain

```
Role: you assist the Buyer and Category Manager at OmniVerse. Use case: Supplier Dispute Drafter (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Buyer and Category Manager at OmniVerse. Use case: Supplier Dispute Drafter (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Buyer and Category Manager at OmniVerse. Use case: Supplier Dispute Drafter (AIU-OVE-06). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Buyer and Category Manager at OmniVerse. Use case: Supplier Dispute Drafter (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Buyer and Category Manager at OmniVerse. Use case: Supplier Dispute Drafter (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message without review. The buyer edits and sends.

Human check: Buyer and Category Manager reviews the output before any use.

## AIU-OVE-07 Discount Opportunity Advisor (Recommend)

Owner: Treasury Cash Manager (OVE-R12). Lists invoices where an early-payment discount is worth more than the cash cost, with the figures.

### PR-OVE-031 Explain

```
Role: you assist the Treasury Cash Manager at OmniVerse. Use case: Discount Opportunity Advisor (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Treasury Cash Manager at OmniVerse. Use case: Discount Opportunity Advisor (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the contractor payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Treasury Cash Manager at OmniVerse. Use case: Discount Opportunity Advisor (AIU-OVE-07). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Treasury Cash Manager at OmniVerse. Use case: Discount Opportunity Advisor (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Treasury Cash Manager at OmniVerse. Use case: Discount Opportunity Advisor (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a payment. Treasury decides; the run lead releases.

Human check: Treasury Cash Manager reviews the output before any use.

## AIU-OVE-08 Approval Delay Assistant (Monitor)

Owner: Procure-to-Pay Process Owner (OVE-R02). Watches approvals near their due date and suggests reminders or substitutes.

### PR-OVE-036 Explain

```
Role: you assist the Procure-to-Pay Process Owner at OmniVerse. Use case: Approval Delay Assistant (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Procure-to-Pay Process Owner at OmniVerse. Use case: Approval Delay Assistant (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture cash-call settlement. Mark anything you are unsure of.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Procure-to-Pay Process Owner at OmniVerse. Use case: Approval Delay Assistant (AIU-OVE-08). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Procure-to-Pay Process Owner at OmniVerse. Use case: Approval Delay Assistant (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Procure-to-Pay Process Owner at OmniVerse. Use case: Approval Delay Assistant (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve on behalf of an approver. Reminders only; approvers decide.

Human check: Procure-to-Pay Process Owner reviews the output before any use.

## AIU-OVE-09 Tax Code Checker (Recommend)

Owner: Indirect Tax Specialist (OVE-R08). Checks tax codes and withholding on invoices against agreed rules and lists likely errors.

### PR-OVE-041 Explain

```
Role: you assist the Indirect Tax Specialist at OmniVerse. Use case: Tax Code Checker (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Indirect Tax Specialist at OmniVerse. Use case: Tax Code Checker (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Indirect Tax Specialist at OmniVerse. Use case: Tax Code Checker (AIU-OVE-09). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Indirect Tax Specialist at OmniVerse. Use case: Tax Code Checker (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Indirect Tax Specialist at OmniVerse. Use case: Tax Code Checker (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax code on a posted invoice. The tax specialist confirms each correction.

Human check: Indirect Tax Specialist reviews the output before any use.

## AIU-OVE-10 Supplier Query Answerer (Draft)

Owner: Invoice Processing Specialist (OVE-R04). Drafts answers to supplier questions about invoice and payment status from system data.

### PR-OVE-046 Explain

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Supplier Query Answerer (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Supplier Query Answerer (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the contractor payment schedule. Mark anything you are unsure of.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Supplier Query Answerer (AIU-OVE-10). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Supplier Query Answerer (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Invoice Processing Specialist at OmniVerse. Use case: Supplier Query Answerer (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: promise a payment date not in the system. Uses system status only; a person sends.

Human check: Invoice Processing Specialist reviews the output before any use.

## AIU-OVE-11 Payables Measures Narrator (Draft)

Owner: Accounts Payable Manager (OVE-R01). Drafts a short reading of touchless rate, holds, discounts and late payments, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Accounts Payable Manager at OmniVerse. Use case: Payables Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Accounts Payable Manager at OmniVerse. Use case: Payables Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture cash-call settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Accounts Payable Manager at OmniVerse. Use case: Payables Measures Narrator (AIU-OVE-11). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Accounts Payable Manager at OmniVerse. Use case: Payables Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Accounts Payable Manager at OmniVerse. Use case: Payables Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Accounts Payable Manager reviews the output before any use.

## AIU-OVE-12 Supplier Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether automation delays small or local suppliers more than others and reports the pattern.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Supplier Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Supplier Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the weekly supplier payment run. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Supplier Fairness Auditor (AIU-OVE-12). Check the draft below against joint-operating-agreement billing rules, sanctions screening and dual approval for contractor payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Supplier Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Supplier Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or a payment term. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
