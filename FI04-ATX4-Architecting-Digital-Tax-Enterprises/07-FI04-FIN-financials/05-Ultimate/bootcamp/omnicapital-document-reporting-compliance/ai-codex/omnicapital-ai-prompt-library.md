# OmniCapital AI prompt library (FI04)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Mandate Change Monitor (Monitor)

Owner: AI Mandate Monitoring Steward (OCF-A02). Watches approved sources for new e-invoicing and reporting mandates and summarises what changes and when.

### PR-OCF-001 Explain

```
Role: you assist the AI Mandate Monitoring Steward at OmniCapital. Use case: Mandate Change Monitor (AIU-OCF-01). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the AI Mandate Monitoring Steward at OmniCapital. Use case: Mandate Change Monitor (AIU-OCF-01). Using only the approved inputs below, draft the output for asset and wealth management entities for the insurance premium tax return. Mark anything you are unsure of.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the AI Mandate Monitoring Steward at OmniCapital. Use case: Mandate Change Monitor (AIU-OCF-01). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the AI Mandate Monitoring Steward at OmniCapital. Use case: Mandate Change Monitor (AIU-OCF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the AI Mandate Monitoring Steward at OmniCapital. Use case: Mandate Change Monitor (AIU-OCF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

## AIU-OCF-02 Tax Code Suggester (Recommend)

Owner: AI Tax Code Suggestion Owner (OCF-A01). Suggests a tax code for an unusual item from product, location and history, with the reason.

### PR-OCF-006 Explain

```
Role: you assist the AI Tax Code Suggestion Owner at OmniCapital. Use case: Tax Code Suggester (AIU-OCF-02). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the AI Tax Code Suggestion Owner at OmniCapital. Use case: Tax Code Suggester (AIU-OCF-02). Using only the approved inputs below, draft the output for insurance entities for the FATCA and CRS reporting. Mark anything you are unsure of.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the AI Tax Code Suggestion Owner at OmniCapital. Use case: Tax Code Suggester (AIU-OCF-02). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the AI Tax Code Suggestion Owner at OmniCapital. Use case: Tax Code Suggester (AIU-OCF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the AI Tax Code Suggestion Owner at OmniCapital. Use case: Tax Code Suggester (AIU-OCF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

## AIU-OCF-03 E-Invoice Rejection Explainer (Recommend)

Owner: E-Invoicing Compliance Specialist (OCF-R04). Reads an authority rejection and explains the cause and the fix in plain words.

### PR-OCF-011 Explain

```
Role: you assist the E-Invoicing Compliance Specialist at OmniCapital. Use case: E-Invoice Rejection Explainer (AIU-OCF-03). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the E-Invoicing Compliance Specialist at OmniCapital. Use case: E-Invoice Rejection Explainer (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking entities for the monthly VAT return with partial exemption. Mark anything you are unsure of.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the E-Invoicing Compliance Specialist at OmniCapital. Use case: E-Invoice Rejection Explainer (AIU-OCF-03). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the E-Invoicing Compliance Specialist at OmniCapital. Use case: E-Invoice Rejection Explainer (AIU-OCF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the E-Invoicing Compliance Specialist at OmniCapital. Use case: E-Invoice Rejection Explainer (AIU-OCF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

## AIU-OCF-04 Return Anomaly Detector (Monitor)

Owner: AI Return Anomaly Reviewer (OCF-A03). Flags return lines that differ unusually from history or from the ledger.

### PR-OCF-016 Explain

```
Role: you assist the AI Return Anomaly Reviewer at OmniCapital. Use case: Return Anomaly Detector (AIU-OCF-04). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the AI Return Anomaly Reviewer at OmniCapital. Use case: Return Anomaly Detector (AIU-OCF-04). Using only the approved inputs below, draft the output for asset and wealth management entities for the insurance premium tax return. Mark anything you are unsure of.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the AI Return Anomaly Reviewer at OmniCapital. Use case: Return Anomaly Detector (AIU-OCF-04). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the AI Return Anomaly Reviewer at OmniCapital. Use case: Return Anomaly Detector (AIU-OCF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the AI Return Anomaly Reviewer at OmniCapital. Use case: Return Anomaly Detector (AIU-OCF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

## AIU-OCF-05 Tax Reconciliation Drafter (Draft)

Owner: Tax Accountant (OCF-R05). Drafts the reconciliation between tax accounts and the return with the differences listed.

### PR-OCF-021 Explain

```
Role: you assist the Tax Accountant at OmniCapital. Use case: Tax Reconciliation Drafter (AIU-OCF-05). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Tax Accountant at OmniCapital. Use case: Tax Reconciliation Drafter (AIU-OCF-05). Using only the approved inputs below, draft the output for insurance entities for the FATCA and CRS reporting. Mark anything you are unsure of.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Tax Accountant at OmniCapital. Use case: Tax Reconciliation Drafter (AIU-OCF-05). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Tax Accountant at OmniCapital. Use case: Tax Reconciliation Drafter (AIU-OCF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Tax Accountant at OmniCapital. Use case: Tax Reconciliation Drafter (AIU-OCF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

## AIU-OCF-06 Withholding Certificate Checker (Recommend)

Owner: Withholding Tax Specialist (OCF-R07). Checks supplier certificates and treaty claims for expiry and missing data.

### PR-OCF-026 Explain

```
Role: you assist the Withholding Tax Specialist at OmniCapital. Use case: Withholding Certificate Checker (AIU-OCF-06). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Withholding Tax Specialist at OmniCapital. Use case: Withholding Certificate Checker (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking entities for the monthly VAT return with partial exemption. Mark anything you are unsure of.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Withholding Tax Specialist at OmniCapital. Use case: Withholding Certificate Checker (AIU-OCF-06). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Withholding Tax Specialist at OmniCapital. Use case: Withholding Certificate Checker (AIU-OCF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Withholding Tax Specialist at OmniCapital. Use case: Withholding Certificate Checker (AIU-OCF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

## AIU-OCF-07 Inquiry Response Drafter (Draft)

Owner: Tax Audit Coordinator (OCF-R12). Drafts a response to an authority inquiry from stored evidence, citing each document.

### PR-OCF-031 Explain

```
Role: you assist the Tax Audit Coordinator at OmniCapital. Use case: Inquiry Response Drafter (AIU-OCF-07). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the Tax Audit Coordinator at OmniCapital. Use case: Inquiry Response Drafter (AIU-OCF-07). Using only the approved inputs below, draft the output for asset and wealth management entities for the insurance premium tax return. Mark anything you are unsure of.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the Tax Audit Coordinator at OmniCapital. Use case: Inquiry Response Drafter (AIU-OCF-07). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the Tax Audit Coordinator at OmniCapital. Use case: Inquiry Response Drafter (AIU-OCF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the Tax Audit Coordinator at OmniCapital. Use case: Inquiry Response Drafter (AIU-OCF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

## AIU-OCF-08 Exemption Certificate Validator (Recommend)

Owner: Tax Master Data Steward (OCF-R08). Checks customer exemption certificates for validity and expiry and lists gaps.

### PR-OCF-036 Explain

```
Role: you assist the Tax Master Data Steward at OmniCapital. Use case: Exemption Certificate Validator (AIU-OCF-08). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the Tax Master Data Steward at OmniCapital. Use case: Exemption Certificate Validator (AIU-OCF-08). Using only the approved inputs below, draft the output for insurance entities for the FATCA and CRS reporting. Mark anything you are unsure of.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the Tax Master Data Steward at OmniCapital. Use case: Exemption Certificate Validator (AIU-OCF-08). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the Tax Master Data Steward at OmniCapital. Use case: Exemption Certificate Validator (AIU-OCF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the Tax Master Data Steward at OmniCapital. Use case: Exemption Certificate Validator (AIU-OCF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

## AIU-OCF-09 Filing Calendar Assistant (Monitor)

Owner: Indirect Tax Manager (OCF-R02). Watches the filing calendar and warns when a return is at risk of being late.

### PR-OCF-041 Explain

```
Role: you assist the Indirect Tax Manager at OmniCapital. Use case: Filing Calendar Assistant (AIU-OCF-09). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the Indirect Tax Manager at OmniCapital. Use case: Filing Calendar Assistant (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking entities for the monthly VAT return with partial exemption. Mark anything you are unsure of.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the Indirect Tax Manager at OmniCapital. Use case: Filing Calendar Assistant (AIU-OCF-09). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the Indirect Tax Manager at OmniCapital. Use case: Filing Calendar Assistant (AIU-OCF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the Indirect Tax Manager at OmniCapital. Use case: Filing Calendar Assistant (AIU-OCF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

## AIU-OCF-10 Pillar Two Data Checker (Recommend)

Owner: Direct Tax and Transfer Pricing Manager (OCF-R06). Checks the completeness of entity data for global minimum tax calculations and lists gaps.

### PR-OCF-046 Explain

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniCapital. Use case: Pillar Two Data Checker (AIU-OCF-10). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniCapital. Use case: Pillar Two Data Checker (AIU-OCF-10). Using only the approved inputs below, draft the output for asset and wealth management entities for the insurance premium tax return. Mark anything you are unsure of.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniCapital. Use case: Pillar Two Data Checker (AIU-OCF-10). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniCapital. Use case: Pillar Two Data Checker (AIU-OCF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniCapital. Use case: Pillar Two Data Checker (AIU-OCF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

## AIU-OCF-11 Tax Measures Narrator (Draft)

Owner: Group Tax Director (OCF-R01). Drafts a short reading of filing timeliness, rejections and adjustments, labelling scenario and measured figures.

### PR-OCF-051 Explain

```
Role: you assist the Group Tax Director at OmniCapital. Use case: Tax Measures Narrator (AIU-OCF-11). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Group Tax Director at OmniCapital. Use case: Tax Measures Narrator (AIU-OCF-11). Using only the approved inputs below, draft the output for insurance entities for the FATCA and CRS reporting. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Group Tax Director at OmniCapital. Use case: Tax Measures Narrator (AIU-OCF-11). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Group Tax Director at OmniCapital. Use case: Tax Measures Narrator (AIU-OCF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Group Tax Director at OmniCapital. Use case: Tax Measures Narrator (AIU-OCF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

## AIU-OCF-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A04). Checks whether automation and checks are applied evenly across countries and entities and reports gaps.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Entity Fairness Auditor (AIU-OCF-12). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Entity Fairness Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking entities for the monthly VAT return with partial exemption. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Entity Fairness Auditor (AIU-OCF-12). Check the draft below against FATCA and CRS reporting, insurance premium tax and partial-exemption VAT with four-eyes review. List each problem with the line it affects.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Entity Fairness Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Entity Fairness Auditor (AIU-OCF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
