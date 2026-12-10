# OmniVerse AI prompt library (FI06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Late Input Watcher (Monitor)

Owner: Planning Process Lead (OVE-R02). Watches the planning calendar and flags late or missing inputs by owner.

### PR-OVE-001 Explain

```
Role: you assist the Planning Process Lead at OmniVerse. Use case: Late Input Watcher (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Planning Process Lead at OmniVerse. Use case: Late Input Watcher (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the price-scenario forecast. Mark anything you are unsure of.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Planning Process Lead at OmniVerse. Use case: Late Input Watcher (AIU-OVE-01). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Planning Process Lead at OmniVerse. Use case: Late Input Watcher (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Planning Process Lead at OmniVerse. Use case: Late Input Watcher (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a deadline. Alerts only; the process lead acts.

Human check: Planning Process Lead reviews the output before any use.

## AIU-OVE-02 Actuals Load Checker (Monitor)

Owner: Data Integration Lead (OVE-R11). Compares loaded actuals with the ledger and flags differences.

### PR-OVE-006 Explain

```
Role: you assist the Data Integration Lead at OmniVerse. Use case: Actuals Load Checker (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Data Integration Lead at OmniVerse. Use case: Actuals Load Checker (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the drilling and maintenance capex plan. Mark anything you are unsure of.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Data Integration Lead at OmniVerse. Use case: Actuals Load Checker (AIU-OVE-02). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Data Integration Lead at OmniVerse. Use case: Actuals Load Checker (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Data Integration Lead at OmniVerse. Use case: Actuals Load Checker (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change loaded data. Reports only; a person fixes the load.

Human check: Data Integration Lead reviews the output before any use.

## AIU-OVE-03 Driver Plausibility Checker (Recommend)

Owner: Business Unit Finance Partner (OVE-R04). Flags driver values far outside history or peers and asks for a reason.

### PR-OVE-011 Explain

```
Role: you assist the Business Unit Finance Partner at OmniVerse. Use case: Driver Plausibility Checker (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Business Unit Finance Partner at OmniVerse. Use case: Driver Plausibility Checker (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the annual operating budget. Mark anything you are unsure of.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Business Unit Finance Partner at OmniVerse. Use case: Driver Plausibility Checker (AIU-OVE-03). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Business Unit Finance Partner at OmniVerse. Use case: Driver Plausibility Checker (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Business Unit Finance Partner at OmniVerse. Use case: Driver Plausibility Checker (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a driver. The owner decides.

Human check: Business Unit Finance Partner reviews the output before any use.

## AIU-OVE-04 Predictive Forecast Assistant (Recommend)

Owner: AI Forecast Model Owner (OVE-A01). Produces a statistical forecast per line with confidence ranges, as a starting point.

### PR-OVE-016 Explain

```
Role: you assist the AI Forecast Model Owner at OmniVerse. Use case: Predictive Forecast Assistant (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the AI Forecast Model Owner at OmniVerse. Use case: Predictive Forecast Assistant (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the price-scenario forecast. Mark anything you are unsure of.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the AI Forecast Model Owner at OmniVerse. Use case: Predictive Forecast Assistant (AIU-OVE-04). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the AI Forecast Model Owner at OmniVerse. Use case: Predictive Forecast Assistant (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the AI Forecast Model Owner at OmniVerse. Use case: Predictive Forecast Assistant (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace the owner's forecast. Owners confirm or override.

Human check: AI Forecast Model Owner reviews the output before any use.

## AIU-OVE-05 Variance Narrator (Draft)

Owner: AI Variance Explanation Steward (OVE-A02). Drafts the explanation of differences between forecast, budget and actual.

### PR-OVE-021 Explain

```
Role: you assist the AI Variance Explanation Steward at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the AI Variance Explanation Steward at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the drilling and maintenance capex plan. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the AI Variance Explanation Steward at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the AI Variance Explanation Steward at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the AI Variance Explanation Steward at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. Uses supplied figures; the partner checks.

Human check: AI Variance Explanation Steward reviews the output before any use.

## AIU-OVE-06 Scenario Builder (Draft)

Owner: AI Scenario Reviewer (OVE-A03). Builds best, base and worst scenarios from agreed driver ranges.

### PR-OVE-026 Explain

```
Role: you assist the AI Scenario Reviewer at OmniVerse. Use case: Scenario Builder (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the AI Scenario Reviewer at OmniVerse. Use case: Scenario Builder (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the annual operating budget. Mark anything you are unsure of.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the AI Scenario Reviewer at OmniVerse. Use case: Scenario Builder (AIU-OVE-06). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the AI Scenario Reviewer at OmniVerse. Use case: Scenario Builder (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the AI Scenario Reviewer at OmniVerse. Use case: Scenario Builder (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the approved plan. Scenarios stay labelled and separate.

Human check: AI Scenario Reviewer reviews the output before any use.

## AIU-OVE-07 Headcount Plan Reconciler (Monitor)

Owner: Workforce Planning Analyst (OVE-R07). Compares planned positions with HR records and flags gaps.

### PR-OVE-031 Explain

```
Role: you assist the Workforce Planning Analyst at OmniVerse. Use case: Headcount Plan Reconciler (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Workforce Planning Analyst at OmniVerse. Use case: Headcount Plan Reconciler (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the price-scenario forecast. Mark anything you are unsure of.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Workforce Planning Analyst at OmniVerse. Use case: Headcount Plan Reconciler (AIU-OVE-07). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Workforce Planning Analyst at OmniVerse. Use case: Headcount Plan Reconciler (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Workforce Planning Analyst at OmniVerse. Use case: Headcount Plan Reconciler (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create or close a position. Reports only.

Human check: Workforce Planning Analyst reviews the output before any use.

## AIU-OVE-08 Pipeline Gap Finder (Recommend)

Owner: Revenue Planning Analyst (OVE-R06). Compares planned revenue with the sales pipeline and lists gaps.

### PR-OVE-036 Explain

```
Role: you assist the Revenue Planning Analyst at OmniVerse. Use case: Pipeline Gap Finder (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Revenue Planning Analyst at OmniVerse. Use case: Pipeline Gap Finder (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the drilling and maintenance capex plan. Mark anything you are unsure of.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Revenue Planning Analyst at OmniVerse. Use case: Pipeline Gap Finder (AIU-OVE-08). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Revenue Planning Analyst at OmniVerse. Use case: Pipeline Gap Finder (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Revenue Planning Analyst at OmniVerse. Use case: Pipeline Gap Finder (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the revenue plan. The analyst decides.

Human check: Revenue Planning Analyst reviews the output before any use.

## AIU-OVE-09 Capex Benefit Tracker (Monitor)

Owner: Capex Planning Analyst (OVE-R08). Tracks approved capital projects against their stated benefits.

### PR-OVE-041 Explain

```
Role: you assist the Capex Planning Analyst at OmniVerse. Use case: Capex Benefit Tracker (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Capex Planning Analyst at OmniVerse. Use case: Capex Benefit Tracker (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the annual operating budget. Mark anything you are unsure of.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Capex Planning Analyst at OmniVerse. Use case: Capex Benefit Tracker (AIU-OVE-09). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Capex Planning Analyst at OmniVerse. Use case: Capex Benefit Tracker (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Capex Planning Analyst at OmniVerse. Use case: Capex Benefit Tracker (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a project. Reports only; owners decide.

Human check: Capex Planning Analyst reviews the output before any use.

## AIU-OVE-10 Plan Approval Summariser (Draft)

Owner: Consolidation Lead (OVE-R09). Drafts a summary of changes between plan versions for approvers.

### PR-OVE-046 Explain

```
Role: you assist the Consolidation Lead at OmniVerse. Use case: Plan Approval Summariser (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Consolidation Lead at OmniVerse. Use case: Plan Approval Summariser (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the price-scenario forecast. Mark anything you are unsure of.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Consolidation Lead at OmniVerse. Use case: Plan Approval Summariser (AIU-OVE-10). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Consolidation Lead at OmniVerse. Use case: Plan Approval Summariser (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Consolidation Lead at OmniVerse. Use case: Plan Approval Summariser (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a plan. Approvers decide.

Human check: Consolidation Lead reviews the output before any use.

## AIU-OVE-11 Planning Measures Narrator (Draft)

Owner: Head of FP&A (OVE-R01). Drafts a reading of cycle time, accuracy and late inputs, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Head of FP&A at OmniVerse. Use case: Planning Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Head of FP&A at OmniVerse. Use case: Planning Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the drilling and maintenance capex plan. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Head of FP&A at OmniVerse. Use case: Planning Measures Narrator (AIU-OVE-11). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Head of FP&A at OmniVerse. Use case: Planning Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Head of FP&A at OmniVerse. Use case: Planning Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of FP&A reviews the output before any use.

## AIU-OVE-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether forecasting or challenge rules treat some units less fairly than others.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the annual operating budget. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Check the draft below against board capex approval limits, joint-venture budget approval rules and the group planning calendar. List each problem with the line it affects.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or target. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
