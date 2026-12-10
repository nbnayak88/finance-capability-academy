# OmniConnect AI prompt library (FI10)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Reconciliation Break Watcher (Monitor)

Owner: Data Quality Analyst (OCN-R05). Compares dashboard figures with the ledger after each refresh and flags breaks.

### PR-OCN-001 Explain

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Reconciliation Break Watcher (AIU-OCN-01). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Reconciliation Break Watcher (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity entities for the network investment scorecard. Mark anything you are unsure of.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Reconciliation Break Watcher (AIU-OCN-01). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Reconciliation Break Watcher (AIU-OCN-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Reconciliation Break Watcher (AIU-OCN-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OCN-02 Stale Data Watcher (Monitor)

Owner: Data Integration Lead (OCN-R10). Flags sources that missed their refresh.

### PR-OCN-006 Explain

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Stale Data Watcher (AIU-OCN-02). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Stale Data Watcher (AIU-OCN-02). Using only the approved inputs below, draft the output for media and content entities for the revenue per user view. Mark anything you are unsure of.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Stale Data Watcher (AIU-OCN-02). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Stale Data Watcher (AIU-OCN-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Stale Data Watcher (AIU-OCN-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OCN-03 KPI Definition Checker (Monitor)

Owner: KPI Owner (OCN-R02). Finds reports that calculate a KPI differently from the catalogue.

### PR-OCN-011 Explain

```
Role: you assist the KPI Owner at OmniConnect. Use case: KPI Definition Checker (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the KPI Owner at OmniConnect. Use case: KPI Definition Checker (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the KPI Owner at OmniConnect. Use case: KPI Definition Checker (AIU-OCN-03). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the KPI Owner at OmniConnect. Use case: KPI Definition Checker (AIU-OCN-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the KPI Owner at OmniConnect. Use case: KPI Definition Checker (AIU-OCN-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

## AIU-OCN-04 Insight Narrator (Draft)

Owner: AI Insight Narrative Owner (OCN-A01). Drafts a short explanation of what changed and the main drivers.

### PR-OCN-016 Explain

```
Role: you assist the AI Insight Narrative Owner at OmniConnect. Use case: Insight Narrator (AIU-OCN-04). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the AI Insight Narrative Owner at OmniConnect. Use case: Insight Narrator (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity entities for the network investment scorecard. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the AI Insight Narrative Owner at OmniConnect. Use case: Insight Narrator (AIU-OCN-04). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the AI Insight Narrative Owner at OmniConnect. Use case: Insight Narrator (AIU-OCN-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the AI Insight Narrative Owner at OmniConnect. Use case: Insight Narrator (AIU-OCN-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

## AIU-OCN-05 Ask Finance Assistant (Draft)

Owner: AI Question Answering Reviewer (OCN-A03). Answers plain questions from certified models and shows the source and filters used.

### PR-OCN-021 Explain

```
Role: you assist the AI Question Answering Reviewer at OmniConnect. Use case: Ask Finance Assistant (AIU-OCN-05). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the AI Question Answering Reviewer at OmniConnect. Use case: Ask Finance Assistant (AIU-OCN-05). Using only the approved inputs below, draft the output for media and content entities for the revenue per user view. Mark anything you are unsure of.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the AI Question Answering Reviewer at OmniConnect. Use case: Ask Finance Assistant (AIU-OCN-05). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the AI Question Answering Reviewer at OmniConnect. Use case: Ask Finance Assistant (AIU-OCN-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the AI Question Answering Reviewer at OmniConnect. Use case: Ask Finance Assistant (AIU-OCN-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

## AIU-OCN-06 Threshold Alert Advisor (Recommend)

Owner: Head of Finance Analytics (OCN-R01). Suggests alert thresholds from history and removes noisy alerts.

### PR-OCN-026 Explain

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Threshold Alert Advisor (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Threshold Alert Advisor (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Threshold Alert Advisor (AIU-OCN-06). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Threshold Alert Advisor (AIU-OCN-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Threshold Alert Advisor (AIU-OCN-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OCN-07 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Steward (OCN-A02). Produces forecasts with confidence ranges, labelled as forecasts.

### PR-OCN-031 Explain

```
Role: you assist the AI Forecast Model Steward at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-07). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the AI Forecast Model Steward at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity entities for the network investment scorecard. Mark anything you are unsure of.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the AI Forecast Model Steward at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-07). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the AI Forecast Model Steward at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the AI Forecast Model Steward at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

## AIU-OCN-08 Unused Report Finder (Recommend)

Owner: Self-Service Champion (OCN-R08). Lists reports with no views for an agreed period.

### PR-OCN-036 Explain

```
Role: you assist the Self-Service Champion at OmniConnect. Use case: Unused Report Finder (AIU-OCN-08). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Self-Service Champion at OmniConnect. Use case: Unused Report Finder (AIU-OCN-08). Using only the approved inputs below, draft the output for media and content entities for the revenue per user view. Mark anything you are unsure of.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Self-Service Champion at OmniConnect. Use case: Unused Report Finder (AIU-OCN-08). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Self-Service Champion at OmniConnect. Use case: Unused Report Finder (AIU-OCN-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Self-Service Champion at OmniConnect. Use case: Unused Report Finder (AIU-OCN-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

## AIU-OCN-09 Sensitive Data Checker (Monitor)

Owner: Data Privacy Lead (OCN-R11). Flags personal or sensitive fields shown without masking.

### PR-OCN-041 Explain

```
Role: you assist the Data Privacy Lead at OmniConnect. Use case: Sensitive Data Checker (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the Data Privacy Lead at OmniConnect. Use case: Sensitive Data Checker (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the Data Privacy Lead at OmniConnect. Use case: Sensitive Data Checker (AIU-OCN-09). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the Data Privacy Lead at OmniConnect. Use case: Sensitive Data Checker (AIU-OCN-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the Data Privacy Lead at OmniConnect. Use case: Sensitive Data Checker (AIU-OCN-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

## AIU-OCN-10 Board Pack Assembler (Draft)

Owner: Chief Financial Officer (OCN-R12). Assembles the board pack draft from certified models.

### PR-OCN-046 Explain

```
Role: you assist the Chief Financial Officer at OmniConnect. Use case: Board Pack Assembler (AIU-OCN-10). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Chief Financial Officer at OmniConnect. Use case: Board Pack Assembler (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity entities for the network investment scorecard. Mark anything you are unsure of.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Chief Financial Officer at OmniConnect. Use case: Board Pack Assembler (AIU-OCN-10). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Chief Financial Officer at OmniConnect. Use case: Board Pack Assembler (AIU-OCN-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Chief Financial Officer at OmniConnect. Use case: Board Pack Assembler (AIU-OCN-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OCN-11 Analytics Measures Narrator (Draft)

Owner: Head of Finance Analytics (OCN-R01). Drafts a reading of use, freshness and breaks, labelling scenario and measured figures.

### PR-OCN-051 Explain

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Analytics Measures Narrator (AIU-OCN-11). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Analytics Measures Narrator (AIU-OCN-11). Using only the approved inputs below, draft the output for media and content entities for the revenue per user view. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Analytics Measures Narrator (AIU-OCN-11). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Analytics Measures Narrator (AIU-OCN-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the Head of Finance Analytics at OmniConnect. Use case: Analytics Measures Narrator (AIU-OCN-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OCN-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A04). Checks whether alerts and narratives single out some units more than the data supports.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Check the draft below against group KPI policy, telecom reporting rules and subscriber data privacy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
