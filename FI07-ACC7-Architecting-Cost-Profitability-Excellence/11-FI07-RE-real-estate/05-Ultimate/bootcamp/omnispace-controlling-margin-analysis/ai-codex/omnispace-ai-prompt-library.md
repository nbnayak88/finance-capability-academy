# OmniSpace AI prompt library (FI07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Unassigned Cost Watcher (Monitor)

Owner: Cost Accounting Lead (OSP-R02). Flags costs posted to default or suspense objects before close.

### PR-OSP-001 Explain

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Unassigned Cost Watcher (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Unassigned Cost Watcher (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the development project cost. Mark anything you are unsure of.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Unassigned Cost Watcher (AIU-OSP-01). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Unassigned Cost Watcher (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Unassigned Cost Watcher (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OSP-02 Cost Object Proposer (Recommend)

Owner: Cost Centre Manager (OSP-R06). Suggests the right cost object for a posting from its text and history.

### PR-OSP-006 Explain

```
Role: you assist the Cost Centre Manager at OmniSpace. Use case: Cost Object Proposer (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Cost Centre Manager at OmniSpace. Use case: Cost Object Proposer (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocation. Mark anything you are unsure of.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Cost Centre Manager at OmniSpace. Use case: Cost Object Proposer (AIU-OSP-02). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Cost Centre Manager at OmniSpace. Use case: Cost Object Proposer (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Cost Centre Manager at OmniSpace. Use case: Cost Object Proposer (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

## AIU-OSP-03 Allocation Checker (Monitor)

Owner: Cost Accounting Lead (OSP-R02). Checks that allocation senders clear and receivers look normal.

### PR-OSP-011 Explain

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Allocation Checker (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Allocation Checker (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the net operating income by property. Mark anything you are unsure of.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Allocation Checker (AIU-OSP-03). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Allocation Checker (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Cost Accounting Lead at OmniSpace. Use case: Allocation Checker (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OSP-04 Driver Suggestion Assistant (Recommend)

Owner: AI Allocation Driver Reviewer (OSP-A03). Suggests allocation drivers that better match actual usage, with evidence.

### PR-OSP-016 Explain

```
Role: you assist the AI Allocation Driver Reviewer at OmniSpace. Use case: Driver Suggestion Assistant (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the AI Allocation Driver Reviewer at OmniSpace. Use case: Driver Suggestion Assistant (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the development project cost. Mark anything you are unsure of.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the AI Allocation Driver Reviewer at OmniSpace. Use case: Driver Suggestion Assistant (AIU-OSP-04). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the AI Allocation Driver Reviewer at OmniSpace. Use case: Driver Suggestion Assistant (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the AI Allocation Driver Reviewer at OmniSpace. Use case: Driver Suggestion Assistant (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

## AIU-OSP-05 Variance Narrator (Draft)

Owner: Product Costing Analyst (OSP-R03). Drafts the explanation of cost variances by price, quantity and efficiency.

### PR-OSP-021 Explain

```
Role: you assist the Product Costing Analyst at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Product Costing Analyst at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocation. Mark anything you are unsure of.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Product Costing Analyst at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Product Costing Analyst at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Product Costing Analyst at OmniSpace. Use case: Variance Narrator (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

## AIU-OSP-06 Budget Overrun Watcher (Monitor)

Owner: Project Controller (OSP-R05). Warns when orders or projects near their budget.

### PR-OSP-026 Explain

```
Role: you assist the Project Controller at OmniSpace. Use case: Budget Overrun Watcher (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Project Controller at OmniSpace. Use case: Budget Overrun Watcher (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the net operating income by property. Mark anything you are unsure of.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Project Controller at OmniSpace. Use case: Budget Overrun Watcher (AIU-OSP-06). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Project Controller at OmniSpace. Use case: Budget Overrun Watcher (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Project Controller at OmniSpace. Use case: Budget Overrun Watcher (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

## AIU-OSP-07 Margin Bridge Drafter (Draft)

Owner: AI Margin Explanation Steward (OSP-A02). Drafts the margin bridge from price, volume, mix and cost.

### PR-OSP-031 Explain

```
Role: you assist the AI Margin Explanation Steward at OmniSpace. Use case: Margin Bridge Drafter (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the AI Margin Explanation Steward at OmniSpace. Use case: Margin Bridge Drafter (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the development project cost. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the AI Margin Explanation Steward at OmniSpace. Use case: Margin Bridge Drafter (AIU-OSP-07). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the AI Margin Explanation Steward at OmniSpace. Use case: Margin Bridge Drafter (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the AI Margin Explanation Steward at OmniSpace. Use case: Margin Bridge Drafter (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

## AIU-OSP-08 Cost Anomaly Detector (Monitor)

Owner: AI Cost Anomaly Owner (OSP-A01). Flags unusual costs by amount, object or timing.

### PR-OSP-036 Explain

```
Role: you assist the AI Cost Anomaly Owner at OmniSpace. Use case: Cost Anomaly Detector (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the AI Cost Anomaly Owner at OmniSpace. Use case: Cost Anomaly Detector (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocation. Mark anything you are unsure of.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the AI Cost Anomaly Owner at OmniSpace. Use case: Cost Anomaly Detector (AIU-OSP-08). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the AI Cost Anomaly Owner at OmniSpace. Use case: Cost Anomaly Detector (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the AI Cost Anomaly Owner at OmniSpace. Use case: Cost Anomaly Detector (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

## AIU-OSP-09 Transfer Price Checker (Monitor)

Owner: Transfer Pricing Lead (OSP-R07). Compares intercompany prices with the policy and flags exceptions.

### PR-OSP-041 Explain

```
Role: you assist the Transfer Pricing Lead at OmniSpace. Use case: Transfer Price Checker (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Transfer Pricing Lead at OmniSpace. Use case: Transfer Price Checker (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the net operating income by property. Mark anything you are unsure of.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Transfer Pricing Lead at OmniSpace. Use case: Transfer Price Checker (AIU-OSP-09). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Transfer Pricing Lead at OmniSpace. Use case: Transfer Price Checker (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Transfer Pricing Lead at OmniSpace. Use case: Transfer Price Checker (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

## AIU-OSP-10 Dormant Object Finder (Recommend)

Owner: Master Data Steward (OSP-R08). Lists cost objects with no postings that could be closed.

### PR-OSP-046 Explain

```
Role: you assist the Master Data Steward at OmniSpace. Use case: Dormant Object Finder (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Master Data Steward at OmniSpace. Use case: Dormant Object Finder (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the development project cost. Mark anything you are unsure of.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Master Data Steward at OmniSpace. Use case: Dormant Object Finder (AIU-OSP-10). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Master Data Steward at OmniSpace. Use case: Dormant Object Finder (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Master Data Steward at OmniSpace. Use case: Dormant Object Finder (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

## AIU-OSP-11 Cost Measures Narrator (Draft)

Owner: Head of Controlling (OSP-R01). Drafts a reading of unassigned costs, cycle time and variances, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Head of Controlling at OmniSpace. Use case: Cost Measures Narrator (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Head of Controlling at OmniSpace. Use case: Cost Measures Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocation. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Head of Controlling at OmniSpace. Use case: Cost Measures Narrator (AIU-OSP-11). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Head of Controlling at OmniSpace. Use case: Cost Measures Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Head of Controlling at OmniSpace. Use case: Cost Measures Narrator (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

## AIU-OSP-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether allocations burden some units more than their usage supports.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the net operating income by property. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Check the draft below against lease service charge rules, development budget approval and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Unit Fairness Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
