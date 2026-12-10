# OmniCapital AI prompt library (FI11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Finance Question Assistant (Draft)

Owner: AI Assistant Owner (OCF-A01). Answers finance questions from governed data and shows the source.

### PR-OCF-001 Explain

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Finance Question Assistant (AIU-OCF-01). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Finance Question Assistant (AIU-OCF-01). Using only the approved inputs below, draft the output for asset and wealth management entities for the expense postings. Mark anything you are unsure of.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Finance Question Assistant (AIU-OCF-01). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Finance Question Assistant (AIU-OCF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Finance Question Assistant (AIU-OCF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OCF-02 Variance Comment Drafter (Draft)

Owner: Finance User Champion (OCF-R07). Drafts variance comments from figures for a person to edit.

### PR-OCF-006 Explain

```
Role: you assist the Finance User Champion at OmniCapital. Use case: Variance Comment Drafter (AIU-OCF-02). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the Finance User Champion at OmniCapital. Use case: Variance Comment Drafter (AIU-OCF-02). Using only the approved inputs below, draft the output for insurance entities for the regulatory report checks. Mark anything you are unsure of.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the Finance User Champion at OmniCapital. Use case: Variance Comment Drafter (AIU-OCF-02). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the Finance User Champion at OmniCapital. Use case: Variance Comment Drafter (AIU-OCF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the Finance User Champion at OmniCapital. Use case: Variance Comment Drafter (AIU-OCF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

## AIU-OCF-03 Invoice Data Extractor (Draft)

Owner: Finance Process Owner (OCF-R04). Extracts invoice fields for posting, with confidence shown.

### PR-OCF-011 Explain

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Invoice Data Extractor (AIU-OCF-03). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Invoice Data Extractor (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking entities for the suspense account clearing entries. Mark anything you are unsure of.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Invoice Data Extractor (AIU-OCF-03). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Invoice Data Extractor (AIU-OCF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Invoice Data Extractor (AIU-OCF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OCF-04 Reconciliation Agent (Recommend)

Owner: AI Agent Steward (OCF-A02). Matches items and proposes entries for unmatched differences.

### PR-OCF-016 Explain

```
Role: you assist the AI Agent Steward at OmniCapital. Use case: Reconciliation Agent (AIU-OCF-04). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the AI Agent Steward at OmniCapital. Use case: Reconciliation Agent (AIU-OCF-04). Using only the approved inputs below, draft the output for asset and wealth management entities for the expense postings. Mark anything you are unsure of.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the AI Agent Steward at OmniCapital. Use case: Reconciliation Agent (AIU-OCF-04). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the AI Agent Steward at OmniCapital. Use case: Reconciliation Agent (AIU-OCF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the AI Agent Steward at OmniCapital. Use case: Reconciliation Agent (AIU-OCF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

## AIU-OCF-05 Close Task Agent (Recommend)

Owner: Finance Process Owner (OCF-R04). Tracks close tasks, chases owners and proposes next steps.

### PR-OCF-021 Explain

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Close Task Agent (AIU-OCF-05). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Close Task Agent (AIU-OCF-05). Using only the approved inputs below, draft the output for insurance entities for the regulatory report checks. Mark anything you are unsure of.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Close Task Agent (AIU-OCF-05). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Close Task Agent (AIU-OCF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Finance Process Owner at OmniCapital. Use case: Close Task Agent (AIU-OCF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OCF-06 Policy Lookup Assistant (Draft)

Owner: AI Assistant Owner (OCF-A01). Answers policy questions from approved policy documents with citations.

### PR-OCF-026 Explain

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Policy Lookup Assistant (AIU-OCF-06). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Policy Lookup Assistant (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking entities for the suspense account clearing entries. Mark anything you are unsure of.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Policy Lookup Assistant (AIU-OCF-06). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Policy Lookup Assistant (AIU-OCF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the AI Assistant Owner at OmniCapital. Use case: Policy Lookup Assistant (AIU-OCF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OCF-07 Automation Exception Router (Monitor)

Owner: Automation Developer (OCF-R05). Routes automation failures to the right person with the cause.

### PR-OCF-031 Explain

```
Role: you assist the Automation Developer at OmniCapital. Use case: Automation Exception Router (AIU-OCF-07). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the Automation Developer at OmniCapital. Use case: Automation Exception Router (AIU-OCF-07). Using only the approved inputs below, draft the output for asset and wealth management entities for the expense postings. Mark anything you are unsure of.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the Automation Developer at OmniCapital. Use case: Automation Exception Router (AIU-OCF-07). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the Automation Developer at OmniCapital. Use case: Automation Exception Router (AIU-OCF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the Automation Developer at OmniCapital. Use case: Automation Exception Router (AIU-OCF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

## AIU-OCF-08 Use Case Value Tracker (Monitor)

Owner: Head of Finance Transformation (OCF-R01). Tracks time saved and errors per use case against its target.

### PR-OCF-036 Explain

```
Role: you assist the Head of Finance Transformation at OmniCapital. Use case: Use Case Value Tracker (AIU-OCF-08). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the Head of Finance Transformation at OmniCapital. Use case: Use Case Value Tracker (AIU-OCF-08). Using only the approved inputs below, draft the output for insurance entities for the regulatory report checks. Mark anything you are unsure of.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the Head of Finance Transformation at OmniCapital. Use case: Use Case Value Tracker (AIU-OCF-08). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the Head of Finance Transformation at OmniCapital. Use case: Use Case Value Tracker (AIU-OCF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the Head of Finance Transformation at OmniCapital. Use case: Use Case Value Tracker (AIU-OCF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

## AIU-OCF-09 AI Output Evaluator (Monitor)

Owner: AI Evaluation Lead (OCF-A03). Scores a sample of AI outputs against expected answers.

### PR-OCF-041 Explain

```
Role: you assist the AI Evaluation Lead at OmniCapital. Use case: AI Output Evaluator (AIU-OCF-09). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the AI Evaluation Lead at OmniCapital. Use case: AI Output Evaluator (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking entities for the suspense account clearing entries. Mark anything you are unsure of.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the AI Evaluation Lead at OmniCapital. Use case: AI Output Evaluator (AIU-OCF-09). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the AI Evaluation Lead at OmniCapital. Use case: AI Output Evaluator (AIU-OCF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the AI Evaluation Lead at OmniCapital. Use case: AI Output Evaluator (AIU-OCF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

## AIU-OCF-10 Prompt Injection Tester (Monitor)

Owner: Information Security Lead (OCF-R10). Runs harmful and tricky inputs against AI uses before release.

### PR-OCF-046 Explain

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Prompt Injection Tester (AIU-OCF-10). Explain in plain words what this use case does for insurance entities, and list what it must never do.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Prompt Injection Tester (AIU-OCF-10). Using only the approved inputs below, draft the output for asset and wealth management entities for the expense postings. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Prompt Injection Tester (AIU-OCF-10). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Prompt Injection Tester (AIU-OCF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Information Security Lead at OmniCapital. Use case: Prompt Injection Tester (AIU-OCF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OCF-11 AI Value Narrator (Draft)

Owner: Chief Financial Officer (OCF-R12). Drafts a reading of use, time saved and errors, labelling scenario and measured figures.

### PR-OCF-051 Explain

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: AI Value Narrator (AIU-OCF-11). Explain in plain words what this use case does for retail banking entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: AI Value Narrator (AIU-OCF-11). Using only the approved inputs below, draft the output for insurance entities for the regulatory report checks. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: AI Value Narrator (AIU-OCF-11). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: AI Value Narrator (AIU-OCF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Chief Financial Officer at OmniCapital. Use case: AI Value Narrator (AIU-OCF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OCF-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A04). Checks whether AI outputs treat some teams, suppliers or customers less fairly than others.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). Explain in plain words what this use case does for asset and wealth management entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking entities for the suspense account clearing entries. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Team Fairness Auditor (AIU-OCF-12). Check the draft below against the finance AI policy, model risk rules and banking regulation. List each problem with the line it affects.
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
