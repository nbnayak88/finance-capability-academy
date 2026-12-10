# OmniGrid AI prompt library (FI04)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Mandate Change Monitor (Monitor)

Owner: AI Mandate Monitoring Steward (OGU-A02). Watches approved sources for new e-invoicing and reporting mandates and summarises what changes and when.

### PR-OGU-001 Explain

```
Role: you assist the AI Mandate Monitoring Steward at OmniGrid. Use case: Mandate Change Monitor (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the AI Mandate Monitoring Steward at OmniGrid. Use case: Mandate Change Monitor (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated price-control tax schedule. Mark anything you are unsure of.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the AI Mandate Monitoring Steward at OmniGrid. Use case: Mandate Change Monitor (AIU-OGU-01). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the AI Mandate Monitoring Steward at OmniGrid. Use case: Mandate Change Monitor (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the AI Mandate Monitoring Steward at OmniGrid. Use case: Mandate Change Monitor (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

## AIU-OGU-02 Tax Code Suggester (Recommend)

Owner: AI Tax Code Suggestion Owner (OGU-A01). Suggests a tax code for an unusual item from product, location and history, with the reason.

### PR-OGU-006 Explain

```
Role: you assist the AI Tax Code Suggestion Owner at OmniGrid. Use case: Tax Code Suggester (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the AI Tax Code Suggestion Owner at OmniGrid. Use case: Tax Code Suggester (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the energy and climate levy declaration. Mark anything you are unsure of.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the AI Tax Code Suggestion Owner at OmniGrid. Use case: Tax Code Suggester (AIU-OGU-02). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the AI Tax Code Suggestion Owner at OmniGrid. Use case: Tax Code Suggester (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the AI Tax Code Suggestion Owner at OmniGrid. Use case: Tax Code Suggester (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

## AIU-OGU-03 E-Invoice Rejection Explainer (Recommend)

Owner: E-Invoicing Compliance Specialist (OGU-R04). Reads an authority rejection and explains the cause and the fix in plain words.

### PR-OGU-011 Explain

```
Role: you assist the E-Invoicing Compliance Specialist at OmniGrid. Use case: E-Invoice Rejection Explainer (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the E-Invoicing Compliance Specialist at OmniGrid. Use case: E-Invoice Rejection Explainer (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the E-Invoicing Compliance Specialist at OmniGrid. Use case: E-Invoice Rejection Explainer (AIU-OGU-03). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the E-Invoicing Compliance Specialist at OmniGrid. Use case: E-Invoice Rejection Explainer (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the E-Invoicing Compliance Specialist at OmniGrid. Use case: E-Invoice Rejection Explainer (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

## AIU-OGU-04 Return Anomaly Detector (Monitor)

Owner: AI Return Anomaly Reviewer (OGU-A03). Flags return lines that differ unusually from history or from the ledger.

### PR-OGU-016 Explain

```
Role: you assist the AI Return Anomaly Reviewer at OmniGrid. Use case: Return Anomaly Detector (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the AI Return Anomaly Reviewer at OmniGrid. Use case: Return Anomaly Detector (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated price-control tax schedule. Mark anything you are unsure of.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the AI Return Anomaly Reviewer at OmniGrid. Use case: Return Anomaly Detector (AIU-OGU-04). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the AI Return Anomaly Reviewer at OmniGrid. Use case: Return Anomaly Detector (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the AI Return Anomaly Reviewer at OmniGrid. Use case: Return Anomaly Detector (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

## AIU-OGU-05 Tax Reconciliation Drafter (Draft)

Owner: Tax Accountant (OGU-R05). Drafts the reconciliation between tax accounts and the return with the differences listed.

### PR-OGU-021 Explain

```
Role: you assist the Tax Accountant at OmniGrid. Use case: Tax Reconciliation Drafter (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Tax Accountant at OmniGrid. Use case: Tax Reconciliation Drafter (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the energy and climate levy declaration. Mark anything you are unsure of.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Tax Accountant at OmniGrid. Use case: Tax Reconciliation Drafter (AIU-OGU-05). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Tax Accountant at OmniGrid. Use case: Tax Reconciliation Drafter (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Tax Accountant at OmniGrid. Use case: Tax Reconciliation Drafter (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

## AIU-OGU-06 Withholding Certificate Checker (Recommend)

Owner: Withholding Tax Specialist (OGU-R07). Checks supplier certificates and treaty claims for expiry and missing data.

### PR-OGU-026 Explain

```
Role: you assist the Withholding Tax Specialist at OmniGrid. Use case: Withholding Certificate Checker (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Withholding Tax Specialist at OmniGrid. Use case: Withholding Certificate Checker (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Withholding Tax Specialist at OmniGrid. Use case: Withholding Certificate Checker (AIU-OGU-06). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Withholding Tax Specialist at OmniGrid. Use case: Withholding Certificate Checker (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Withholding Tax Specialist at OmniGrid. Use case: Withholding Certificate Checker (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

## AIU-OGU-07 Inquiry Response Drafter (Draft)

Owner: Tax Audit Coordinator (OGU-R12). Drafts a response to an authority inquiry from stored evidence, citing each document.

### PR-OGU-031 Explain

```
Role: you assist the Tax Audit Coordinator at OmniGrid. Use case: Inquiry Response Drafter (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Tax Audit Coordinator at OmniGrid. Use case: Inquiry Response Drafter (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated price-control tax schedule. Mark anything you are unsure of.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Tax Audit Coordinator at OmniGrid. Use case: Inquiry Response Drafter (AIU-OGU-07). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Tax Audit Coordinator at OmniGrid. Use case: Inquiry Response Drafter (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Tax Audit Coordinator at OmniGrid. Use case: Inquiry Response Drafter (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

## AIU-OGU-08 Exemption Certificate Validator (Recommend)

Owner: Tax Master Data Steward (OGU-R08). Checks customer exemption certificates for validity and expiry and lists gaps.

### PR-OGU-036 Explain

```
Role: you assist the Tax Master Data Steward at OmniGrid. Use case: Exemption Certificate Validator (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Tax Master Data Steward at OmniGrid. Use case: Exemption Certificate Validator (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the energy and climate levy declaration. Mark anything you are unsure of.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Tax Master Data Steward at OmniGrid. Use case: Exemption Certificate Validator (AIU-OGU-08). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Tax Master Data Steward at OmniGrid. Use case: Exemption Certificate Validator (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Tax Master Data Steward at OmniGrid. Use case: Exemption Certificate Validator (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

## AIU-OGU-09 Filing Calendar Assistant (Monitor)

Owner: Indirect Tax Manager (OGU-R02). Watches the filing calendar and warns when a return is at risk of being late.

### PR-OGU-041 Explain

```
Role: you assist the Indirect Tax Manager at OmniGrid. Use case: Filing Calendar Assistant (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Indirect Tax Manager at OmniGrid. Use case: Filing Calendar Assistant (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Indirect Tax Manager at OmniGrid. Use case: Filing Calendar Assistant (AIU-OGU-09). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Indirect Tax Manager at OmniGrid. Use case: Filing Calendar Assistant (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Indirect Tax Manager at OmniGrid. Use case: Filing Calendar Assistant (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

## AIU-OGU-10 Pillar Two Data Checker (Recommend)

Owner: Direct Tax and Transfer Pricing Manager (OGU-R06). Checks the completeness of entity data for global minimum tax calculations and lists gaps.

### PR-OGU-046 Explain

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniGrid. Use case: Pillar Two Data Checker (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniGrid. Use case: Pillar Two Data Checker (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated price-control tax schedule. Mark anything you are unsure of.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniGrid. Use case: Pillar Two Data Checker (AIU-OGU-10). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniGrid. Use case: Pillar Two Data Checker (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniGrid. Use case: Pillar Two Data Checker (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

## AIU-OGU-11 Tax Measures Narrator (Draft)

Owner: Group Tax Director (OGU-R01). Drafts a short reading of filing timeliness, rejections and adjustments, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Group Tax Director at OmniGrid. Use case: Tax Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Group Tax Director at OmniGrid. Use case: Tax Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the energy and climate levy declaration. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Group Tax Director at OmniGrid. Use case: Tax Measures Narrator (AIU-OGU-11). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Group Tax Director at OmniGrid. Use case: Tax Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Group Tax Director at OmniGrid. Use case: Tax Measures Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

## AIU-OGU-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether automation and checks are applied evenly across countries and entities and reports gaps.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Check the draft below against energy and climate levies, regulated tax allowances and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
