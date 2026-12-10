# OmniDaily AI prompt library (FI12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Interface Error Watcher (Monitor)

Owner: Integration Support Analyst (ODG-R08). Watches all finance interfaces and alerts owners to failures.

### PR-ODG-001 Explain

```
Role: you assist the Integration Support Analyst at OmniDaily. Use case: Interface Error Watcher (AIU-ODG-01). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Integration Support Analyst at OmniDaily. Use case: Interface Error Watcher (AIU-ODG-01). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the logistics cost interface. Mark anything you are unsure of.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Integration Support Analyst at OmniDaily. Use case: Interface Error Watcher (AIU-ODG-01). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Integration Support Analyst at OmniDaily. Use case: Interface Error Watcher (AIU-ODG-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Integration Support Analyst at OmniDaily. Use case: Interface Error Watcher (AIU-ODG-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

## AIU-ODG-02 Error Cause Explainer (Recommend)

Owner: AI Error Triage Reviewer (ODG-A03). Reads error logs and suggests the likely cause and fix.

### PR-ODG-006 Explain

```
Role: you assist the AI Error Triage Reviewer at OmniDaily. Use case: Error Cause Explainer (AIU-ODG-02). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the AI Error Triage Reviewer at OmniDaily. Use case: Error Cause Explainer (AIU-ODG-02). Using only the approved inputs below, draft the output for home and personal care entities for the trade promotion feed. Mark anything you are unsure of.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the AI Error Triage Reviewer at OmniDaily. Use case: Error Cause Explainer (AIU-ODG-02). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the AI Error Triage Reviewer at OmniDaily. Use case: Error Cause Explainer (AIU-ODG-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the AI Error Triage Reviewer at OmniDaily. Use case: Error Cause Explainer (AIU-ODG-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

## AIU-ODG-03 Bank Rejection Reader (Recommend)

Owner: Bank Connectivity Lead (ODG-R03). Reads bank rejection codes and explains them in plain words.

### PR-ODG-011 Explain

```
Role: you assist the Bank Connectivity Lead at OmniDaily. Use case: Bank Rejection Reader (AIU-ODG-03). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Bank Connectivity Lead at OmniDaily. Use case: Bank Rejection Reader (AIU-ODG-03). Using only the approved inputs below, draft the output for food and beverage plants for the retailer EDI channel. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Bank Connectivity Lead at OmniDaily. Use case: Bank Rejection Reader (AIU-ODG-03). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Bank Connectivity Lead at OmniDaily. Use case: Bank Rejection Reader (AIU-ODG-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Bank Connectivity Lead at OmniDaily. Use case: Bank Rejection Reader (AIU-ODG-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

## AIU-ODG-04 Mapping Suggestion Assistant (Draft)

Owner: AI Mapping Assistant Steward (ODG-A02). Suggests field mappings between formats for a developer to check.

### PR-ODG-016 Explain

```
Role: you assist the AI Mapping Assistant Steward at OmniDaily. Use case: Mapping Suggestion Assistant (AIU-ODG-04). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the AI Mapping Assistant Steward at OmniDaily. Use case: Mapping Suggestion Assistant (AIU-ODG-04). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the logistics cost interface. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the AI Mapping Assistant Steward at OmniDaily. Use case: Mapping Suggestion Assistant (AIU-ODG-04). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the AI Mapping Assistant Steward at OmniDaily. Use case: Mapping Suggestion Assistant (AIU-ODG-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the AI Mapping Assistant Steward at OmniDaily. Use case: Mapping Suggestion Assistant (AIU-ODG-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

## AIU-ODG-05 Replication Gap Finder (Monitor)

Owner: Master Data Governance Lead (ODG-R06). Finds master data records that differ between systems.

### PR-ODG-021 Explain

```
Role: you assist the Master Data Governance Lead at OmniDaily. Use case: Replication Gap Finder (AIU-ODG-05). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the Master Data Governance Lead at OmniDaily. Use case: Replication Gap Finder (AIU-ODG-05). Using only the approved inputs below, draft the output for home and personal care entities for the trade promotion feed. Mark anything you are unsure of.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the Master Data Governance Lead at OmniDaily. Use case: Replication Gap Finder (AIU-ODG-05). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the Master Data Governance Lead at OmniDaily. Use case: Replication Gap Finder (AIU-ODG-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the Master Data Governance Lead at OmniDaily. Use case: Replication Gap Finder (AIU-ODG-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

## AIU-ODG-06 Certificate Expiry Watcher (Monitor)

Owner: Information Security Lead (ODG-R10). Warns before certificates and keys expire.

### PR-ODG-026 Explain

```
Role: you assist the Information Security Lead at OmniDaily. Use case: Certificate Expiry Watcher (AIU-ODG-06). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Information Security Lead at OmniDaily. Use case: Certificate Expiry Watcher (AIU-ODG-06). Using only the approved inputs below, draft the output for food and beverage plants for the retailer EDI channel. Mark anything you are unsure of.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Information Security Lead at OmniDaily. Use case: Certificate Expiry Watcher (AIU-ODG-06). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Information Security Lead at OmniDaily. Use case: Certificate Expiry Watcher (AIU-ODG-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Information Security Lead at OmniDaily. Use case: Certificate Expiry Watcher (AIU-ODG-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

## AIU-ODG-07 Volume Anomaly Detector (Monitor)

Owner: AI Integration Monitoring Owner (ODG-A01). Flags unusual message volumes or timing that may signal a problem.

### PR-ODG-031 Explain

```
Role: you assist the AI Integration Monitoring Owner at OmniDaily. Use case: Volume Anomaly Detector (AIU-ODG-07). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the AI Integration Monitoring Owner at OmniDaily. Use case: Volume Anomaly Detector (AIU-ODG-07). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the logistics cost interface. Mark anything you are unsure of.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the AI Integration Monitoring Owner at OmniDaily. Use case: Volume Anomaly Detector (AIU-ODG-07). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the AI Integration Monitoring Owner at OmniDaily. Use case: Volume Anomaly Detector (AIU-ODG-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the AI Integration Monitoring Owner at OmniDaily. Use case: Volume Anomaly Detector (AIU-ODG-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

## AIU-ODG-08 Partner Document Checker (Monitor)

Owner: E-Invoicing Lead (ODG-R05). Checks partner documents against formats and business rules.

### PR-ODG-036 Explain

```
Role: you assist the E-Invoicing Lead at OmniDaily. Use case: Partner Document Checker (AIU-ODG-08). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the E-Invoicing Lead at OmniDaily. Use case: Partner Document Checker (AIU-ODG-08). Using only the approved inputs below, draft the output for home and personal care entities for the trade promotion feed. Mark anything you are unsure of.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the E-Invoicing Lead at OmniDaily. Use case: Partner Document Checker (AIU-ODG-08). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the E-Invoicing Lead at OmniDaily. Use case: Partner Document Checker (AIU-ODG-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the E-Invoicing Lead at OmniDaily. Use case: Partner Document Checker (AIU-ODG-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

## AIU-ODG-09 API Usage Analyst (Recommend)

Owner: API Product Owner (ODG-R07). Reports API use and suggests which old versions can be retired.

### PR-ODG-041 Explain

```
Role: you assist the API Product Owner at OmniDaily. Use case: API Usage Analyst (AIU-ODG-09). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the API Product Owner at OmniDaily. Use case: API Usage Analyst (AIU-ODG-09). Using only the approved inputs below, draft the output for food and beverage plants for the retailer EDI channel. Mark anything you are unsure of.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the API Product Owner at OmniDaily. Use case: API Usage Analyst (AIU-ODG-09). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the API Product Owner at OmniDaily. Use case: API Usage Analyst (AIU-ODG-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the API Product Owner at OmniDaily. Use case: API Usage Analyst (AIU-ODG-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

## AIU-ODG-10 Intercompany Difference Router (Recommend)

Owner: Intercompany Process Owner (ODG-R04). Groups intercompany differences by cause and routes them to owners.

### PR-ODG-046 Explain

```
Role: you assist the Intercompany Process Owner at OmniDaily. Use case: Intercompany Difference Router (AIU-ODG-10). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Intercompany Process Owner at OmniDaily. Use case: Intercompany Difference Router (AIU-ODG-10). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the logistics cost interface. Mark anything you are unsure of.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Intercompany Process Owner at OmniDaily. Use case: Intercompany Difference Router (AIU-ODG-10). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Intercompany Process Owner at OmniDaily. Use case: Intercompany Difference Router (AIU-ODG-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Intercompany Process Owner at OmniDaily. Use case: Intercompany Difference Router (AIU-ODG-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

## AIU-ODG-11 Integration Measures Narrator (Draft)

Owner: Head of Finance Systems (ODG-R01). Drafts a reading of errors, recovery and straight-through rates, labelling scenario and measured figures.

### PR-ODG-051 Explain

```
Role: you assist the Head of Finance Systems at OmniDaily. Use case: Integration Measures Narrator (AIU-ODG-11). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Head of Finance Systems at OmniDaily. Use case: Integration Measures Narrator (AIU-ODG-11). Using only the approved inputs below, draft the output for home and personal care entities for the trade promotion feed. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Head of Finance Systems at OmniDaily. Use case: Integration Measures Narrator (AIU-ODG-11). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Head of Finance Systems at OmniDaily. Use case: Integration Measures Narrator (AIU-ODG-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Head of Finance Systems at OmniDaily. Use case: Integration Measures Narrator (AIU-ODG-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

## AIU-ODG-12 Partner Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether checks and rejections hit some partners more than the data supports.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Partner Fairness Auditor (AIU-ODG-12). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Partner Fairness Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for food and beverage plants for the retailer EDI channel. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Partner Fairness Auditor (AIU-ODG-12). Check the draft below against retailer EDI terms, trade spend rules and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Partner Fairness Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Partner Fairness Auditor (AIU-ODG-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
