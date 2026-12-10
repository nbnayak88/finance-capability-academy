# OmniVibe AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OVC-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OVC-001 Explain

```
Role: you assist the Cash Manager at OmniVibe. Use case: Missing Statement Watcher (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Cash Manager at OmniVibe. Use case: Missing Statement Watcher (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketplace payout and card settlement view. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Cash Manager at OmniVibe. Use case: Missing Statement Watcher (AIU-OVC-01). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Cash Manager at OmniVibe. Use case: Missing Statement Watcher (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Cash Manager at OmniVibe. Use case: Missing Statement Watcher (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OVC-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OVC-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OVC-006 Explain

```
Role: you assist the Cash Manager at OmniVibe. Use case: Cash Position Narrator (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Cash Manager at OmniVibe. Use case: Cash Position Narrator (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the peak-season inventory funding. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Cash Manager at OmniVibe. Use case: Cash Position Narrator (AIU-OVC-02). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Cash Manager at OmniVibe. Use case: Cash Position Narrator (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Cash Manager at OmniVibe. Use case: Cash Position Narrator (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OVC-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OVC-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OVC-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniVibe. Use case: Liquidity Forecast Assistant (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniVibe. Use case: Liquidity Forecast Assistant (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniVibe. Use case: Liquidity Forecast Assistant (AIU-OVC-03). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniVibe. Use case: Liquidity Forecast Assistant (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniVibe. Use case: Liquidity Forecast Assistant (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OVC-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OVC-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OVC-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniVibe. Use case: Forecast Variance Explainer (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniVibe. Use case: Forecast Variance Explainer (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketplace payout and card settlement view. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniVibe. Use case: Forecast Variance Explainer (AIU-OVC-04). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniVibe. Use case: Forecast Variance Explainer (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniVibe. Use case: Forecast Variance Explainer (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OVC-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OVC-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OVC-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniVibe. Use case: Payment Anomaly Detector (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniVibe. Use case: Payment Anomaly Detector (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the peak-season inventory funding. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniVibe. Use case: Payment Anomaly Detector (AIU-OVC-05). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniVibe. Use case: Payment Anomaly Detector (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniVibe. Use case: Payment Anomaly Detector (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OVC-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OVC-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OVC-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVibe. Use case: Beneficiary Change Checker (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVibe. Use case: Beneficiary Change Checker (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVibe. Use case: Beneficiary Change Checker (AIU-OVC-06). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVibe. Use case: Beneficiary Change Checker (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVibe. Use case: Beneficiary Change Checker (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OVC-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OVC-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OVC-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniVibe. Use case: Exposure Summary Drafter (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniVibe. Use case: Exposure Summary Drafter (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketplace payout and card settlement view. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniVibe. Use case: Exposure Summary Drafter (AIU-OVC-07). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniVibe. Use case: Exposure Summary Drafter (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniVibe. Use case: Exposure Summary Drafter (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OVC-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OVC-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OVC-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniVibe. Use case: Covenant Headroom Monitor (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniVibe. Use case: Covenant Headroom Monitor (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the peak-season inventory funding. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Debt and Investments Manager at OmniVibe. Use case: Covenant Headroom Monitor (AIU-OVC-08). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniVibe. Use case: Covenant Headroom Monitor (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniVibe. Use case: Covenant Headroom Monitor (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OVC-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OVC-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OVC-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniVibe. Use case: Bank Fee Analyser (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniVibe. Use case: Bank Fee Analyser (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Bank Relationship Manager at OmniVibe. Use case: Bank Fee Analyser (AIU-OVC-09). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniVibe. Use case: Bank Fee Analyser (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniVibe. Use case: Bank Fee Analyser (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OVC-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OVC-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OVC-046 Explain

```
Role: you assist the Payments Factory Lead at OmniVibe. Use case: Payment Failure Explainer (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Payments Factory Lead at OmniVibe. Use case: Payment Failure Explainer (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the marketplace payout and card settlement view. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Payments Factory Lead at OmniVibe. Use case: Payment Failure Explainer (AIU-OVC-10). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniVibe. Use case: Payment Failure Explainer (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniVibe. Use case: Payment Failure Explainer (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OVC-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OVC-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Group Treasurer at OmniVibe. Use case: Treasury Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Group Treasurer at OmniVibe. Use case: Treasury Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the peak-season inventory funding. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Group Treasurer at OmniVibe. Use case: Treasury Measures Narrator (AIU-OVC-11). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Group Treasurer at OmniVibe. Use case: Treasury Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Group Treasurer at OmniVibe. Use case: Treasury Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OVC-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Entity Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Entity Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Entity Fairness Auditor (AIU-OVC-12). Check the draft below against seasonal funding facilities, card settlement terms and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Entity Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Entity Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
