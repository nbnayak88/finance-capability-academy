# OmniVerse AI prompt library (FI12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Interface Error Watcher (Monitor)

Owner: Integration Support Analyst (OVE-R08). Watches all finance interfaces and alerts owners to failures.

### PR-OVE-001 Explain

```
Role: you assist the Integration Support Analyst at OmniVerse. Use case: Interface Error Watcher (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Integration Support Analyst at OmniVerse. Use case: Interface Error Watcher (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the bank payment channel. Mark anything you are unsure of.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Integration Support Analyst at OmniVerse. Use case: Interface Error Watcher (AIU-OVE-01). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Integration Support Analyst at OmniVerse. Use case: Interface Error Watcher (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Integration Support Analyst at OmniVerse. Use case: Interface Error Watcher (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a message. Alerts only.

Human check: Integration Support Analyst reviews the output before any use.

## AIU-OVE-02 Error Cause Explainer (Recommend)

Owner: AI Error Triage Reviewer (OVE-A03). Reads error logs and suggests the likely cause and fix.

### PR-OVE-006 Explain

```
Role: you assist the AI Error Triage Reviewer at OmniVerse. Use case: Error Cause Explainer (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the AI Error Triage Reviewer at OmniVerse. Use case: Error Cause Explainer (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture billing feed. Mark anything you are unsure of.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the AI Error Triage Reviewer at OmniVerse. Use case: Error Cause Explainer (AIU-OVE-02). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the AI Error Triage Reviewer at OmniVerse. Use case: Error Cause Explainer (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the AI Error Triage Reviewer at OmniVerse. Use case: Error Cause Explainer (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a mapping. The analyst decides.

Human check: AI Error Triage Reviewer reviews the output before any use.

## AIU-OVE-03 Bank Rejection Reader (Recommend)

Owner: Bank Connectivity Lead (OVE-R03). Reads bank rejection codes and explains them in plain words.

### PR-OVE-011 Explain

```
Role: you assist the Bank Connectivity Lead at OmniVerse. Use case: Bank Rejection Reader (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Bank Connectivity Lead at OmniVerse. Use case: Bank Rejection Reader (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the trading-to-finance interface. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Bank Connectivity Lead at OmniVerse. Use case: Bank Rejection Reader (AIU-OVE-03). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Bank Connectivity Lead at OmniVerse. Use case: Bank Rejection Reader (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Bank Connectivity Lead at OmniVerse. Use case: Bank Rejection Reader (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead resends after approval.

Human check: Bank Connectivity Lead reviews the output before any use.

## AIU-OVE-04 Mapping Suggestion Assistant (Draft)

Owner: AI Mapping Assistant Steward (OVE-A02). Suggests field mappings between formats for a developer to check.

### PR-OVE-016 Explain

```
Role: you assist the AI Mapping Assistant Steward at OmniVerse. Use case: Mapping Suggestion Assistant (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the AI Mapping Assistant Steward at OmniVerse. Use case: Mapping Suggestion Assistant (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the bank payment channel. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the AI Mapping Assistant Steward at OmniVerse. Use case: Mapping Suggestion Assistant (AIU-OVE-04). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the AI Mapping Assistant Steward at OmniVerse. Use case: Mapping Suggestion Assistant (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the AI Mapping Assistant Steward at OmniVerse. Use case: Mapping Suggestion Assistant (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. A developer tests and approves.

Human check: AI Mapping Assistant Steward reviews the output before any use.

## AIU-OVE-05 Replication Gap Finder (Monitor)

Owner: Master Data Governance Lead (OVE-R06). Finds master data records that differ between systems.

### PR-OVE-021 Explain

```
Role: you assist the Master Data Governance Lead at OmniVerse. Use case: Replication Gap Finder (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the Master Data Governance Lead at OmniVerse. Use case: Replication Gap Finder (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture billing feed. Mark anything you are unsure of.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the Master Data Governance Lead at OmniVerse. Use case: Replication Gap Finder (AIU-OVE-05). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the Master Data Governance Lead at OmniVerse. Use case: Replication Gap Finder (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the Master Data Governance Lead at OmniVerse. Use case: Replication Gap Finder (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change master data. Reports only.

Human check: Master Data Governance Lead reviews the output before any use.

## AIU-OVE-06 Certificate Expiry Watcher (Monitor)

Owner: Information Security Lead (OVE-R10). Warns before certificates and keys expire.

### PR-OVE-026 Explain

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Certificate Expiry Watcher (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Certificate Expiry Watcher (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the trading-to-finance interface. Mark anything you are unsure of.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Certificate Expiry Watcher (AIU-OVE-06). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Certificate Expiry Watcher (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Certificate Expiry Watcher (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: renew a certificate. Alerts only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OVE-07 Volume Anomaly Detector (Monitor)

Owner: AI Integration Monitoring Owner (OVE-A01). Flags unusual message volumes or timing that may signal a problem.

### PR-OVE-031 Explain

```
Role: you assist the AI Integration Monitoring Owner at OmniVerse. Use case: Volume Anomaly Detector (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the AI Integration Monitoring Owner at OmniVerse. Use case: Volume Anomaly Detector (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the bank payment channel. Mark anything you are unsure of.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the AI Integration Monitoring Owner at OmniVerse. Use case: Volume Anomaly Detector (AIU-OVE-07). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the AI Integration Monitoring Owner at OmniVerse. Use case: Volume Anomaly Detector (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the AI Integration Monitoring Owner at OmniVerse. Use case: Volume Anomaly Detector (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop an interface. Alerts only.

Human check: AI Integration Monitoring Owner reviews the output before any use.

## AIU-OVE-08 Partner Document Checker (Monitor)

Owner: E-Invoicing Lead (OVE-R05). Checks partner documents against formats and business rules.

### PR-OVE-036 Explain

```
Role: you assist the E-Invoicing Lead at OmniVerse. Use case: Partner Document Checker (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the E-Invoicing Lead at OmniVerse. Use case: Partner Document Checker (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture billing feed. Mark anything you are unsure of.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the E-Invoicing Lead at OmniVerse. Use case: Partner Document Checker (AIU-OVE-08). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the E-Invoicing Lead at OmniVerse. Use case: Partner Document Checker (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the E-Invoicing Lead at OmniVerse. Use case: Partner Document Checker (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject a document. Reports only.

Human check: E-Invoicing Lead reviews the output before any use.

## AIU-OVE-09 API Usage Analyst (Recommend)

Owner: API Product Owner (OVE-R07). Reports API use and suggests which old versions can be retired.

### PR-OVE-041 Explain

```
Role: you assist the API Product Owner at OmniVerse. Use case: API Usage Analyst (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the API Product Owner at OmniVerse. Use case: API Usage Analyst (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the trading-to-finance interface. Mark anything you are unsure of.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the API Product Owner at OmniVerse. Use case: API Usage Analyst (AIU-OVE-09). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the API Product Owner at OmniVerse. Use case: API Usage Analyst (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the API Product Owner at OmniVerse. Use case: API Usage Analyst (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire an api. The owner decides.

Human check: API Product Owner reviews the output before any use.

## AIU-OVE-10 Intercompany Difference Router (Recommend)

Owner: Intercompany Process Owner (OVE-R04). Groups intercompany differences by cause and routes them to owners.

### PR-OVE-046 Explain

```
Role: you assist the Intercompany Process Owner at OmniVerse. Use case: Intercompany Difference Router (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Intercompany Process Owner at OmniVerse. Use case: Intercompany Difference Router (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the bank payment channel. Mark anything you are unsure of.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Intercompany Process Owner at OmniVerse. Use case: Intercompany Difference Router (AIU-OVE-10). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Intercompany Process Owner at OmniVerse. Use case: Intercompany Difference Router (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Intercompany Process Owner at OmniVerse. Use case: Intercompany Difference Router (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an adjustment. Owners decide.

Human check: Intercompany Process Owner reviews the output before any use.

## AIU-OVE-11 Integration Measures Narrator (Draft)

Owner: Head of Finance Systems (OVE-R01). Drafts a reading of errors, recovery and straight-through rates, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Head of Finance Systems at OmniVerse. Use case: Integration Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Head of Finance Systems at OmniVerse. Use case: Integration Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the joint-venture billing feed. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Head of Finance Systems at OmniVerse. Use case: Integration Measures Narrator (AIU-OVE-11). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Head of Finance Systems at OmniVerse. Use case: Integration Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Head of Finance Systems at OmniVerse. Use case: Integration Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Systems reviews the output before any use.

## AIU-OVE-12 Partner Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether checks and rejections hit some partners more than the data supports.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Partner Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Partner Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the trading-to-finance interface. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Partner Fairness Auditor (AIU-OVE-12). Check the draft below against trading control rules, joint-venture data exchange terms and payment security policy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Partner Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Partner Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
