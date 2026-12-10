# OmniCapital AI prompt library (FI12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Interface Error Watcher (Monitor)

Owner: Integration Support Analyst (OCF-R08). Watches all finance interfaces and alerts owners to failures.

### PR-OCF-001 Explain

```
Role: you assist the Integration Support Analyst at OmniCapital. Use case: Interface Error Watcher (AIU-OCF-01). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the Integration Support Analyst at OmniCapital. Use case: Interface Error Watcher (AIU-OCF-01). Using only the approved inputs below, draft the output for asset and wealth management entities for the regulatory reporting feed. Mark anything you are unsure of.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the Integration Support Analyst at OmniCapital. Use case: Interface Error Watcher (AIU-OCF-01). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the Integration Support Analyst at OmniCapital. Use case: Interface Error Watcher (AIU-OCF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the Integration Support Analyst at OmniCapital. Use case: Interface Error Watcher (AIU-OCF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

## AIU-OCF-02 Error Cause Explainer (Recommend)

Owner: AI Error Triage Reviewer (OCF-A03). Reads error logs and suggests the likely cause and fix.

### PR-OCF-006 Explain

```
Role: you assist the AI Error Triage Reviewer at OmniCapital. Use case: Error Cause Explainer (AIU-OCF-02). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the AI Error Triage Reviewer at OmniCapital. Use case: Error Cause Explainer (AIU-OCF-02). Using only the approved inputs below, draft the output for insurance entities for the payment system gateway. Mark anything you are unsure of.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the AI Error Triage Reviewer at OmniCapital. Use case: Error Cause Explainer (AIU-OCF-02). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the AI Error Triage Reviewer at OmniCapital. Use case: Error Cause Explainer (AIU-OCF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the AI Error Triage Reviewer at OmniCapital. Use case: Error Cause Explainer (AIU-OCF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

## AIU-OCF-03 Bank Rejection Reader (Recommend)

Owner: Bank Connectivity Lead (OCF-R03). Reads bank rejection codes and explains them in plain words.

### PR-OCF-011 Explain

```
Role: you assist the Bank Connectivity Lead at OmniCapital. Use case: Bank Rejection Reader (AIU-OCF-03). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the Bank Connectivity Lead at OmniCapital. Use case: Bank Rejection Reader (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking entities for the core banking to ledger feed. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the Bank Connectivity Lead at OmniCapital. Use case: Bank Rejection Reader (AIU-OCF-03). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the Bank Connectivity Lead at OmniCapital. Use case: Bank Rejection Reader (AIU-OCF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the Bank Connectivity Lead at OmniCapital. Use case: Bank Rejection Reader (AIU-OCF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

## AIU-OCF-04 Mapping Suggestion Assistant (Draft)

Owner: AI Mapping Assistant Steward (OCF-A02). Suggests field mappings between formats for a developer to check.

### PR-OCF-016 Explain

```
Role: you assist the AI Mapping Assistant Steward at OmniCapital. Use case: Mapping Suggestion Assistant (AIU-OCF-04). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the AI Mapping Assistant Steward at OmniCapital. Use case: Mapping Suggestion Assistant (AIU-OCF-04). Using only the approved inputs below, draft the output for asset and wealth management entities for the regulatory reporting feed. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the AI Mapping Assistant Steward at OmniCapital. Use case: Mapping Suggestion Assistant (AIU-OCF-04). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the AI Mapping Assistant Steward at OmniCapital. Use case: Mapping Suggestion Assistant (AIU-OCF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the AI Mapping Assistant Steward at OmniCapital. Use case: Mapping Suggestion Assistant (AIU-OCF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

## AIU-OCF-05 Replication Gap Finder (Monitor)

Owner: Master Data Governance Lead (OCF-R06). Finds master data records that differ between systems.

### PR-OCF-021 Explain

```
Role: you assist the Master Data Governance Lead at OmniCapital. Use case: Replication Gap Finder (AIU-OCF-05). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Master Data Governance Lead at OmniCapital. Use case: Replication Gap Finder (AIU-OCF-05). Using only the approved inputs below, draft the output for insurance entities for the payment system gateway. Mark anything you are unsure of.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Master Data Governance Lead at OmniCapital. Use case: Replication Gap Finder (AIU-OCF-05). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Master Data Governance Lead at OmniCapital. Use case: Replication Gap Finder (AIU-OCF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Master Data Governance Lead at OmniCapital. Use case: Replication Gap Finder (AIU-OCF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

## AIU-OCF-06 Certificate Expiry Watcher (Monitor)

Owner: Information Security Lead (OCF-R10). Warns before certificates and keys expire.

### PR-OCF-026 Explain

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Certificate Expiry Watcher (AIU-OCF-06). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Certificate Expiry Watcher (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking entities for the core banking to ledger feed. Mark anything you are unsure of.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Certificate Expiry Watcher (AIU-OCF-06). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Certificate Expiry Watcher (AIU-OCF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Certificate Expiry Watcher (AIU-OCF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OCF-07 Volume Anomaly Detector (Monitor)

Owner: AI Integration Monitoring Owner (OCF-A01). Flags unusual message volumes or timing that may signal a problem.

### PR-OCF-031 Explain

```
Role: you assist the AI Integration Monitoring Owner at OmniCapital. Use case: Volume Anomaly Detector (AIU-OCF-07). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the AI Integration Monitoring Owner at OmniCapital. Use case: Volume Anomaly Detector (AIU-OCF-07). Using only the approved inputs below, draft the output for asset and wealth management entities for the regulatory reporting feed. Mark anything you are unsure of.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the AI Integration Monitoring Owner at OmniCapital. Use case: Volume Anomaly Detector (AIU-OCF-07). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the AI Integration Monitoring Owner at OmniCapital. Use case: Volume Anomaly Detector (AIU-OCF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the AI Integration Monitoring Owner at OmniCapital. Use case: Volume Anomaly Detector (AIU-OCF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

## AIU-OCF-08 Partner Document Checker (Monitor)

Owner: E-Invoicing Lead (OCF-R05). Checks partner documents against formats and business rules.

### PR-OCF-036 Explain

```
Role: you assist the E-Invoicing Lead at OmniCapital. Use case: Partner Document Checker (AIU-OCF-08). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the E-Invoicing Lead at OmniCapital. Use case: Partner Document Checker (AIU-OCF-08). Using only the approved inputs below, draft the output for insurance entities for the payment system gateway. Mark anything you are unsure of.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the E-Invoicing Lead at OmniCapital. Use case: Partner Document Checker (AIU-OCF-08). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the E-Invoicing Lead at OmniCapital. Use case: Partner Document Checker (AIU-OCF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the E-Invoicing Lead at OmniCapital. Use case: Partner Document Checker (AIU-OCF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

## AIU-OCF-09 API Usage Analyst (Recommend)

Owner: API Product Owner (OCF-R07). Reports API use and suggests which old versions can be retired.

### PR-OCF-041 Explain

```
Role: you assist the API Product Owner at OmniCapital. Use case: API Usage Analyst (AIU-OCF-09). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the API Product Owner at OmniCapital. Use case: API Usage Analyst (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking entities for the core banking to ledger feed. Mark anything you are unsure of.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the API Product Owner at OmniCapital. Use case: API Usage Analyst (AIU-OCF-09). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the API Product Owner at OmniCapital. Use case: API Usage Analyst (AIU-OCF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the API Product Owner at OmniCapital. Use case: API Usage Analyst (AIU-OCF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

## AIU-OCF-10 Intercompany Difference Router (Recommend)

Owner: Intercompany Process Owner (OCF-R04). Groups intercompany differences by cause and routes them to owners.

### PR-OCF-046 Explain

```
Role: you assist the Intercompany Process Owner at OmniCapital. Use case: Intercompany Difference Router (AIU-OCF-10). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Intercompany Process Owner at OmniCapital. Use case: Intercompany Difference Router (AIU-OCF-10). Using only the approved inputs below, draft the output for asset and wealth management entities for the regulatory reporting feed. Mark anything you are unsure of.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Intercompany Process Owner at OmniCapital. Use case: Intercompany Difference Router (AIU-OCF-10). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Intercompany Process Owner at OmniCapital. Use case: Intercompany Difference Router (AIU-OCF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Intercompany Process Owner at OmniCapital. Use case: Intercompany Difference Router (AIU-OCF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

## AIU-OCF-11 Integration Measures Narrator (Draft)

Owner: Head of Finance Systems (OCF-R01). Drafts a reading of errors, recovery and straight-through rates, labelling scenario and measured figures.

### PR-OCF-051 Explain

```
Role: you assist the Head of Finance Systems at OmniCapital. Use case: Integration Measures Narrator (AIU-OCF-11). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Head of Finance Systems at OmniCapital. Use case: Integration Measures Narrator (AIU-OCF-11). Using only the approved inputs below, draft the output for insurance entities for the payment system gateway. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Head of Finance Systems at OmniCapital. Use case: Integration Measures Narrator (AIU-OCF-11). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Head of Finance Systems at OmniCapital. Use case: Integration Measures Narrator (AIU-OCF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Head of Finance Systems at OmniCapital. Use case: Integration Measures Narrator (AIU-OCF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

## AIU-OCF-12 Partner Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A04). Checks whether checks and rejections hit some partners more than the data supports.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Partner Fairness Auditor (AIU-OCF-12). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Partner Fairness Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking entities for the core banking to ledger feed. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Partner Fairness Auditor (AIU-OCF-12). Check the draft below against banking regulation, payment system rules and data security policy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Partner Fairness Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Partner Fairness Auditor (AIU-OCF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
