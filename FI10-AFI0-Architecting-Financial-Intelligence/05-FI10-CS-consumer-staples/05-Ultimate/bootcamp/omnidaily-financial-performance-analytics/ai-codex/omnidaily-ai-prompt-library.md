# OmniDaily AI prompt library (FI10)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Reconciliation Break Watcher (Monitor)

Owner: Data Quality Analyst (ODG-R05). Compares dashboard figures with the ledger after each refresh and flags breaks.

### PR-ODG-001 Explain

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Reconciliation Break Watcher (AIU-ODG-01). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Reconciliation Break Watcher (AIU-ODG-01). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer scorecard. Mark anything you are unsure of.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Reconciliation Break Watcher (AIU-ODG-01). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Reconciliation Break Watcher (AIU-ODG-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Reconciliation Break Watcher (AIU-ODG-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-ODG-02 Stale Data Watcher (Monitor)

Owner: Data Integration Lead (ODG-R10). Flags sources that missed their refresh.

### PR-ODG-006 Explain

```
Role: you assist the Data Integration Lead at OmniDaily. Use case: Stale Data Watcher (AIU-ODG-02). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Data Integration Lead at OmniDaily. Use case: Stale Data Watcher (AIU-ODG-02). Using only the approved inputs below, draft the output for home and personal care entities for the trade spend return view. Mark anything you are unsure of.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Data Integration Lead at OmniDaily. Use case: Stale Data Watcher (AIU-ODG-02). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniDaily. Use case: Stale Data Watcher (AIU-ODG-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Data Integration Lead at OmniDaily. Use case: Stale Data Watcher (AIU-ODG-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

## AIU-ODG-03 KPI Definition Checker (Monitor)

Owner: KPI Owner (ODG-R02). Finds reports that calculate a KPI differently from the catalogue.

### PR-ODG-011 Explain

```
Role: you assist the KPI Owner at OmniDaily. Use case: KPI Definition Checker (AIU-ODG-03). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the KPI Owner at OmniDaily. Use case: KPI Definition Checker (AIU-ODG-03). Using only the approved inputs below, draft the output for food and beverage plants for the brand performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the KPI Owner at OmniDaily. Use case: KPI Definition Checker (AIU-ODG-03). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the KPI Owner at OmniDaily. Use case: KPI Definition Checker (AIU-ODG-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the KPI Owner at OmniDaily. Use case: KPI Definition Checker (AIU-ODG-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

## AIU-ODG-04 Insight Narrator (Draft)

Owner: AI Insight Narrative Owner (ODG-A01). Drafts a short explanation of what changed and the main drivers.

### PR-ODG-016 Explain

```
Role: you assist the AI Insight Narrative Owner at OmniDaily. Use case: Insight Narrator (AIU-ODG-04). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the AI Insight Narrative Owner at OmniDaily. Use case: Insight Narrator (AIU-ODG-04). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer scorecard. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the AI Insight Narrative Owner at OmniDaily. Use case: Insight Narrator (AIU-ODG-04). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the AI Insight Narrative Owner at OmniDaily. Use case: Insight Narrator (AIU-ODG-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the AI Insight Narrative Owner at OmniDaily. Use case: Insight Narrator (AIU-ODG-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

## AIU-ODG-05 Ask Finance Assistant (Draft)

Owner: AI Question Answering Reviewer (ODG-A03). Answers plain questions from certified models and shows the source and filters used.

### PR-ODG-021 Explain

```
Role: you assist the AI Question Answering Reviewer at OmniDaily. Use case: Ask Finance Assistant (AIU-ODG-05). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the AI Question Answering Reviewer at OmniDaily. Use case: Ask Finance Assistant (AIU-ODG-05). Using only the approved inputs below, draft the output for home and personal care entities for the trade spend return view. Mark anything you are unsure of.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the AI Question Answering Reviewer at OmniDaily. Use case: Ask Finance Assistant (AIU-ODG-05). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the AI Question Answering Reviewer at OmniDaily. Use case: Ask Finance Assistant (AIU-ODG-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the AI Question Answering Reviewer at OmniDaily. Use case: Ask Finance Assistant (AIU-ODG-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

## AIU-ODG-06 Threshold Alert Advisor (Recommend)

Owner: Head of Finance Analytics (ODG-R01). Suggests alert thresholds from history and removes noisy alerts.

### PR-ODG-026 Explain

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Threshold Alert Advisor (AIU-ODG-06). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Threshold Alert Advisor (AIU-ODG-06). Using only the approved inputs below, draft the output for food and beverage plants for the brand performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Threshold Alert Advisor (AIU-ODG-06). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Threshold Alert Advisor (AIU-ODG-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Threshold Alert Advisor (AIU-ODG-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-ODG-07 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Steward (ODG-A02). Produces forecasts with confidence ranges, labelled as forecasts.

### PR-ODG-031 Explain

```
Role: you assist the AI Forecast Model Steward at OmniDaily. Use case: Predictive Forecast Assistant (AIU-ODG-07). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the AI Forecast Model Steward at OmniDaily. Use case: Predictive Forecast Assistant (AIU-ODG-07). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer scorecard. Mark anything you are unsure of.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the AI Forecast Model Steward at OmniDaily. Use case: Predictive Forecast Assistant (AIU-ODG-07). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the AI Forecast Model Steward at OmniDaily. Use case: Predictive Forecast Assistant (AIU-ODG-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the AI Forecast Model Steward at OmniDaily. Use case: Predictive Forecast Assistant (AIU-ODG-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

## AIU-ODG-08 Unused Report Finder (Recommend)

Owner: Self-Service Champion (ODG-R08). Lists reports with no views for an agreed period.

### PR-ODG-036 Explain

```
Role: you assist the Self-Service Champion at OmniDaily. Use case: Unused Report Finder (AIU-ODG-08). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Self-Service Champion at OmniDaily. Use case: Unused Report Finder (AIU-ODG-08). Using only the approved inputs below, draft the output for home and personal care entities for the trade spend return view. Mark anything you are unsure of.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Self-Service Champion at OmniDaily. Use case: Unused Report Finder (AIU-ODG-08). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Self-Service Champion at OmniDaily. Use case: Unused Report Finder (AIU-ODG-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Self-Service Champion at OmniDaily. Use case: Unused Report Finder (AIU-ODG-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

## AIU-ODG-09 Sensitive Data Checker (Monitor)

Owner: Data Privacy Lead (ODG-R11). Flags personal or sensitive fields shown without masking.

### PR-ODG-041 Explain

```
Role: you assist the Data Privacy Lead at OmniDaily. Use case: Sensitive Data Checker (AIU-ODG-09). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Data Privacy Lead at OmniDaily. Use case: Sensitive Data Checker (AIU-ODG-09). Using only the approved inputs below, draft the output for food and beverage plants for the brand performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Data Privacy Lead at OmniDaily. Use case: Sensitive Data Checker (AIU-ODG-09). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Data Privacy Lead at OmniDaily. Use case: Sensitive Data Checker (AIU-ODG-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Data Privacy Lead at OmniDaily. Use case: Sensitive Data Checker (AIU-ODG-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

## AIU-ODG-10 Board Pack Assembler (Draft)

Owner: Chief Financial Officer (ODG-R12). Assembles the board pack draft from certified models.

### PR-ODG-046 Explain

```
Role: you assist the Chief Financial Officer at OmniDaily. Use case: Board Pack Assembler (AIU-ODG-10). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Chief Financial Officer at OmniDaily. Use case: Board Pack Assembler (AIU-ODG-10). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer scorecard. Mark anything you are unsure of.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Chief Financial Officer at OmniDaily. Use case: Board Pack Assembler (AIU-ODG-10). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Chief Financial Officer at OmniDaily. Use case: Board Pack Assembler (AIU-ODG-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Chief Financial Officer at OmniDaily. Use case: Board Pack Assembler (AIU-ODG-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-ODG-11 Analytics Measures Narrator (Draft)

Owner: Head of Finance Analytics (ODG-R01). Drafts a reading of use, freshness and breaks, labelling scenario and measured figures.

### PR-ODG-051 Explain

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Analytics Measures Narrator (AIU-ODG-11). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Analytics Measures Narrator (AIU-ODG-11). Using only the approved inputs below, draft the output for home and personal care entities for the trade spend return view. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Analytics Measures Narrator (AIU-ODG-11). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Analytics Measures Narrator (AIU-ODG-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Head of Finance Analytics at OmniDaily. Use case: Analytics Measures Narrator (AIU-ODG-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-ODG-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether alerts and narratives single out some units more than the data supports.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for food and beverage plants for the brand performance dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). Check the draft below against group KPI policy, trade spend reporting rules and brand reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
