# OmniVibe AI prompt library (FI07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Unassigned Cost Watcher (Monitor)

Owner: Cost Accounting Lead (OVC-R02). Flags costs posted to default or suspense objects before close.

### PR-OVC-001 Explain

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Unassigned Cost Watcher (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Unassigned Cost Watcher (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the online fulfilment cost. Mark anything you are unsure of.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Unassigned Cost Watcher (AIU-OVC-01). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Unassigned Cost Watcher (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Unassigned Cost Watcher (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OVC-02 Cost Object Proposer (Recommend)

Owner: Cost Centre Manager (OVC-R06). Suggests the right cost object for a posting from its text and history.

### PR-OVC-006 Explain

```
Role: you assist the Cost Centre Manager at OmniVibe. Use case: Cost Object Proposer (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Cost Centre Manager at OmniVibe. Use case: Cost Object Proposer (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store profitability report. Mark anything you are unsure of.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Cost Centre Manager at OmniVibe. Use case: Cost Object Proposer (AIU-OVC-02). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Cost Centre Manager at OmniVibe. Use case: Cost Object Proposer (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Cost Centre Manager at OmniVibe. Use case: Cost Object Proposer (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

## AIU-OVC-03 Allocation Checker (Monitor)

Owner: Cost Accounting Lead (OVC-R02). Checks that allocation senders clear and receivers look normal.

### PR-OVC-011 Explain

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Allocation Checker (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Allocation Checker (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the margin by product and channel. Mark anything you are unsure of.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Allocation Checker (AIU-OVC-03). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Allocation Checker (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Cost Accounting Lead at OmniVibe. Use case: Allocation Checker (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OVC-04 Driver Suggestion Assistant (Recommend)

Owner: AI Allocation Driver Reviewer (OVC-A03). Suggests allocation drivers that better match actual usage, with evidence.

### PR-OVC-016 Explain

```
Role: you assist the AI Allocation Driver Reviewer at OmniVibe. Use case: Driver Suggestion Assistant (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the AI Allocation Driver Reviewer at OmniVibe. Use case: Driver Suggestion Assistant (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the online fulfilment cost. Mark anything you are unsure of.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the AI Allocation Driver Reviewer at OmniVibe. Use case: Driver Suggestion Assistant (AIU-OVC-04). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the AI Allocation Driver Reviewer at OmniVibe. Use case: Driver Suggestion Assistant (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the AI Allocation Driver Reviewer at OmniVibe. Use case: Driver Suggestion Assistant (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

## AIU-OVC-05 Variance Narrator (Draft)

Owner: Product Costing Analyst (OVC-R03). Drafts the explanation of cost variances by price, quantity and efficiency.

### PR-OVC-021 Explain

```
Role: you assist the Product Costing Analyst at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the Product Costing Analyst at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store profitability report. Mark anything you are unsure of.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the Product Costing Analyst at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the Product Costing Analyst at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the Product Costing Analyst at OmniVibe. Use case: Variance Narrator (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

## AIU-OVC-06 Budget Overrun Watcher (Monitor)

Owner: Project Controller (OVC-R05). Warns when orders or projects near their budget.

### PR-OVC-026 Explain

```
Role: you assist the Project Controller at OmniVibe. Use case: Budget Overrun Watcher (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Project Controller at OmniVibe. Use case: Budget Overrun Watcher (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the margin by product and channel. Mark anything you are unsure of.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Project Controller at OmniVibe. Use case: Budget Overrun Watcher (AIU-OVC-06). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Project Controller at OmniVibe. Use case: Budget Overrun Watcher (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Project Controller at OmniVibe. Use case: Budget Overrun Watcher (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

## AIU-OVC-07 Margin Bridge Drafter (Draft)

Owner: AI Margin Explanation Steward (OVC-A02). Drafts the margin bridge from price, volume, mix and cost.

### PR-OVC-031 Explain

```
Role: you assist the AI Margin Explanation Steward at OmniVibe. Use case: Margin Bridge Drafter (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the AI Margin Explanation Steward at OmniVibe. Use case: Margin Bridge Drafter (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the online fulfilment cost. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the AI Margin Explanation Steward at OmniVibe. Use case: Margin Bridge Drafter (AIU-OVC-07). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the AI Margin Explanation Steward at OmniVibe. Use case: Margin Bridge Drafter (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the AI Margin Explanation Steward at OmniVibe. Use case: Margin Bridge Drafter (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

## AIU-OVC-08 Cost Anomaly Detector (Monitor)

Owner: AI Cost Anomaly Owner (OVC-A01). Flags unusual costs by amount, object or timing.

### PR-OVC-036 Explain

```
Role: you assist the AI Cost Anomaly Owner at OmniVibe. Use case: Cost Anomaly Detector (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the AI Cost Anomaly Owner at OmniVibe. Use case: Cost Anomaly Detector (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store profitability report. Mark anything you are unsure of.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the AI Cost Anomaly Owner at OmniVibe. Use case: Cost Anomaly Detector (AIU-OVC-08). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the AI Cost Anomaly Owner at OmniVibe. Use case: Cost Anomaly Detector (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the AI Cost Anomaly Owner at OmniVibe. Use case: Cost Anomaly Detector (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

## AIU-OVC-09 Transfer Price Checker (Monitor)

Owner: Transfer Pricing Lead (OVC-R07). Compares intercompany prices with the policy and flags exceptions.

### PR-OVC-041 Explain

```
Role: you assist the Transfer Pricing Lead at OmniVibe. Use case: Transfer Price Checker (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Transfer Pricing Lead at OmniVibe. Use case: Transfer Price Checker (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the margin by product and channel. Mark anything you are unsure of.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Transfer Pricing Lead at OmniVibe. Use case: Transfer Price Checker (AIU-OVC-09). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Transfer Pricing Lead at OmniVibe. Use case: Transfer Price Checker (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Transfer Pricing Lead at OmniVibe. Use case: Transfer Price Checker (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

## AIU-OVC-10 Dormant Object Finder (Recommend)

Owner: Master Data Steward (OVC-R08). Lists cost objects with no postings that could be closed.

### PR-OVC-046 Explain

```
Role: you assist the Master Data Steward at OmniVibe. Use case: Dormant Object Finder (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Master Data Steward at OmniVibe. Use case: Dormant Object Finder (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the online fulfilment cost. Mark anything you are unsure of.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Master Data Steward at OmniVibe. Use case: Dormant Object Finder (AIU-OVC-10). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Master Data Steward at OmniVibe. Use case: Dormant Object Finder (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Master Data Steward at OmniVibe. Use case: Dormant Object Finder (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

## AIU-OVC-11 Cost Measures Narrator (Draft)

Owner: Head of Controlling (OVC-R01). Drafts a reading of unassigned costs, cycle time and variances, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Head of Controlling at OmniVibe. Use case: Cost Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Head of Controlling at OmniVibe. Use case: Cost Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the store profitability report. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Head of Controlling at OmniVibe. Use case: Cost Measures Narrator (AIU-OVC-11). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Head of Controlling at OmniVibe. Use case: Cost Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Head of Controlling at OmniVibe. Use case: Cost Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

## AIU-OVC-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether allocations burden some units more than their usage supports.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the margin by product and channel. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Check the draft below against channel costing rules, markdown approval limits and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Unit Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
