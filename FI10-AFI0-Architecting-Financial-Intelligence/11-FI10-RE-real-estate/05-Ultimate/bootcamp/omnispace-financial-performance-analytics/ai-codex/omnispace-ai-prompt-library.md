# OmniSpace AI prompt library (FI10)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Reconciliation Break Watcher (Monitor)

Owner: Data Quality Analyst (OSP-R05). Compares dashboard figures with the ledger after each refresh and flags breaks.

### PR-OSP-001 Explain

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Reconciliation Break Watcher (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Reconciliation Break Watcher (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the covenant scorecard. Mark anything you are unsure of.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Reconciliation Break Watcher (AIU-OSP-01). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Reconciliation Break Watcher (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Reconciliation Break Watcher (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OSP-02 Stale Data Watcher (Monitor)

Owner: Data Integration Lead (OSP-R10). Flags sources that missed their refresh.

### PR-OSP-006 Explain

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Stale Data Watcher (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Stale Data Watcher (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the occupancy and rent view. Mark anything you are unsure of.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Stale Data Watcher (AIU-OSP-02). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Stale Data Watcher (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Stale Data Watcher (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OSP-03 KPI Definition Checker (Monitor)

Owner: KPI Owner (OSP-R02). Finds reports that calculate a KPI differently from the catalogue.

### PR-OSP-011 Explain

```
Role: you assist the KPI Owner at OmniSpace. Use case: KPI Definition Checker (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the KPI Owner at OmniSpace. Use case: KPI Definition Checker (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the portfolio performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the KPI Owner at OmniSpace. Use case: KPI Definition Checker (AIU-OSP-03). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the KPI Owner at OmniSpace. Use case: KPI Definition Checker (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the KPI Owner at OmniSpace. Use case: KPI Definition Checker (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

## AIU-OSP-04 Insight Narrator (Draft)

Owner: AI Insight Narrative Owner (OSP-A01). Drafts a short explanation of what changed and the main drivers.

### PR-OSP-016 Explain

```
Role: you assist the AI Insight Narrative Owner at OmniSpace. Use case: Insight Narrator (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the AI Insight Narrative Owner at OmniSpace. Use case: Insight Narrator (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the covenant scorecard. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the AI Insight Narrative Owner at OmniSpace. Use case: Insight Narrator (AIU-OSP-04). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the AI Insight Narrative Owner at OmniSpace. Use case: Insight Narrator (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the AI Insight Narrative Owner at OmniSpace. Use case: Insight Narrator (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

## AIU-OSP-05 Ask Finance Assistant (Draft)

Owner: AI Question Answering Reviewer (OSP-A03). Answers plain questions from certified models and shows the source and filters used.

### PR-OSP-021 Explain

```
Role: you assist the AI Question Answering Reviewer at OmniSpace. Use case: Ask Finance Assistant (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Question Answering Reviewer at OmniSpace. Use case: Ask Finance Assistant (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the occupancy and rent view. Mark anything you are unsure of.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Question Answering Reviewer at OmniSpace. Use case: Ask Finance Assistant (AIU-OSP-05). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Question Answering Reviewer at OmniSpace. Use case: Ask Finance Assistant (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Question Answering Reviewer at OmniSpace. Use case: Ask Finance Assistant (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

## AIU-OSP-06 Threshold Alert Advisor (Recommend)

Owner: Head of Finance Analytics (OSP-R01). Suggests alert thresholds from history and removes noisy alerts.

### PR-OSP-026 Explain

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Threshold Alert Advisor (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Threshold Alert Advisor (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the portfolio performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Threshold Alert Advisor (AIU-OSP-06). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Threshold Alert Advisor (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Threshold Alert Advisor (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OSP-07 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Steward (OSP-A02). Produces forecasts with confidence ranges, labelled as forecasts.

### PR-OSP-031 Explain

```
Role: you assist the AI Forecast Model Steward at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the AI Forecast Model Steward at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the covenant scorecard. Mark anything you are unsure of.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the AI Forecast Model Steward at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-07). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the AI Forecast Model Steward at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the AI Forecast Model Steward at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

## AIU-OSP-08 Unused Report Finder (Recommend)

Owner: Self-Service Champion (OSP-R08). Lists reports with no views for an agreed period.

### PR-OSP-036 Explain

```
Role: you assist the Self-Service Champion at OmniSpace. Use case: Unused Report Finder (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Self-Service Champion at OmniSpace. Use case: Unused Report Finder (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the occupancy and rent view. Mark anything you are unsure of.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Self-Service Champion at OmniSpace. Use case: Unused Report Finder (AIU-OSP-08). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Self-Service Champion at OmniSpace. Use case: Unused Report Finder (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Self-Service Champion at OmniSpace. Use case: Unused Report Finder (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

## AIU-OSP-09 Sensitive Data Checker (Monitor)

Owner: Data Privacy Lead (OSP-R11). Flags personal or sensitive fields shown without masking.

### PR-OSP-041 Explain

```
Role: you assist the Data Privacy Lead at OmniSpace. Use case: Sensitive Data Checker (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Data Privacy Lead at OmniSpace. Use case: Sensitive Data Checker (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the portfolio performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Data Privacy Lead at OmniSpace. Use case: Sensitive Data Checker (AIU-OSP-09). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Data Privacy Lead at OmniSpace. Use case: Sensitive Data Checker (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Data Privacy Lead at OmniSpace. Use case: Sensitive Data Checker (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

## AIU-OSP-10 Board Pack Assembler (Draft)

Owner: Chief Financial Officer (OSP-R12). Assembles the board pack draft from certified models.

### PR-OSP-046 Explain

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: Board Pack Assembler (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: Board Pack Assembler (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the covenant scorecard. Mark anything you are unsure of.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: Board Pack Assembler (AIU-OSP-10). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: Board Pack Assembler (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: Board Pack Assembler (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OSP-11 Analytics Measures Narrator (Draft)

Owner: Head of Finance Analytics (OSP-R01). Drafts a reading of use, freshness and breaks, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Analytics Measures Narrator (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Analytics Measures Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the occupancy and rent view. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Analytics Measures Narrator (AIU-OSP-11). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Analytics Measures Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Head of Finance Analytics at OmniSpace. Use case: Analytics Measures Narrator (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OSP-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether alerts and narratives single out some units more than the data supports.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the portfolio performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Check the draft below against group KPI policy, valuation reporting rules and loan covenant reporting. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
