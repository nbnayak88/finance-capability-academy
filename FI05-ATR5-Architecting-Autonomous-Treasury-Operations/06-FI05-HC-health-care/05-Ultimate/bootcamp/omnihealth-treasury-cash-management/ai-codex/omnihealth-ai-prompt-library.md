# OmniHealth AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OHS-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OHS-001 Explain

```
Role: you assist the Cash Manager at OmniHealth. Use case: Missing Statement Watcher (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the Cash Manager at OmniHealth. Use case: Missing Statement Watcher (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the capital equipment funding plan. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the Cash Manager at OmniHealth. Use case: Missing Statement Watcher (AIU-OHS-01). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the Cash Manager at OmniHealth. Use case: Missing Statement Watcher (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the Cash Manager at OmniHealth. Use case: Missing Statement Watcher (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OHS-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OHS-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OHS-006 Explain

```
Role: you assist the Cash Manager at OmniHealth. Use case: Cash Position Narrator (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the Cash Manager at OmniHealth. Use case: Cash Position Narrator (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the Cash Manager at OmniHealth. Use case: Cash Position Narrator (AIU-OHS-02). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the Cash Manager at OmniHealth. Use case: Cash Position Narrator (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the Cash Manager at OmniHealth. Use case: Cash Position Narrator (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OHS-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OHS-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OHS-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniHealth. Use case: Liquidity Forecast Assistant (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniHealth. Use case: Liquidity Forecast Assistant (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniHealth. Use case: Liquidity Forecast Assistant (AIU-OHS-03). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniHealth. Use case: Liquidity Forecast Assistant (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniHealth. Use case: Liquidity Forecast Assistant (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OHS-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OHS-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OHS-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniHealth. Use case: Forecast Variance Explainer (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniHealth. Use case: Forecast Variance Explainer (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the capital equipment funding plan. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniHealth. Use case: Forecast Variance Explainer (AIU-OHS-04). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniHealth. Use case: Forecast Variance Explainer (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniHealth. Use case: Forecast Variance Explainer (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OHS-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OHS-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OHS-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniHealth. Use case: Payment Anomaly Detector (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniHealth. Use case: Payment Anomaly Detector (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniHealth. Use case: Payment Anomaly Detector (AIU-OHS-05). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniHealth. Use case: Payment Anomaly Detector (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniHealth. Use case: Payment Anomaly Detector (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OHS-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OHS-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OHS-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniHealth. Use case: Beneficiary Change Checker (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniHealth. Use case: Beneficiary Change Checker (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniHealth. Use case: Beneficiary Change Checker (AIU-OHS-06). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniHealth. Use case: Beneficiary Change Checker (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniHealth. Use case: Beneficiary Change Checker (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OHS-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OHS-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OHS-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniHealth. Use case: Exposure Summary Drafter (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniHealth. Use case: Exposure Summary Drafter (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the capital equipment funding plan. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniHealth. Use case: Exposure Summary Drafter (AIU-OHS-07). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniHealth. Use case: Exposure Summary Drafter (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniHealth. Use case: Exposure Summary Drafter (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OHS-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OHS-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OHS-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniHealth. Use case: Covenant Headroom Monitor (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniHealth. Use case: Covenant Headroom Monitor (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the Debt and Investments Manager at OmniHealth. Use case: Covenant Headroom Monitor (AIU-OHS-08). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniHealth. Use case: Covenant Headroom Monitor (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniHealth. Use case: Covenant Headroom Monitor (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OHS-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OHS-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OHS-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniHealth. Use case: Bank Fee Analyser (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniHealth. Use case: Bank Fee Analyser (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the Bank Relationship Manager at OmniHealth. Use case: Bank Fee Analyser (AIU-OHS-09). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniHealth. Use case: Bank Fee Analyser (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniHealth. Use case: Bank Fee Analyser (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OHS-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OHS-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OHS-046 Explain

```
Role: you assist the Payments Factory Lead at OmniHealth. Use case: Payment Failure Explainer (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Payments Factory Lead at OmniHealth. Use case: Payment Failure Explainer (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the capital equipment funding plan. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Payments Factory Lead at OmniHealth. Use case: Payment Failure Explainer (AIU-OHS-10). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniHealth. Use case: Payment Failure Explainer (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniHealth. Use case: Payment Failure Explainer (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OHS-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OHS-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OHS-051 Explain

```
Role: you assist the Group Treasurer at OmniHealth. Use case: Treasury Measures Narrator (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Group Treasurer at OmniHealth. Use case: Treasury Measures Narrator (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the payer receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Group Treasurer at OmniHealth. Use case: Treasury Measures Narrator (AIU-OHS-11). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Group Treasurer at OmniHealth. Use case: Treasury Measures Narrator (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Group Treasurer at OmniHealth. Use case: Treasury Measures Narrator (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OHS-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Entity Fairness Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Entity Fairness Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Entity Fairness Auditor (AIU-OHS-12). Check the draft below against restricted-fund rules for grants, capital approval limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Entity Fairness Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Entity Fairness Auditor (AIU-OHS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
