# OmniHealth AI prompt library (FI09)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Control Exception Watcher (Monitor)

Owner: AI Control Analytics Owner (OHS-A01). Watches automated control rules and flags breaks to the owner.

### PR-OHS-001 Explain

```
Role: you assist the AI Control Analytics Owner at OmniHealth. Use case: Control Exception Watcher (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the AI Control Analytics Owner at OmniHealth. Use case: Control Exception Watcher (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the drug inventory controls. Mark anything you are unsure of.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the AI Control Analytics Owner at OmniHealth. Use case: Control Exception Watcher (AIU-OHS-01). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the AI Control Analytics Owner at OmniHealth. Use case: Control Exception Watcher (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the AI Control Analytics Owner at OmniHealth. Use case: Control Exception Watcher (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a transaction. Alerts only; the owner acts.

Human check: AI Control Analytics Owner reviews the output before any use.

## AIU-OHS-02 Configuration Change Monitor (Monitor)

Owner: GRC Systems Lead (OHS-R09). Reports changes to settings that affect financial controls.

### PR-OHS-006 Explain

```
Role: you assist the GRC Systems Lead at OmniHealth. Use case: Configuration Change Monitor (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the GRC Systems Lead at OmniHealth. Use case: Configuration Change Monitor (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant spending controls. Mark anything you are unsure of.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the GRC Systems Lead at OmniHealth. Use case: Configuration Change Monitor (AIU-OHS-02). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the GRC Systems Lead at OmniHealth. Use case: Configuration Change Monitor (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the GRC Systems Lead at OmniHealth. Use case: Configuration Change Monitor (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a change. Reports only.

Human check: GRC Systems Lead reviews the output before any use.

## AIU-OHS-03 Evidence Completeness Checker (Monitor)

Owner: AI Evidence Review Steward (OHS-A02). Checks that test evidence is complete and matches the control and period.

### PR-OHS-011 Explain

```
Role: you assist the AI Evidence Review Steward at OmniHealth. Use case: Evidence Completeness Checker (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the AI Evidence Review Steward at OmniHealth. Use case: Evidence Completeness Checker (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing controls. Mark anything you are unsure of.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the AI Evidence Review Steward at OmniHealth. Use case: Evidence Completeness Checker (AIU-OHS-03). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the AI Evidence Review Steward at OmniHealth. Use case: Evidence Completeness Checker (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the AI Evidence Review Steward at OmniHealth. Use case: Evidence Completeness Checker (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a test. The tester decides.

Human check: AI Evidence Review Steward reviews the output before any use.

## AIU-OHS-04 Test Sample Selector (Recommend)

Owner: Control Tester (OHS-R05). Suggests a test sample by stated method and explains the choice.

### PR-OHS-016 Explain

```
Role: you assist the Control Tester at OmniHealth. Use case: Test Sample Selector (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Control Tester at OmniHealth. Use case: Test Sample Selector (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the drug inventory controls. Mark anything you are unsure of.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Control Tester at OmniHealth. Use case: Test Sample Selector (AIU-OHS-04). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Control Tester at OmniHealth. Use case: Test Sample Selector (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Control Tester at OmniHealth. Use case: Test Sample Selector (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: record a test result. The tester confirms.

Human check: Control Tester reviews the output before any use.

## AIU-OHS-05 Issue Root Cause Drafter (Draft)

Owner: Head of Internal Controls (OHS-R02). Drafts a root cause and remediation plan for a failed control.

### PR-OHS-021 Explain

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Issue Root Cause Drafter (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Issue Root Cause Drafter (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant spending controls. Mark anything you are unsure of.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Issue Root Cause Drafter (AIU-OHS-05). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Issue Root Cause Drafter (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Issue Root Cause Drafter (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close an issue. The owner checks and decides.

Human check: Head of Internal Controls reviews the output before any use.

## AIU-OHS-06 Access Conflict Analyser (Monitor)

Owner: Access Governance Lead (OHS-R07). Flags conflicting duties in access requests and current access.

### PR-OHS-026 Explain

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Access Conflict Analyser (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Access Conflict Analyser (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing controls. Mark anything you are unsure of.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Access Conflict Analyser (AIU-OHS-06). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Access Conflict Analyser (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Access Conflict Analyser (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: grant or remove access. Reports only.

Human check: Access Governance Lead reviews the output before any use.

## AIU-OHS-07 Emergency Access Reviewer (Draft)

Owner: Access Governance Lead (OHS-R07). Summarises what was done in emergency access sessions for review.

### PR-OHS-031 Explain

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Emergency Access Reviewer (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Emergency Access Reviewer (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the drug inventory controls. Mark anything you are unsure of.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Emergency Access Reviewer (AIU-OHS-07). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Emergency Access Reviewer (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Access Governance Lead at OmniHealth. Use case: Emergency Access Reviewer (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a session. The reviewer decides.

Human check: Access Governance Lead reviews the output before any use.

## AIU-OHS-08 Risk Signal Scanner (Monitor)

Owner: AI Risk Signal Reviewer (OHS-A03). Scans indicators and news for signals that a risk rating may need review.

### PR-OHS-036 Explain

```
Role: you assist the AI Risk Signal Reviewer at OmniHealth. Use case: Risk Signal Scanner (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the AI Risk Signal Reviewer at OmniHealth. Use case: Risk Signal Scanner (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant spending controls. Mark anything you are unsure of.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the AI Risk Signal Reviewer at OmniHealth. Use case: Risk Signal Scanner (AIU-OHS-08). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the AI Risk Signal Reviewer at OmniHealth. Use case: Risk Signal Scanner (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the AI Risk Signal Reviewer at OmniHealth. Use case: Risk Signal Scanner (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a risk rating. Alerts only.

Human check: AI Risk Signal Reviewer reviews the output before any use.

## AIU-OHS-09 Certification Summariser (Draft)

Owner: Chief Financial Officer (OHS-R11). Drafts a summary of certifications and open issues for disclosure review.

### PR-OHS-041 Explain

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: Certification Summariser (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: Certification Summariser (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing controls. Mark anything you are unsure of.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: Certification Summariser (AIU-OHS-09). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: Certification Summariser (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: Certification Summariser (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: sign a disclosure. The CFO decides.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OHS-10 Control Rationalisation Advisor (Recommend)

Owner: Head of Internal Controls (OHS-R02). Suggests duplicate or low-value controls that could be merged or automated.

### PR-OHS-046 Explain

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Control Rationalisation Advisor (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Control Rationalisation Advisor (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the drug inventory controls. Mark anything you are unsure of.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Control Rationalisation Advisor (AIU-OHS-10). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Control Rationalisation Advisor (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Head of Internal Controls at OmniHealth. Use case: Control Rationalisation Advisor (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a control. The head decides.

Human check: Head of Internal Controls reviews the output before any use.

## AIU-OHS-11 Governance Measures Narrator (Draft)

Owner: Chief Risk Officer (OHS-R01). Drafts a reading of failures, overdue issues and conflicts, labelling scenario and measured figures.

### PR-OHS-051 Explain

```
Role: you assist the Chief Risk Officer at OmniHealth. Use case: Governance Measures Narrator (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Chief Risk Officer at OmniHealth. Use case: Governance Measures Narrator (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant spending controls. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Chief Risk Officer at OmniHealth. Use case: Governance Measures Narrator (AIU-OHS-11). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Chief Risk Officer at OmniHealth. Use case: Governance Measures Narrator (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Chief Risk Officer at OmniHealth. Use case: Governance Measures Narrator (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Risk Officer reviews the output before any use.

## AIU-OHS-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether exception and test rules target some teams more than the risk supports.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the patient billing controls. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). Check the draft below against internal control rules, health billing regulations and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
