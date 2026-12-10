# OmniConnect AI prompt library (FI06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Late Input Watcher (Monitor)

Owner: Planning Process Lead (OCN-R02). Watches the planning calendar and flags late or missing inputs by owner.

### PR-OCN-001 Explain

```
Role: you assist the Planning Process Lead at OmniConnect. Use case: Late Input Watcher (AIU-OCN-01). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Planning Process Lead at OmniConnect. Use case: Late Input Watcher (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content spend budget. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Planning Process Lead at OmniConnect. Use case: Late Input Watcher (AIU-OCN-01). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Planning Process Lead at OmniConnect. Use case: Late Input Watcher (AIU-OCN-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Planning Process Lead at OmniConnect. Use case: Late Input Watcher (AIU-OCN-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

## AIU-OCN-02 Actuals Load Checker (Monitor)

Owner: Data Integration Lead (OCN-R11). Compares loaded actuals with the ledger and flags differences.

### PR-OCN-006 Explain

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Actuals Load Checker (AIU-OCN-02). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Actuals Load Checker (AIU-OCN-02). Using only the approved inputs below, draft the output for media and content entities for the network capex plan. Mark anything you are unsure of.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Actuals Load Checker (AIU-OCN-02). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Actuals Load Checker (AIU-OCN-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the Data Integration Lead at OmniConnect. Use case: Actuals Load Checker (AIU-OCN-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OCN-03 Driver Plausibility Checker (Recommend)

Owner: Business Unit Finance Partner (OCN-R04). Flags driver values far outside history or peers and asks for a reason.

### PR-OCN-011 Explain

```
Role: you assist the Business Unit Finance Partner at OmniConnect. Use case: Driver Plausibility Checker (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the Business Unit Finance Partner at OmniConnect. Use case: Driver Plausibility Checker (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber and revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the Business Unit Finance Partner at OmniConnect. Use case: Driver Plausibility Checker (AIU-OCN-03). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the Business Unit Finance Partner at OmniConnect. Use case: Driver Plausibility Checker (AIU-OCN-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the Business Unit Finance Partner at OmniConnect. Use case: Driver Plausibility Checker (AIU-OCN-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

## AIU-OCN-04 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Owner (OCN-A01). Produces a statistical forecast per line with confidence ranges, as a starting point.

### PR-OCN-016 Explain

```
Role: you assist the AI Forecast Model Owner at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-04). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the AI Forecast Model Owner at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content spend budget. Mark anything you are unsure of.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the AI Forecast Model Owner at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-04). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the AI Forecast Model Owner at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the AI Forecast Model Owner at OmniConnect. Use case: Predictive Forecast Assistant (AIU-OCN-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

## AIU-OCN-05 Variance Narrator (Draft)

Owner: AI Variance Explanation Steward (OCN-A02). Drafts the explanation of differences between forecast, budget and actual.

### PR-OCN-021 Explain

```
Role: you assist the AI Variance Explanation Steward at OmniConnect. Use case: Variance Narrator (AIU-OCN-05). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the AI Variance Explanation Steward at OmniConnect. Use case: Variance Narrator (AIU-OCN-05). Using only the approved inputs below, draft the output for media and content entities for the network capex plan. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the AI Variance Explanation Steward at OmniConnect. Use case: Variance Narrator (AIU-OCN-05). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the AI Variance Explanation Steward at OmniConnect. Use case: Variance Narrator (AIU-OCN-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the AI Variance Explanation Steward at OmniConnect. Use case: Variance Narrator (AIU-OCN-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

## AIU-OCN-06 Scenario Builder (Draft)

Owner: AI Scenario Reviewer (OCN-A03). Builds best, base and worst scenarios from agreed driver ranges.

### PR-OCN-026 Explain

```
Role: you assist the AI Scenario Reviewer at OmniConnect. Use case: Scenario Builder (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the AI Scenario Reviewer at OmniConnect. Use case: Scenario Builder (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber and revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the AI Scenario Reviewer at OmniConnect. Use case: Scenario Builder (AIU-OCN-06). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the AI Scenario Reviewer at OmniConnect. Use case: Scenario Builder (AIU-OCN-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the AI Scenario Reviewer at OmniConnect. Use case: Scenario Builder (AIU-OCN-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

## AIU-OCN-07 Headcount Plan Reconciler (Monitor)

Owner: Workforce Planning Analyst (OCN-R07). Compares planned positions with HR records and flags gaps.

### PR-OCN-031 Explain

```
Role: you assist the Workforce Planning Analyst at OmniConnect. Use case: Headcount Plan Reconciler (AIU-OCN-07). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the Workforce Planning Analyst at OmniConnect. Use case: Headcount Plan Reconciler (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content spend budget. Mark anything you are unsure of.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the Workforce Planning Analyst at OmniConnect. Use case: Headcount Plan Reconciler (AIU-OCN-07). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the Workforce Planning Analyst at OmniConnect. Use case: Headcount Plan Reconciler (AIU-OCN-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the Workforce Planning Analyst at OmniConnect. Use case: Headcount Plan Reconciler (AIU-OCN-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

## AIU-OCN-08 Pipeline Gap Finder (Recommend)

Owner: Revenue Planning Analyst (OCN-R06). Compares planned revenue with the sales pipeline and lists gaps.

### PR-OCN-036 Explain

```
Role: you assist the Revenue Planning Analyst at OmniConnect. Use case: Pipeline Gap Finder (AIU-OCN-08). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Revenue Planning Analyst at OmniConnect. Use case: Pipeline Gap Finder (AIU-OCN-08). Using only the approved inputs below, draft the output for media and content entities for the network capex plan. Mark anything you are unsure of.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Revenue Planning Analyst at OmniConnect. Use case: Pipeline Gap Finder (AIU-OCN-08). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Revenue Planning Analyst at OmniConnect. Use case: Pipeline Gap Finder (AIU-OCN-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Revenue Planning Analyst at OmniConnect. Use case: Pipeline Gap Finder (AIU-OCN-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

## AIU-OCN-09 Capex Benefit Tracker (Monitor)

Owner: Capex Planning Analyst (OCN-R08). Tracks approved capital projects against their stated benefits.

### PR-OCN-041 Explain

```
Role: you assist the Capex Planning Analyst at OmniConnect. Use case: Capex Benefit Tracker (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the Capex Planning Analyst at OmniConnect. Use case: Capex Benefit Tracker (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber and revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the Capex Planning Analyst at OmniConnect. Use case: Capex Benefit Tracker (AIU-OCN-09). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the Capex Planning Analyst at OmniConnect. Use case: Capex Benefit Tracker (AIU-OCN-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the Capex Planning Analyst at OmniConnect. Use case: Capex Benefit Tracker (AIU-OCN-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

## AIU-OCN-10 Plan Approval Summariser (Draft)

Owner: Consolidation Lead (OCN-R09). Drafts a summary of changes between plan versions for approvers.

### PR-OCN-046 Explain

```
Role: you assist the Consolidation Lead at OmniConnect. Use case: Plan Approval Summariser (AIU-OCN-10). Explain in plain words what this use case does for media and content entities, and list what it must never do.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Consolidation Lead at OmniConnect. Use case: Plan Approval Summariser (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity entities for the content spend budget. Mark anything you are unsure of.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Consolidation Lead at OmniConnect. Use case: Plan Approval Summariser (AIU-OCN-10). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Consolidation Lead at OmniConnect. Use case: Plan Approval Summariser (AIU-OCN-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Consolidation Lead at OmniConnect. Use case: Plan Approval Summariser (AIU-OCN-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

## AIU-OCN-11 Planning Measures Narrator (Draft)

Owner: Head of FP&A (OCN-R01). Drafts a reading of cycle time, accuracy and late inputs, labelling scenario and measured figures.

### PR-OCN-051 Explain

```
Role: you assist the Head of FP&A at OmniConnect. Use case: Planning Measures Narrator (AIU-OCN-11). Explain in plain words what this use case does for mobile and fixed network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the Head of FP&A at OmniConnect. Use case: Planning Measures Narrator (AIU-OCN-11). Using only the approved inputs below, draft the output for media and content entities for the network capex plan. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the Head of FP&A at OmniConnect. Use case: Planning Measures Narrator (AIU-OCN-11). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the Head of FP&A at OmniConnect. Use case: Planning Measures Narrator (AIU-OCN-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the Head of FP&A at OmniConnect. Use case: Planning Measures Narrator (AIU-OCN-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

## AIU-OCN-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A04). Checks whether forecasting or challenge rules treat some units less fairly than others.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity entities, and list what it must never do.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and fixed network entities for the subscriber and revenue plan. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Check the draft below against capex approval limits, content spend approval and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Unit Fairness Auditor (AIU-OCN-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
