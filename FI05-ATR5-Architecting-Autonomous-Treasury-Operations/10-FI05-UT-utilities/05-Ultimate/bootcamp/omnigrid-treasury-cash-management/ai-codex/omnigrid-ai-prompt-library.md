# OmniGrid AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OGU-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OGU-001 Explain

```
Role: you assist the Cash Manager at OmniGrid. Use case: Missing Statement Watcher (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Cash Manager at OmniGrid. Use case: Missing Statement Watcher (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase collateral view. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Cash Manager at OmniGrid. Use case: Missing Statement Watcher (AIU-OGU-01). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Cash Manager at OmniGrid. Use case: Missing Statement Watcher (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Cash Manager at OmniGrid. Use case: Missing Statement Watcher (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OGU-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OGU-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OGU-006 Explain

```
Role: you assist the Cash Manager at OmniGrid. Use case: Cash Position Narrator (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Cash Manager at OmniGrid. Use case: Cash Position Narrator (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the capital programme funding plan. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Cash Manager at OmniGrid. Use case: Cash Position Narrator (AIU-OGU-02). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Cash Manager at OmniGrid. Use case: Cash Position Narrator (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Cash Manager at OmniGrid. Use case: Cash Position Narrator (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OGU-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OGU-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OGU-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniGrid. Use case: Liquidity Forecast Assistant (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniGrid. Use case: Liquidity Forecast Assistant (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniGrid. Use case: Liquidity Forecast Assistant (AIU-OGU-03). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniGrid. Use case: Liquidity Forecast Assistant (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniGrid. Use case: Liquidity Forecast Assistant (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OGU-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OGU-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OGU-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniGrid. Use case: Forecast Variance Explainer (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniGrid. Use case: Forecast Variance Explainer (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase collateral view. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniGrid. Use case: Forecast Variance Explainer (AIU-OGU-04). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniGrid. Use case: Forecast Variance Explainer (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniGrid. Use case: Forecast Variance Explainer (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OGU-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OGU-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OGU-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniGrid. Use case: Payment Anomaly Detector (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniGrid. Use case: Payment Anomaly Detector (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the capital programme funding plan. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniGrid. Use case: Payment Anomaly Detector (AIU-OGU-05). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniGrid. Use case: Payment Anomaly Detector (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniGrid. Use case: Payment Anomaly Detector (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OGU-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OGU-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OGU-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniGrid. Use case: Beneficiary Change Checker (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniGrid. Use case: Beneficiary Change Checker (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniGrid. Use case: Beneficiary Change Checker (AIU-OGU-06). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniGrid. Use case: Beneficiary Change Checker (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniGrid. Use case: Beneficiary Change Checker (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OGU-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OGU-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OGU-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniGrid. Use case: Exposure Summary Drafter (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniGrid. Use case: Exposure Summary Drafter (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase collateral view. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniGrid. Use case: Exposure Summary Drafter (AIU-OGU-07). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniGrid. Use case: Exposure Summary Drafter (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniGrid. Use case: Exposure Summary Drafter (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OGU-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OGU-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OGU-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniGrid. Use case: Covenant Headroom Monitor (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniGrid. Use case: Covenant Headroom Monitor (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the capital programme funding plan. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Debt and Investments Manager at OmniGrid. Use case: Covenant Headroom Monitor (AIU-OGU-08). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniGrid. Use case: Covenant Headroom Monitor (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniGrid. Use case: Covenant Headroom Monitor (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OGU-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OGU-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OGU-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniGrid. Use case: Bank Fee Analyser (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniGrid. Use case: Bank Fee Analyser (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Bank Relationship Manager at OmniGrid. Use case: Bank Fee Analyser (AIU-OGU-09). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniGrid. Use case: Bank Fee Analyser (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniGrid. Use case: Bank Fee Analyser (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OGU-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OGU-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OGU-046 Explain

```
Role: you assist the Payments Factory Lead at OmniGrid. Use case: Payment Failure Explainer (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Payments Factory Lead at OmniGrid. Use case: Payment Failure Explainer (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase collateral view. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Payments Factory Lead at OmniGrid. Use case: Payment Failure Explainer (AIU-OGU-10). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniGrid. Use case: Payment Failure Explainer (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniGrid. Use case: Payment Failure Explainer (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OGU-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OGU-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Group Treasurer at OmniGrid. Use case: Treasury Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Group Treasurer at OmniGrid. Use case: Treasury Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the capital programme funding plan. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Group Treasurer at OmniGrid. Use case: Treasury Measures Narrator (AIU-OGU-11). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Group Treasurer at OmniGrid. Use case: Treasury Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Group Treasurer at OmniGrid. Use case: Treasury Measures Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OGU-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Check the draft below against regulated ring-fencing between licensed entities, green-bond use-of-proceeds rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Entity Fairness Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
