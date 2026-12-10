# OmniForge AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OMF-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OMF-001 Explain

```
Role: you assist the Cash Manager at OmniForge. Use case: Missing Statement Watcher (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the Cash Manager at OmniForge. Use case: Missing Statement Watcher (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals entities for the export receipts and FX conversion. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the Cash Manager at OmniForge. Use case: Missing Statement Watcher (AIU-OMF-01). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the Cash Manager at OmniForge. Use case: Missing Statement Watcher (AIU-OMF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the Cash Manager at OmniForge. Use case: Missing Statement Watcher (AIU-OMF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OMF-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OMF-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OMF-006 Explain

```
Role: you assist the Cash Manager at OmniForge. Use case: Cash Position Narrator (AIU-OMF-02). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Cash Manager at OmniForge. Use case: Cash Position Narrator (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals entities for the plant working-capital funding. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Cash Manager at OmniForge. Use case: Cash Position Narrator (AIU-OMF-02). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Cash Manager at OmniForge. Use case: Cash Position Narrator (AIU-OMF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Cash Manager at OmniForge. Use case: Cash Position Narrator (AIU-OMF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OMF-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OMF-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OMF-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniForge. Use case: Liquidity Forecast Assistant (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniForge. Use case: Liquidity Forecast Assistant (AIU-OMF-03). Using only the approved inputs below, draft the output for cement and aggregates plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniForge. Use case: Liquidity Forecast Assistant (AIU-OMF-03). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniForge. Use case: Liquidity Forecast Assistant (AIU-OMF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniForge. Use case: Liquidity Forecast Assistant (AIU-OMF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OMF-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OMF-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OMF-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniForge. Use case: Forecast Variance Explainer (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniForge. Use case: Forecast Variance Explainer (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals entities for the export receipts and FX conversion. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniForge. Use case: Forecast Variance Explainer (AIU-OMF-04). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniForge. Use case: Forecast Variance Explainer (AIU-OMF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniForge. Use case: Forecast Variance Explainer (AIU-OMF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OMF-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OMF-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OMF-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniForge. Use case: Payment Anomaly Detector (AIU-OMF-05). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniForge. Use case: Payment Anomaly Detector (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals entities for the plant working-capital funding. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniForge. Use case: Payment Anomaly Detector (AIU-OMF-05). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniForge. Use case: Payment Anomaly Detector (AIU-OMF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniForge. Use case: Payment Anomaly Detector (AIU-OMF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OMF-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OMF-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OMF-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniForge. Use case: Beneficiary Change Checker (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniForge. Use case: Beneficiary Change Checker (AIU-OMF-06). Using only the approved inputs below, draft the output for cement and aggregates plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniForge. Use case: Beneficiary Change Checker (AIU-OMF-06). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniForge. Use case: Beneficiary Change Checker (AIU-OMF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniForge. Use case: Beneficiary Change Checker (AIU-OMF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OMF-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OMF-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OMF-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniForge. Use case: Exposure Summary Drafter (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniForge. Use case: Exposure Summary Drafter (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals entities for the export receipts and FX conversion. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniForge. Use case: Exposure Summary Drafter (AIU-OMF-07). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniForge. Use case: Exposure Summary Drafter (AIU-OMF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniForge. Use case: Exposure Summary Drafter (AIU-OMF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OMF-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OMF-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OMF-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniForge. Use case: Covenant Headroom Monitor (AIU-OMF-08). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniForge. Use case: Covenant Headroom Monitor (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals entities for the plant working-capital funding. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Debt and Investments Manager at OmniForge. Use case: Covenant Headroom Monitor (AIU-OMF-08). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniForge. Use case: Covenant Headroom Monitor (AIU-OMF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniForge. Use case: Covenant Headroom Monitor (AIU-OMF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OMF-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OMF-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OMF-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniForge. Use case: Bank Fee Analyser (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniForge. Use case: Bank Fee Analyser (AIU-OMF-09). Using only the approved inputs below, draft the output for cement and aggregates plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the Bank Relationship Manager at OmniForge. Use case: Bank Fee Analyser (AIU-OMF-09). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniForge. Use case: Bank Fee Analyser (AIU-OMF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniForge. Use case: Bank Fee Analyser (AIU-OMF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OMF-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OMF-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OMF-046 Explain

```
Role: you assist the Payments Factory Lead at OmniForge. Use case: Payment Failure Explainer (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Payments Factory Lead at OmniForge. Use case: Payment Failure Explainer (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals entities for the export receipts and FX conversion. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Payments Factory Lead at OmniForge. Use case: Payment Failure Explainer (AIU-OMF-10). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniForge. Use case: Payment Failure Explainer (AIU-OMF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniForge. Use case: Payment Failure Explainer (AIU-OMF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OMF-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OMF-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OMF-051 Explain

```
Role: you assist the Group Treasurer at OmniForge. Use case: Treasury Measures Narrator (AIU-OMF-11). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Group Treasurer at OmniForge. Use case: Treasury Measures Narrator (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals entities for the plant working-capital funding. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Group Treasurer at OmniForge. Use case: Treasury Measures Narrator (AIU-OMF-11). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Group Treasurer at OmniForge. Use case: Treasury Measures Narrator (AIU-OMF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Group Treasurer at OmniForge. Use case: Treasury Measures Narrator (AIU-OMF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OMF-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OMF-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OMF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Entity Fairness Auditor (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Entity Fairness Auditor (AIU-OMF-12). Using only the approved inputs below, draft the output for cement and aggregates plants for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Entity Fairness Auditor (AIU-OMF-12). Check the draft below against working-capital limits by plant, FX hedge policy for export receipts and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Entity Fairness Auditor (AIU-OMF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Entity Fairness Auditor (AIU-OMF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
