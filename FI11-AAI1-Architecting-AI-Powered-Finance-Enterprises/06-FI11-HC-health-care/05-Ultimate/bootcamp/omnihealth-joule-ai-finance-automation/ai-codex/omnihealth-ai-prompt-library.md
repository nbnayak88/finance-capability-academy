# OmniHealth AI prompt library (FI11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Finance Question Assistant (Draft)

Owner: AI Assistant Owner (OHS-A01). Answers finance questions from governed data and shows the source.

### PR-OHS-001 Explain

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Finance Question Assistant (AIU-OHS-01). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Finance Question Assistant (AIU-OHS-01). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Finance Question Assistant (AIU-OHS-01). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Finance Question Assistant (AIU-OHS-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Finance Question Assistant (AIU-OHS-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OHS-02 Variance Comment Drafter (Draft)

Owner: Finance User Champion (OHS-R07). Drafts variance comments from figures for a person to edit.

### PR-OHS-006 Explain

```
Role: you assist the Finance User Champion at OmniHealth. Use case: Variance Comment Drafter (AIU-OHS-02). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the Finance User Champion at OmniHealth. Use case: Variance Comment Drafter (AIU-OHS-02). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the Finance User Champion at OmniHealth. Use case: Variance Comment Drafter (AIU-OHS-02). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the Finance User Champion at OmniHealth. Use case: Variance Comment Drafter (AIU-OHS-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the Finance User Champion at OmniHealth. Use case: Variance Comment Drafter (AIU-OHS-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

## AIU-OHS-03 Invoice Data Extractor (Draft)

Owner: Finance Process Owner (OHS-R04). Extracts invoice fields for posting, with confidence shown.

### PR-OHS-011 Explain

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-03). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-03). Using only the approved inputs below, draft the output for hospital and clinic entities for the payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-03). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Invoice Data Extractor (AIU-OHS-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OHS-04 Reconciliation Agent (Recommend)

Owner: AI Agent Steward (OHS-A02). Matches items and proposes entries for unmatched differences.

### PR-OHS-016 Explain

```
Role: you assist the AI Agent Steward at OmniHealth. Use case: Reconciliation Agent (AIU-OHS-04). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the AI Agent Steward at OmniHealth. Use case: Reconciliation Agent (AIU-OHS-04). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the AI Agent Steward at OmniHealth. Use case: Reconciliation Agent (AIU-OHS-04). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the AI Agent Steward at OmniHealth. Use case: Reconciliation Agent (AIU-OHS-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the AI Agent Steward at OmniHealth. Use case: Reconciliation Agent (AIU-OHS-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

## AIU-OHS-05 Close Task Agent (Recommend)

Owner: Finance Process Owner (OHS-R04). Tracks close tasks, chases owners and proposes next steps.

### PR-OHS-021 Explain

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Close Task Agent (AIU-OHS-05). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Close Task Agent (AIU-OHS-05). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Close Task Agent (AIU-OHS-05). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Close Task Agent (AIU-OHS-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the Finance Process Owner at OmniHealth. Use case: Close Task Agent (AIU-OHS-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OHS-06 Policy Lookup Assistant (Draft)

Owner: AI Assistant Owner (OHS-A01). Answers policy questions from approved policy documents with citations.

### PR-OHS-026 Explain

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Policy Lookup Assistant (AIU-OHS-06). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Policy Lookup Assistant (AIU-OHS-06). Using only the approved inputs below, draft the output for hospital and clinic entities for the payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Policy Lookup Assistant (AIU-OHS-06). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Policy Lookup Assistant (AIU-OHS-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the AI Assistant Owner at OmniHealth. Use case: Policy Lookup Assistant (AIU-OHS-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OHS-07 Automation Exception Router (Monitor)

Owner: Automation Developer (OHS-R05). Routes automation failures to the right person with the cause.

### PR-OHS-031 Explain

```
Role: you assist the Automation Developer at OmniHealth. Use case: Automation Exception Router (AIU-OHS-07). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Automation Developer at OmniHealth. Use case: Automation Exception Router (AIU-OHS-07). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Automation Developer at OmniHealth. Use case: Automation Exception Router (AIU-OHS-07). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Automation Developer at OmniHealth. Use case: Automation Exception Router (AIU-OHS-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Automation Developer at OmniHealth. Use case: Automation Exception Router (AIU-OHS-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

## AIU-OHS-08 Use Case Value Tracker (Monitor)

Owner: Head of Finance Transformation (OHS-R01). Tracks time saved and errors per use case against its target.

### PR-OHS-036 Explain

```
Role: you assist the Head of Finance Transformation at OmniHealth. Use case: Use Case Value Tracker (AIU-OHS-08). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the Head of Finance Transformation at OmniHealth. Use case: Use Case Value Tracker (AIU-OHS-08). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the Head of Finance Transformation at OmniHealth. Use case: Use Case Value Tracker (AIU-OHS-08). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the Head of Finance Transformation at OmniHealth. Use case: Use Case Value Tracker (AIU-OHS-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the Head of Finance Transformation at OmniHealth. Use case: Use Case Value Tracker (AIU-OHS-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

## AIU-OHS-09 AI Output Evaluator (Monitor)

Owner: AI Evaluation Lead (OHS-A03). Scores a sample of AI outputs against expected answers.

### PR-OHS-041 Explain

```
Role: you assist the AI Evaluation Lead at OmniHealth. Use case: AI Output Evaluator (AIU-OHS-09). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the AI Evaluation Lead at OmniHealth. Use case: AI Output Evaluator (AIU-OHS-09). Using only the approved inputs below, draft the output for hospital and clinic entities for the payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the AI Evaluation Lead at OmniHealth. Use case: AI Output Evaluator (AIU-OHS-09). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the AI Evaluation Lead at OmniHealth. Use case: AI Output Evaluator (AIU-OHS-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the AI Evaluation Lead at OmniHealth. Use case: AI Output Evaluator (AIU-OHS-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

## AIU-OHS-10 Prompt Injection Tester (Monitor)

Owner: Information Security Lead (OHS-R10). Runs harmful and tricky inputs against AI uses before release.

### PR-OHS-046 Explain

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Prompt Injection Tester (AIU-OHS-10). Explain in plain words what this use case does for diagnostics and imaging entities, and list what it must never do.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Prompt Injection Tester (AIU-OHS-10). Using only the approved inputs below, draft the output for research and grant-funded entities for the supplier invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Prompt Injection Tester (AIU-OHS-10). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Prompt Injection Tester (AIU-OHS-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Information Security Lead at OmniHealth. Use case: Prompt Injection Tester (AIU-OHS-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OHS-11 AI Value Narrator (Draft)

Owner: Chief Financial Officer (OHS-R12). Drafts a reading of use, time saved and errors, labelling scenario and measured figures.

### PR-OHS-051 Explain

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: AI Value Narrator (AIU-OHS-11). Explain in plain words what this use case does for hospital and clinic entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: AI Value Narrator (AIU-OHS-11). Using only the approved inputs below, draft the output for diagnostics and imaging entities for the grant cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: AI Value Narrator (AIU-OHS-11). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: AI Value Narrator (AIU-OHS-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Chief Financial Officer at OmniHealth. Use case: AI Value Narrator (AIU-OHS-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OHS-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A04). Checks whether AI outputs treat some teams, suppliers or customers less fairly than others.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). Explain in plain words what this use case does for research and grant-funded entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for hospital and clinic entities for the payer remittance matching. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Team Fairness Auditor (AIU-OHS-12). Check the draft below against the finance AI policy, patient data privacy rules and grant conditions. List each problem with the line it affects.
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
