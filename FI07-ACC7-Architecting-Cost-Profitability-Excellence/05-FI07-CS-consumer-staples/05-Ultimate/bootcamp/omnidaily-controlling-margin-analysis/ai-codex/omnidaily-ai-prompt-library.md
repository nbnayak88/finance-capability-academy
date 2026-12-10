# OmniDaily AI prompt library (FI07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Unassigned Cost Watcher (Monitor)

Owner: Cost Accounting Lead (ODG-R02). Flags costs posted to default or suspense objects before close.

### PR-ODG-001 Explain

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Unassigned Cost Watcher (AIU-ODG-01). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Unassigned Cost Watcher (AIU-ODG-01). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade spend profitability. Mark anything you are unsure of.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Unassigned Cost Watcher (AIU-ODG-01). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Unassigned Cost Watcher (AIU-ODG-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Unassigned Cost Watcher (AIU-ODG-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-ODG-02 Cost Object Proposer (Recommend)

Owner: Cost Centre Manager (ODG-R06). Suggests the right cost object for a posting from its text and history.

### PR-ODG-006 Explain

```
Role: you assist the Cost Centre Manager at OmniDaily. Use case: Cost Object Proposer (AIU-ODG-02). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Cost Centre Manager at OmniDaily. Use case: Cost Object Proposer (AIU-ODG-02). Using only the approved inputs below, draft the output for home and personal care entities for the cost-to-serve by retailer. Mark anything you are unsure of.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Cost Centre Manager at OmniDaily. Use case: Cost Object Proposer (AIU-ODG-02). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Cost Centre Manager at OmniDaily. Use case: Cost Object Proposer (AIU-ODG-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Cost Centre Manager at OmniDaily. Use case: Cost Object Proposer (AIU-ODG-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

## AIU-ODG-03 Allocation Checker (Monitor)

Owner: Cost Accounting Lead (ODG-R02). Checks that allocation senders clear and receivers look normal.

### PR-ODG-011 Explain

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Allocation Checker (AIU-ODG-03). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Allocation Checker (AIU-ODG-03). Using only the approved inputs below, draft the output for food and beverage plants for the margin by brand and pack. Mark anything you are unsure of.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Allocation Checker (AIU-ODG-03). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Allocation Checker (AIU-ODG-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Cost Accounting Lead at OmniDaily. Use case: Allocation Checker (AIU-ODG-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-ODG-04 Driver Suggestion Assistant (Recommend)

Owner: AI Allocation Driver Reviewer (ODG-A03). Suggests allocation drivers that better match actual usage, with evidence.

### PR-ODG-016 Explain

```
Role: you assist the AI Allocation Driver Reviewer at OmniDaily. Use case: Driver Suggestion Assistant (AIU-ODG-04). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the AI Allocation Driver Reviewer at OmniDaily. Use case: Driver Suggestion Assistant (AIU-ODG-04). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade spend profitability. Mark anything you are unsure of.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the AI Allocation Driver Reviewer at OmniDaily. Use case: Driver Suggestion Assistant (AIU-ODG-04). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the AI Allocation Driver Reviewer at OmniDaily. Use case: Driver Suggestion Assistant (AIU-ODG-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the AI Allocation Driver Reviewer at OmniDaily. Use case: Driver Suggestion Assistant (AIU-ODG-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

## AIU-ODG-05 Variance Narrator (Draft)

Owner: Product Costing Analyst (ODG-R03). Drafts the explanation of cost variances by price, quantity and efficiency.

### PR-ODG-021 Explain

```
Role: you assist the Product Costing Analyst at OmniDaily. Use case: Variance Narrator (AIU-ODG-05). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the Product Costing Analyst at OmniDaily. Use case: Variance Narrator (AIU-ODG-05). Using only the approved inputs below, draft the output for home and personal care entities for the cost-to-serve by retailer. Mark anything you are unsure of.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the Product Costing Analyst at OmniDaily. Use case: Variance Narrator (AIU-ODG-05). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the Product Costing Analyst at OmniDaily. Use case: Variance Narrator (AIU-ODG-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the Product Costing Analyst at OmniDaily. Use case: Variance Narrator (AIU-ODG-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

## AIU-ODG-06 Budget Overrun Watcher (Monitor)

Owner: Project Controller (ODG-R05). Warns when orders or projects near their budget.

### PR-ODG-026 Explain

```
Role: you assist the Project Controller at OmniDaily. Use case: Budget Overrun Watcher (AIU-ODG-06). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Project Controller at OmniDaily. Use case: Budget Overrun Watcher (AIU-ODG-06). Using only the approved inputs below, draft the output for food and beverage plants for the margin by brand and pack. Mark anything you are unsure of.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Project Controller at OmniDaily. Use case: Budget Overrun Watcher (AIU-ODG-06). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Project Controller at OmniDaily. Use case: Budget Overrun Watcher (AIU-ODG-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Project Controller at OmniDaily. Use case: Budget Overrun Watcher (AIU-ODG-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

## AIU-ODG-07 Margin Bridge Drafter (Draft)

Owner: AI Margin Explanation Steward (ODG-A02). Drafts the margin bridge from price, volume, mix and cost.

### PR-ODG-031 Explain

```
Role: you assist the AI Margin Explanation Steward at OmniDaily. Use case: Margin Bridge Drafter (AIU-ODG-07). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the AI Margin Explanation Steward at OmniDaily. Use case: Margin Bridge Drafter (AIU-ODG-07). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade spend profitability. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the AI Margin Explanation Steward at OmniDaily. Use case: Margin Bridge Drafter (AIU-ODG-07). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the AI Margin Explanation Steward at OmniDaily. Use case: Margin Bridge Drafter (AIU-ODG-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the AI Margin Explanation Steward at OmniDaily. Use case: Margin Bridge Drafter (AIU-ODG-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

## AIU-ODG-08 Cost Anomaly Detector (Monitor)

Owner: AI Cost Anomaly Owner (ODG-A01). Flags unusual costs by amount, object or timing.

### PR-ODG-036 Explain

```
Role: you assist the AI Cost Anomaly Owner at OmniDaily. Use case: Cost Anomaly Detector (AIU-ODG-08). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the AI Cost Anomaly Owner at OmniDaily. Use case: Cost Anomaly Detector (AIU-ODG-08). Using only the approved inputs below, draft the output for home and personal care entities for the cost-to-serve by retailer. Mark anything you are unsure of.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the AI Cost Anomaly Owner at OmniDaily. Use case: Cost Anomaly Detector (AIU-ODG-08). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the AI Cost Anomaly Owner at OmniDaily. Use case: Cost Anomaly Detector (AIU-ODG-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the AI Cost Anomaly Owner at OmniDaily. Use case: Cost Anomaly Detector (AIU-ODG-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

## AIU-ODG-09 Transfer Price Checker (Monitor)

Owner: Transfer Pricing Lead (ODG-R07). Compares intercompany prices with the policy and flags exceptions.

### PR-ODG-041 Explain

```
Role: you assist the Transfer Pricing Lead at OmniDaily. Use case: Transfer Price Checker (AIU-ODG-09). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Transfer Pricing Lead at OmniDaily. Use case: Transfer Price Checker (AIU-ODG-09). Using only the approved inputs below, draft the output for food and beverage plants for the margin by brand and pack. Mark anything you are unsure of.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Transfer Pricing Lead at OmniDaily. Use case: Transfer Price Checker (AIU-ODG-09). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Transfer Pricing Lead at OmniDaily. Use case: Transfer Price Checker (AIU-ODG-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Transfer Pricing Lead at OmniDaily. Use case: Transfer Price Checker (AIU-ODG-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

## AIU-ODG-10 Dormant Object Finder (Recommend)

Owner: Master Data Steward (ODG-R08). Lists cost objects with no postings that could be closed.

### PR-ODG-046 Explain

```
Role: you assist the Master Data Steward at OmniDaily. Use case: Dormant Object Finder (AIU-ODG-10). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Master Data Steward at OmniDaily. Use case: Dormant Object Finder (AIU-ODG-10). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the trade spend profitability. Mark anything you are unsure of.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Master Data Steward at OmniDaily. Use case: Dormant Object Finder (AIU-ODG-10). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Master Data Steward at OmniDaily. Use case: Dormant Object Finder (AIU-ODG-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Master Data Steward at OmniDaily. Use case: Dormant Object Finder (AIU-ODG-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

## AIU-ODG-11 Cost Measures Narrator (Draft)

Owner: Head of Controlling (ODG-R01). Drafts a reading of unassigned costs, cycle time and variances, labelling scenario and measured figures.

### PR-ODG-051 Explain

```
Role: you assist the Head of Controlling at OmniDaily. Use case: Cost Measures Narrator (AIU-ODG-11). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Head of Controlling at OmniDaily. Use case: Cost Measures Narrator (AIU-ODG-11). Using only the approved inputs below, draft the output for home and personal care entities for the cost-to-serve by retailer. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Head of Controlling at OmniDaily. Use case: Cost Measures Narrator (AIU-ODG-11). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Head of Controlling at OmniDaily. Use case: Cost Measures Narrator (AIU-ODG-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Head of Controlling at OmniDaily. Use case: Cost Measures Narrator (AIU-ODG-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

## AIU-ODG-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether allocations burden some units more than their usage supports.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for food and beverage plants for the margin by brand and pack. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Unit Fairness Auditor (AIU-ODG-12). Check the draft below against brand costing rules, trade spend approval limits and allocation approval. List each problem with the line it affects.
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
