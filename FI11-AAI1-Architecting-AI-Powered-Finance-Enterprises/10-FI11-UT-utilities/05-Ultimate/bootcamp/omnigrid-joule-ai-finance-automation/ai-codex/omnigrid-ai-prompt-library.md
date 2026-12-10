# OmniGrid AI prompt library (FI11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Finance Question Assistant (Draft)

Owner: AI Assistant Owner (OGU-A01). Answers finance questions from governed data and shows the source.

### PR-OGU-001 Explain

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Finance Question Assistant (AIU-OGU-01). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Finance Question Assistant (AIU-OGU-01). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase postings. Mark anything you are unsure of.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Finance Question Assistant (AIU-OGU-01). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Finance Question Assistant (AIU-OGU-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Finance Question Assistant (AIU-OGU-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OGU-02 Variance Comment Drafter (Draft)

Owner: Finance User Champion (OGU-R07). Drafts variance comments from figures for a person to edit.

### PR-OGU-006 Explain

```
Role: you assist the Finance User Champion at OmniGrid. Use case: Variance Comment Drafter (AIU-OGU-02). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Finance User Champion at OmniGrid. Use case: Variance Comment Drafter (AIU-OGU-02). Using only the approved inputs below, draft the output for renewable generation entities for the regulatory cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Finance User Champion at OmniGrid. Use case: Variance Comment Drafter (AIU-OGU-02). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Finance User Champion at OmniGrid. Use case: Variance Comment Drafter (AIU-OGU-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Finance User Champion at OmniGrid. Use case: Variance Comment Drafter (AIU-OGU-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

## AIU-OGU-03 Invoice Data Extractor (Draft)

Owner: Finance Process Owner (OGU-R04). Extracts invoice fields for posting, with confidence shown.

### PR-OGU-011 Explain

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Invoice Data Extractor (AIU-OGU-03). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Invoice Data Extractor (AIU-OGU-03). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the meter-to-cash reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Invoice Data Extractor (AIU-OGU-03). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Invoice Data Extractor (AIU-OGU-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Invoice Data Extractor (AIU-OGU-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OGU-04 Reconciliation Agent (Recommend)

Owner: AI Agent Steward (OGU-A02). Matches items and proposes entries for unmatched differences.

### PR-OGU-016 Explain

```
Role: you assist the AI Agent Steward at OmniGrid. Use case: Reconciliation Agent (AIU-OGU-04). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the AI Agent Steward at OmniGrid. Use case: Reconciliation Agent (AIU-OGU-04). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase postings. Mark anything you are unsure of.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the AI Agent Steward at OmniGrid. Use case: Reconciliation Agent (AIU-OGU-04). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the AI Agent Steward at OmniGrid. Use case: Reconciliation Agent (AIU-OGU-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the AI Agent Steward at OmniGrid. Use case: Reconciliation Agent (AIU-OGU-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

## AIU-OGU-05 Close Task Agent (Recommend)

Owner: Finance Process Owner (OGU-R04). Tracks close tasks, chases owners and proposes next steps.

### PR-OGU-021 Explain

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Close Task Agent (AIU-OGU-05). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Close Task Agent (AIU-OGU-05). Using only the approved inputs below, draft the output for renewable generation entities for the regulatory cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Close Task Agent (AIU-OGU-05). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Close Task Agent (AIU-OGU-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Finance Process Owner at OmniGrid. Use case: Close Task Agent (AIU-OGU-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OGU-06 Policy Lookup Assistant (Draft)

Owner: AI Assistant Owner (OGU-A01). Answers policy questions from approved policy documents with citations.

### PR-OGU-026 Explain

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Policy Lookup Assistant (AIU-OGU-06). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Policy Lookup Assistant (AIU-OGU-06). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the meter-to-cash reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Policy Lookup Assistant (AIU-OGU-06). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Policy Lookup Assistant (AIU-OGU-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the AI Assistant Owner at OmniGrid. Use case: Policy Lookup Assistant (AIU-OGU-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OGU-07 Automation Exception Router (Monitor)

Owner: Automation Developer (OGU-R05). Routes automation failures to the right person with the cause.

### PR-OGU-031 Explain

```
Role: you assist the Automation Developer at OmniGrid. Use case: Automation Exception Router (AIU-OGU-07). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Automation Developer at OmniGrid. Use case: Automation Exception Router (AIU-OGU-07). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase postings. Mark anything you are unsure of.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Automation Developer at OmniGrid. Use case: Automation Exception Router (AIU-OGU-07). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Automation Developer at OmniGrid. Use case: Automation Exception Router (AIU-OGU-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Automation Developer at OmniGrid. Use case: Automation Exception Router (AIU-OGU-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

## AIU-OGU-08 Use Case Value Tracker (Monitor)

Owner: Head of Finance Transformation (OGU-R01). Tracks time saved and errors per use case against its target.

### PR-OGU-036 Explain

```
Role: you assist the Head of Finance Transformation at OmniGrid. Use case: Use Case Value Tracker (AIU-OGU-08). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Head of Finance Transformation at OmniGrid. Use case: Use Case Value Tracker (AIU-OGU-08). Using only the approved inputs below, draft the output for renewable generation entities for the regulatory cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Head of Finance Transformation at OmniGrid. Use case: Use Case Value Tracker (AIU-OGU-08). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Head of Finance Transformation at OmniGrid. Use case: Use Case Value Tracker (AIU-OGU-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Head of Finance Transformation at OmniGrid. Use case: Use Case Value Tracker (AIU-OGU-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

## AIU-OGU-09 AI Output Evaluator (Monitor)

Owner: AI Evaluation Lead (OGU-A03). Scores a sample of AI outputs against expected answers.

### PR-OGU-041 Explain

```
Role: you assist the AI Evaluation Lead at OmniGrid. Use case: AI Output Evaluator (AIU-OGU-09). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the AI Evaluation Lead at OmniGrid. Use case: AI Output Evaluator (AIU-OGU-09). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the meter-to-cash reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the AI Evaluation Lead at OmniGrid. Use case: AI Output Evaluator (AIU-OGU-09). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the AI Evaluation Lead at OmniGrid. Use case: AI Output Evaluator (AIU-OGU-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the AI Evaluation Lead at OmniGrid. Use case: AI Output Evaluator (AIU-OGU-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

## AIU-OGU-10 Prompt Injection Tester (Monitor)

Owner: Information Security Lead (OGU-R10). Runs harmful and tricky inputs against AI uses before release.

### PR-OGU-046 Explain

```
Role: you assist the Information Security Lead at OmniGrid. Use case: Prompt Injection Tester (AIU-OGU-10). Explain in plain words what this use case does for renewable generation entities, and list what it must never do.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Information Security Lead at OmniGrid. Use case: Prompt Injection Tester (AIU-OGU-10). Using only the approved inputs below, draft the output for water and environmental services entities for the energy purchase postings. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Information Security Lead at OmniGrid. Use case: Prompt Injection Tester (AIU-OGU-10). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Information Security Lead at OmniGrid. Use case: Prompt Injection Tester (AIU-OGU-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Information Security Lead at OmniGrid. Use case: Prompt Injection Tester (AIU-OGU-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OGU-11 AI Value Narrator (Draft)

Owner: Chief Financial Officer (OGU-R12). Drafts a reading of use, time saved and errors, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: AI Value Narrator (AIU-OGU-11). Explain in plain words what this use case does for regulated electricity and gas network entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: AI Value Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for renewable generation entities for the regulatory cost allocations. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: AI Value Narrator (AIU-OGU-11). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: AI Value Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Chief Financial Officer at OmniGrid. Use case: AI Value Narrator (AIU-OGU-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OGU-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether AI outputs treat some teams, suppliers or customers less fairly than others.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Team Fairness Auditor (AIU-OGU-12). Explain in plain words what this use case does for water and environmental services entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Team Fairness Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for regulated electricity and gas network entities for the meter-to-cash reconciliation. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Team Fairness Auditor (AIU-OGU-12). Check the draft below against the finance AI policy, regulatory reporting rules and customer data privacy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Team Fairness Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Team Fairness Auditor (AIU-OGU-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
