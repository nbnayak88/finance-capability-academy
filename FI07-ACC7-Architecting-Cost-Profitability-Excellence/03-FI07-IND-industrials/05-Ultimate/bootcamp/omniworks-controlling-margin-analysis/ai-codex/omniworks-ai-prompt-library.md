# OmniWorks AI prompt library (FI07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Unassigned Cost Watcher (Monitor)

Owner: Cost Accounting Lead (OW-R02). Flags costs posted to default or suspense objects before close.

### PR-OW-001 Explain

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Unassigned Cost Watcher (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Unassigned Cost Watcher (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee overhead allocation. Mark anything you are unsure of.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Unassigned Cost Watcher (AIU-OW-01). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Unassigned Cost Watcher (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Unassigned Cost Watcher (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OW-02 Cost Object Proposer (Recommend)

Owner: Cost Centre Manager (OW-R06). Suggests the right cost object for a posting from its text and history.

### PR-OW-006 Explain

```
Role: you assist the Cost Centre Manager at OmniWorks. Use case: Cost Object Proposer (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Cost Centre Manager at OmniWorks. Use case: Cost Object Proposer (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the product cost by line. Mark anything you are unsure of.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Cost Centre Manager at OmniWorks. Use case: Cost Object Proposer (AIU-OW-02). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Cost Centre Manager at OmniWorks. Use case: Cost Object Proposer (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Cost Centre Manager at OmniWorks. Use case: Cost Object Proposer (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

## AIU-OW-03 Allocation Checker (Monitor)

Owner: Cost Accounting Lead (OW-R02). Checks that allocation senders clear and receivers look normal.

### PR-OW-011 Explain

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Allocation Checker (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Allocation Checker (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the project margin by contract. Mark anything you are unsure of.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Allocation Checker (AIU-OW-03). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Allocation Checker (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the Cost Accounting Lead at OmniWorks. Use case: Allocation Checker (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OW-04 Driver Suggestion Assistant (Recommend)

Owner: AI Allocation Driver Reviewer (OW-A03). Suggests allocation drivers that better match actual usage, with evidence.

### PR-OW-016 Explain

```
Role: you assist the AI Allocation Driver Reviewer at OmniWorks. Use case: Driver Suggestion Assistant (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the AI Allocation Driver Reviewer at OmniWorks. Use case: Driver Suggestion Assistant (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee overhead allocation. Mark anything you are unsure of.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the AI Allocation Driver Reviewer at OmniWorks. Use case: Driver Suggestion Assistant (AIU-OW-04). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the AI Allocation Driver Reviewer at OmniWorks. Use case: Driver Suggestion Assistant (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the AI Allocation Driver Reviewer at OmniWorks. Use case: Driver Suggestion Assistant (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

## AIU-OW-05 Variance Narrator (Draft)

Owner: Product Costing Analyst (OW-R03). Drafts the explanation of cost variances by price, quantity and efficiency.

### PR-OW-021 Explain

```
Role: you assist the Product Costing Analyst at OmniWorks. Use case: Variance Narrator (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the Product Costing Analyst at OmniWorks. Use case: Variance Narrator (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the product cost by line. Mark anything you are unsure of.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the Product Costing Analyst at OmniWorks. Use case: Variance Narrator (AIU-OW-05). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the Product Costing Analyst at OmniWorks. Use case: Variance Narrator (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the Product Costing Analyst at OmniWorks. Use case: Variance Narrator (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

## AIU-OW-06 Budget Overrun Watcher (Monitor)

Owner: Project Controller (OW-R05). Warns when orders or projects near their budget.

### PR-OW-026 Explain

```
Role: you assist the Project Controller at OmniWorks. Use case: Budget Overrun Watcher (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Project Controller at OmniWorks. Use case: Budget Overrun Watcher (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the project margin by contract. Mark anything you are unsure of.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Project Controller at OmniWorks. Use case: Budget Overrun Watcher (AIU-OW-06). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Project Controller at OmniWorks. Use case: Budget Overrun Watcher (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Project Controller at OmniWorks. Use case: Budget Overrun Watcher (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

## AIU-OW-07 Margin Bridge Drafter (Draft)

Owner: AI Margin Explanation Steward (OW-A02). Drafts the margin bridge from price, volume, mix and cost.

### PR-OW-031 Explain

```
Role: you assist the AI Margin Explanation Steward at OmniWorks. Use case: Margin Bridge Drafter (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the AI Margin Explanation Steward at OmniWorks. Use case: Margin Bridge Drafter (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee overhead allocation. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the AI Margin Explanation Steward at OmniWorks. Use case: Margin Bridge Drafter (AIU-OW-07). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the AI Margin Explanation Steward at OmniWorks. Use case: Margin Bridge Drafter (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the AI Margin Explanation Steward at OmniWorks. Use case: Margin Bridge Drafter (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

## AIU-OW-08 Cost Anomaly Detector (Monitor)

Owner: AI Cost Anomaly Owner (OW-A01). Flags unusual costs by amount, object or timing.

### PR-OW-036 Explain

```
Role: you assist the AI Cost Anomaly Owner at OmniWorks. Use case: Cost Anomaly Detector (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the AI Cost Anomaly Owner at OmniWorks. Use case: Cost Anomaly Detector (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the product cost by line. Mark anything you are unsure of.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the AI Cost Anomaly Owner at OmniWorks. Use case: Cost Anomaly Detector (AIU-OW-08). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the AI Cost Anomaly Owner at OmniWorks. Use case: Cost Anomaly Detector (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the AI Cost Anomaly Owner at OmniWorks. Use case: Cost Anomaly Detector (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

## AIU-OW-09 Transfer Price Checker (Monitor)

Owner: Transfer Pricing Lead (OW-R07). Compares intercompany prices with the policy and flags exceptions.

### PR-OW-041 Explain

```
Role: you assist the Transfer Pricing Lead at OmniWorks. Use case: Transfer Price Checker (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Transfer Pricing Lead at OmniWorks. Use case: Transfer Price Checker (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the project margin by contract. Mark anything you are unsure of.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Transfer Pricing Lead at OmniWorks. Use case: Transfer Price Checker (AIU-OW-09). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Transfer Pricing Lead at OmniWorks. Use case: Transfer Price Checker (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Transfer Pricing Lead at OmniWorks. Use case: Transfer Price Checker (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

## AIU-OW-10 Dormant Object Finder (Recommend)

Owner: Master Data Steward (OW-R08). Lists cost objects with no postings that could be closed.

### PR-OW-046 Explain

```
Role: you assist the Master Data Steward at OmniWorks. Use case: Dormant Object Finder (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Master Data Steward at OmniWorks. Use case: Dormant Object Finder (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee overhead allocation. Mark anything you are unsure of.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Master Data Steward at OmniWorks. Use case: Dormant Object Finder (AIU-OW-10). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Master Data Steward at OmniWorks. Use case: Dormant Object Finder (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Master Data Steward at OmniWorks. Use case: Dormant Object Finder (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

## AIU-OW-11 Cost Measures Narrator (Draft)

Owner: Head of Controlling (OW-R01). Drafts a reading of unassigned costs, cycle time and variances, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Head of Controlling at OmniWorks. Use case: Cost Measures Narrator (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Head of Controlling at OmniWorks. Use case: Cost Measures Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the product cost by line. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Head of Controlling at OmniWorks. Use case: Cost Measures Narrator (AIU-OW-11). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Head of Controlling at OmniWorks. Use case: Cost Measures Narrator (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Head of Controlling at OmniWorks. Use case: Cost Measures Narrator (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

## AIU-OW-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether allocations burden some units more than their usage supports.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the project margin by contract. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Check the draft below against project costing rules, transfer price policy between euro and rupee entities and allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Unit Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
