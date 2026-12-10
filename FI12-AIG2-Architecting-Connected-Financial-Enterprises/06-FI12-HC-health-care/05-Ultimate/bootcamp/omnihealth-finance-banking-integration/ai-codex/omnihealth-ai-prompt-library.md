# OmniHealth AI prompt library (FI12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Interface Error Watcher (Monitor)

Owner: Integration Support Analyst (OHS-R08). Watches all finance interfaces and alerts owners to failures.

### PR-OHS-001 Explain

```
Role: you assist the Integration Support Analyst at OmniHealth. Use case: Interface Error Watcher (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the Integration Support Analyst at OmniHealth. Use case: Interface Error Watcher (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier e-invoice channel. Mark anything you are unsure of.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the Integration Support Analyst at OmniHealth. Use case: Interface Error Watcher (AIU-OHS-01). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the Integration Support Analyst at OmniHealth. Use case: Interface Error Watcher (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the Integration Support Analyst at OmniHealth. Use case: Interface Error Watcher (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

## AIU-OHS-02 Error Cause Explainer (Recommend)

Owner: AI Error Triage Reviewer (OHS-A03). Reads error logs and suggests the likely cause and fix.

### PR-OHS-006 Explain

```
Role: you assist the AI Error Triage Reviewer at OmniHealth. Use case: Error Cause Explainer (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the AI Error Triage Reviewer at OmniHealth. Use case: Error Cause Explainer (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer remittance channel. Mark anything you are unsure of.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the AI Error Triage Reviewer at OmniHealth. Use case: Error Cause Explainer (AIU-OHS-02). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the AI Error Triage Reviewer at OmniHealth. Use case: Error Cause Explainer (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the AI Error Triage Reviewer at OmniHealth. Use case: Error Cause Explainer (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

## AIU-OHS-03 Bank Rejection Reader (Recommend)

Owner: Bank Connectivity Lead (OHS-R03). Reads bank rejection codes and explains them in plain words.

### PR-OHS-011 Explain

```
Role: you assist the Bank Connectivity Lead at OmniHealth. Use case: Bank Rejection Reader (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the Bank Connectivity Lead at OmniHealth. Use case: Bank Rejection Reader (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing to finance feed. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the Bank Connectivity Lead at OmniHealth. Use case: Bank Rejection Reader (AIU-OHS-03). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the Bank Connectivity Lead at OmniHealth. Use case: Bank Rejection Reader (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the Bank Connectivity Lead at OmniHealth. Use case: Bank Rejection Reader (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

## AIU-OHS-04 Mapping Suggestion Assistant (Draft)

Owner: AI Mapping Assistant Steward (OHS-A02). Suggests field mappings between formats for a developer to check.

### PR-OHS-016 Explain

```
Role: you assist the AI Mapping Assistant Steward at OmniHealth. Use case: Mapping Suggestion Assistant (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the AI Mapping Assistant Steward at OmniHealth. Use case: Mapping Suggestion Assistant (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier e-invoice channel. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the AI Mapping Assistant Steward at OmniHealth. Use case: Mapping Suggestion Assistant (AIU-OHS-04). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the AI Mapping Assistant Steward at OmniHealth. Use case: Mapping Suggestion Assistant (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the AI Mapping Assistant Steward at OmniHealth. Use case: Mapping Suggestion Assistant (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

## AIU-OHS-05 Replication Gap Finder (Monitor)

Owner: Master Data Governance Lead (OHS-R06). Finds master data records that differ between systems.

### PR-OHS-021 Explain

```
Role: you assist the Master Data Governance Lead at OmniHealth. Use case: Replication Gap Finder (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the Master Data Governance Lead at OmniHealth. Use case: Replication Gap Finder (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer remittance channel. Mark anything you are unsure of.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the Master Data Governance Lead at OmniHealth. Use case: Replication Gap Finder (AIU-OHS-05). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the Master Data Governance Lead at OmniHealth. Use case: Replication Gap Finder (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the Master Data Governance Lead at OmniHealth. Use case: Replication Gap Finder (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

## AIU-OHS-06 Certificate Expiry Watcher (Monitor)

Owner: Information Security Lead (OHS-R10). Warns before certificates and keys expire.

### PR-OHS-026 Explain

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Certificate Expiry Watcher (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Certificate Expiry Watcher (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing to finance feed. Mark anything you are unsure of.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Certificate Expiry Watcher (AIU-OHS-06). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Certificate Expiry Watcher (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Certificate Expiry Watcher (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OHS-07 Volume Anomaly Detector (Monitor)

Owner: AI Integration Monitoring Owner (OHS-A01). Flags unusual message volumes or timing that may signal a problem.

### PR-OHS-031 Explain

```
Role: you assist the AI Integration Monitoring Owner at OmniHealth. Use case: Volume Anomaly Detector (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the AI Integration Monitoring Owner at OmniHealth. Use case: Volume Anomaly Detector (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier e-invoice channel. Mark anything you are unsure of.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the AI Integration Monitoring Owner at OmniHealth. Use case: Volume Anomaly Detector (AIU-OHS-07). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the AI Integration Monitoring Owner at OmniHealth. Use case: Volume Anomaly Detector (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the AI Integration Monitoring Owner at OmniHealth. Use case: Volume Anomaly Detector (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

## AIU-OHS-08 Partner Document Checker (Monitor)

Owner: E-Invoicing Lead (OHS-R05). Checks partner documents against formats and business rules.

### PR-OHS-036 Explain

```
Role: you assist the E-Invoicing Lead at OmniHealth. Use case: Partner Document Checker (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the E-Invoicing Lead at OmniHealth. Use case: Partner Document Checker (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer remittance channel. Mark anything you are unsure of.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the E-Invoicing Lead at OmniHealth. Use case: Partner Document Checker (AIU-OHS-08). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the E-Invoicing Lead at OmniHealth. Use case: Partner Document Checker (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the E-Invoicing Lead at OmniHealth. Use case: Partner Document Checker (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

## AIU-OHS-09 API Usage Analyst (Recommend)

Owner: API Product Owner (OHS-R07). Reports API use and suggests which old versions can be retired.

### PR-OHS-041 Explain

```
Role: you assist the API Product Owner at OmniHealth. Use case: API Usage Analyst (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the API Product Owner at OmniHealth. Use case: API Usage Analyst (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing to finance feed. Mark anything you are unsure of.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the API Product Owner at OmniHealth. Use case: API Usage Analyst (AIU-OHS-09). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the API Product Owner at OmniHealth. Use case: API Usage Analyst (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the API Product Owner at OmniHealth. Use case: API Usage Analyst (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

## AIU-OHS-10 Intercompany Difference Router (Recommend)

Owner: Intercompany Process Owner (OHS-R04). Groups intercompany differences by cause and routes them to owners.

### PR-OHS-046 Explain

```
Role: you assist the Intercompany Process Owner at OmniHealth. Use case: Intercompany Difference Router (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Intercompany Process Owner at OmniHealth. Use case: Intercompany Difference Router (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier e-invoice channel. Mark anything you are unsure of.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Intercompany Process Owner at OmniHealth. Use case: Intercompany Difference Router (AIU-OHS-10). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Intercompany Process Owner at OmniHealth. Use case: Intercompany Difference Router (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Intercompany Process Owner at OmniHealth. Use case: Intercompany Difference Router (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

## AIU-OHS-11 Integration Measures Narrator (Draft)

Owner: Head of Finance Systems (OHS-R01). Drafts a reading of errors, recovery and straight-through rates, labelling scenario and measured figures.

### PR-OHS-051 Explain

```
Role: you assist the Head of Finance Systems at OmniHealth. Use case: Integration Measures Narrator (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Head of Finance Systems at OmniHealth. Use case: Integration Measures Narrator (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer remittance channel. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Head of Finance Systems at OmniHealth. Use case: Integration Measures Narrator (AIU-OHS-11). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Head of Finance Systems at OmniHealth. Use case: Integration Measures Narrator (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Head of Finance Systems at OmniHealth. Use case: Integration Measures Narrator (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

## AIU-OHS-12 Partner Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether checks and rejections hit some partners more than the data supports.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Partner Fairness Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Partner Fairness Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing to finance feed. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Partner Fairness Auditor (AIU-OHS-12). Check the draft below against patient data privacy rules, payer exchange standards and e-invoicing mandates. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Partner Fairness Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Partner Fairness Auditor (AIU-OHS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
