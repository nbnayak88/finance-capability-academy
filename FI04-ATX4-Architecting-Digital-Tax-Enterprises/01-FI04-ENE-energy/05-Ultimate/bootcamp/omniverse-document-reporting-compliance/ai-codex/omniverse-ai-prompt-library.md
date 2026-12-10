# OmniVerse AI prompt library (FI04)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Mandate Change Monitor (Monitor)

Owner: AI Mandate Monitoring Steward (OVE-A02). Watches approved sources for new e-invoicing and reporting mandates and summarises what changes and when.

### PR-OVE-001 Explain

```
Role: you assist the AI Mandate Monitoring Steward at OmniVerse. Use case: Mandate Change Monitor (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the AI Mandate Monitoring Steward at OmniVerse. Use case: Mandate Change Monitor (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the country-by-country report. Mark anything you are unsure of.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the AI Mandate Monitoring Steward at OmniVerse. Use case: Mandate Change Monitor (AIU-OVE-01). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the AI Mandate Monitoring Steward at OmniVerse. Use case: Mandate Change Monitor (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the AI Mandate Monitoring Steward at OmniVerse. Use case: Mandate Change Monitor (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

## AIU-OVE-02 Tax Code Suggester (Recommend)

Owner: AI Tax Code Suggestion Owner (OVE-A01). Suggests a tax code for an unusual item from product, location and history, with the reason.

### PR-OVE-006 Explain

```
Role: you assist the AI Tax Code Suggestion Owner at OmniVerse. Use case: Tax Code Suggester (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the AI Tax Code Suggestion Owner at OmniVerse. Use case: Tax Code Suggester (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the excise and fuel-duty declaration. Mark anything you are unsure of.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the AI Tax Code Suggestion Owner at OmniVerse. Use case: Tax Code Suggester (AIU-OVE-02). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the AI Tax Code Suggestion Owner at OmniVerse. Use case: Tax Code Suggester (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the AI Tax Code Suggestion Owner at OmniVerse. Use case: Tax Code Suggester (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

## AIU-OVE-03 E-Invoice Rejection Explainer (Recommend)

Owner: E-Invoicing Compliance Specialist (OVE-R04). Reads an authority rejection and explains the cause and the fix in plain words.

### PR-OVE-011 Explain

```
Role: you assist the E-Invoicing Compliance Specialist at OmniVerse. Use case: E-Invoice Rejection Explainer (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the E-Invoicing Compliance Specialist at OmniVerse. Use case: E-Invoice Rejection Explainer (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the E-Invoicing Compliance Specialist at OmniVerse. Use case: E-Invoice Rejection Explainer (AIU-OVE-03). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the E-Invoicing Compliance Specialist at OmniVerse. Use case: E-Invoice Rejection Explainer (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the E-Invoicing Compliance Specialist at OmniVerse. Use case: E-Invoice Rejection Explainer (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

## AIU-OVE-04 Return Anomaly Detector (Monitor)

Owner: AI Return Anomaly Reviewer (OVE-A03). Flags return lines that differ unusually from history or from the ledger.

### PR-OVE-016 Explain

```
Role: you assist the AI Return Anomaly Reviewer at OmniVerse. Use case: Return Anomaly Detector (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the AI Return Anomaly Reviewer at OmniVerse. Use case: Return Anomaly Detector (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the country-by-country report. Mark anything you are unsure of.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the AI Return Anomaly Reviewer at OmniVerse. Use case: Return Anomaly Detector (AIU-OVE-04). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the AI Return Anomaly Reviewer at OmniVerse. Use case: Return Anomaly Detector (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the AI Return Anomaly Reviewer at OmniVerse. Use case: Return Anomaly Detector (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

## AIU-OVE-05 Tax Reconciliation Drafter (Draft)

Owner: Tax Accountant (OVE-R05). Drafts the reconciliation between tax accounts and the return with the differences listed.

### PR-OVE-021 Explain

```
Role: you assist the Tax Accountant at OmniVerse. Use case: Tax Reconciliation Drafter (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the Tax Accountant at OmniVerse. Use case: Tax Reconciliation Drafter (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the excise and fuel-duty declaration. Mark anything you are unsure of.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the Tax Accountant at OmniVerse. Use case: Tax Reconciliation Drafter (AIU-OVE-05). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the Tax Accountant at OmniVerse. Use case: Tax Reconciliation Drafter (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the Tax Accountant at OmniVerse. Use case: Tax Reconciliation Drafter (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

## AIU-OVE-06 Withholding Certificate Checker (Recommend)

Owner: Withholding Tax Specialist (OVE-R07). Checks supplier certificates and treaty claims for expiry and missing data.

### PR-OVE-026 Explain

```
Role: you assist the Withholding Tax Specialist at OmniVerse. Use case: Withholding Certificate Checker (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Withholding Tax Specialist at OmniVerse. Use case: Withholding Certificate Checker (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Withholding Tax Specialist at OmniVerse. Use case: Withholding Certificate Checker (AIU-OVE-06). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Withholding Tax Specialist at OmniVerse. Use case: Withholding Certificate Checker (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Withholding Tax Specialist at OmniVerse. Use case: Withholding Certificate Checker (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

## AIU-OVE-07 Inquiry Response Drafter (Draft)

Owner: Tax Audit Coordinator (OVE-R12). Drafts a response to an authority inquiry from stored evidence, citing each document.

### PR-OVE-031 Explain

```
Role: you assist the Tax Audit Coordinator at OmniVerse. Use case: Inquiry Response Drafter (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Tax Audit Coordinator at OmniVerse. Use case: Inquiry Response Drafter (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the country-by-country report. Mark anything you are unsure of.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Tax Audit Coordinator at OmniVerse. Use case: Inquiry Response Drafter (AIU-OVE-07). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Tax Audit Coordinator at OmniVerse. Use case: Inquiry Response Drafter (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Tax Audit Coordinator at OmniVerse. Use case: Inquiry Response Drafter (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

## AIU-OVE-08 Exemption Certificate Validator (Recommend)

Owner: Tax Master Data Steward (OVE-R08). Checks customer exemption certificates for validity and expiry and lists gaps.

### PR-OVE-036 Explain

```
Role: you assist the Tax Master Data Steward at OmniVerse. Use case: Exemption Certificate Validator (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Tax Master Data Steward at OmniVerse. Use case: Exemption Certificate Validator (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the excise and fuel-duty declaration. Mark anything you are unsure of.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Tax Master Data Steward at OmniVerse. Use case: Exemption Certificate Validator (AIU-OVE-08). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Tax Master Data Steward at OmniVerse. Use case: Exemption Certificate Validator (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Tax Master Data Steward at OmniVerse. Use case: Exemption Certificate Validator (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

## AIU-OVE-09 Filing Calendar Assistant (Monitor)

Owner: Indirect Tax Manager (OVE-R02). Watches the filing calendar and warns when a return is at risk of being late.

### PR-OVE-041 Explain

```
Role: you assist the Indirect Tax Manager at OmniVerse. Use case: Filing Calendar Assistant (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Indirect Tax Manager at OmniVerse. Use case: Filing Calendar Assistant (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Indirect Tax Manager at OmniVerse. Use case: Filing Calendar Assistant (AIU-OVE-09). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Indirect Tax Manager at OmniVerse. Use case: Filing Calendar Assistant (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Indirect Tax Manager at OmniVerse. Use case: Filing Calendar Assistant (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

## AIU-OVE-10 Pillar Two Data Checker (Recommend)

Owner: Direct Tax and Transfer Pricing Manager (OVE-R06). Checks the completeness of entity data for global minimum tax calculations and lists gaps.

### PR-OVE-046 Explain

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniVerse. Use case: Pillar Two Data Checker (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniVerse. Use case: Pillar Two Data Checker (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the country-by-country report. Mark anything you are unsure of.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniVerse. Use case: Pillar Two Data Checker (AIU-OVE-10). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniVerse. Use case: Pillar Two Data Checker (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniVerse. Use case: Pillar Two Data Checker (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

## AIU-OVE-11 Tax Measures Narrator (Draft)

Owner: Group Tax Director (OVE-R01). Drafts a short reading of filing timeliness, rejections and adjustments, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Group Tax Director at OmniVerse. Use case: Tax Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Group Tax Director at OmniVerse. Use case: Tax Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the excise and fuel-duty declaration. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Group Tax Director at OmniVerse. Use case: Tax Measures Narrator (AIU-OVE-11). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Group Tax Director at OmniVerse. Use case: Tax Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Group Tax Director at OmniVerse. Use case: Tax Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

## AIU-OVE-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether automation and checks are applied evenly across countries and entities and reports gaps.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the monthly VAT return. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Check the draft below against excise and fuel-duty rules, joint-venture tax reporting and Pillar Two data for every jurisdiction. List each problem with the line it affects.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
