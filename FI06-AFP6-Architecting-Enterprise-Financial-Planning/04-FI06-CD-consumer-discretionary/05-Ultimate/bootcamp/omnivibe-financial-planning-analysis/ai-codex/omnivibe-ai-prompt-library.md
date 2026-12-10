# OmniVibe AI prompt library (FI06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Late Input Watcher (Monitor)

Owner: Planning Process Lead (OVC-R02). Watches the planning calendar and flags late or missing inputs by owner.

### PR-OVC-001 Explain

```
Role: you assist the Planning Process Lead at OmniVibe. Use case: Late Input Watcher (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Planning Process Lead at OmniVibe. Use case: Late Input Watcher (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketing spend plan. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Planning Process Lead at OmniVibe. Use case: Late Input Watcher (AIU-OVC-01). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Planning Process Lead at OmniVibe. Use case: Late Input Watcher (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Planning Process Lead at OmniVibe. Use case: Late Input Watcher (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

## AIU-OVC-02 Actuals Load Checker (Monitor)

Owner: Data Integration Lead (OVC-R11). Compares loaded actuals with the ledger and flags differences.

### PR-OVC-006 Explain

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Actuals Load Checker (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Actuals Load Checker (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel budget. Mark anything you are unsure of.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Actuals Load Checker (AIU-OVC-02). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Actuals Load Checker (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Data Integration Lead at OmniVibe. Use case: Actuals Load Checker (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OVC-03 Driver Plausibility Checker (Recommend)

Owner: Business Unit Finance Partner (OVC-R04). Flags driver values far outside history or peers and asks for a reason.

### PR-OVC-011 Explain

```
Role: you assist the Business Unit Finance Partner at OmniVibe. Use case: Driver Plausibility Checker (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Business Unit Finance Partner at OmniVibe. Use case: Driver Plausibility Checker (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the seasonal sales plan. Mark anything you are unsure of.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Business Unit Finance Partner at OmniVibe. Use case: Driver Plausibility Checker (AIU-OVC-03). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Business Unit Finance Partner at OmniVibe. Use case: Driver Plausibility Checker (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Business Unit Finance Partner at OmniVibe. Use case: Driver Plausibility Checker (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

## AIU-OVC-04 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Owner (OVC-A01). Produces a statistical forecast per line with confidence ranges, as a starting point.

### PR-OVC-016 Explain

```
Role: you assist the AI Forecast Model Owner at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the AI Forecast Model Owner at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketing spend plan. Mark anything you are unsure of.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the AI Forecast Model Owner at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-04). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the AI Forecast Model Owner at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the AI Forecast Model Owner at OmniVibe. Use case: Predictive Forecast Assistant (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

## AIU-OVC-05 Variance Narrator (Draft)

Owner: AI Variance Explanation Steward (OVC-A02). Drafts the explanation of differences between forecast, budget and actual.

### PR-OVC-021 Explain

```
Role: you assist the AI Variance Explanation Steward at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Variance Explanation Steward at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel budget. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Variance Explanation Steward at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Variance Explanation Steward at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Variance Explanation Steward at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

## AIU-OVC-06 Scenario Builder (Draft)

Owner: AI Scenario Reviewer (OVC-A03). Builds best, base and worst scenarios from agreed driver ranges.

### PR-OVC-026 Explain

```
Role: you assist the AI Scenario Reviewer at OmniVibe. Use case: Scenario Builder (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the AI Scenario Reviewer at OmniVibe. Use case: Scenario Builder (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the seasonal sales plan. Mark anything you are unsure of.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the AI Scenario Reviewer at OmniVibe. Use case: Scenario Builder (AIU-OVC-06). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the AI Scenario Reviewer at OmniVibe. Use case: Scenario Builder (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the AI Scenario Reviewer at OmniVibe. Use case: Scenario Builder (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

## AIU-OVC-07 Headcount Plan Reconciler (Monitor)

Owner: Workforce Planning Analyst (OVC-R07). Compares planned positions with HR records and flags gaps.

### PR-OVC-031 Explain

```
Role: you assist the Workforce Planning Analyst at OmniVibe. Use case: Headcount Plan Reconciler (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Workforce Planning Analyst at OmniVibe. Use case: Headcount Plan Reconciler (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketing spend plan. Mark anything you are unsure of.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Workforce Planning Analyst at OmniVibe. Use case: Headcount Plan Reconciler (AIU-OVC-07). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Workforce Planning Analyst at OmniVibe. Use case: Headcount Plan Reconciler (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Workforce Planning Analyst at OmniVibe. Use case: Headcount Plan Reconciler (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

## AIU-OVC-08 Pipeline Gap Finder (Recommend)

Owner: Revenue Planning Analyst (OVC-R06). Compares planned revenue with the sales pipeline and lists gaps.

### PR-OVC-036 Explain

```
Role: you assist the Revenue Planning Analyst at OmniVibe. Use case: Pipeline Gap Finder (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Revenue Planning Analyst at OmniVibe. Use case: Pipeline Gap Finder (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel budget. Mark anything you are unsure of.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Revenue Planning Analyst at OmniVibe. Use case: Pipeline Gap Finder (AIU-OVC-08). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Revenue Planning Analyst at OmniVibe. Use case: Pipeline Gap Finder (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Revenue Planning Analyst at OmniVibe. Use case: Pipeline Gap Finder (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

## AIU-OVC-09 Capex Benefit Tracker (Monitor)

Owner: Capex Planning Analyst (OVC-R08). Tracks approved capital projects against their stated benefits.

### PR-OVC-041 Explain

```
Role: you assist the Capex Planning Analyst at OmniVibe. Use case: Capex Benefit Tracker (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Capex Planning Analyst at OmniVibe. Use case: Capex Benefit Tracker (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the seasonal sales plan. Mark anything you are unsure of.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Capex Planning Analyst at OmniVibe. Use case: Capex Benefit Tracker (AIU-OVC-09). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Capex Planning Analyst at OmniVibe. Use case: Capex Benefit Tracker (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Capex Planning Analyst at OmniVibe. Use case: Capex Benefit Tracker (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

## AIU-OVC-10 Plan Approval Summariser (Draft)

Owner: Consolidation Lead (OVC-R09). Drafts a summary of changes between plan versions for approvers.

### PR-OVC-046 Explain

```
Role: you assist the Consolidation Lead at OmniVibe. Use case: Plan Approval Summariser (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Consolidation Lead at OmniVibe. Use case: Plan Approval Summariser (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketing spend plan. Mark anything you are unsure of.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Consolidation Lead at OmniVibe. Use case: Plan Approval Summariser (AIU-OVC-10). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Consolidation Lead at OmniVibe. Use case: Plan Approval Summariser (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Consolidation Lead at OmniVibe. Use case: Plan Approval Summariser (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

## AIU-OVC-11 Planning Measures Narrator (Draft)

Owner: Head of FP&A (OVC-R01). Drafts a reading of cycle time, accuracy and late inputs, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Head of FP&A at OmniVibe. Use case: Planning Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Head of FP&A at OmniVibe. Use case: Planning Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store and channel budget. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Head of FP&A at OmniVibe. Use case: Planning Measures Narrator (AIU-OVC-11). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Head of FP&A at OmniVibe. Use case: Planning Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Head of FP&A at OmniVibe. Use case: Planning Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

## AIU-OVC-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether forecasting or challenge rules treat some units less fairly than others.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the seasonal sales plan. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Check the draft below against store opening approval rules, marketing budget limits and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
