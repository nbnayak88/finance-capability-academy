# OmniGrid AI prompt library (FI07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Unassigned Cost Watcher (Monitor)

Owner: Cost Accounting Lead (OGU-R02). Flags costs posted to default or suspense objects before close.

### PR-OGU-001 Explain

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Unassigned Cost Watcher (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Unassigned Cost Watcher (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated versus unregulated split. Mark anything you are unsure of.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Unassigned Cost Watcher (AIU-OGU-01). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Unassigned Cost Watcher (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Unassigned Cost Watcher (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OGU-02 Cost Object Proposer (Recommend)

Owner: Cost Centre Manager (OGU-R06). Suggests the right cost object for a posting from its text and history.

### PR-OGU-006 Explain

```
Role: you assist the Cost Centre Manager at OmniGrid. Use case: Cost Object Proposer (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Cost Centre Manager at OmniGrid. Use case: Cost Object Proposer (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the asset cost allocation. Mark anything you are unsure of.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Cost Centre Manager at OmniGrid. Use case: Cost Object Proposer (AIU-OGU-02). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Cost Centre Manager at OmniGrid. Use case: Cost Object Proposer (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Cost Centre Manager at OmniGrid. Use case: Cost Object Proposer (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

## AIU-OGU-03 Allocation Checker (Monitor)

Owner: Cost Accounting Lead (OGU-R02). Checks that allocation senders clear and receivers look normal.

### PR-OGU-011 Explain

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Allocation Checker (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Allocation Checker (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the cost per regulated service. Mark anything you are unsure of.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Allocation Checker (AIU-OGU-03). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Allocation Checker (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the Cost Accounting Lead at OmniGrid. Use case: Allocation Checker (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OGU-04 Driver Suggestion Assistant (Recommend)

Owner: AI Allocation Driver Reviewer (OGU-A03). Suggests allocation drivers that better match actual usage, with evidence.

### PR-OGU-016 Explain

```
Role: you assist the AI Allocation Driver Reviewer at OmniGrid. Use case: Driver Suggestion Assistant (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the AI Allocation Driver Reviewer at OmniGrid. Use case: Driver Suggestion Assistant (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated versus unregulated split. Mark anything you are unsure of.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the AI Allocation Driver Reviewer at OmniGrid. Use case: Driver Suggestion Assistant (AIU-OGU-04). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the AI Allocation Driver Reviewer at OmniGrid. Use case: Driver Suggestion Assistant (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the AI Allocation Driver Reviewer at OmniGrid. Use case: Driver Suggestion Assistant (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

## AIU-OGU-05 Variance Narrator (Draft)

Owner: Product Costing Analyst (OGU-R03). Drafts the explanation of cost variances by price, quantity and efficiency.

### PR-OGU-021 Explain

```
Role: you assist the Product Costing Analyst at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Product Costing Analyst at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the asset cost allocation. Mark anything you are unsure of.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Product Costing Analyst at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Product Costing Analyst at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Product Costing Analyst at OmniGrid. Use case: Variance Narrator (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

## AIU-OGU-06 Budget Overrun Watcher (Monitor)

Owner: Project Controller (OGU-R05). Warns when orders or projects near their budget.

### PR-OGU-026 Explain

```
Role: you assist the Project Controller at OmniGrid. Use case: Budget Overrun Watcher (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Project Controller at OmniGrid. Use case: Budget Overrun Watcher (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the cost per regulated service. Mark anything you are unsure of.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Project Controller at OmniGrid. Use case: Budget Overrun Watcher (AIU-OGU-06). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Project Controller at OmniGrid. Use case: Budget Overrun Watcher (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Project Controller at OmniGrid. Use case: Budget Overrun Watcher (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

## AIU-OGU-07 Margin Bridge Drafter (Draft)

Owner: AI Margin Explanation Steward (OGU-A02). Drafts the margin bridge from price, volume, mix and cost.

### PR-OGU-031 Explain

```
Role: you assist the AI Margin Explanation Steward at OmniGrid. Use case: Margin Bridge Drafter (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the AI Margin Explanation Steward at OmniGrid. Use case: Margin Bridge Drafter (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated versus unregulated split. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the AI Margin Explanation Steward at OmniGrid. Use case: Margin Bridge Drafter (AIU-OGU-07). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the AI Margin Explanation Steward at OmniGrid. Use case: Margin Bridge Drafter (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the AI Margin Explanation Steward at OmniGrid. Use case: Margin Bridge Drafter (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

## AIU-OGU-08 Cost Anomaly Detector (Monitor)

Owner: AI Cost Anomaly Owner (OGU-A01). Flags unusual costs by amount, object or timing.

### PR-OGU-036 Explain

```
Role: you assist the AI Cost Anomaly Owner at OmniGrid. Use case: Cost Anomaly Detector (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the AI Cost Anomaly Owner at OmniGrid. Use case: Cost Anomaly Detector (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the asset cost allocation. Mark anything you are unsure of.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the AI Cost Anomaly Owner at OmniGrid. Use case: Cost Anomaly Detector (AIU-OGU-08). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the AI Cost Anomaly Owner at OmniGrid. Use case: Cost Anomaly Detector (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the AI Cost Anomaly Owner at OmniGrid. Use case: Cost Anomaly Detector (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

## AIU-OGU-09 Transfer Price Checker (Monitor)

Owner: Transfer Pricing Lead (OGU-R07). Compares intercompany prices with the policy and flags exceptions.

### PR-OGU-041 Explain

```
Role: you assist the Transfer Pricing Lead at OmniGrid. Use case: Transfer Price Checker (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Transfer Pricing Lead at OmniGrid. Use case: Transfer Price Checker (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the cost per regulated service. Mark anything you are unsure of.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Transfer Pricing Lead at OmniGrid. Use case: Transfer Price Checker (AIU-OGU-09). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Transfer Pricing Lead at OmniGrid. Use case: Transfer Price Checker (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Transfer Pricing Lead at OmniGrid. Use case: Transfer Price Checker (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

## AIU-OGU-10 Dormant Object Finder (Recommend)

Owner: Master Data Steward (OGU-R08). Lists cost objects with no postings that could be closed.

### PR-OGU-046 Explain

```
Role: you assist the Master Data Steward at OmniGrid. Use case: Dormant Object Finder (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Master Data Steward at OmniGrid. Use case: Dormant Object Finder (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the regulated versus unregulated split. Mark anything you are unsure of.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Master Data Steward at OmniGrid. Use case: Dormant Object Finder (AIU-OGU-10). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Master Data Steward at OmniGrid. Use case: Dormant Object Finder (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Master Data Steward at OmniGrid. Use case: Dormant Object Finder (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

## AIU-OGU-11 Cost Measures Narrator (Draft)

Owner: Head of Controlling (OGU-R01). Drafts a reading of unassigned costs, cycle time and variances, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Head of Controlling at OmniGrid. Use case: Cost Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Head of Controlling at OmniGrid. Use case: Cost Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the asset cost allocation. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Head of Controlling at OmniGrid. Use case: Cost Measures Narrator (AIU-OGU-11). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Head of Controlling at OmniGrid. Use case: Cost Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Head of Controlling at OmniGrid. Use case: Cost Measures Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

## AIU-OGU-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether allocations burden some units more than their usage supports.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the cost per regulated service. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Check the draft below against regulatory cost allocation rules, ring-fencing rules and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Unit Fairness Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
