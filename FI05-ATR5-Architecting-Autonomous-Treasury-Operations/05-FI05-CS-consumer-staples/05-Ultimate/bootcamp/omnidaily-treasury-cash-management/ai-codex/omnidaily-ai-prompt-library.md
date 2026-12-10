# OmniDaily AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (ODG-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-ODG-001 Explain

```
Role: you assist the Cash Manager at OmniDaily. Use case: Missing Statement Watcher (AIU-ODG-01). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Cash Manager at OmniDaily. Use case: Missing Statement Watcher (AIU-ODG-01). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Cash Manager at OmniDaily. Use case: Missing Statement Watcher (AIU-ODG-01). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Cash Manager at OmniDaily. Use case: Missing Statement Watcher (AIU-ODG-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Cash Manager at OmniDaily. Use case: Missing Statement Watcher (AIU-ODG-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-ODG-02 Cash Position Narrator (Draft)

Owner: Cash Manager (ODG-R02). Drafts the morning summary of the cash position and the main movements.

### PR-ODG-006 Explain

```
Role: you assist the Cash Manager at OmniDaily. Use case: Cash Position Narrator (AIU-ODG-02). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Cash Manager at OmniDaily. Use case: Cash Position Narrator (AIU-ODG-02). Using only the approved inputs below, draft the output for home and personal care entities for the harvest-season commodity funding. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Cash Manager at OmniDaily. Use case: Cash Position Narrator (AIU-ODG-02). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Cash Manager at OmniDaily. Use case: Cash Position Narrator (AIU-ODG-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Cash Manager at OmniDaily. Use case: Cash Position Narrator (AIU-ODG-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-ODG-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (ODG-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-ODG-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniDaily. Use case: Liquidity Forecast Assistant (AIU-ODG-03). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniDaily. Use case: Liquidity Forecast Assistant (AIU-ODG-03). Using only the approved inputs below, draft the output for food and beverage plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniDaily. Use case: Liquidity Forecast Assistant (AIU-ODG-03). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniDaily. Use case: Liquidity Forecast Assistant (AIU-ODG-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniDaily. Use case: Liquidity Forecast Assistant (AIU-ODG-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-ODG-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (ODG-R03). Explains the main reasons why actual cash differed from forecast.

### PR-ODG-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniDaily. Use case: Forecast Variance Explainer (AIU-ODG-04). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniDaily. Use case: Forecast Variance Explainer (AIU-ODG-04). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniDaily. Use case: Forecast Variance Explainer (AIU-ODG-04). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniDaily. Use case: Forecast Variance Explainer (AIU-ODG-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniDaily. Use case: Forecast Variance Explainer (AIU-ODG-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-ODG-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (ODG-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-ODG-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniDaily. Use case: Payment Anomaly Detector (AIU-ODG-05). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniDaily. Use case: Payment Anomaly Detector (AIU-ODG-05). Using only the approved inputs below, draft the output for home and personal care entities for the harvest-season commodity funding. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniDaily. Use case: Payment Anomaly Detector (AIU-ODG-05). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniDaily. Use case: Payment Anomaly Detector (AIU-ODG-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniDaily. Use case: Payment Anomaly Detector (AIU-ODG-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-ODG-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (ODG-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-ODG-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniDaily. Use case: Beneficiary Change Checker (AIU-ODG-06). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniDaily. Use case: Beneficiary Change Checker (AIU-ODG-06). Using only the approved inputs below, draft the output for food and beverage plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniDaily. Use case: Beneficiary Change Checker (AIU-ODG-06). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniDaily. Use case: Beneficiary Change Checker (AIU-ODG-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniDaily. Use case: Beneficiary Change Checker (AIU-ODG-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-ODG-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (ODG-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-ODG-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniDaily. Use case: Exposure Summary Drafter (AIU-ODG-07). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniDaily. Use case: Exposure Summary Drafter (AIU-ODG-07). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniDaily. Use case: Exposure Summary Drafter (AIU-ODG-07). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniDaily. Use case: Exposure Summary Drafter (AIU-ODG-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniDaily. Use case: Exposure Summary Drafter (AIU-ODG-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-ODG-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (ODG-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-ODG-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniDaily. Use case: Covenant Headroom Monitor (AIU-ODG-08). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniDaily. Use case: Covenant Headroom Monitor (AIU-ODG-08). Using only the approved inputs below, draft the output for home and personal care entities for the harvest-season commodity funding. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Debt and Investments Manager at OmniDaily. Use case: Covenant Headroom Monitor (AIU-ODG-08). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniDaily. Use case: Covenant Headroom Monitor (AIU-ODG-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniDaily. Use case: Covenant Headroom Monitor (AIU-ODG-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-ODG-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (ODG-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-ODG-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniDaily. Use case: Bank Fee Analyser (AIU-ODG-09). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniDaily. Use case: Bank Fee Analyser (AIU-ODG-09). Using only the approved inputs below, draft the output for food and beverage plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Bank Relationship Manager at OmniDaily. Use case: Bank Fee Analyser (AIU-ODG-09). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniDaily. Use case: Bank Fee Analyser (AIU-ODG-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniDaily. Use case: Bank Fee Analyser (AIU-ODG-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-ODG-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (ODG-R04). Reads a bank rejection and explains the cause and the fix.

### PR-ODG-046 Explain

```
Role: you assist the Payments Factory Lead at OmniDaily. Use case: Payment Failure Explainer (AIU-ODG-10). Explain in plain words what this use case does for home and personal care entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Payments Factory Lead at OmniDaily. Use case: Payment Failure Explainer (AIU-ODG-10). Using only the approved inputs below, draft the output for distributor and route-to-market entities for the retailer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Payments Factory Lead at OmniDaily. Use case: Payment Failure Explainer (AIU-ODG-10). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniDaily. Use case: Payment Failure Explainer (AIU-ODG-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniDaily. Use case: Payment Failure Explainer (AIU-ODG-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-ODG-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (ODG-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-ODG-051 Explain

```
Role: you assist the Group Treasurer at OmniDaily. Use case: Treasury Measures Narrator (AIU-ODG-11). Explain in plain words what this use case does for food and beverage plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Group Treasurer at OmniDaily. Use case: Treasury Measures Narrator (AIU-ODG-11). Using only the approved inputs below, draft the output for home and personal care entities for the harvest-season commodity funding. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Group Treasurer at OmniDaily. Use case: Treasury Measures Narrator (AIU-ODG-11). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Group Treasurer at OmniDaily. Use case: Treasury Measures Narrator (AIU-ODG-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Group Treasurer at OmniDaily. Use case: Treasury Measures Narrator (AIU-ODG-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-ODG-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Entity Fairness Auditor (AIU-ODG-12). Explain in plain words what this use case does for distributor and route-to-market entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Entity Fairness Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for food and beverage plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Entity Fairness Auditor (AIU-ODG-12). Check the draft below against commodity purchasing limits, FX hedge policy and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Entity Fairness Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Entity Fairness Auditor (AIU-ODG-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
