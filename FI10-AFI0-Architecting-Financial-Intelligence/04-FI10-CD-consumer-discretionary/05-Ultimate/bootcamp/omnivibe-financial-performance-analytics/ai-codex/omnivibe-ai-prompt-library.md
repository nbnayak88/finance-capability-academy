# OmniVibe AI prompt library (FI10)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Reconciliation Break Watcher (Monitor)

Owner: Data Quality Analyst (OVC-R05). Compares dashboard figures with the ledger after each refresh and flags breaks.

### PR-OVC-001 Explain

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Reconciliation Break Watcher (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Reconciliation Break Watcher (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory health scorecard. Mark anything you are unsure of.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Reconciliation Break Watcher (AIU-OVC-01). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Reconciliation Break Watcher (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Reconciliation Break Watcher (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change data. Alerts only; the analyst fixes.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OVC-02 Stale Data Watcher (Monitor)

Owner: Data Integration Lead (OVC-R10). Flags sources that missed their refresh.

### PR-OVC-006 Explain

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Stale Data Watcher (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Stale Data Watcher (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel view. Mark anything you are unsure of.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Stale Data Watcher (AIU-OVC-02). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Stale Data Watcher (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Stale Data Watcher (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun a load. Alerts only.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OVC-03 KPI Definition Checker (Monitor)

Owner: KPI Owner (OVC-R02). Finds reports that calculate a KPI differently from the catalogue.

### PR-OVC-011 Explain

```
Role: you assist the KPI Owner at OmniVibe. Use case: KPI Definition Checker (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the KPI Owner at OmniVibe. Use case: KPI Definition Checker (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the sales and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the KPI Owner at OmniVibe. Use case: KPI Definition Checker (AIU-OVC-03). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the KPI Owner at OmniVibe. Use case: KPI Definition Checker (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the KPI Owner at OmniVibe. Use case: KPI Definition Checker (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a report. Reports only.

Human check: KPI Owner reviews the output before any use.

## AIU-OVC-04 Insight Narrator (Draft)

Owner: AI Insight Narrative Owner (OVC-A01). Drafts a short explanation of what changed and the main drivers.

### PR-OVC-016 Explain

```
Role: you assist the AI Insight Narrative Owner at OmniVibe. Use case: Insight Narrator (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the AI Insight Narrative Owner at OmniVibe. Use case: Insight Narrator (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory health scorecard. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the AI Insight Narrative Owner at OmniVibe. Use case: Insight Narrator (AIU-OVC-04). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the AI Insight Narrative Owner at OmniVibe. Use case: Insight Narrator (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the AI Insight Narrative Owner at OmniVibe. Use case: Insight Narrator (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures; the partner checks.

Human check: AI Insight Narrative Owner reviews the output before any use.

## AIU-OVC-05 Ask Finance Assistant (Draft)

Owner: AI Question Answering Reviewer (OVC-A03). Answers plain questions from certified models and shows the source and filters used.

### PR-OVC-021 Explain

```
Role: you assist the AI Question Answering Reviewer at OmniVibe. Use case: Ask Finance Assistant (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Question Answering Reviewer at OmniVibe. Use case: Ask Finance Assistant (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel view. Mark anything you are unsure of.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Question Answering Reviewer at OmniVibe. Use case: Ask Finance Assistant (AIU-OVC-05). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Question Answering Reviewer at OmniVibe. Use case: Ask Finance Assistant (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Question Answering Reviewer at OmniVibe. Use case: Ask Finance Assistant (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer from uncertified data. Answers cite their model.

Human check: AI Question Answering Reviewer reviews the output before any use.

## AIU-OVC-06 Threshold Alert Advisor (Recommend)

Owner: Head of Finance Analytics (OVC-R01). Suggests alert thresholds from history and removes noisy alerts.

### PR-OVC-026 Explain

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Threshold Alert Advisor (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Threshold Alert Advisor (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the sales and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Threshold Alert Advisor (AIU-OVC-06). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Threshold Alert Advisor (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Threshold Alert Advisor (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a threshold. The owner decides.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OVC-07 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Steward (OVC-A02). Produces forecasts with confidence ranges, labelled as forecasts.

### PR-OVC-031 Explain

```
Role: you assist the AI Forecast Model Steward at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the AI Forecast Model Steward at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory health scorecard. Mark anything you are unsure of.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the AI Forecast Model Steward at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-07). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the AI Forecast Model Steward at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the AI Forecast Model Steward at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the official forecast. Owners decide.

Human check: AI Forecast Model Steward reviews the output before any use.

## AIU-OVC-08 Unused Report Finder (Recommend)

Owner: Self-Service Champion (OVC-R08). Lists reports with no views for an agreed period.

### PR-OVC-036 Explain

```
Role: you assist the Self-Service Champion at OmniVibe. Use case: Unused Report Finder (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Self-Service Champion at OmniVibe. Use case: Unused Report Finder (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel view. Mark anything you are unsure of.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Self-Service Champion at OmniVibe. Use case: Unused Report Finder (AIU-OVC-08). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Self-Service Champion at OmniVibe. Use case: Unused Report Finder (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Self-Service Champion at OmniVibe. Use case: Unused Report Finder (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete a report. The owner decides.

Human check: Self-Service Champion reviews the output before any use.

## AIU-OVC-09 Sensitive Data Checker (Monitor)

Owner: Data Privacy Lead (OVC-R11). Flags personal or sensitive fields shown without masking.

### PR-OVC-041 Explain

```
Role: you assist the Data Privacy Lead at OmniVibe. Use case: Sensitive Data Checker (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Data Privacy Lead at OmniVibe. Use case: Sensitive Data Checker (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the sales and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Data Privacy Lead at OmniVibe. Use case: Sensitive Data Checker (AIU-OVC-09). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Data Privacy Lead at OmniVibe. Use case: Sensitive Data Checker (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Data Privacy Lead at OmniVibe. Use case: Sensitive Data Checker (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change access. Reports only.

Human check: Data Privacy Lead reviews the output before any use.

## AIU-OVC-10 Board Pack Assembler (Draft)

Owner: Chief Financial Officer (OVC-R12). Assembles the board pack draft from certified models.

### PR-OVC-046 Explain

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Board Pack Assembler (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Board Pack Assembler (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory health scorecard. Mark anything you are unsure of.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Board Pack Assembler (AIU-OVC-10). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Board Pack Assembler (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Board Pack Assembler (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send the board pack. The CFO approves.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OVC-11 Analytics Measures Narrator (Draft)

Owner: Head of Finance Analytics (OVC-R01). Drafts a reading of use, freshness and breaks, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Analytics Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Analytics Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel view. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Analytics Measures Narrator (AIU-OVC-11). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Analytics Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Head of Finance Analytics at OmniVibe. Use case: Analytics Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Finance Analytics reviews the output before any use.

## AIU-OVC-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether alerts and narratives single out some units more than the data supports.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the sales and margin dashboard. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Check the draft below against group KPI policy, like-for-like sales rules and inventory reporting rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
