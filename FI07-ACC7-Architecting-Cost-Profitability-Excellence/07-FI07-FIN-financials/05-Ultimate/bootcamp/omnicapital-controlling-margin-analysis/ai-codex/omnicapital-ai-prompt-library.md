# OmniCapital AI prompt library (FI07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Unassigned Cost Watcher (Monitor)

Owner: Cost Accounting Lead (OCF-R02). Flags costs posted to default or suspense objects before close.

### PR-OCF-001 Explain

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Unassigned Cost Watcher (AIU-OCF-01). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Unassigned Cost Watcher (AIU-OCF-01). Using only the approved inputs below, draft the output for asset and wealth management entities for the funds transfer pricing result. Mark anything you are unsure of.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Unassigned Cost Watcher (AIU-OCF-01). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Unassigned Cost Watcher (AIU-OCF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Unassigned Cost Watcher (AIU-OCF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OCF-02 Cost Object Proposer (Recommend)

Owner: Cost Centre Manager (OCF-R06). Suggests the right cost object for a posting from its text and history.

### PR-OCF-006 Explain

```
Role: you assist the Cost Centre Manager at OmniCapital. Use case: Cost Object Proposer (AIU-OCF-02). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the Cost Centre Manager at OmniCapital. Use case: Cost Object Proposer (AIU-OCF-02). Using only the approved inputs below, draft the output for insurance entities for the branch cost report. Mark anything you are unsure of.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the Cost Centre Manager at OmniCapital. Use case: Cost Object Proposer (AIU-OCF-02). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the Cost Centre Manager at OmniCapital. Use case: Cost Object Proposer (AIU-OCF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the Cost Centre Manager at OmniCapital. Use case: Cost Object Proposer (AIU-OCF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

## AIU-OCF-03 Allocation Checker (Monitor)

Owner: Cost Accounting Lead (OCF-R02). Checks that allocation senders clear and receivers look normal.

### PR-OCF-011 Explain

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Allocation Checker (AIU-OCF-03). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Allocation Checker (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking entities for the product profitability by account type. Mark anything you are unsure of.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Allocation Checker (AIU-OCF-03). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Allocation Checker (AIU-OCF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the Cost Accounting Lead at OmniCapital. Use case: Allocation Checker (AIU-OCF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OCF-04 Driver Suggestion Assistant (Recommend)

Owner: AI Allocation Driver Reviewer (OCF-A03). Suggests allocation drivers that better match actual usage, with evidence.

### PR-OCF-016 Explain

```
Role: you assist the AI Allocation Driver Reviewer at OmniCapital. Use case: Driver Suggestion Assistant (AIU-OCF-04). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the AI Allocation Driver Reviewer at OmniCapital. Use case: Driver Suggestion Assistant (AIU-OCF-04). Using only the approved inputs below, draft the output for asset and wealth management entities for the funds transfer pricing result. Mark anything you are unsure of.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the AI Allocation Driver Reviewer at OmniCapital. Use case: Driver Suggestion Assistant (AIU-OCF-04). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the AI Allocation Driver Reviewer at OmniCapital. Use case: Driver Suggestion Assistant (AIU-OCF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the AI Allocation Driver Reviewer at OmniCapital. Use case: Driver Suggestion Assistant (AIU-OCF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

## AIU-OCF-05 Variance Narrator (Draft)

Owner: Product Costing Analyst (OCF-R03). Drafts the explanation of cost variances by price, quantity and efficiency.

### PR-OCF-021 Explain

```
Role: you assist the Product Costing Analyst at OmniCapital. Use case: Variance Narrator (AIU-OCF-05). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Product Costing Analyst at OmniCapital. Use case: Variance Narrator (AIU-OCF-05). Using only the approved inputs below, draft the output for insurance entities for the branch cost report. Mark anything you are unsure of.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Product Costing Analyst at OmniCapital. Use case: Variance Narrator (AIU-OCF-05). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Product Costing Analyst at OmniCapital. Use case: Variance Narrator (AIU-OCF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Product Costing Analyst at OmniCapital. Use case: Variance Narrator (AIU-OCF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

## AIU-OCF-06 Budget Overrun Watcher (Monitor)

Owner: Project Controller (OCF-R05). Warns when orders or projects near their budget.

### PR-OCF-026 Explain

```
Role: you assist the Project Controller at OmniCapital. Use case: Budget Overrun Watcher (AIU-OCF-06). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Project Controller at OmniCapital. Use case: Budget Overrun Watcher (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking entities for the product profitability by account type. Mark anything you are unsure of.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Project Controller at OmniCapital. Use case: Budget Overrun Watcher (AIU-OCF-06). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Project Controller at OmniCapital. Use case: Budget Overrun Watcher (AIU-OCF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Project Controller at OmniCapital. Use case: Budget Overrun Watcher (AIU-OCF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

## AIU-OCF-07 Margin Bridge Drafter (Draft)

Owner: AI Margin Explanation Steward (OCF-A02). Drafts the margin bridge from price, volume, mix and cost.

### PR-OCF-031 Explain

```
Role: you assist the AI Margin Explanation Steward at OmniCapital. Use case: Margin Bridge Drafter (AIU-OCF-07). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the AI Margin Explanation Steward at OmniCapital. Use case: Margin Bridge Drafter (AIU-OCF-07). Using only the approved inputs below, draft the output for asset and wealth management entities for the funds transfer pricing result. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the AI Margin Explanation Steward at OmniCapital. Use case: Margin Bridge Drafter (AIU-OCF-07). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the AI Margin Explanation Steward at OmniCapital. Use case: Margin Bridge Drafter (AIU-OCF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the AI Margin Explanation Steward at OmniCapital. Use case: Margin Bridge Drafter (AIU-OCF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

## AIU-OCF-08 Cost Anomaly Detector (Monitor)

Owner: AI Cost Anomaly Owner (OCF-A01). Flags unusual costs by amount, object or timing.

### PR-OCF-036 Explain

```
Role: you assist the AI Cost Anomaly Owner at OmniCapital. Use case: Cost Anomaly Detector (AIU-OCF-08). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the AI Cost Anomaly Owner at OmniCapital. Use case: Cost Anomaly Detector (AIU-OCF-08). Using only the approved inputs below, draft the output for insurance entities for the branch cost report. Mark anything you are unsure of.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the AI Cost Anomaly Owner at OmniCapital. Use case: Cost Anomaly Detector (AIU-OCF-08). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the AI Cost Anomaly Owner at OmniCapital. Use case: Cost Anomaly Detector (AIU-OCF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the AI Cost Anomaly Owner at OmniCapital. Use case: Cost Anomaly Detector (AIU-OCF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

## AIU-OCF-09 Transfer Price Checker (Monitor)

Owner: Transfer Pricing Lead (OCF-R07). Compares intercompany prices with the policy and flags exceptions.

### PR-OCF-041 Explain

```
Role: you assist the Transfer Pricing Lead at OmniCapital. Use case: Transfer Price Checker (AIU-OCF-09). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the Transfer Pricing Lead at OmniCapital. Use case: Transfer Price Checker (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking entities for the product profitability by account type. Mark anything you are unsure of.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the Transfer Pricing Lead at OmniCapital. Use case: Transfer Price Checker (AIU-OCF-09). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the Transfer Pricing Lead at OmniCapital. Use case: Transfer Price Checker (AIU-OCF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the Transfer Pricing Lead at OmniCapital. Use case: Transfer Price Checker (AIU-OCF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

## AIU-OCF-10 Dormant Object Finder (Recommend)

Owner: Master Data Steward (OCF-R08). Lists cost objects with no postings that could be closed.

### PR-OCF-046 Explain

```
Role: you assist the Master Data Steward at OmniCapital. Use case: Dormant Object Finder (AIU-OCF-10). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Master Data Steward at OmniCapital. Use case: Dormant Object Finder (AIU-OCF-10). Using only the approved inputs below, draft the output for asset and wealth management entities for the funds transfer pricing result. Mark anything you are unsure of.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Master Data Steward at OmniCapital. Use case: Dormant Object Finder (AIU-OCF-10). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Master Data Steward at OmniCapital. Use case: Dormant Object Finder (AIU-OCF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Master Data Steward at OmniCapital. Use case: Dormant Object Finder (AIU-OCF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

## AIU-OCF-11 Cost Measures Narrator (Draft)

Owner: Head of Controlling (OCF-R01). Drafts a reading of unassigned costs, cycle time and variances, labelling scenario and measured figures.

### PR-OCF-051 Explain

```
Role: you assist the Head of Controlling at OmniCapital. Use case: Cost Measures Narrator (AIU-OCF-11). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Head of Controlling at OmniCapital. Use case: Cost Measures Narrator (AIU-OCF-11). Using only the approved inputs below, draft the output for insurance entities for the branch cost report. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Head of Controlling at OmniCapital. Use case: Cost Measures Narrator (AIU-OCF-11). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Head of Controlling at OmniCapital. Use case: Cost Measures Narrator (AIU-OCF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Head of Controlling at OmniCapital. Use case: Cost Measures Narrator (AIU-OCF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

## AIU-OCF-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A04). Checks whether allocations burden some units more than their usage supports.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Unit Fairness Auditor (AIU-OCF-12). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Unit Fairness Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking entities for the product profitability by account type. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Unit Fairness Auditor (AIU-OCF-12). Check the draft below against funds transfer pricing policy, regulatory cost reporting and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Unit Fairness Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Unit Fairness Auditor (AIU-OCF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
