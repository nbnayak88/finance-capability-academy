# OmniWorks AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OW-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OW-001 Explain

```
Role: you assist the Cash Manager at OmniWorks. Use case: Missing Statement Watcher (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the Cash Manager at OmniWorks. Use case: Missing Statement Watcher (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the project advance and guarantee funding. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the Cash Manager at OmniWorks. Use case: Missing Statement Watcher (AIU-OW-01). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the Cash Manager at OmniWorks. Use case: Missing Statement Watcher (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the Cash Manager at OmniWorks. Use case: Missing Statement Watcher (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OW-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OW-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OW-006 Explain

```
Role: you assist the Cash Manager at OmniWorks. Use case: Cash Position Narrator (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Cash Manager at OmniWorks. Use case: Cash Position Narrator (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the euro and rupee intercompany settlement. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Cash Manager at OmniWorks. Use case: Cash Position Narrator (AIU-OW-02). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Cash Manager at OmniWorks. Use case: Cash Position Narrator (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Cash Manager at OmniWorks. Use case: Cash Position Narrator (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OW-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OW-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OW-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniWorks. Use case: Liquidity Forecast Assistant (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniWorks. Use case: Liquidity Forecast Assistant (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniWorks. Use case: Liquidity Forecast Assistant (AIU-OW-03). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniWorks. Use case: Liquidity Forecast Assistant (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniWorks. Use case: Liquidity Forecast Assistant (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OW-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OW-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OW-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniWorks. Use case: Forecast Variance Explainer (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniWorks. Use case: Forecast Variance Explainer (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the project advance and guarantee funding. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniWorks. Use case: Forecast Variance Explainer (AIU-OW-04). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniWorks. Use case: Forecast Variance Explainer (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniWorks. Use case: Forecast Variance Explainer (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OW-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OW-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OW-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniWorks. Use case: Payment Anomaly Detector (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniWorks. Use case: Payment Anomaly Detector (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the euro and rupee intercompany settlement. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniWorks. Use case: Payment Anomaly Detector (AIU-OW-05). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniWorks. Use case: Payment Anomaly Detector (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniWorks. Use case: Payment Anomaly Detector (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OW-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OW-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OW-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniWorks. Use case: Beneficiary Change Checker (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniWorks. Use case: Beneficiary Change Checker (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniWorks. Use case: Beneficiary Change Checker (AIU-OW-06). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniWorks. Use case: Beneficiary Change Checker (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniWorks. Use case: Beneficiary Change Checker (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OW-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OW-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OW-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniWorks. Use case: Exposure Summary Drafter (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniWorks. Use case: Exposure Summary Drafter (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the project advance and guarantee funding. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniWorks. Use case: Exposure Summary Drafter (AIU-OW-07). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniWorks. Use case: Exposure Summary Drafter (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniWorks. Use case: Exposure Summary Drafter (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OW-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OW-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OW-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniWorks. Use case: Covenant Headroom Monitor (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniWorks. Use case: Covenant Headroom Monitor (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the euro and rupee intercompany settlement. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Debt and Investments Manager at OmniWorks. Use case: Covenant Headroom Monitor (AIU-OW-08). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniWorks. Use case: Covenant Headroom Monitor (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniWorks. Use case: Covenant Headroom Monitor (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OW-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OW-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OW-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniWorks. Use case: Bank Fee Analyser (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniWorks. Use case: Bank Fee Analyser (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Bank Relationship Manager at OmniWorks. Use case: Bank Fee Analyser (AIU-OW-09). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniWorks. Use case: Bank Fee Analyser (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniWorks. Use case: Bank Fee Analyser (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OW-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OW-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OW-046 Explain

```
Role: you assist the Payments Factory Lead at OmniWorks. Use case: Payment Failure Explainer (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Payments Factory Lead at OmniWorks. Use case: Payment Failure Explainer (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the project advance and guarantee funding. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Payments Factory Lead at OmniWorks. Use case: Payment Failure Explainer (AIU-OW-10). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniWorks. Use case: Payment Failure Explainer (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniWorks. Use case: Payment Failure Explainer (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OW-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OW-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Group Treasurer at OmniWorks. Use case: Treasury Measures Narrator (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Group Treasurer at OmniWorks. Use case: Treasury Measures Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the euro and rupee intercompany settlement. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Group Treasurer at OmniWorks. Use case: Treasury Measures Narrator (AIU-OW-11). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Group Treasurer at OmniWorks. Use case: Treasury Measures Narrator (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Group Treasurer at OmniWorks. Use case: Treasury Measures Narrator (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OW-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Check the draft below against euro and rupee FX policy, bank guarantee limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Entity Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
