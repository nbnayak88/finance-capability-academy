# OmniWorks AI prompt library (FI04)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Mandate Change Monitor (Monitor)

Owner: AI Mandate Monitoring Steward (OW-A02). Watches approved sources for new e-invoicing and reporting mandates and summarises what changes and when.

### PR-OW-001 Explain

```
Role: you assist the AI Mandate Monitoring Steward at OmniWorks. Use case: Mandate Change Monitor (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the AI Mandate Monitoring Steward at OmniWorks. Use case: Mandate Change Monitor (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the transfer-pricing documentation. Mark anything you are unsure of.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the AI Mandate Monitoring Steward at OmniWorks. Use case: Mandate Change Monitor (AIU-OW-01). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the AI Mandate Monitoring Steward at OmniWorks. Use case: Mandate Change Monitor (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the AI Mandate Monitoring Steward at OmniWorks. Use case: Mandate Change Monitor (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax rule or obligation. Summaries only; the tax manager decides any change.

Human check: AI Mandate Monitoring Steward reviews the output before any use.

## AIU-OW-02 Tax Code Suggester (Recommend)

Owner: AI Tax Code Suggestion Owner (OW-A01). Suggests a tax code for an unusual item from product, location and history, with the reason.

### PR-OW-006 Explain

```
Role: you assist the AI Tax Code Suggestion Owner at OmniWorks. Use case: Tax Code Suggester (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the AI Tax Code Suggestion Owner at OmniWorks. Use case: Tax Code Suggester (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the e-invoice clearance for India. Mark anything you are unsure of.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the AI Tax Code Suggestion Owner at OmniWorks. Use case: Tax Code Suggester (AIU-OW-02). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the AI Tax Code Suggestion Owner at OmniWorks. Use case: Tax Code Suggester (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the AI Tax Code Suggestion Owner at OmniWorks. Use case: Tax Code Suggester (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a tax code. The accountant accepts or edits every suggestion.

Human check: AI Tax Code Suggestion Owner reviews the output before any use.

## AIU-OW-03 E-Invoice Rejection Explainer (Recommend)

Owner: E-Invoicing Compliance Specialist (OW-R04). Reads an authority rejection and explains the cause and the fix in plain words.

### PR-OW-011 Explain

```
Role: you assist the E-Invoicing Compliance Specialist at OmniWorks. Use case: E-Invoice Rejection Explainer (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the E-Invoicing Compliance Specialist at OmniWorks. Use case: E-Invoice Rejection Explainer (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly VAT and GST returns for Germany and India. Mark anything you are unsure of.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the E-Invoicing Compliance Specialist at OmniWorks. Use case: E-Invoice Rejection Explainer (AIU-OW-03). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the E-Invoicing Compliance Specialist at OmniWorks. Use case: E-Invoice Rejection Explainer (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the E-Invoicing Compliance Specialist at OmniWorks. Use case: E-Invoice Rejection Explainer (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resubmit an invoice. The specialist fixes and resubmits.

Human check: E-Invoicing Compliance Specialist reviews the output before any use.

## AIU-OW-04 Return Anomaly Detector (Monitor)

Owner: AI Return Anomaly Reviewer (OW-A03). Flags return lines that differ unusually from history or from the ledger.

### PR-OW-016 Explain

```
Role: you assist the AI Return Anomaly Reviewer at OmniWorks. Use case: Return Anomaly Detector (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the AI Return Anomaly Reviewer at OmniWorks. Use case: Return Anomaly Detector (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the transfer-pricing documentation. Mark anything you are unsure of.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the AI Return Anomaly Reviewer at OmniWorks. Use case: Return Anomaly Detector (AIU-OW-04). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the AI Return Anomaly Reviewer at OmniWorks. Use case: Return Anomaly Detector (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the AI Return Anomaly Reviewer at OmniWorks. Use case: Return Anomaly Detector (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a return. Alerts only; the preparer decides.

Human check: AI Return Anomaly Reviewer reviews the output before any use.

## AIU-OW-05 Tax Reconciliation Drafter (Draft)

Owner: Tax Accountant (OW-R05). Drafts the reconciliation between tax accounts and the return with the differences listed.

### PR-OW-021 Explain

```
Role: you assist the Tax Accountant at OmniWorks. Use case: Tax Reconciliation Drafter (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the Tax Accountant at OmniWorks. Use case: Tax Reconciliation Drafter (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the e-invoice clearance for India. Mark anything you are unsure of.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the Tax Accountant at OmniWorks. Use case: Tax Reconciliation Drafter (AIU-OW-05). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the Tax Accountant at OmniWorks. Use case: Tax Reconciliation Drafter (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the Tax Accountant at OmniWorks. Use case: Tax Reconciliation Drafter (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a reconciliation. The reviewer approves.

Human check: Tax Accountant reviews the output before any use.

## AIU-OW-06 Withholding Certificate Checker (Recommend)

Owner: Withholding Tax Specialist (OW-R07). Checks supplier certificates and treaty claims for expiry and missing data.

### PR-OW-026 Explain

```
Role: you assist the Withholding Tax Specialist at OmniWorks. Use case: Withholding Certificate Checker (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Withholding Tax Specialist at OmniWorks. Use case: Withholding Certificate Checker (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly VAT and GST returns for Germany and India. Mark anything you are unsure of.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Withholding Tax Specialist at OmniWorks. Use case: Withholding Certificate Checker (AIU-OW-06). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Withholding Tax Specialist at OmniWorks. Use case: Withholding Certificate Checker (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Withholding Tax Specialist at OmniWorks. Use case: Withholding Certificate Checker (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: apply a reduced rate. The specialist confirms each rate.

Human check: Withholding Tax Specialist reviews the output before any use.

## AIU-OW-07 Inquiry Response Drafter (Draft)

Owner: Tax Audit Coordinator (OW-R12). Drafts a response to an authority inquiry from stored evidence, citing each document.

### PR-OW-031 Explain

```
Role: you assist the Tax Audit Coordinator at OmniWorks. Use case: Inquiry Response Drafter (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the Tax Audit Coordinator at OmniWorks. Use case: Inquiry Response Drafter (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the transfer-pricing documentation. Mark anything you are unsure of.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the Tax Audit Coordinator at OmniWorks. Use case: Inquiry Response Drafter (AIU-OW-07). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the Tax Audit Coordinator at OmniWorks. Use case: Inquiry Response Drafter (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the Tax Audit Coordinator at OmniWorks. Use case: Inquiry Response Drafter (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a response to an authority. The coordinator and tax director approve.

Human check: Tax Audit Coordinator reviews the output before any use.

## AIU-OW-08 Exemption Certificate Validator (Recommend)

Owner: Tax Master Data Steward (OW-R08). Checks customer exemption certificates for validity and expiry and lists gaps.

### PR-OW-036 Explain

```
Role: you assist the Tax Master Data Steward at OmniWorks. Use case: Exemption Certificate Validator (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Tax Master Data Steward at OmniWorks. Use case: Exemption Certificate Validator (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the e-invoice clearance for India. Mark anything you are unsure of.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Tax Master Data Steward at OmniWorks. Use case: Exemption Certificate Validator (AIU-OW-08). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Tax Master Data Steward at OmniWorks. Use case: Exemption Certificate Validator (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Tax Master Data Steward at OmniWorks. Use case: Exemption Certificate Validator (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: exempt a transaction. The steward confirms each certificate.

Human check: Tax Master Data Steward reviews the output before any use.

## AIU-OW-09 Filing Calendar Assistant (Monitor)

Owner: Indirect Tax Manager (OW-R02). Watches the filing calendar and warns when a return is at risk of being late.

### PR-OW-041 Explain

```
Role: you assist the Indirect Tax Manager at OmniWorks. Use case: Filing Calendar Assistant (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Indirect Tax Manager at OmniWorks. Use case: Filing Calendar Assistant (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly VAT and GST returns for Germany and India. Mark anything you are unsure of.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Indirect Tax Manager at OmniWorks. Use case: Filing Calendar Assistant (AIU-OW-09). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Indirect Tax Manager at OmniWorks. Use case: Filing Calendar Assistant (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Indirect Tax Manager at OmniWorks. Use case: Filing Calendar Assistant (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: submit a return. Reminders only; owners act.

Human check: Indirect Tax Manager reviews the output before any use.

## AIU-OW-10 Pillar Two Data Checker (Recommend)

Owner: Direct Tax and Transfer Pricing Manager (OW-R06). Checks the completeness of entity data for global minimum tax calculations and lists gaps.

### PR-OW-046 Explain

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniWorks. Use case: Pillar Two Data Checker (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniWorks. Use case: Pillar Two Data Checker (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the transfer-pricing documentation. Mark anything you are unsure of.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniWorks. Use case: Pillar Two Data Checker (AIU-OW-10). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniWorks. Use case: Pillar Two Data Checker (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Direct Tax and Transfer Pricing Manager at OmniWorks. Use case: Pillar Two Data Checker (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a tax calculation. The manager decides and documents.

Human check: Direct Tax and Transfer Pricing Manager reviews the output before any use.

## AIU-OW-11 Tax Measures Narrator (Draft)

Owner: Group Tax Director (OW-R01). Drafts a short reading of filing timeliness, rejections and adjustments, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Group Tax Director at OmniWorks. Use case: Tax Measures Narrator (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Group Tax Director at OmniWorks. Use case: Tax Measures Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the e-invoice clearance for India. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Group Tax Director at OmniWorks. Use case: Tax Measures Narrator (AIU-OW-11). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Group Tax Director at OmniWorks. Use case: Tax Measures Narrator (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Group Tax Director at OmniWorks. Use case: Tax Measures Narrator (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Tax Director reviews the output before any use.

## AIU-OW-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether automation and checks are applied evenly across countries and entities and reports gaps.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the monthly VAT and GST returns for Germany and India. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Check the draft below against German VAT and Indian GST with e-invoicing, transfer-pricing documentation and dual review of each return. List each problem with the line it affects.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or routing. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
