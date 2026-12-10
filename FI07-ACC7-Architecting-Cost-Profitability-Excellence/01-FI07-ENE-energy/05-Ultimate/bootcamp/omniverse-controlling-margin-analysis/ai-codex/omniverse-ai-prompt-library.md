# OmniVerse AI prompt library (FI07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Unassigned Cost Watcher (Monitor)

Owner: Cost Accounting Lead (OVE-R02). Flags costs posted to default or suspense objects before close.

### PR-OVE-001 Explain

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Unassigned Cost Watcher (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Unassigned Cost Watcher (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the shared services allocation. Mark anything you are unsure of.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Unassigned Cost Watcher (AIU-OVE-01). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Unassigned Cost Watcher (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Unassigned Cost Watcher (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: repost a cost. Alerts only; the lead acts.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OVE-02 Cost Object Proposer (Recommend)

Owner: Cost Centre Manager (OVE-R06). Suggests the right cost object for a posting from its text and history.

### PR-OVE-006 Explain

```
Role: you assist the Cost Centre Manager at OmniVerse. Use case: Cost Object Proposer (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Cost Centre Manager at OmniVerse. Use case: Cost Object Proposer (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the refinery margin by product. Mark anything you are unsure of.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Cost Centre Manager at OmniVerse. Use case: Cost Object Proposer (AIU-OVE-02). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Cost Centre Manager at OmniVerse. Use case: Cost Object Proposer (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Cost Centre Manager at OmniVerse. Use case: Cost Object Proposer (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post the cost. The poster confirms.

Human check: Cost Centre Manager reviews the output before any use.

## AIU-OVE-03 Allocation Checker (Monitor)

Owner: Cost Accounting Lead (OVE-R02). Checks that allocation senders clear and receivers look normal.

### PR-OVE-011 Explain

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Allocation Checker (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Allocation Checker (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the cost per barrel by field. Mark anything you are unsure of.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Allocation Checker (AIU-OVE-03). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Allocation Checker (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Cost Accounting Lead at OmniVerse. Use case: Allocation Checker (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: run or reverse an allocation. Reports only.

Human check: Cost Accounting Lead reviews the output before any use.

## AIU-OVE-04 Driver Suggestion Assistant (Recommend)

Owner: AI Allocation Driver Reviewer (OVE-A03). Suggests allocation drivers that better match actual usage, with evidence.

### PR-OVE-016 Explain

```
Role: you assist the AI Allocation Driver Reviewer at OmniVerse. Use case: Driver Suggestion Assistant (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the AI Allocation Driver Reviewer at OmniVerse. Use case: Driver Suggestion Assistant (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the shared services allocation. Mark anything you are unsure of.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the AI Allocation Driver Reviewer at OmniVerse. Use case: Driver Suggestion Assistant (AIU-OVE-04). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the AI Allocation Driver Reviewer at OmniVerse. Use case: Driver Suggestion Assistant (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the AI Allocation Driver Reviewer at OmniVerse. Use case: Driver Suggestion Assistant (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an allocation rule. The owner decides.

Human check: AI Allocation Driver Reviewer reviews the output before any use.

## AIU-OVE-05 Variance Narrator (Draft)

Owner: Product Costing Analyst (OVE-R03). Drafts the explanation of cost variances by price, quantity and efficiency.

### PR-OVE-021 Explain

```
Role: you assist the Product Costing Analyst at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the Product Costing Analyst at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the refinery margin by product. Mark anything you are unsure of.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the Product Costing Analyst at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the Product Costing Analyst at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the Product Costing Analyst at OmniVerse. Use case: Variance Narrator (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a standard cost. Uses supplied figures; the analyst checks.

Human check: Product Costing Analyst reviews the output before any use.

## AIU-OVE-06 Budget Overrun Watcher (Monitor)

Owner: Project Controller (OVE-R05). Warns when orders or projects near their budget.

### PR-OVE-026 Explain

```
Role: you assist the Project Controller at OmniVerse. Use case: Budget Overrun Watcher (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Project Controller at OmniVerse. Use case: Budget Overrun Watcher (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the cost per barrel by field. Mark anything you are unsure of.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Project Controller at OmniVerse. Use case: Budget Overrun Watcher (AIU-OVE-06). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Project Controller at OmniVerse. Use case: Budget Overrun Watcher (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Project Controller at OmniVerse. Use case: Budget Overrun Watcher (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block postings. Alerts only.

Human check: Project Controller reviews the output before any use.

## AIU-OVE-07 Margin Bridge Drafter (Draft)

Owner: AI Margin Explanation Steward (OVE-A02). Drafts the margin bridge from price, volume, mix and cost.

### PR-OVE-031 Explain

```
Role: you assist the AI Margin Explanation Steward at OmniVerse. Use case: Margin Bridge Drafter (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the AI Margin Explanation Steward at OmniVerse. Use case: Margin Bridge Drafter (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the shared services allocation. Mark anything you are unsure of.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the AI Margin Explanation Steward at OmniVerse. Use case: Margin Bridge Drafter (AIU-OVE-07). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the AI Margin Explanation Steward at OmniVerse. Use case: Margin Bridge Drafter (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the AI Margin Explanation Steward at OmniVerse. Use case: Margin Bridge Drafter (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish commentary. The analyst checks before use.

Human check: AI Margin Explanation Steward reviews the output before any use.

## AIU-OVE-08 Cost Anomaly Detector (Monitor)

Owner: AI Cost Anomaly Owner (OVE-A01). Flags unusual costs by amount, object or timing.

### PR-OVE-036 Explain

```
Role: you assist the AI Cost Anomaly Owner at OmniVerse. Use case: Cost Anomaly Detector (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the AI Cost Anomaly Owner at OmniVerse. Use case: Cost Anomaly Detector (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the refinery margin by product. Mark anything you are unsure of.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the AI Cost Anomaly Owner at OmniVerse. Use case: Cost Anomaly Detector (AIU-OVE-08). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the AI Cost Anomaly Owner at OmniVerse. Use case: Cost Anomaly Detector (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the AI Cost Anomaly Owner at OmniVerse. Use case: Cost Anomaly Detector (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a posting. Alerts only.

Human check: AI Cost Anomaly Owner reviews the output before any use.

## AIU-OVE-09 Transfer Price Checker (Monitor)

Owner: Transfer Pricing Lead (OVE-R07). Compares intercompany prices with the policy and flags exceptions.

### PR-OVE-041 Explain

```
Role: you assist the Transfer Pricing Lead at OmniVerse. Use case: Transfer Price Checker (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Transfer Pricing Lead at OmniVerse. Use case: Transfer Price Checker (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the cost per barrel by field. Mark anything you are unsure of.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Transfer Pricing Lead at OmniVerse. Use case: Transfer Price Checker (AIU-OVE-09). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Transfer Pricing Lead at OmniVerse. Use case: Transfer Price Checker (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Transfer Pricing Lead at OmniVerse. Use case: Transfer Price Checker (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transfer price. Reports only.

Human check: Transfer Pricing Lead reviews the output before any use.

## AIU-OVE-10 Dormant Object Finder (Recommend)

Owner: Master Data Steward (OVE-R08). Lists cost objects with no postings that could be closed.

### PR-OVE-046 Explain

```
Role: you assist the Master Data Steward at OmniVerse. Use case: Dormant Object Finder (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Master Data Steward at OmniVerse. Use case: Dormant Object Finder (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the shared services allocation. Mark anything you are unsure of.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Master Data Steward at OmniVerse. Use case: Dormant Object Finder (AIU-OVE-10). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Master Data Steward at OmniVerse. Use case: Dormant Object Finder (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Master Data Steward at OmniVerse. Use case: Dormant Object Finder (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an object. The steward decides.

Human check: Master Data Steward reviews the output before any use.

## AIU-OVE-11 Cost Measures Narrator (Draft)

Owner: Head of Controlling (OVE-R01). Drafts a reading of unassigned costs, cycle time and variances, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Head of Controlling at OmniVerse. Use case: Cost Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Head of Controlling at OmniVerse. Use case: Cost Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the refinery margin by product. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Head of Controlling at OmniVerse. Use case: Cost Measures Narrator (AIU-OVE-11). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Head of Controlling at OmniVerse. Use case: Cost Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Head of Controlling at OmniVerse. Use case: Cost Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Head of Controlling reviews the output before any use.

## AIU-OVE-12 Unit Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether allocations burden some units more than their usage supports.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the cost per barrel by field. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Check the draft below against joint-operating-agreement overhead rules, transfer price policy and cost allocation approval. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Unit Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
