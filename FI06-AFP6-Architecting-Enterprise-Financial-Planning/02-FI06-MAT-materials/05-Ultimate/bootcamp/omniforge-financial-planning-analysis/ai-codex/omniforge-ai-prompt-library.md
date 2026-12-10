# OmniForge AI prompt library (FI06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Late Input Watcher (Monitor)

Owner: Planning Process Lead (OMF-R02). Watches the planning calendar and flags late or missing inputs by owner.

### PR-OMF-001 Explain

```
Role: you assist the Planning Process Lead at OmniForge. Use case: Late Input Watcher (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the Planning Process Lead at OmniForge. Use case: Late Input Watcher (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals entities for the capacity expansion capex plan. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the Planning Process Lead at OmniForge. Use case: Late Input Watcher (AIU-OMF-01). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the Planning Process Lead at OmniForge. Use case: Late Input Watcher (AIU-OMF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the Planning Process Lead at OmniForge. Use case: Late Input Watcher (AIU-OMF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

## AIU-OMF-02 Actuals Load Checker (Monitor)

Owner: Data Integration Lead (OMF-R11). Compares loaded actuals with the ledger and flags differences.

### PR-OMF-006 Explain

```
Role: you assist the Data Integration Lead at OmniForge. Use case: Actuals Load Checker (AIU-OMF-02). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Data Integration Lead at OmniForge. Use case: Actuals Load Checker (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy cost forecast. Mark anything you are unsure of.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Data Integration Lead at OmniForge. Use case: Actuals Load Checker (AIU-OMF-02). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniForge. Use case: Actuals Load Checker (AIU-OMF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Data Integration Lead at OmniForge. Use case: Actuals Load Checker (AIU-OMF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OMF-03 Driver Plausibility Checker (Recommend)

Owner: Business Unit Finance Partner (OMF-R04). Flags driver values far outside history or peers and asks for a reason.

### PR-OMF-011 Explain

```
Role: you assist the Business Unit Finance Partner at OmniForge. Use case: Driver Plausibility Checker (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the Business Unit Finance Partner at OmniForge. Use case: Driver Plausibility Checker (AIU-OMF-03). Using only the approved inputs below, draft the output for cement and aggregates plants for the annual plant budget. Mark anything you are unsure of.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the Business Unit Finance Partner at OmniForge. Use case: Driver Plausibility Checker (AIU-OMF-03). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the Business Unit Finance Partner at OmniForge. Use case: Driver Plausibility Checker (AIU-OMF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the Business Unit Finance Partner at OmniForge. Use case: Driver Plausibility Checker (AIU-OMF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

## AIU-OMF-04 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Owner (OMF-A01). Produces a statistical forecast per line with confidence ranges, as a starting point.

### PR-OMF-016 Explain

```
Role: you assist the AI Forecast Model Owner at OmniForge. Use case: Predictive Forecast Assistant (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the AI Forecast Model Owner at OmniForge. Use case: Predictive Forecast Assistant (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals entities for the capacity expansion capex plan. Mark anything you are unsure of.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the AI Forecast Model Owner at OmniForge. Use case: Predictive Forecast Assistant (AIU-OMF-04). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the AI Forecast Model Owner at OmniForge. Use case: Predictive Forecast Assistant (AIU-OMF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the AI Forecast Model Owner at OmniForge. Use case: Predictive Forecast Assistant (AIU-OMF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

## AIU-OMF-05 Variance Narrator (Draft)

Owner: AI Variance Explanation Steward (OMF-A02). Drafts the explanation of differences between forecast, budget and actual.

### PR-OMF-021 Explain

```
Role: you assist the AI Variance Explanation Steward at OmniForge. Use case: Variance Narrator (AIU-OMF-05). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the AI Variance Explanation Steward at OmniForge. Use case: Variance Narrator (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy cost forecast. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the AI Variance Explanation Steward at OmniForge. Use case: Variance Narrator (AIU-OMF-05). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the AI Variance Explanation Steward at OmniForge. Use case: Variance Narrator (AIU-OMF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the AI Variance Explanation Steward at OmniForge. Use case: Variance Narrator (AIU-OMF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

## AIU-OMF-06 Scenario Builder (Draft)

Owner: AI Scenario Reviewer (OMF-A03). Builds best, base and worst scenarios from agreed driver ranges.

### PR-OMF-026 Explain

```
Role: you assist the AI Scenario Reviewer at OmniForge. Use case: Scenario Builder (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the AI Scenario Reviewer at OmniForge. Use case: Scenario Builder (AIU-OMF-06). Using only the approved inputs below, draft the output for cement and aggregates plants for the annual plant budget. Mark anything you are unsure of.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the AI Scenario Reviewer at OmniForge. Use case: Scenario Builder (AIU-OMF-06). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the AI Scenario Reviewer at OmniForge. Use case: Scenario Builder (AIU-OMF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the AI Scenario Reviewer at OmniForge. Use case: Scenario Builder (AIU-OMF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

## AIU-OMF-07 Headcount Plan Reconciler (Monitor)

Owner: Workforce Planning Analyst (OMF-R07). Compares planned positions with HR records and flags gaps.

### PR-OMF-031 Explain

```
Role: you assist the Workforce Planning Analyst at OmniForge. Use case: Headcount Plan Reconciler (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the Workforce Planning Analyst at OmniForge. Use case: Headcount Plan Reconciler (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals entities for the capacity expansion capex plan. Mark anything you are unsure of.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the Workforce Planning Analyst at OmniForge. Use case: Headcount Plan Reconciler (AIU-OMF-07). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the Workforce Planning Analyst at OmniForge. Use case: Headcount Plan Reconciler (AIU-OMF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the Workforce Planning Analyst at OmniForge. Use case: Headcount Plan Reconciler (AIU-OMF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

## AIU-OMF-08 Pipeline Gap Finder (Recommend)

Owner: Revenue Planning Analyst (OMF-R06). Compares planned revenue with the sales pipeline and lists gaps.

### PR-OMF-036 Explain

```
Role: you assist the Revenue Planning Analyst at OmniForge. Use case: Pipeline Gap Finder (AIU-OMF-08). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Revenue Planning Analyst at OmniForge. Use case: Pipeline Gap Finder (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy cost forecast. Mark anything you are unsure of.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Revenue Planning Analyst at OmniForge. Use case: Pipeline Gap Finder (AIU-OMF-08). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Revenue Planning Analyst at OmniForge. Use case: Pipeline Gap Finder (AIU-OMF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Revenue Planning Analyst at OmniForge. Use case: Pipeline Gap Finder (AIU-OMF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

## AIU-OMF-09 Capex Benefit Tracker (Monitor)

Owner: Capex Planning Analyst (OMF-R08). Tracks approved capital projects against their stated benefits.

### PR-OMF-041 Explain

```
Role: you assist the Capex Planning Analyst at OmniForge. Use case: Capex Benefit Tracker (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the Capex Planning Analyst at OmniForge. Use case: Capex Benefit Tracker (AIU-OMF-09). Using only the approved inputs below, draft the output for cement and aggregates plants for the annual plant budget. Mark anything you are unsure of.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the Capex Planning Analyst at OmniForge. Use case: Capex Benefit Tracker (AIU-OMF-09). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the Capex Planning Analyst at OmniForge. Use case: Capex Benefit Tracker (AIU-OMF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the Capex Planning Analyst at OmniForge. Use case: Capex Benefit Tracker (AIU-OMF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

## AIU-OMF-10 Plan Approval Summariser (Draft)

Owner: Consolidation Lead (OMF-R09). Drafts a summary of changes between plan versions for approvers.

### PR-OMF-046 Explain

```
Role: you assist the Consolidation Lead at OmniForge. Use case: Plan Approval Summariser (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Consolidation Lead at OmniForge. Use case: Plan Approval Summariser (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals entities for the capacity expansion capex plan. Mark anything you are unsure of.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Consolidation Lead at OmniForge. Use case: Plan Approval Summariser (AIU-OMF-10). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Consolidation Lead at OmniForge. Use case: Plan Approval Summariser (AIU-OMF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Consolidation Lead at OmniForge. Use case: Plan Approval Summariser (AIU-OMF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

## AIU-OMF-11 Planning Measures Narrator (Draft)

Owner: Head of FP&A (OMF-R01). Drafts a reading of cycle time, accuracy and late inputs, labelling scenario and measured figures.

### PR-OMF-051 Explain

```
Role: you assist the Head of FP&A at OmniForge. Use case: Planning Measures Narrator (AIU-OMF-11). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Head of FP&A at OmniForge. Use case: Planning Measures Narrator (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy cost forecast. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Head of FP&A at OmniForge. Use case: Planning Measures Narrator (AIU-OMF-11). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Head of FP&A at OmniForge. Use case: Planning Measures Narrator (AIU-OMF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Head of FP&A at OmniForge. Use case: Planning Measures Narrator (AIU-OMF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

## AIU-OMF-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OMF-A04). Checks whether forecasting or challenge rules treat some units less fairly than others.

### PR-OMF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Unit Fairness Auditor (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Unit Fairness Auditor (AIU-OMF-12). Using only the approved inputs below, draft the output for cement and aggregates plants for the annual plant budget. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Unit Fairness Auditor (AIU-OMF-12). Check the draft below against plant budget approval limits, capex approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Unit Fairness Auditor (AIU-OMF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Unit Fairness Auditor (AIU-OMF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
