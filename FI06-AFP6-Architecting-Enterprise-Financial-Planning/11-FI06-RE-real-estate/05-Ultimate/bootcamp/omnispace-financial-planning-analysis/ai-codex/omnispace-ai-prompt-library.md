# OmniSpace AI prompt library (FI06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Late Input Watcher (Monitor)

Owner: Planning Process Lead (OSP-R02). Watches the planning calendar and flags late or missing inputs by owner.

### PR-OSP-001 Explain

```
Role: you assist the Planning Process Lead at OmniSpace. Use case: Late Input Watcher (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Planning Process Lead at OmniSpace. Use case: Late Input Watcher (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the portfolio valuation forecast. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Planning Process Lead at OmniSpace. Use case: Late Input Watcher (AIU-OSP-01). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Planning Process Lead at OmniSpace. Use case: Late Input Watcher (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Planning Process Lead at OmniSpace. Use case: Late Input Watcher (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

## AIU-OSP-02 Actuals Load Checker (Monitor)

Owner: Data Integration Lead (OSP-R11). Compares loaded actuals with the ledger and flags differences.

### PR-OSP-006 Explain

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Actuals Load Checker (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Actuals Load Checker (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the development budget. Mark anything you are unsure of.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Actuals Load Checker (AIU-OSP-02). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Actuals Load Checker (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Data Integration Lead at OmniSpace. Use case: Actuals Load Checker (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OSP-03 Driver Plausibility Checker (Recommend)

Owner: Business Unit Finance Partner (OSP-R04). Flags driver values far outside history or peers and asks for a reason.

### PR-OSP-011 Explain

```
Role: you assist the Business Unit Finance Partner at OmniSpace. Use case: Driver Plausibility Checker (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Business Unit Finance Partner at OmniSpace. Use case: Driver Plausibility Checker (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the rental income plan. Mark anything you are unsure of.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Business Unit Finance Partner at OmniSpace. Use case: Driver Plausibility Checker (AIU-OSP-03). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Business Unit Finance Partner at OmniSpace. Use case: Driver Plausibility Checker (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Business Unit Finance Partner at OmniSpace. Use case: Driver Plausibility Checker (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

## AIU-OSP-04 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Owner (OSP-A01). Produces a statistical forecast per line with confidence ranges, as a starting point.

### PR-OSP-016 Explain

```
Role: you assist the AI Forecast Model Owner at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the AI Forecast Model Owner at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the portfolio valuation forecast. Mark anything you are unsure of.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the AI Forecast Model Owner at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-04). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the AI Forecast Model Owner at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the AI Forecast Model Owner at OmniSpace. Use case: Predictive Forecast Assistant (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

## AIU-OSP-05 Variance Narrator (Draft)

Owner: AI Variance Explanation Steward (OSP-A02). Drafts the explanation of differences between forecast, budget and actual.

### PR-OSP-021 Explain

```
Role: you assist the AI Variance Explanation Steward at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Variance Explanation Steward at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the development budget. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Variance Explanation Steward at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Variance Explanation Steward at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Variance Explanation Steward at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

## AIU-OSP-06 Scenario Builder (Draft)

Owner: AI Scenario Reviewer (OSP-A03). Builds best, base and worst scenarios from agreed driver ranges.

### PR-OSP-026 Explain

```
Role: you assist the AI Scenario Reviewer at OmniSpace. Use case: Scenario Builder (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the AI Scenario Reviewer at OmniSpace. Use case: Scenario Builder (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the rental income plan. Mark anything you are unsure of.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the AI Scenario Reviewer at OmniSpace. Use case: Scenario Builder (AIU-OSP-06). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the AI Scenario Reviewer at OmniSpace. Use case: Scenario Builder (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the AI Scenario Reviewer at OmniSpace. Use case: Scenario Builder (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

## AIU-OSP-07 Headcount Plan Reconciler (Monitor)

Owner: Workforce Planning Analyst (OSP-R07). Compares planned positions with HR records and flags gaps.

### PR-OSP-031 Explain

```
Role: you assist the Workforce Planning Analyst at OmniSpace. Use case: Headcount Plan Reconciler (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Workforce Planning Analyst at OmniSpace. Use case: Headcount Plan Reconciler (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the portfolio valuation forecast. Mark anything you are unsure of.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Workforce Planning Analyst at OmniSpace. Use case: Headcount Plan Reconciler (AIU-OSP-07). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Workforce Planning Analyst at OmniSpace. Use case: Headcount Plan Reconciler (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Workforce Planning Analyst at OmniSpace. Use case: Headcount Plan Reconciler (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

## AIU-OSP-08 Pipeline Gap Finder (Recommend)

Owner: Revenue Planning Analyst (OSP-R06). Compares planned revenue with the sales pipeline and lists gaps.

### PR-OSP-036 Explain

```
Role: you assist the Revenue Planning Analyst at OmniSpace. Use case: Pipeline Gap Finder (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Revenue Planning Analyst at OmniSpace. Use case: Pipeline Gap Finder (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the development budget. Mark anything you are unsure of.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Revenue Planning Analyst at OmniSpace. Use case: Pipeline Gap Finder (AIU-OSP-08). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Revenue Planning Analyst at OmniSpace. Use case: Pipeline Gap Finder (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Revenue Planning Analyst at OmniSpace. Use case: Pipeline Gap Finder (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

## AIU-OSP-09 Capex Benefit Tracker (Monitor)

Owner: Capex Planning Analyst (OSP-R08). Tracks approved capital projects against their stated benefits.

### PR-OSP-041 Explain

```
Role: you assist the Capex Planning Analyst at OmniSpace. Use case: Capex Benefit Tracker (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Capex Planning Analyst at OmniSpace. Use case: Capex Benefit Tracker (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the rental income plan. Mark anything you are unsure of.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Capex Planning Analyst at OmniSpace. Use case: Capex Benefit Tracker (AIU-OSP-09). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Capex Planning Analyst at OmniSpace. Use case: Capex Benefit Tracker (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Capex Planning Analyst at OmniSpace. Use case: Capex Benefit Tracker (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

## AIU-OSP-10 Plan Approval Summariser (Draft)

Owner: Consolidation Lead (OSP-R09). Drafts a summary of changes between plan versions for approvers.

### PR-OSP-046 Explain

```
Role: you assist the Consolidation Lead at OmniSpace. Use case: Plan Approval Summariser (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Consolidation Lead at OmniSpace. Use case: Plan Approval Summariser (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the portfolio valuation forecast. Mark anything you are unsure of.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Consolidation Lead at OmniSpace. Use case: Plan Approval Summariser (AIU-OSP-10). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Consolidation Lead at OmniSpace. Use case: Plan Approval Summariser (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Consolidation Lead at OmniSpace. Use case: Plan Approval Summariser (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

## AIU-OSP-11 Planning Measures Narrator (Draft)

Owner: Head of FP&A (OSP-R01). Drafts a reading of cycle time, accuracy and late inputs, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Head of FP&A at OmniSpace. Use case: Planning Measures Narrator (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Head of FP&A at OmniSpace. Use case: Planning Measures Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the development budget. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Head of FP&A at OmniSpace. Use case: Planning Measures Narrator (AIU-OSP-11). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Head of FP&A at OmniSpace. Use case: Planning Measures Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Head of FP&A at OmniSpace. Use case: Planning Measures Narrator (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

## AIU-OSP-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether forecasting or challenge rules treat some units less fairly than others.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the rental income plan. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Check the draft below against loan covenant limits, development approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
