# OmniTech AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OTS-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OTS-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OTS-001 Explain

```
Role: you assist the Cash Manager at OmniTech. Use case: Missing Statement Watcher (AIU-OTS-01). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-002 Draft

```
Role: you assist the Cash Manager at OmniTech. Use case: Missing Statement Watcher (AIU-OTS-01). Using only the approved inputs below, draft the output for hardware and partner resale entities for the acquisition funding plan. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-003 Check

```
Role: you assist the Cash Manager at OmniTech. Use case: Missing Statement Watcher (AIU-OTS-01). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-004 Explain a result

```
Role: you assist the Cash Manager at OmniTech. Use case: Missing Statement Watcher (AIU-OTS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-005 Escalate

```
Role: you assist the Cash Manager at OmniTech. Use case: Missing Statement Watcher (AIU-OTS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OTS-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OTS-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OTS-006 Explain

```
Role: you assist the Cash Manager at OmniTech. Use case: Cash Position Narrator (AIU-OTS-02). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-007 Draft

```
Role: you assist the Cash Manager at OmniTech. Use case: Cash Position Narrator (AIU-OTS-02). Using only the approved inputs below, draft the output for managed services entities for the subscription receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-008 Check

```
Role: you assist the Cash Manager at OmniTech. Use case: Cash Position Narrator (AIU-OTS-02). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-009 Explain a result

```
Role: you assist the Cash Manager at OmniTech. Use case: Cash Position Narrator (AIU-OTS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OTS-010 Escalate

```
Role: you assist the Cash Manager at OmniTech. Use case: Cash Position Narrator (AIU-OTS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OTS-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OTS-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OTS-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniTech. Use case: Liquidity Forecast Assistant (AIU-OTS-03). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OTS-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniTech. Use case: Liquidity Forecast Assistant (AIU-OTS-03). Using only the approved inputs below, draft the output for software subscription entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OTS-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniTech. Use case: Liquidity Forecast Assistant (AIU-OTS-03). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OTS-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniTech. Use case: Liquidity Forecast Assistant (AIU-OTS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OTS-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniTech. Use case: Liquidity Forecast Assistant (AIU-OTS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OTS-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OTS-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OTS-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniTech. Use case: Forecast Variance Explainer (AIU-OTS-04). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OTS-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniTech. Use case: Forecast Variance Explainer (AIU-OTS-04). Using only the approved inputs below, draft the output for hardware and partner resale entities for the acquisition funding plan. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OTS-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniTech. Use case: Forecast Variance Explainer (AIU-OTS-04). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OTS-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniTech. Use case: Forecast Variance Explainer (AIU-OTS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OTS-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniTech. Use case: Forecast Variance Explainer (AIU-OTS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OTS-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OTS-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OTS-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniTech. Use case: Payment Anomaly Detector (AIU-OTS-05). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OTS-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniTech. Use case: Payment Anomaly Detector (AIU-OTS-05). Using only the approved inputs below, draft the output for managed services entities for the subscription receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OTS-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniTech. Use case: Payment Anomaly Detector (AIU-OTS-05). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OTS-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniTech. Use case: Payment Anomaly Detector (AIU-OTS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OTS-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniTech. Use case: Payment Anomaly Detector (AIU-OTS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OTS-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OTS-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OTS-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniTech. Use case: Beneficiary Change Checker (AIU-OTS-06). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OTS-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniTech. Use case: Beneficiary Change Checker (AIU-OTS-06). Using only the approved inputs below, draft the output for software subscription entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OTS-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniTech. Use case: Beneficiary Change Checker (AIU-OTS-06). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OTS-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniTech. Use case: Beneficiary Change Checker (AIU-OTS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OTS-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniTech. Use case: Beneficiary Change Checker (AIU-OTS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OTS-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OTS-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OTS-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniTech. Use case: Exposure Summary Drafter (AIU-OTS-07). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OTS-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniTech. Use case: Exposure Summary Drafter (AIU-OTS-07). Using only the approved inputs below, draft the output for hardware and partner resale entities for the acquisition funding plan. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OTS-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniTech. Use case: Exposure Summary Drafter (AIU-OTS-07). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OTS-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniTech. Use case: Exposure Summary Drafter (AIU-OTS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OTS-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniTech. Use case: Exposure Summary Drafter (AIU-OTS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OTS-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OTS-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OTS-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniTech. Use case: Covenant Headroom Monitor (AIU-OTS-08). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OTS-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniTech. Use case: Covenant Headroom Monitor (AIU-OTS-08). Using only the approved inputs below, draft the output for managed services entities for the subscription receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OTS-038 Check

```
Role: you assist the Debt and Investments Manager at OmniTech. Use case: Covenant Headroom Monitor (AIU-OTS-08). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OTS-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniTech. Use case: Covenant Headroom Monitor (AIU-OTS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OTS-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniTech. Use case: Covenant Headroom Monitor (AIU-OTS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OTS-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OTS-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OTS-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniTech. Use case: Bank Fee Analyser (AIU-OTS-09). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OTS-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniTech. Use case: Bank Fee Analyser (AIU-OTS-09). Using only the approved inputs below, draft the output for software subscription entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OTS-043 Check

```
Role: you assist the Bank Relationship Manager at OmniTech. Use case: Bank Fee Analyser (AIU-OTS-09). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OTS-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniTech. Use case: Bank Fee Analyser (AIU-OTS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OTS-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniTech. Use case: Bank Fee Analyser (AIU-OTS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OTS-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OTS-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OTS-046 Explain

```
Role: you assist the Payments Factory Lead at OmniTech. Use case: Payment Failure Explainer (AIU-OTS-10). Explain in plain words what this use case does for managed services entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OTS-047 Draft

```
Role: you assist the Payments Factory Lead at OmniTech. Use case: Payment Failure Explainer (AIU-OTS-10). Using only the approved inputs below, draft the output for hardware and partner resale entities for the acquisition funding plan. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OTS-048 Check

```
Role: you assist the Payments Factory Lead at OmniTech. Use case: Payment Failure Explainer (AIU-OTS-10). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OTS-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniTech. Use case: Payment Failure Explainer (AIU-OTS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OTS-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniTech. Use case: Payment Failure Explainer (AIU-OTS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OTS-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OTS-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OTS-051 Explain

```
Role: you assist the Group Treasurer at OmniTech. Use case: Treasury Measures Narrator (AIU-OTS-11). Explain in plain words what this use case does for software subscription entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OTS-052 Draft

```
Role: you assist the Group Treasurer at OmniTech. Use case: Treasury Measures Narrator (AIU-OTS-11). Using only the approved inputs below, draft the output for managed services entities for the subscription receipts forecast. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OTS-053 Check

```
Role: you assist the Group Treasurer at OmniTech. Use case: Treasury Measures Narrator (AIU-OTS-11). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OTS-054 Explain a result

```
Role: you assist the Group Treasurer at OmniTech. Use case: Treasury Measures Narrator (AIU-OTS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OTS-055 Escalate

```
Role: you assist the Group Treasurer at OmniTech. Use case: Treasury Measures Narrator (AIU-OTS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OTS-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OTS-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OTS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Entity Fairness Auditor (AIU-OTS-12). Explain in plain words what this use case does for hardware and partner resale entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Entity Fairness Auditor (AIU-OTS-12). Using only the approved inputs below, draft the output for software subscription entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Entity Fairness Auditor (AIU-OTS-12). Check the draft below against investment policy for surplus cash, acquisition funding limits and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Entity Fairness Auditor (AIU-OTS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Entity Fairness Auditor (AIU-OTS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
