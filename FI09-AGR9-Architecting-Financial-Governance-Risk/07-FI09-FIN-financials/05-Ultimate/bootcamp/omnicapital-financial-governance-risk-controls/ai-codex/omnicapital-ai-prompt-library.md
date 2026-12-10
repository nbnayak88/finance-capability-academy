# OmniCapital AI prompt library (FI09)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Control Exception Watcher (Monitor)

Owner: AI Control Analytics Owner (OCF-A01). Watches automated control rules and flags breaks to the owner.

### PR-OCF-001 Explain

```
Role: you assist the AI Control Analytics Owner at OmniCapital. Use case: Control Exception Watcher (AIU-OCF-01). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the AI Control Analytics Owner at OmniCapital. Use case: Control Exception Watcher (AIU-OCF-01). Using only the approved inputs below, draft the output for asset and wealth management entities for the payment controls. Mark anything you are unsure of.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the AI Control Analytics Owner at OmniCapital. Use case: Control Exception Watcher (AIU-OCF-01). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the AI Control Analytics Owner at OmniCapital. Use case: Control Exception Watcher (AIU-OCF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the AI Control Analytics Owner at OmniCapital. Use case: Control Exception Watcher (AIU-OCF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

## AIU-OCF-02 Configuration Change Monitor (Monitor)

Owner: GRC Systems Lead (OCF-R09). Reports changes to settings that affect financial controls.

### PR-OCF-006 Explain

```
Role: you assist the GRC Systems Lead at OmniCapital. Use case: Configuration Change Monitor (AIU-OCF-02). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the GRC Systems Lead at OmniCapital. Use case: Configuration Change Monitor (AIU-OCF-02). Using only the approved inputs below, draft the output for insurance entities for the regulatory capital controls. Mark anything you are unsure of.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the GRC Systems Lead at OmniCapital. Use case: Configuration Change Monitor (AIU-OCF-02). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the GRC Systems Lead at OmniCapital. Use case: Configuration Change Monitor (AIU-OCF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the GRC Systems Lead at OmniCapital. Use case: Configuration Change Monitor (AIU-OCF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

## AIU-OCF-03 Evidence Completeness Checker (Monitor)

Owner: AI Evidence Review Steward (OCF-A02). Checks that test evidence is complete and matches the control and period.

### PR-OCF-011 Explain

```
Role: you assist the AI Evidence Review Steward at OmniCapital. Use case: Evidence Completeness Checker (AIU-OCF-03). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the AI Evidence Review Steward at OmniCapital. Use case: Evidence Completeness Checker (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking entities for the financial reporting controls. Mark anything you are unsure of.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the AI Evidence Review Steward at OmniCapital. Use case: Evidence Completeness Checker (AIU-OCF-03). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the AI Evidence Review Steward at OmniCapital. Use case: Evidence Completeness Checker (AIU-OCF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the AI Evidence Review Steward at OmniCapital. Use case: Evidence Completeness Checker (AIU-OCF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

## AIU-OCF-04 Test Sample Selector (Recommend)

Owner: Control Tester (OCF-R05). Suggests a test sample by stated method and explains the choice.

### PR-OCF-016 Explain

```
Role: you assist the Control Tester at OmniCapital. Use case: Test Sample Selector (AIU-OCF-04). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the Control Tester at OmniCapital. Use case: Test Sample Selector (AIU-OCF-04). Using only the approved inputs below, draft the output for asset and wealth management entities for the payment controls. Mark anything you are unsure of.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the Control Tester at OmniCapital. Use case: Test Sample Selector (AIU-OCF-04). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the Control Tester at OmniCapital. Use case: Test Sample Selector (AIU-OCF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the Control Tester at OmniCapital. Use case: Test Sample Selector (AIU-OCF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

## AIU-OCF-05 Issue Root Cause Drafter (Draft)

Owner: Head of Internal Controls (OCF-R02). Drafts a root cause and remediation plan for a failed control.

### PR-OCF-021 Explain

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Issue Root Cause Drafter (AIU-OCF-05). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Issue Root Cause Drafter (AIU-OCF-05). Using only the approved inputs below, draft the output for insurance entities for the regulatory capital controls. Mark anything you are unsure of.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Issue Root Cause Drafter (AIU-OCF-05). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Issue Root Cause Drafter (AIU-OCF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Issue Root Cause Drafter (AIU-OCF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

## AIU-OCF-06 Access Conflict Analyser (Monitor)

Owner: Access Governance Lead (OCF-R07). Flags conflicting duties in access requests and current access.

### PR-OCF-026 Explain

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Access Conflict Analyser (AIU-OCF-06). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Access Conflict Analyser (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking entities for the financial reporting controls. Mark anything you are unsure of.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Access Conflict Analyser (AIU-OCF-06). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Access Conflict Analyser (AIU-OCF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Access Conflict Analyser (AIU-OCF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

## AIU-OCF-07 Emergency Access Reviewer (Draft)

Owner: Access Governance Lead (OCF-R07). Summarises what was done in emergency access sessions for review.

### PR-OCF-031 Explain

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Emergency Access Reviewer (AIU-OCF-07). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Emergency Access Reviewer (AIU-OCF-07). Using only the approved inputs below, draft the output for asset and wealth management entities for the payment controls. Mark anything you are unsure of.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Emergency Access Reviewer (AIU-OCF-07). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Emergency Access Reviewer (AIU-OCF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the Access Governance Lead at OmniCapital. Use case: Emergency Access Reviewer (AIU-OCF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

## AIU-OCF-08 Risk Signal Scanner (Monitor)

Owner: AI Risk Signal Reviewer (OCF-A03). Scans indicators and news for signals that a risk rating may need review.

### PR-OCF-036 Explain

```
Role: you assist the AI Risk Signal Reviewer at OmniCapital. Use case: Risk Signal Scanner (AIU-OCF-08). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the AI Risk Signal Reviewer at OmniCapital. Use case: Risk Signal Scanner (AIU-OCF-08). Using only the approved inputs below, draft the output for insurance entities for the regulatory capital controls. Mark anything you are unsure of.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the AI Risk Signal Reviewer at OmniCapital. Use case: Risk Signal Scanner (AIU-OCF-08). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the AI Risk Signal Reviewer at OmniCapital. Use case: Risk Signal Scanner (AIU-OCF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the AI Risk Signal Reviewer at OmniCapital. Use case: Risk Signal Scanner (AIU-OCF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

## AIU-OCF-09 Certification Summariser (Draft)

Owner: Chief Financial Officer (OCF-R11). Drafts a summary of certifications and open issues for disclosure review.

### PR-OCF-041 Explain

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: Certification Summariser (AIU-OCF-09). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: Certification Summariser (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking entities for the financial reporting controls. Mark anything you are unsure of.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: Certification Summariser (AIU-OCF-09). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: Certification Summariser (AIU-OCF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: Certification Summariser (AIU-OCF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OCF-10 Control Rationalisation Advisor (Recommend)

Owner: Head of Internal Controls (OCF-R02). Suggests duplicate or low-value controls that could be merged or automated.

### PR-OCF-046 Explain

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Control Rationalisation Advisor (AIU-OCF-10). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Control Rationalisation Advisor (AIU-OCF-10). Using only the approved inputs below, draft the output for asset and wealth management entities for the payment controls. Mark anything you are unsure of.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Control Rationalisation Advisor (AIU-OCF-10). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Control Rationalisation Advisor (AIU-OCF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Head of Internal Controls at OmniCapital. Use case: Control Rationalisation Advisor (AIU-OCF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

## AIU-OCF-11 Governance Measures Narrator (Draft)

Owner: Chief Risk Officer (OCF-R01). Drafts a reading of failures, overdue issues and conflicts, labelling scenario and measured figures.

### PR-OCF-051 Explain

```
Role: you assist the Chief Risk Officer at OmniCapital. Use case: Governance Measures Narrator (AIU-OCF-11). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Chief Risk Officer at OmniCapital. Use case: Governance Measures Narrator (AIU-OCF-11). Using only the approved inputs below, draft the output for insurance entities for the regulatory capital controls. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Chief Risk Officer at OmniCapital. Use case: Governance Measures Narrator (AIU-OCF-11). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Chief Risk Officer at OmniCapital. Use case: Governance Measures Narrator (AIU-OCF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Chief Risk Officer at OmniCapital. Use case: Governance Measures Narrator (AIU-OCF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

## AIU-OCF-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A04). Checks whether exception and test rules target some teams more than the risk supports.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking entities for the financial reporting controls. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). Check the draft below against banking regulation, SOX-style internal control rules and model risk policy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
