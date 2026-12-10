# OmniVibe AI prompt library (FI09)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Control Exception Watcher (Monitor)

Owner: AI Control Analytics Owner (OVC-A01). Watches automated control rules and flags breaks to the owner.

### PR-OVC-001 Explain

```
Role: you assist the AI Control Analytics Owner at OmniVibe. Use case: Control Exception Watcher (AIU-OVC-01). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the AI Control Analytics Owner at OmniVibe. Use case: Control Exception Watcher (AIU-OVC-01). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory shrinkage controls. Mark anything you are unsure of.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the AI Control Analytics Owner at OmniVibe. Use case: Control Exception Watcher (AIU-OVC-01). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the AI Control Analytics Owner at OmniVibe. Use case: Control Exception Watcher (AIU-OVC-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the AI Control Analytics Owner at OmniVibe. Use case: Control Exception Watcher (AIU-OVC-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

## AIU-OVC-02 Configuration Change Monitor (Monitor)

Owner: GRC Systems Lead (OVC-R09). Reports changes to settings that affect financial controls.

### PR-OVC-006 Explain

```
Role: you assist the GRC Systems Lead at OmniVibe. Use case: Configuration Change Monitor (AIU-OVC-02). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the GRC Systems Lead at OmniVibe. Use case: Configuration Change Monitor (AIU-OVC-02). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the returns and refund controls. Mark anything you are unsure of.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the GRC Systems Lead at OmniVibe. Use case: Configuration Change Monitor (AIU-OVC-02). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the GRC Systems Lead at OmniVibe. Use case: Configuration Change Monitor (AIU-OVC-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the GRC Systems Lead at OmniVibe. Use case: Configuration Change Monitor (AIU-OVC-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

## AIU-OVC-03 Evidence Completeness Checker (Monitor)

Owner: AI Evidence Review Steward (OVC-A02). Checks that test evidence is complete and matches the control and period.

### PR-OVC-011 Explain

```
Role: you assist the AI Evidence Review Steward at OmniVibe. Use case: Evidence Completeness Checker (AIU-OVC-03). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the AI Evidence Review Steward at OmniVibe. Use case: Evidence Completeness Checker (AIU-OVC-03). Using only the approved inputs below, draft the output for store retail entities for the store cash controls. Mark anything you are unsure of.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the AI Evidence Review Steward at OmniVibe. Use case: Evidence Completeness Checker (AIU-OVC-03). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the AI Evidence Review Steward at OmniVibe. Use case: Evidence Completeness Checker (AIU-OVC-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the AI Evidence Review Steward at OmniVibe. Use case: Evidence Completeness Checker (AIU-OVC-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

## AIU-OVC-04 Test Sample Selector (Recommend)

Owner: Control Tester (OVC-R05). Suggests a test sample by stated method and explains the choice.

### PR-OVC-016 Explain

```
Role: you assist the Control Tester at OmniVibe. Use case: Test Sample Selector (AIU-OVC-04). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Control Tester at OmniVibe. Use case: Test Sample Selector (AIU-OVC-04). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory shrinkage controls. Mark anything you are unsure of.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Control Tester at OmniVibe. Use case: Test Sample Selector (AIU-OVC-04). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Control Tester at OmniVibe. Use case: Test Sample Selector (AIU-OVC-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Control Tester at OmniVibe. Use case: Test Sample Selector (AIU-OVC-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

## AIU-OVC-05 Issue Root Cause Drafter (Draft)

Owner: Head of Internal Controls (OVC-R02). Drafts a root cause and remediation plan for a failed control.

### PR-OVC-021 Explain

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Issue Root Cause Drafter (AIU-OVC-05). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Issue Root Cause Drafter (AIU-OVC-05). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the returns and refund controls. Mark anything you are unsure of.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Issue Root Cause Drafter (AIU-OVC-05). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Issue Root Cause Drafter (AIU-OVC-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Issue Root Cause Drafter (AIU-OVC-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

## AIU-OVC-06 Access Conflict Analyser (Monitor)

Owner: Access Governance Lead (OVC-R07). Flags conflicting duties in access requests and current access.

### PR-OVC-026 Explain

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Access Conflict Analyser (AIU-OVC-06). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Access Conflict Analyser (AIU-OVC-06). Using only the approved inputs below, draft the output for store retail entities for the store cash controls. Mark anything you are unsure of.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Access Conflict Analyser (AIU-OVC-06). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Access Conflict Analyser (AIU-OVC-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Access Conflict Analyser (AIU-OVC-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

## AIU-OVC-07 Emergency Access Reviewer (Draft)

Owner: Access Governance Lead (OVC-R07). Summarises what was done in emergency access sessions for review.

### PR-OVC-031 Explain

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Emergency Access Reviewer (AIU-OVC-07). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Emergency Access Reviewer (AIU-OVC-07). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory shrinkage controls. Mark anything you are unsure of.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Emergency Access Reviewer (AIU-OVC-07). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Emergency Access Reviewer (AIU-OVC-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Access Governance Lead at OmniVibe. Use case: Emergency Access Reviewer (AIU-OVC-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

## AIU-OVC-08 Risk Signal Scanner (Monitor)

Owner: AI Risk Signal Reviewer (OVC-A03). Scans indicators and news for signals that a risk rating may need review.

### PR-OVC-036 Explain

```
Role: you assist the AI Risk Signal Reviewer at OmniVibe. Use case: Risk Signal Scanner (AIU-OVC-08). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the AI Risk Signal Reviewer at OmniVibe. Use case: Risk Signal Scanner (AIU-OVC-08). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the returns and refund controls. Mark anything you are unsure of.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the AI Risk Signal Reviewer at OmniVibe. Use case: Risk Signal Scanner (AIU-OVC-08). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the AI Risk Signal Reviewer at OmniVibe. Use case: Risk Signal Scanner (AIU-OVC-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the AI Risk Signal Reviewer at OmniVibe. Use case: Risk Signal Scanner (AIU-OVC-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

## AIU-OVC-09 Certification Summariser (Draft)

Owner: Chief Financial Officer (OVC-R11). Drafts a summary of certifications and open issues for disclosure review.

### PR-OVC-041 Explain

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Certification Summariser (AIU-OVC-09). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Certification Summariser (AIU-OVC-09). Using only the approved inputs below, draft the output for store retail entities for the store cash controls. Mark anything you are unsure of.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Certification Summariser (AIU-OVC-09). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Certification Summariser (AIU-OVC-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Chief Financial Officer at OmniVibe. Use case: Certification Summariser (AIU-OVC-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OVC-10 Control Rationalisation Advisor (Recommend)

Owner: Head of Internal Controls (OVC-R02). Suggests duplicate or low-value controls that could be merged or automated.

### PR-OVC-046 Explain

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Control Rationalisation Advisor (AIU-OVC-10). Explain in plain words what this use case does for e-commerce and marketplace entities, and list what it must never do.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Control Rationalisation Advisor (AIU-OVC-10). Using only the approved inputs below, draft the output for franchise and licensing entities for the inventory shrinkage controls. Mark anything you are unsure of.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Control Rationalisation Advisor (AIU-OVC-10). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Control Rationalisation Advisor (AIU-OVC-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Head of Internal Controls at OmniVibe. Use case: Control Rationalisation Advisor (AIU-OVC-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

## AIU-OVC-11 Governance Measures Narrator (Draft)

Owner: Chief Risk Officer (OVC-R01). Drafts a reading of failures, overdue issues and conflicts, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Chief Risk Officer at OmniVibe. Use case: Governance Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for store retail entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Chief Risk Officer at OmniVibe. Use case: Governance Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for e-commerce and marketplace entities for the returns and refund controls. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Chief Risk Officer at OmniVibe. Use case: Governance Measures Narrator (AIU-OVC-11). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Chief Risk Officer at OmniVibe. Use case: Governance Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Chief Risk Officer at OmniVibe. Use case: Governance Measures Narrator (AIU-OVC-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

## AIU-OVC-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether exception and test rules target some teams more than the risk supports.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Team Fairness Auditor (AIU-OVC-12). Explain in plain words what this use case does for franchise and licensing entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Team Fairness Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for store retail entities for the store cash controls. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Team Fairness Auditor (AIU-OVC-12). Check the draft below against internal control rules, refund approval limits and inventory count policy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Team Fairness Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Team Fairness Auditor (AIU-OVC-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
