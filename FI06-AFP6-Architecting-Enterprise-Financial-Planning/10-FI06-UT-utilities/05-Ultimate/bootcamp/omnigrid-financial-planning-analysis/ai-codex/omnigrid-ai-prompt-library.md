# OmniGrid AI prompt library (FI06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Late Input Watcher (Monitor)

Owner: Planning Process Lead (OGU-R02). Watches the planning calendar and flags late or missing inputs by owner.

### PR-OGU-001 Explain

```
Role: you assist the Planning Process Lead at OmniGrid. Use case: Late Input Watcher (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Planning Process Lead at OmniGrid. Use case: Late Input Watcher (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the operating cost budget. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Planning Process Lead at OmniGrid. Use case: Late Input Watcher (AIU-OGU-01). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Planning Process Lead at OmniGrid. Use case: Late Input Watcher (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Planning Process Lead at OmniGrid. Use case: Late Input Watcher (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

## AIU-OGU-02 Actuals Load Checker (Monitor)

Owner: Data Integration Lead (OGU-R11). Compares loaded actuals with the ledger and flags differences.

### PR-OGU-006 Explain

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Actuals Load Checker (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Actuals Load Checker (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment plan. Mark anything you are unsure of.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Actuals Load Checker (AIU-OGU-02). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Actuals Load Checker (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Data Integration Lead at OmniGrid. Use case: Actuals Load Checker (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OGU-03 Driver Plausibility Checker (Recommend)

Owner: Business Unit Finance Partner (OGU-R04). Flags driver values far outside history or peers and asks for a reason.

### PR-OGU-011 Explain

```
Role: you assist the Business Unit Finance Partner at OmniGrid. Use case: Driver Plausibility Checker (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the Business Unit Finance Partner at OmniGrid. Use case: Driver Plausibility Checker (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the Business Unit Finance Partner at OmniGrid. Use case: Driver Plausibility Checker (AIU-OGU-03). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the Business Unit Finance Partner at OmniGrid. Use case: Driver Plausibility Checker (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the Business Unit Finance Partner at OmniGrid. Use case: Driver Plausibility Checker (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

## AIU-OGU-04 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Owner (OGU-A01). Produces a statistical forecast per line with confidence ranges, as a starting point.

### PR-OGU-016 Explain

```
Role: you assist the AI Forecast Model Owner at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the AI Forecast Model Owner at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the operating cost budget. Mark anything you are unsure of.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the AI Forecast Model Owner at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-04). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the AI Forecast Model Owner at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the AI Forecast Model Owner at OmniGrid. Use case: Predictive Forecast Assistant (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

## AIU-OGU-05 Variance Narrator (Draft)

Owner: AI Variance Explanation Steward (OGU-A02). Drafts the explanation of differences between forecast, budget and actual.

### PR-OGU-021 Explain

```
Role: you assist the AI Variance Explanation Steward at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the AI Variance Explanation Steward at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment plan. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the AI Variance Explanation Steward at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the AI Variance Explanation Steward at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the AI Variance Explanation Steward at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

## AIU-OGU-06 Scenario Builder (Draft)

Owner: AI Scenario Reviewer (OGU-A03). Builds best, base and worst scenarios from agreed driver ranges.

### PR-OGU-026 Explain

```
Role: you assist the AI Scenario Reviewer at OmniGrid. Use case: Scenario Builder (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the AI Scenario Reviewer at OmniGrid. Use case: Scenario Builder (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the AI Scenario Reviewer at OmniGrid. Use case: Scenario Builder (AIU-OGU-06). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the AI Scenario Reviewer at OmniGrid. Use case: Scenario Builder (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the AI Scenario Reviewer at OmniGrid. Use case: Scenario Builder (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

## AIU-OGU-07 Headcount Plan Reconciler (Monitor)

Owner: Workforce Planning Analyst (OGU-R07). Compares planned positions with HR records and flags gaps.

### PR-OGU-031 Explain

```
Role: you assist the Workforce Planning Analyst at OmniGrid. Use case: Headcount Plan Reconciler (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Workforce Planning Analyst at OmniGrid. Use case: Headcount Plan Reconciler (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the operating cost budget. Mark anything you are unsure of.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Workforce Planning Analyst at OmniGrid. Use case: Headcount Plan Reconciler (AIU-OGU-07). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Workforce Planning Analyst at OmniGrid. Use case: Headcount Plan Reconciler (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Workforce Planning Analyst at OmniGrid. Use case: Headcount Plan Reconciler (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

## AIU-OGU-08 Pipeline Gap Finder (Recommend)

Owner: Revenue Planning Analyst (OGU-R06). Compares planned revenue with the sales pipeline and lists gaps.

### PR-OGU-036 Explain

```
Role: you assist the Revenue Planning Analyst at OmniGrid. Use case: Pipeline Gap Finder (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Revenue Planning Analyst at OmniGrid. Use case: Pipeline Gap Finder (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment plan. Mark anything you are unsure of.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Revenue Planning Analyst at OmniGrid. Use case: Pipeline Gap Finder (AIU-OGU-08). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Revenue Planning Analyst at OmniGrid. Use case: Pipeline Gap Finder (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Revenue Planning Analyst at OmniGrid. Use case: Pipeline Gap Finder (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

## AIU-OGU-09 Capex Benefit Tracker (Monitor)

Owner: Capex Planning Analyst (OGU-R08). Tracks approved capital projects against their stated benefits.

### PR-OGU-041 Explain

```
Role: you assist the Capex Planning Analyst at OmniGrid. Use case: Capex Benefit Tracker (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Capex Planning Analyst at OmniGrid. Use case: Capex Benefit Tracker (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Capex Planning Analyst at OmniGrid. Use case: Capex Benefit Tracker (AIU-OGU-09). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Capex Planning Analyst at OmniGrid. Use case: Capex Benefit Tracker (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Capex Planning Analyst at OmniGrid. Use case: Capex Benefit Tracker (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

## AIU-OGU-10 Plan Approval Summariser (Draft)

Owner: Consolidation Lead (OGU-R09). Drafts a summary of changes between plan versions for approvers.

### PR-OGU-046 Explain

```
Role: you assist the Consolidation Lead at OmniGrid. Use case: Plan Approval Summariser (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Consolidation Lead at OmniGrid. Use case: Plan Approval Summariser (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the operating cost budget. Mark anything you are unsure of.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Consolidation Lead at OmniGrid. Use case: Plan Approval Summariser (AIU-OGU-10). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Consolidation Lead at OmniGrid. Use case: Plan Approval Summariser (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Consolidation Lead at OmniGrid. Use case: Plan Approval Summariser (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

## AIU-OGU-11 Planning Measures Narrator (Draft)

Owner: Head of FP&A (OGU-R01). Drafts a reading of cycle time, accuracy and late inputs, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Head of FP&A at OmniGrid. Use case: Planning Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Head of FP&A at OmniGrid. Use case: Planning Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the asset investment plan. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Head of FP&A at OmniGrid. Use case: Planning Measures Narrator (AIU-OGU-11). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Head of FP&A at OmniGrid. Use case: Planning Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Head of FP&A at OmniGrid. Use case: Planning Measures Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

## AIU-OGU-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether forecasting or challenge rules treat some units less fairly than others.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the regulated revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Check the draft below against regulatory price control rules, asset investment approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
