# OmniGrid AI prompt library (FI10)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Reconciliation Break Watcher (Monitor)

Owner: Data Quality Analyst (OGU-R05). Compares dashboard figures with the ledger after each refresh and flags breaks.

### PR-OGU-001 Explain

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Reconciliation Break Watcher (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Reconciliation Break Watcher (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the customer and cash scorecard. Mark anything you are unsure of.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Reconciliation Break Watcher (AIU-OGU-01). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Reconciliation Break Watcher (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Reconciliation Break Watcher (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OGU-02 Stale Data Watcher (Monitor)

Owner: Data Integration Lead (OGU-R10). Flags sources that missed their refresh.

### PR-OGU-006 Explain

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Stale Data Watcher (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Stale Data Watcher (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment view. Mark anything you are unsure of.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Stale Data Watcher (AIU-OGU-02). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Stale Data Watcher (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Stale Data Watcher (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OGU-03 KPI Definition Checker (Monitor)

Owner: KPI Owner (OGU-R02). Finds reports that calculate a KPI differently from the catalogue.

### PR-OGU-011 Explain

```
Role: you assist the KPI Owner at OmniGrid. Use case: KPI Definition Checker (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the KPI Owner at OmniGrid. Use case: KPI Definition Checker (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the KPI Owner at OmniGrid. Use case: KPI Definition Checker (AIU-OGU-03). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the KPI Owner at OmniGrid. Use case: KPI Definition Checker (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the KPI Owner at OmniGrid. Use case: KPI Definition Checker (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

## AIU-OGU-04 Insight Narrator (Draft)

Owner: AI Insight Narrative Owner (OGU-A01). Drafts a short explanation of what changed and the main drivers.

### PR-OGU-016 Explain

```
Role: you assist the AI Insight Narrative Owner at OmniGrid. Use case: Insight Narrator (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the AI Insight Narrative Owner at OmniGrid. Use case: Insight Narrator (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the customer and cash scorecard. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the AI Insight Narrative Owner at OmniGrid. Use case: Insight Narrator (AIU-OGU-04). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the AI Insight Narrative Owner at OmniGrid. Use case: Insight Narrator (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the AI Insight Narrative Owner at OmniGrid. Use case: Insight Narrator (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

## AIU-OGU-05 Ask Finance Assistant (Draft)

Owner: AI Question Answering Reviewer (OGU-A03). Answers plain questions from certified models and shows the source and filters used.

### PR-OGU-021 Explain

```
Role: you assist the AI Question Answering Reviewer at OmniGrid. Use case: Ask Finance Assistant (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the AI Question Answering Reviewer at OmniGrid. Use case: Ask Finance Assistant (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment view. Mark anything you are unsure of.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the AI Question Answering Reviewer at OmniGrid. Use case: Ask Finance Assistant (AIU-OGU-05). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the AI Question Answering Reviewer at OmniGrid. Use case: Ask Finance Assistant (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the AI Question Answering Reviewer at OmniGrid. Use case: Ask Finance Assistant (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

## AIU-OGU-06 Threshold Alert Advisor (Recommend)

Owner: Head of Finance Analytics (OGU-R01). Suggests alert thresholds from history and removes noisy alerts.

### PR-OGU-026 Explain

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Threshold Alert Advisor (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Threshold Alert Advisor (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Threshold Alert Advisor (AIU-OGU-06). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Threshold Alert Advisor (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Threshold Alert Advisor (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OGU-07 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Steward (OGU-A02). Produces forecasts with confidence ranges, labelled as forecasts.

### PR-OGU-031 Explain

```
Role: you assist the AI Forecast Model Steward at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the AI Forecast Model Steward at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the customer and cash scorecard. Mark anything you are unsure of.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the AI Forecast Model Steward at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-07). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the AI Forecast Model Steward at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the AI Forecast Model Steward at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

## AIU-OGU-08 Unused Report Finder (Recommend)

Owner: Self-Service Champion (OGU-R08). Lists reports with no views for an agreed period.

### PR-OGU-036 Explain

```
Role: you assist the Self-Service Champion at OmniGrid. Use case: Unused Report Finder (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Self-Service Champion at OmniGrid. Use case: Unused Report Finder (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment view. Mark anything you are unsure of.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Self-Service Champion at OmniGrid. Use case: Unused Report Finder (AIU-OGU-08). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Self-Service Champion at OmniGrid. Use case: Unused Report Finder (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Self-Service Champion at OmniGrid. Use case: Unused Report Finder (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

## AIU-OGU-09 Sensitive Data Checker (Monitor)

Owner: Data Privacy Lead (OGU-R11). Flags personal or sensitive fields shown without masking.

### PR-OGU-041 Explain

```
Role: you assist the Data Privacy Lead at OmniGrid. Use case: Sensitive Data Checker (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Data Privacy Lead at OmniGrid. Use case: Sensitive Data Checker (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Data Privacy Lead at OmniGrid. Use case: Sensitive Data Checker (AIU-OGU-09). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Data Privacy Lead at OmniGrid. Use case: Sensitive Data Checker (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Data Privacy Lead at OmniGrid. Use case: Sensitive Data Checker (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

## AIU-OGU-10 Board Pack Assembler (Draft)

Owner: Chief Financial Officer (OGU-R12). Assembles the board pack draft from certified models.

### PR-OGU-046 Explain

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: Board Pack Assembler (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: Board Pack Assembler (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the customer and cash scorecard. Mark anything you are unsure of.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: Board Pack Assembler (AIU-OGU-10). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: Board Pack Assembler (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: Board Pack Assembler (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OGU-11 Analytics Measures Narrator (Draft)

Owner: Head of Finance Analytics (OGU-R01). Drafts a reading of use, freshness and breaks, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Analytics Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Analytics Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment view. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Analytics Measures Narrator (AIU-OGU-11). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Analytics Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Head of Finance Analytics at OmniGrid. Use case: Analytics Measures Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OGU-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether alerts and narratives single out some units more than the data supports.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Check the draft below against group KPI policy, regulatory reporting rules and ring-fencing rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
