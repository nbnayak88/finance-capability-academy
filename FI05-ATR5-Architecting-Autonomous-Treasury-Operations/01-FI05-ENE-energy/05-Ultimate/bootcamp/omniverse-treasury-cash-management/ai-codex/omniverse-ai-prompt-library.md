# OmniVerse AI prompt library (FI05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Missing Statement Watcher (Monitor)

Owner: Cash Manager (OVE-R02). Watches expected bank statements and flags any that are missing or incomplete.

### PR-OVE-001 Explain

```
Role: you assist the Cash Manager at OmniVerse. Use case: Missing Statement Watcher (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Cash Manager at OmniVerse. Use case: Missing Statement Watcher (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the joint-venture cash-call funding. Mark anything you are unsure of.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Cash Manager at OmniVerse. Use case: Missing Statement Watcher (AIU-OVE-01). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Cash Manager at OmniVerse. Use case: Missing Statement Watcher (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Cash Manager at OmniVerse. Use case: Missing Statement Watcher (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a bank or change a position. Alerts only; the cash manager acts.

Human check: Cash Manager reviews the output before any use.

## AIU-OVE-02 Cash Position Narrator (Draft)

Owner: Cash Manager (OVE-R02). Drafts the morning summary of the cash position and the main movements.

### PR-OVE-006 Explain

```
Role: you assist the Cash Manager at OmniVerse. Use case: Cash Position Narrator (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Cash Manager at OmniVerse. Use case: Cash Position Narrator (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the margin-call funding decision. Mark anything you are unsure of.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Cash Manager at OmniVerse. Use case: Cash Position Narrator (AIU-OVE-02). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Cash Manager at OmniVerse. Use case: Cash Position Narrator (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Cash Manager at OmniVerse. Use case: Cash Position Narrator (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: move cash. Uses statement data only; the cash manager decides.

Human check: Cash Manager reviews the output before any use.

## AIU-OVE-03 Liquidity Forecast Assistant (Recommend)

Owner: AI Cash Forecast Owner (OVE-A01). Forecasts receipts and payments from history and open items, with confidence ranges.

### PR-OVE-011 Explain

```
Role: you assist the AI Cash Forecast Owner at OmniVerse. Use case: Liquidity Forecast Assistant (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the AI Cash Forecast Owner at OmniVerse. Use case: Liquidity Forecast Assistant (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the AI Cash Forecast Owner at OmniVerse. Use case: Liquidity Forecast Assistant (AIU-OVE-03). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the AI Cash Forecast Owner at OmniVerse. Use case: Liquidity Forecast Assistant (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the AI Cash Forecast Owner at OmniVerse. Use case: Liquidity Forecast Assistant (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: replace an entity's own forecast. Entity owners confirm or override.

Human check: AI Cash Forecast Owner reviews the output before any use.

## AIU-OVE-04 Forecast Variance Explainer (Recommend)

Owner: Liquidity Forecasting Analyst (OVE-R03). Explains the main reasons why actual cash differed from forecast.

### PR-OVE-016 Explain

```
Role: you assist the Liquidity Forecasting Analyst at OmniVerse. Use case: Forecast Variance Explainer (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Liquidity Forecasting Analyst at OmniVerse. Use case: Forecast Variance Explainer (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the joint-venture cash-call funding. Mark anything you are unsure of.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Liquidity Forecasting Analyst at OmniVerse. Use case: Forecast Variance Explainer (AIU-OVE-04). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Liquidity Forecasting Analyst at OmniVerse. Use case: Forecast Variance Explainer (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Liquidity Forecasting Analyst at OmniVerse. Use case: Forecast Variance Explainer (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change the forecast method. The analyst decides what to change.

Human check: Liquidity Forecasting Analyst reviews the output before any use.

## AIU-OVE-05 Payment Anomaly Detector (Monitor)

Owner: AI Payment Anomaly Steward (OVE-A02). Flags payments unusual by amount, beneficiary, country or timing before release.

### PR-OVE-021 Explain

```
Role: you assist the AI Payment Anomaly Steward at OmniVerse. Use case: Payment Anomaly Detector (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the AI Payment Anomaly Steward at OmniVerse. Use case: Payment Anomaly Detector (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the margin-call funding decision. Mark anything you are unsure of.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the AI Payment Anomaly Steward at OmniVerse. Use case: Payment Anomaly Detector (AIU-OVE-05). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the AI Payment Anomaly Steward at OmniVerse. Use case: Payment Anomaly Detector (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the AI Payment Anomaly Steward at OmniVerse. Use case: Payment Anomaly Detector (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or release a payment. Alerts only; two people decide.

Human check: AI Payment Anomaly Steward reviews the output before any use.

## AIU-OVE-06 Beneficiary Change Checker (Monitor)

Owner: Treasury Controls and Fraud Lead (OVE-R09). Compares a beneficiary bank change with independent sources and past patterns.

### PR-OVE-026 Explain

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVerse. Use case: Beneficiary Change Checker (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVerse. Use case: Beneficiary Change Checker (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVerse. Use case: Beneficiary Change Checker (AIU-OVE-06). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVerse. Use case: Beneficiary Change Checker (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Treasury Controls and Fraud Lead at OmniVerse. Use case: Beneficiary Change Checker (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change beneficiary details. Reads requests only; a person completes the call-back.

Human check: Treasury Controls and Fraud Lead reviews the output before any use.

## AIU-OVE-07 Exposure Summary Drafter (Draft)

Owner: AI Market and Exposure Reviewer (OVE-A03). Drafts a summary of currency exposures by date and the hedge cover against policy.

### PR-OVE-031 Explain

```
Role: you assist the AI Market and Exposure Reviewer at OmniVerse. Use case: Exposure Summary Drafter (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the AI Market and Exposure Reviewer at OmniVerse. Use case: Exposure Summary Drafter (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the joint-venture cash-call funding. Mark anything you are unsure of.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the AI Market and Exposure Reviewer at OmniVerse. Use case: Exposure Summary Drafter (AIU-OVE-07). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the AI Market and Exposure Reviewer at OmniVerse. Use case: Exposure Summary Drafter (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the AI Market and Exposure Reviewer at OmniVerse. Use case: Exposure Summary Drafter (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place a hedge. The FX manager decides.

Human check: AI Market and Exposure Reviewer reviews the output before any use.

## AIU-OVE-08 Covenant Headroom Monitor (Monitor)

Owner: Debt and Investments Manager (OVE-R07). Calculates covenant headroom from forecasts and warns when it falls below the limit.

### PR-OVE-036 Explain

```
Role: you assist the Debt and Investments Manager at OmniVerse. Use case: Covenant Headroom Monitor (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Debt and Investments Manager at OmniVerse. Use case: Covenant Headroom Monitor (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the margin-call funding decision. Mark anything you are unsure of.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Debt and Investments Manager at OmniVerse. Use case: Covenant Headroom Monitor (AIU-OVE-08). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Debt and Investments Manager at OmniVerse. Use case: Covenant Headroom Monitor (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Debt and Investments Manager at OmniVerse. Use case: Covenant Headroom Monitor (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: talk to lenders. Warnings only; the treasurer decides.

Human check: Debt and Investments Manager reviews the output before any use.

## AIU-OVE-09 Bank Fee Analyser (Recommend)

Owner: Bank Relationship Manager (OVE-R05). Compares bank fee statements with agreed prices and lists overcharges.

### PR-OVE-041 Explain

```
Role: you assist the Bank Relationship Manager at OmniVerse. Use case: Bank Fee Analyser (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Bank Relationship Manager at OmniVerse. Use case: Bank Fee Analyser (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Bank Relationship Manager at OmniVerse. Use case: Bank Fee Analyser (AIU-OVE-09). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Bank Relationship Manager at OmniVerse. Use case: Bank Fee Analyser (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Bank Relationship Manager at OmniVerse. Use case: Bank Fee Analyser (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: dispute a fee with a bank. The manager decides and raises it.

Human check: Bank Relationship Manager reviews the output before any use.

## AIU-OVE-10 Payment Failure Explainer (Recommend)

Owner: Payments Factory Lead (OVE-R04). Reads a bank rejection and explains the cause and the fix.

### PR-OVE-046 Explain

```
Role: you assist the Payments Factory Lead at OmniVerse. Use case: Payment Failure Explainer (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Payments Factory Lead at OmniVerse. Use case: Payment Failure Explainer (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the joint-venture cash-call funding. Mark anything you are unsure of.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Payments Factory Lead at OmniVerse. Use case: Payment Failure Explainer (AIU-OVE-10). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Payments Factory Lead at OmniVerse. Use case: Payment Failure Explainer (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Payments Factory Lead at OmniVerse. Use case: Payment Failure Explainer (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: resend a payment. The lead fixes and resends after approval.

Human check: Payments Factory Lead reviews the output before any use.

## AIU-OVE-11 Treasury Measures Narrator (Draft)

Owner: Group Treasurer (OVE-R01). Drafts a short reading of forecast accuracy, idle cash and fees, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Group Treasurer at OmniVerse. Use case: Treasury Measures Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Group Treasurer at OmniVerse. Use case: Treasury Measures Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the margin-call funding decision. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Group Treasurer at OmniVerse. Use case: Treasury Measures Narrator (AIU-OVE-11). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Group Treasurer at OmniVerse. Use case: Treasury Measures Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Group Treasurer at OmniVerse. Use case: Treasury Measures Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Group Treasurer reviews the output before any use.

## AIU-OVE-12 Entity Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether pooling and forecasting treat some entities' cash needs less fairly than others.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the morning group cash position. Mark anything you are unsure of.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Check the draft below against commodity margin and collateral rules, joint-operating-agreement funding and dual approval for payments above threshold. List each problem with the line it affects.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Entity Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule or limit. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
