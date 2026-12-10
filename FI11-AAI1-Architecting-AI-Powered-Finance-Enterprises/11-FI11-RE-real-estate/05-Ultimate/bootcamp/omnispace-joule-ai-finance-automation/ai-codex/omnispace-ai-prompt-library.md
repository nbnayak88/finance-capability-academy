# OmniSpace AI prompt library (FI11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Finance Question Assistant (Draft)

Owner: AI Assistant Owner (OSP-A01). Answers finance questions from governed data and shows the source.

### PR-OSP-001 Explain

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Finance Question Assistant (AIU-OSP-01). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Finance Question Assistant (AIU-OSP-01). Using only the approved inputs below, draft the output for development and joint-venture entities for the lease abstraction. Mark anything you are unsure of.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Finance Question Assistant (AIU-OSP-01). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Finance Question Assistant (AIU-OSP-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Finance Question Assistant (AIU-OSP-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OSP-02 Variance Comment Drafter (Draft)

Owner: Finance User Champion (OSP-R07). Drafts variance comments from figures for a person to edit.

### PR-OSP-006 Explain

```
Role: you assist the Finance User Champion at OmniSpace. Use case: Variance Comment Drafter (AIU-OSP-02). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Finance User Champion at OmniSpace. Use case: Variance Comment Drafter (AIU-OSP-02). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocations. Mark anything you are unsure of.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Finance User Champion at OmniSpace. Use case: Variance Comment Drafter (AIU-OSP-02). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Finance User Champion at OmniSpace. Use case: Variance Comment Drafter (AIU-OSP-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Finance User Champion at OmniSpace. Use case: Variance Comment Drafter (AIU-OSP-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

## AIU-OSP-03 Invoice Data Extractor (Draft)

Owner: Finance Process Owner (OSP-R04). Extracts invoice fields for posting, with confidence shown.

### PR-OSP-011 Explain

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Invoice Data Extractor (AIU-OSP-03). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Invoice Data Extractor (AIU-OSP-03). Using only the approved inputs below, draft the output for office and logistics property entities for the rent receipt matching. Mark anything you are unsure of.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Invoice Data Extractor (AIU-OSP-03). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Invoice Data Extractor (AIU-OSP-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Invoice Data Extractor (AIU-OSP-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OSP-04 Reconciliation Agent (Recommend)

Owner: AI Agent Steward (OSP-A02). Matches items and proposes entries for unmatched differences.

### PR-OSP-016 Explain

```
Role: you assist the AI Agent Steward at OmniSpace. Use case: Reconciliation Agent (AIU-OSP-04). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the AI Agent Steward at OmniSpace. Use case: Reconciliation Agent (AIU-OSP-04). Using only the approved inputs below, draft the output for development and joint-venture entities for the lease abstraction. Mark anything you are unsure of.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the AI Agent Steward at OmniSpace. Use case: Reconciliation Agent (AIU-OSP-04). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the AI Agent Steward at OmniSpace. Use case: Reconciliation Agent (AIU-OSP-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the AI Agent Steward at OmniSpace. Use case: Reconciliation Agent (AIU-OSP-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

## AIU-OSP-05 Close Task Agent (Recommend)

Owner: Finance Process Owner (OSP-R04). Tracks close tasks, chases owners and proposes next steps.

### PR-OSP-021 Explain

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Close Task Agent (AIU-OSP-05). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Close Task Agent (AIU-OSP-05). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocations. Mark anything you are unsure of.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Close Task Agent (AIU-OSP-05). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Close Task Agent (AIU-OSP-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Finance Process Owner at OmniSpace. Use case: Close Task Agent (AIU-OSP-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OSP-06 Policy Lookup Assistant (Draft)

Owner: AI Assistant Owner (OSP-A01). Answers policy questions from approved policy documents with citations.

### PR-OSP-026 Explain

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Policy Lookup Assistant (AIU-OSP-06). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Policy Lookup Assistant (AIU-OSP-06). Using only the approved inputs below, draft the output for office and logistics property entities for the rent receipt matching. Mark anything you are unsure of.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Policy Lookup Assistant (AIU-OSP-06). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Policy Lookup Assistant (AIU-OSP-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the AI Assistant Owner at OmniSpace. Use case: Policy Lookup Assistant (AIU-OSP-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OSP-07 Automation Exception Router (Monitor)

Owner: Automation Developer (OSP-R05). Routes automation failures to the right person with the cause.

### PR-OSP-031 Explain

```
Role: you assist the Automation Developer at OmniSpace. Use case: Automation Exception Router (AIU-OSP-07). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Automation Developer at OmniSpace. Use case: Automation Exception Router (AIU-OSP-07). Using only the approved inputs below, draft the output for development and joint-venture entities for the lease abstraction. Mark anything you are unsure of.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Automation Developer at OmniSpace. Use case: Automation Exception Router (AIU-OSP-07). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Automation Developer at OmniSpace. Use case: Automation Exception Router (AIU-OSP-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Automation Developer at OmniSpace. Use case: Automation Exception Router (AIU-OSP-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

## AIU-OSP-08 Use Case Value Tracker (Monitor)

Owner: Head of Finance Transformation (OSP-R01). Tracks time saved and errors per use case against its target.

### PR-OSP-036 Explain

```
Role: you assist the Head of Finance Transformation at OmniSpace. Use case: Use Case Value Tracker (AIU-OSP-08). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Head of Finance Transformation at OmniSpace. Use case: Use Case Value Tracker (AIU-OSP-08). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocations. Mark anything you are unsure of.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Head of Finance Transformation at OmniSpace. Use case: Use Case Value Tracker (AIU-OSP-08). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Head of Finance Transformation at OmniSpace. Use case: Use Case Value Tracker (AIU-OSP-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Head of Finance Transformation at OmniSpace. Use case: Use Case Value Tracker (AIU-OSP-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

## AIU-OSP-09 AI Output Evaluator (Monitor)

Owner: AI Evaluation Lead (OSP-A03). Scores a sample of AI outputs against expected answers.

### PR-OSP-041 Explain

```
Role: you assist the AI Evaluation Lead at OmniSpace. Use case: AI Output Evaluator (AIU-OSP-09). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the AI Evaluation Lead at OmniSpace. Use case: AI Output Evaluator (AIU-OSP-09). Using only the approved inputs below, draft the output for office and logistics property entities for the rent receipt matching. Mark anything you are unsure of.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the AI Evaluation Lead at OmniSpace. Use case: AI Output Evaluator (AIU-OSP-09). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the AI Evaluation Lead at OmniSpace. Use case: AI Output Evaluator (AIU-OSP-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the AI Evaluation Lead at OmniSpace. Use case: AI Output Evaluator (AIU-OSP-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

## AIU-OSP-10 Prompt Injection Tester (Monitor)

Owner: Information Security Lead (OSP-R10). Runs harmful and tricky inputs against AI uses before release.

### PR-OSP-046 Explain

```
Role: you assist the Information Security Lead at OmniSpace. Use case: Prompt Injection Tester (AIU-OSP-10). Explain in plain words what this use case does for residential rental entities, and list what it must never do.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Information Security Lead at OmniSpace. Use case: Prompt Injection Tester (AIU-OSP-10). Using only the approved inputs below, draft the output for development and joint-venture entities for the lease abstraction. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Information Security Lead at OmniSpace. Use case: Prompt Injection Tester (AIU-OSP-10). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Information Security Lead at OmniSpace. Use case: Prompt Injection Tester (AIU-OSP-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Information Security Lead at OmniSpace. Use case: Prompt Injection Tester (AIU-OSP-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OSP-11 AI Value Narrator (Draft)

Owner: Chief Financial Officer (OSP-R12). Drafts a reading of use, time saved and errors, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: AI Value Narrator (AIU-OSP-11). Explain in plain words what this use case does for office and logistics property entities, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: AI Value Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for residential rental entities for the service charge allocations. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: AI Value Narrator (AIU-OSP-11). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: AI Value Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Chief Financial Officer at OmniSpace. Use case: AI Value Narrator (AIU-OSP-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OSP-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether AI outputs treat some teams, suppliers or customers less fairly than others.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Team Fairness Auditor (AIU-OSP-12). Explain in plain words what this use case does for development and joint-venture entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Team Fairness Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for office and logistics property entities for the rent receipt matching. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Team Fairness Auditor (AIU-OSP-12). Check the draft below against the finance AI policy, lease accounting rules and tenant data privacy. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Team Fairness Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Team Fairness Auditor (AIU-OSP-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
