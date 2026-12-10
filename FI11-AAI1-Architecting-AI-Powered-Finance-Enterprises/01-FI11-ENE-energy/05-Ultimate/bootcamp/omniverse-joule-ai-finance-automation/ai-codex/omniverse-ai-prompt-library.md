# OmniVerse AI prompt library (FI11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Finance Question Assistant (Draft)

Owner: AI Assistant Owner (OVE-A01). Answers finance questions from governed data and shows the source.

### PR-OVE-001 Explain

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Finance Question Assistant (AIU-OVE-01). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Finance Question Assistant (AIU-OVE-01). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the field cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Finance Question Assistant (AIU-OVE-01). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Finance Question Assistant (AIU-OVE-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Finance Question Assistant (AIU-OVE-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OVE-02 Variance Comment Drafter (Draft)

Owner: Finance User Champion (OVE-R07). Drafts variance comments from figures for a person to edit.

### PR-OVE-006 Explain

```
Role: you assist the Finance User Champion at OmniVerse. Use case: Variance Comment Drafter (AIU-OVE-02). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Finance User Champion at OmniVerse. Use case: Variance Comment Drafter (AIU-OVE-02). Using only the approved inputs below, draft the output for refining and trading entities for the trading reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Finance User Champion at OmniVerse. Use case: Variance Comment Drafter (AIU-OVE-02). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Finance User Champion at OmniVerse. Use case: Variance Comment Drafter (AIU-OVE-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Finance User Champion at OmniVerse. Use case: Variance Comment Drafter (AIU-OVE-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

## AIU-OVE-03 Invoice Data Extractor (Draft)

Owner: Finance Process Owner (OVE-R04). Extracts invoice fields for posting, with confidence shown.

### PR-OVE-011 Explain

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-03). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-03). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the joint-venture billing entries. Mark anything you are unsure of.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-03). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Invoice Data Extractor (AIU-OVE-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OVE-04 Reconciliation Agent (Recommend)

Owner: AI Agent Steward (OVE-A02). Matches items and proposes entries for unmatched differences.

### PR-OVE-016 Explain

```
Role: you assist the AI Agent Steward at OmniVerse. Use case: Reconciliation Agent (AIU-OVE-04). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the AI Agent Steward at OmniVerse. Use case: Reconciliation Agent (AIU-OVE-04). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the field cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the AI Agent Steward at OmniVerse. Use case: Reconciliation Agent (AIU-OVE-04). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the AI Agent Steward at OmniVerse. Use case: Reconciliation Agent (AIU-OVE-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the AI Agent Steward at OmniVerse. Use case: Reconciliation Agent (AIU-OVE-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

## AIU-OVE-05 Close Task Agent (Recommend)

Owner: Finance Process Owner (OVE-R04). Tracks close tasks, chases owners and proposes next steps.

### PR-OVE-021 Explain

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Close Task Agent (AIU-OVE-05). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Close Task Agent (AIU-OVE-05). Using only the approved inputs below, draft the output for refining and trading entities for the trading reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Close Task Agent (AIU-OVE-05). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Close Task Agent (AIU-OVE-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the Finance Process Owner at OmniVerse. Use case: Close Task Agent (AIU-OVE-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OVE-06 Policy Lookup Assistant (Draft)

Owner: AI Assistant Owner (OVE-A01). Answers policy questions from approved policy documents with citations.

### PR-OVE-026 Explain

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Policy Lookup Assistant (AIU-OVE-06). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Policy Lookup Assistant (AIU-OVE-06). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the joint-venture billing entries. Mark anything you are unsure of.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Policy Lookup Assistant (AIU-OVE-06). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Policy Lookup Assistant (AIU-OVE-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the AI Assistant Owner at OmniVerse. Use case: Policy Lookup Assistant (AIU-OVE-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OVE-07 Automation Exception Router (Monitor)

Owner: Automation Developer (OVE-R05). Routes automation failures to the right person with the cause.

### PR-OVE-031 Explain

```
Role: you assist the Automation Developer at OmniVerse. Use case: Automation Exception Router (AIU-OVE-07). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Automation Developer at OmniVerse. Use case: Automation Exception Router (AIU-OVE-07). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the field cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Automation Developer at OmniVerse. Use case: Automation Exception Router (AIU-OVE-07). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Automation Developer at OmniVerse. Use case: Automation Exception Router (AIU-OVE-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Automation Developer at OmniVerse. Use case: Automation Exception Router (AIU-OVE-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

## AIU-OVE-08 Use Case Value Tracker (Monitor)

Owner: Head of Finance Transformation (OVE-R01). Tracks time saved and errors per use case against its target.

### PR-OVE-036 Explain

```
Role: you assist the Head of Finance Transformation at OmniVerse. Use case: Use Case Value Tracker (AIU-OVE-08). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Head of Finance Transformation at OmniVerse. Use case: Use Case Value Tracker (AIU-OVE-08). Using only the approved inputs below, draft the output for refining and trading entities for the trading reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Head of Finance Transformation at OmniVerse. Use case: Use Case Value Tracker (AIU-OVE-08). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Head of Finance Transformation at OmniVerse. Use case: Use Case Value Tracker (AIU-OVE-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Head of Finance Transformation at OmniVerse. Use case: Use Case Value Tracker (AIU-OVE-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

## AIU-OVE-09 AI Output Evaluator (Monitor)

Owner: AI Evaluation Lead (OVE-A03). Scores a sample of AI outputs against expected answers.

### PR-OVE-041 Explain

```
Role: you assist the AI Evaluation Lead at OmniVerse. Use case: AI Output Evaluator (AIU-OVE-09). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the AI Evaluation Lead at OmniVerse. Use case: AI Output Evaluator (AIU-OVE-09). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the joint-venture billing entries. Mark anything you are unsure of.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the AI Evaluation Lead at OmniVerse. Use case: AI Output Evaluator (AIU-OVE-09). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the AI Evaluation Lead at OmniVerse. Use case: AI Output Evaluator (AIU-OVE-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the AI Evaluation Lead at OmniVerse. Use case: AI Output Evaluator (AIU-OVE-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

## AIU-OVE-10 Prompt Injection Tester (Monitor)

Owner: Information Security Lead (OVE-R10). Runs harmful and tricky inputs against AI uses before release.

### PR-OVE-046 Explain

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Prompt Injection Tester (AIU-OVE-10). Explain in plain words what this use case does for refining and trading entities, and list what it must never do.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Prompt Injection Tester (AIU-OVE-10). Using only the approved inputs below, draft the output for retail fuel and power-supply entities for the field cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Prompt Injection Tester (AIU-OVE-10). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Prompt Injection Tester (AIU-OVE-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Information Security Lead at OmniVerse. Use case: Prompt Injection Tester (AIU-OVE-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OVE-11 AI Value Narrator (Draft)

Owner: Chief Financial Officer (OVE-R12). Drafts a reading of use, time saved and errors, labelling scenario and measured figures.

### PR-OVE-051 Explain

```
Role: you assist the Chief Financial Officer at OmniVerse. Use case: AI Value Narrator (AIU-OVE-11). Explain in plain words what this use case does for upstream production and joint-venture entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Chief Financial Officer at OmniVerse. Use case: AI Value Narrator (AIU-OVE-11). Using only the approved inputs below, draft the output for refining and trading entities for the trading reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Chief Financial Officer at OmniVerse. Use case: AI Value Narrator (AIU-OVE-11). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Chief Financial Officer at OmniVerse. Use case: AI Value Narrator (AIU-OVE-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Chief Financial Officer at OmniVerse. Use case: AI Value Narrator (AIU-OVE-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OVE-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A04). Checks whether AI outputs treat some teams, suppliers or customers less fairly than others.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Team Fairness Auditor (AIU-OVE-12). Explain in plain words what this use case does for retail fuel and power-supply entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Team Fairness Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for upstream production and joint-venture entities for the joint-venture billing entries. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Team Fairness Auditor (AIU-OVE-12). Check the draft below against the finance AI policy, trading control rules and joint-venture billing rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Team Fairness Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Team Fairness Auditor (AIU-OVE-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
