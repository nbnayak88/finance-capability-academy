# OmniSpace AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OSP-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OSP-001 Explain

```
Role: you assist the Cash Manager at OmniSpace. Use case: Missing Statement Watcher (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Cash Manager at OmniSpace. Use case: Missing Statement Watcher (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the rent receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Cash Manager at OmniSpace. Use case: Missing Statement Watcher (AIU-OSP-01). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Cash Manager at OmniSpace. Use case: Missing Statement Watcher (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Cash Manager at OmniSpace. Use case: Missing Statement Watcher (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OSP-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OSP-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OSP-006 Explain

```
Role: you assist the Cash Manager at OmniSpace. Use case: Cash Position Narrator (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Cash Manager at OmniSpace. Use case: Cash Position Narrator (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the development drawdown schedule. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Cash Manager at OmniSpace. Use case: Cash Position Narrator (AIU-OSP-02). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Cash Manager at OmniSpace. Use case: Cash Position Narrator (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Cash Manager at OmniSpace. Use case: Cash Position Narrator (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OSP-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OSP-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OSP-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniSpace. Use case: Liquidity Forecast Assistant (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniSpace. Use case: Liquidity Forecast Assistant (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniSpace. Use case: Liquidity Forecast Assistant (AIU-OSP-03). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniSpace. Use case: Liquidity Forecast Assistant (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniSpace. Use case: Liquidity Forecast Assistant (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OSP-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OSP-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OSP-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniSpace. Use case: Forecast Variance Explainer (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniSpace. Use case: Forecast Variance Explainer (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the rent receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniSpace. Use case: Forecast Variance Explainer (AIU-OSP-04). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniSpace. Use case: Forecast Variance Explainer (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniSpace. Use case: Forecast Variance Explainer (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OSP-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OSP-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OSP-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniSpace. Use case: Payment Anomaly Detector (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniSpace. Use case: Payment Anomaly Detector (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the development drawdown schedule. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniSpace. Use case: Payment Anomaly Detector (AIU-OSP-05). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniSpace. Use case: Payment Anomaly Detector (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniSpace. Use case: Payment Anomaly Detector (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OSP-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OSP-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OSP-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniSpace. Use case: Beneficiary Change Checker (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniSpace. Use case: Beneficiary Change Checker (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniSpace. Use case: Beneficiary Change Checker (AIU-OSP-06). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniSpace. Use case: Beneficiary Change Checker (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniSpace. Use case: Beneficiary Change Checker (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OSP-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OSP-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OSP-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniSpace. Use case: Exposure Summary Drafter (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniSpace. Use case: Exposure Summary Drafter (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the rent receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniSpace. Use case: Exposure Summary Drafter (AIU-OSP-07). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniSpace. Use case: Exposure Summary Drafter (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniSpace. Use case: Exposure Summary Drafter (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OSP-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OSP-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OSP-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniSpace. Use case: Covenant Headroom Monitor (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniSpace. Use case: Covenant Headroom Monitor (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the development drawdown schedule. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Debt and Investments Manager at OmniSpace. Use case: Covenant Headroom Monitor (AIU-OSP-08). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniSpace. Use case: Covenant Headroom Monitor (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniSpace. Use case: Covenant Headroom Monitor (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OSP-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OSP-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OSP-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniSpace. Use case: Bank Fee Analyser (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniSpace. Use case: Bank Fee Analyser (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Bank Relationship Manager at OmniSpace. Use case: Bank Fee Analyser (AIU-OSP-09). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniSpace. Use case: Bank Fee Analyser (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniSpace. Use case: Bank Fee Analyser (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OSP-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OSP-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OSP-046 Explain

```
Role: you assist the Payments Factory Lead at OmniSpace. Use case: Payment Failure Explainer (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Payments Factory Lead at OmniSpace. Use case: Payment Failure Explainer (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the rent receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Payments Factory Lead at OmniSpace. Use case: Payment Failure Explainer (AIU-OSP-10). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniSpace. Use case: Payment Failure Explainer (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniSpace. Use case: Payment Failure Explainer (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OSP-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OSP-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Group Treasurer at OmniSpace. Use case: Treasury Measures Narrator (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Group Treasurer at OmniSpace. Use case: Treasury Measures Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the development drawdown schedule. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Group Treasurer at OmniSpace. Use case: Treasury Measures Narrator (AIU-OSP-11). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Group Treasurer at OmniSpace. Use case: Treasury Measures Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Group Treasurer at OmniSpace. Use case: Treasury Measures Narrator (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OSP-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Entity Fairness Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Entity Fairness Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Entity Fairness Auditor (AIU-OSP-12). Check the draft below against loan covenants on loan-to-value and interest cover, escrow rules and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Entity Fairness Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Entity Fairness Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
