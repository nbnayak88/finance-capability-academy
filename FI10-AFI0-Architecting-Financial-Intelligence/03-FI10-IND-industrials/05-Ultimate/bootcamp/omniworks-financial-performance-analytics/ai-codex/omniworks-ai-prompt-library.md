# OmniWorks AI prompt library (FI10)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Reconciliation Break Watcher (Monitor)

Owner: Data Quality Analyst (OW-R05). Compares dashboard figures with the ledger after each refresh and flags breaks.

### PR-OW-001 Explain

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Reconciliation Break Watcher (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Reconciliation Break Watcher (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee results view. Mark anything you are unsure of.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Reconciliation Break Watcher (AIU-OW-01). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Reconciliation Break Watcher (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Reconciliation Break Watcher (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OW-02 Stale Data Watcher (Monitor)

Owner: Data Integration Lead (OW-R10). Flags sources that missed their refresh.

### PR-OW-006 Explain

```
Role: you assist the Data Integration Lead at OmniWorks. Use case: Stale Data Watcher (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Data Integration Lead at OmniWorks. Use case: Stale Data Watcher (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project portfolio view. Mark anything you are unsure of.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Data Integration Lead at OmniWorks. Use case: Stale Data Watcher (AIU-OW-02). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniWorks. Use case: Stale Data Watcher (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Data Integration Lead at OmniWorks. Use case: Stale Data Watcher (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OW-03 KPI Definition Checker (Monitor)

Owner: KPI Owner (OW-R02). Finds reports that calculate a KPI differently from the catalogue.

### PR-OW-011 Explain

```
Role: you assist the KPI Owner at OmniWorks. Use case: KPI Definition Checker (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the KPI Owner at OmniWorks. Use case: KPI Definition Checker (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the order book and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the KPI Owner at OmniWorks. Use case: KPI Definition Checker (AIU-OW-03). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the KPI Owner at OmniWorks. Use case: KPI Definition Checker (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the KPI Owner at OmniWorks. Use case: KPI Definition Checker (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

## AIU-OW-04 Insight Narrator (Draft)

Owner: AI Insight Narrative Owner (OW-A01). Drafts a short explanation of what changed and the main drivers.

### PR-OW-016 Explain

```
Role: you assist the AI Insight Narrative Owner at OmniWorks. Use case: Insight Narrator (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the AI Insight Narrative Owner at OmniWorks. Use case: Insight Narrator (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee results view. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the AI Insight Narrative Owner at OmniWorks. Use case: Insight Narrator (AIU-OW-04). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the AI Insight Narrative Owner at OmniWorks. Use case: Insight Narrator (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the AI Insight Narrative Owner at OmniWorks. Use case: Insight Narrator (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

## AIU-OW-05 Ask Finance Assistant (Draft)

Owner: AI Question Answering Reviewer (OW-A03). Answers plain questions from certified models and shows the source and filters used.

### PR-OW-021 Explain

```
Role: you assist the AI Question Answering Reviewer at OmniWorks. Use case: Ask Finance Assistant (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the AI Question Answering Reviewer at OmniWorks. Use case: Ask Finance Assistant (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project portfolio view. Mark anything you are unsure of.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the AI Question Answering Reviewer at OmniWorks. Use case: Ask Finance Assistant (AIU-OW-05). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the AI Question Answering Reviewer at OmniWorks. Use case: Ask Finance Assistant (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the AI Question Answering Reviewer at OmniWorks. Use case: Ask Finance Assistant (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

## AIU-OW-06 Threshold Alert Advisor (Recommend)

Owner: Head of Finance Analytics (OW-R01). Suggests alert thresholds from history and removes noisy alerts.

### PR-OW-026 Explain

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Threshold Alert Advisor (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Threshold Alert Advisor (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the order book and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Threshold Alert Advisor (AIU-OW-06). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Threshold Alert Advisor (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Threshold Alert Advisor (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OW-07 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Steward (OW-A02). Produces forecasts with confidence ranges, labelled as forecasts.

### PR-OW-031 Explain

```
Role: you assist the AI Forecast Model Steward at OmniWorks. Use case: Predictive Forecast Assistant (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the AI Forecast Model Steward at OmniWorks. Use case: Predictive Forecast Assistant (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee results view. Mark anything you are unsure of.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the AI Forecast Model Steward at OmniWorks. Use case: Predictive Forecast Assistant (AIU-OW-07). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the AI Forecast Model Steward at OmniWorks. Use case: Predictive Forecast Assistant (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the AI Forecast Model Steward at OmniWorks. Use case: Predictive Forecast Assistant (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

## AIU-OW-08 Unused Report Finder (Recommend)

Owner: Self-Service Champion (OW-R08). Lists reports with no views for an agreed period.

### PR-OW-036 Explain

```
Role: you assist the Self-Service Champion at OmniWorks. Use case: Unused Report Finder (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Self-Service Champion at OmniWorks. Use case: Unused Report Finder (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project portfolio view. Mark anything you are unsure of.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Self-Service Champion at OmniWorks. Use case: Unused Report Finder (AIU-OW-08). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Self-Service Champion at OmniWorks. Use case: Unused Report Finder (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Self-Service Champion at OmniWorks. Use case: Unused Report Finder (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

## AIU-OW-09 Sensitive Data Checker (Monitor)

Owner: Data Privacy Lead (OW-R11). Flags personal or sensitive fields shown without masking.

### PR-OW-041 Explain

```
Role: you assist the Data Privacy Lead at OmniWorks. Use case: Sensitive Data Checker (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Data Privacy Lead at OmniWorks. Use case: Sensitive Data Checker (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the order book and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Data Privacy Lead at OmniWorks. Use case: Sensitive Data Checker (AIU-OW-09). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Data Privacy Lead at OmniWorks. Use case: Sensitive Data Checker (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Data Privacy Lead at OmniWorks. Use case: Sensitive Data Checker (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

## AIU-OW-10 Board Pack Assembler (Draft)

Owner: Chief Financial Officer (OW-R12). Assembles the board pack draft from certified models.

### PR-OW-046 Explain

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: Board Pack Assembler (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: Board Pack Assembler (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee results view. Mark anything you are unsure of.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: Board Pack Assembler (AIU-OW-10). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: Board Pack Assembler (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: Board Pack Assembler (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OW-11 Analytics Measures Narrator (Draft)

Owner: Head of Finance Analytics (OW-R01). Drafts a reading of use, freshness and breaks, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Analytics Measures Narrator (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Analytics Measures Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project portfolio view. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Analytics Measures Narrator (AIU-OW-11). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Analytics Measures Narrator (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Head of Finance Analytics at OmniWorks. Use case: Analytics Measures Narrator (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OW-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether alerts and narratives single out some units more than the data supports.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the order book and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Check the draft below against group KPI policy, project reporting rules and multi-currency reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
