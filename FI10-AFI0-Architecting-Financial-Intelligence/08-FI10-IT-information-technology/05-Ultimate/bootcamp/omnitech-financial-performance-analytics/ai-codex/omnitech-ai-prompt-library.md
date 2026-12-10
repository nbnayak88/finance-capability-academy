# OmniTech AI prompt library (FI10)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OTS-01 Reconciliation Break Watcher (Monitor)

Owner: Data Quality Analyst (OTS-R05). Compares dashboard figures with the ledger after each refresh and flags breaks.

### PR-OTS-001 Explain

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Reconciliation Break Watcher (AIU-OTS-01). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-002 Draft

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Reconciliation Break Watcher (AIU-OTS-01). Using only the approved inputs below, draft the output for hardware and partner resale entities for the cloud cost scorecard. Mark anything you are unsure of.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-003 Check

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Reconciliation Break Watcher (AIU-OTS-01). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-004 Explain a result

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Reconciliation Break Watcher (AIU-OTS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-005 Escalate

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Reconciliation Break Watcher (AIU-OTS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OTS-02 Stale Data Watcher (Monitor)

Owner: Data Integration Lead (OTS-R10). Flags sources that missed their refresh.

### PR-OTS-006 Explain

```
Role: you assist the Data Integration Lead at OmniTech. Use case: Stale Data Watcher (AIU-OTS-02). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OTS-007 Draft

```
Role: you assist the Data Integration Lead at OmniTech. Use case: Stale Data Watcher (AIU-OTS-02). Using only the approved inputs below, draft the output for managed services entities for the customer health view. Mark anything you are unsure of.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OTS-008 Check

```
Role: you assist the Data Integration Lead at OmniTech. Use case: Stale Data Watcher (AIU-OTS-02). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OTS-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniTech. Use case: Stale Data Watcher (AIU-OTS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OTS-010 Escalate

```
Role: you assist the Data Integration Lead at OmniTech. Use case: Stale Data Watcher (AIU-OTS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OTS-03 KPI Definition Checker (Monitor)

Owner: KPI Owner (OTS-R02). Finds reports that calculate a KPI differently from the catalogue.

### PR-OTS-011 Explain

```
Role: you assist the KPI Owner at OmniTech. Use case: KPI Definition Checker (AIU-OTS-03). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OTS-012 Draft

```
Role: you assist the KPI Owner at OmniTech. Use case: KPI Definition Checker (AIU-OTS-03). Using only the approved inputs below, draft the output for software subscription entities for the recurring revenue dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OTS-013 Check

```
Role: you assist the KPI Owner at OmniTech. Use case: KPI Definition Checker (AIU-OTS-03). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OTS-014 Explain a result

```
Role: you assist the KPI Owner at OmniTech. Use case: KPI Definition Checker (AIU-OTS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OTS-015 Escalate

```
Role: you assist the KPI Owner at OmniTech. Use case: KPI Definition Checker (AIU-OTS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

## AIU-OTS-04 Insight Narrator (Draft)

Owner: AI Insight Narrative Owner (OTS-A01). Drafts a short explanation of what changed and the main drivers.

### PR-OTS-016 Explain

```
Role: you assist the AI Insight Narrative Owner at OmniTech. Use case: Insight Narrator (AIU-OTS-04). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OTS-017 Draft

```
Role: you assist the AI Insight Narrative Owner at OmniTech. Use case: Insight Narrator (AIU-OTS-04). Using only the approved inputs below, draft the output for hardware and partner resale entities for the cloud cost scorecard. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OTS-018 Check

```
Role: you assist the AI Insight Narrative Owner at OmniTech. Use case: Insight Narrator (AIU-OTS-04). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OTS-019 Explain a result

```
Role: you assist the AI Insight Narrative Owner at OmniTech. Use case: Insight Narrator (AIU-OTS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OTS-020 Escalate

```
Role: you assist the AI Insight Narrative Owner at OmniTech. Use case: Insight Narrator (AIU-OTS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

## AIU-OTS-05 Ask Finance Assistant (Draft)

Owner: AI Question Answering Reviewer (OTS-A03). Answers plain questions from certified models and shows the source and filters used.

### PR-OTS-021 Explain

```
Role: you assist the AI Question Answering Reviewer at OmniTech. Use case: Ask Finance Assistant (AIU-OTS-05). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OTS-022 Draft

```
Role: you assist the AI Question Answering Reviewer at OmniTech. Use case: Ask Finance Assistant (AIU-OTS-05). Using only the approved inputs below, draft the output for managed services entities for the customer health view. Mark anything you are unsure of.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OTS-023 Check

```
Role: you assist the AI Question Answering Reviewer at OmniTech. Use case: Ask Finance Assistant (AIU-OTS-05). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OTS-024 Explain a result

```
Role: you assist the AI Question Answering Reviewer at OmniTech. Use case: Ask Finance Assistant (AIU-OTS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OTS-025 Escalate

```
Role: you assist the AI Question Answering Reviewer at OmniTech. Use case: Ask Finance Assistant (AIU-OTS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

## AIU-OTS-06 Threshold Alert Advisor (Recommend)

Owner: Head of Finance Analytics (OTS-R01). Suggests alert thresholds from history and removes noisy alerts.

### PR-OTS-026 Explain

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Threshold Alert Advisor (AIU-OTS-06). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-027 Draft

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Threshold Alert Advisor (AIU-OTS-06). Using only the approved inputs below, draft the output for software subscription entities for the recurring revenue dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-028 Check

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Threshold Alert Advisor (AIU-OTS-06). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-029 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Threshold Alert Advisor (AIU-OTS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-030 Escalate

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Threshold Alert Advisor (AIU-OTS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OTS-07 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Steward (OTS-A02). Produces forecasts with confidence ranges, labelled as forecasts.

### PR-OTS-031 Explain

```
Role: you assist the AI Forecast Model Steward at OmniTech. Use case: Predictive Forecast Assistant (AIU-OTS-07). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OTS-032 Draft

```
Role: you assist the AI Forecast Model Steward at OmniTech. Use case: Predictive Forecast Assistant (AIU-OTS-07). Using only the approved inputs below, draft the output for hardware and partner resale entities for the cloud cost scorecard. Mark anything you are unsure of.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OTS-033 Check

```
Role: you assist the AI Forecast Model Steward at OmniTech. Use case: Predictive Forecast Assistant (AIU-OTS-07). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OTS-034 Explain a result

```
Role: you assist the AI Forecast Model Steward at OmniTech. Use case: Predictive Forecast Assistant (AIU-OTS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OTS-035 Escalate

```
Role: you assist the AI Forecast Model Steward at OmniTech. Use case: Predictive Forecast Assistant (AIU-OTS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

## AIU-OTS-08 Unused Report Finder (Recommend)

Owner: Self-Service Champion (OTS-R08). Lists reports with no views for an agreed period.

### PR-OTS-036 Explain

```
Role: you assist the Self-Service Champion at OmniTech. Use case: Unused Report Finder (AIU-OTS-08). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OTS-037 Draft

```
Role: you assist the Self-Service Champion at OmniTech. Use case: Unused Report Finder (AIU-OTS-08). Using only the approved inputs below, draft the output for managed services entities for the customer health view. Mark anything you are unsure of.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OTS-038 Check

```
Role: you assist the Self-Service Champion at OmniTech. Use case: Unused Report Finder (AIU-OTS-08). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OTS-039 Explain a result

```
Role: you assist the Self-Service Champion at OmniTech. Use case: Unused Report Finder (AIU-OTS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OTS-040 Escalate

```
Role: you assist the Self-Service Champion at OmniTech. Use case: Unused Report Finder (AIU-OTS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

## AIU-OTS-09 Sensitive Data Checker (Monitor)

Owner: Data Privacy Lead (OTS-R11). Flags personal or sensitive fields shown without masking.

### PR-OTS-041 Explain

```
Role: you assist the Data Privacy Lead at OmniTech. Use case: Sensitive Data Checker (AIU-OTS-09). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OTS-042 Draft

```
Role: you assist the Data Privacy Lead at OmniTech. Use case: Sensitive Data Checker (AIU-OTS-09). Using only the approved inputs below, draft the output for software subscription entities for the recurring revenue dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OTS-043 Check

```
Role: you assist the Data Privacy Lead at OmniTech. Use case: Sensitive Data Checker (AIU-OTS-09). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OTS-044 Explain a result

```
Role: you assist the Data Privacy Lead at OmniTech. Use case: Sensitive Data Checker (AIU-OTS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OTS-045 Escalate

```
Role: you assist the Data Privacy Lead at OmniTech. Use case: Sensitive Data Checker (AIU-OTS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

## AIU-OTS-10 Board Pack Assembler (Draft)

Owner: Chief Financial Officer (OTS-R12). Assembles the board pack draft from certified models.

### PR-OTS-046 Explain

```
Role: you assist the Chief Financial Officer at OmniTech. Use case: Board Pack Assembler (AIU-OTS-10). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OTS-047 Draft

```
Role: you assist the Chief Financial Officer at OmniTech. Use case: Board Pack Assembler (AIU-OTS-10). Using only the approved inputs below, draft the output for hardware and partner resale entities for the cloud cost scorecard. Mark anything you are unsure of.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OTS-048 Check

```
Role: you assist the Chief Financial Officer at OmniTech. Use case: Board Pack Assembler (AIU-OTS-10). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OTS-049 Explain a result

```
Role: you assist the Chief Financial Officer at OmniTech. Use case: Board Pack Assembler (AIU-OTS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OTS-050 Escalate

```
Role: you assist the Chief Financial Officer at OmniTech. Use case: Board Pack Assembler (AIU-OTS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OTS-11 Analytics Measures Narrator (Draft)

Owner: Head of Finance Analytics (OTS-R01). Drafts a reading of use, freshness and breaks, labelling scenario and measured figures.

### PR-OTS-051 Explain

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Analytics Measures Narrator (AIU-OTS-11). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-052 Draft

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Analytics Measures Narrator (AIU-OTS-11). Using only the approved inputs below, draft the output for managed services entities for the customer health view. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-053 Check

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Analytics Measures Narrator (AIU-OTS-11). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-054 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Analytics Measures Narrator (AIU-OTS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OTS-055 Escalate

```
Role: you assist the Head of Finance Analytics at OmniTech. Use case: Analytics Measures Narrator (AIU-OTS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OTS-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OTS-A04). Checks whether alerts and narratives single out some units more than the data supports.

### PR-OTS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Unit Fairness Auditor (AIU-OTS-12). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Unit Fairness Auditor (AIU-OTS-12). Using only the approved inputs below, draft the output for software subscription entities for the recurring revenue dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Unit Fairness Auditor (AIU-OTS-12). Check the draft below against group KPI policy, recurring revenue definitions and revenue recognition rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Unit Fairness Auditor (AIU-OTS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Unit Fairness Auditor (AIU-OTS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
