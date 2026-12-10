# OmniForge AI prompt library (FI11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Finance Question Assistant (Draft)

Owner: AI Assistant Owner (OMF-A01). Answers finance questions from governed data and shows the source.

### PR-OMF-001 Explain

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Finance Question Assistant (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Finance Question Assistant (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals entities for the freight cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Finance Question Assistant (AIU-OMF-01). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Finance Question Assistant (AIU-OMF-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Finance Question Assistant (AIU-OMF-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OMF-02 Variance Comment Drafter (Draft)

Owner: Finance User Champion (OMF-R07). Drafts variance comments from figures for a person to edit.

### PR-OMF-006 Explain

```
Role: you assist the Finance User Champion at OmniForge. Use case: Variance Comment Drafter (AIU-OMF-02). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Finance User Champion at OmniForge. Use case: Variance Comment Drafter (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Finance User Champion at OmniForge. Use case: Variance Comment Drafter (AIU-OMF-02). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Finance User Champion at OmniForge. Use case: Variance Comment Drafter (AIU-OMF-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Finance User Champion at OmniForge. Use case: Variance Comment Drafter (AIU-OMF-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

## AIU-OMF-03 Invoice Data Extractor (Draft)

Owner: Finance Process Owner (OMF-R04). Extracts invoice fields for posting, with confidence shown.

### PR-OMF-011 Explain

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-03). Using only the approved inputs below, draft the output for cement and aggregates plants for the plant inventory adjustments. Mark anything you are unsure of.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-03). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Invoice Data Extractor (AIU-OMF-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OMF-04 Reconciliation Agent (Recommend)

Owner: AI Agent Steward (OMF-A02). Matches items and proposes entries for unmatched differences.

### PR-OMF-016 Explain

```
Role: you assist the AI Agent Steward at OmniForge. Use case: Reconciliation Agent (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the AI Agent Steward at OmniForge. Use case: Reconciliation Agent (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals entities for the freight cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the AI Agent Steward at OmniForge. Use case: Reconciliation Agent (AIU-OMF-04). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the AI Agent Steward at OmniForge. Use case: Reconciliation Agent (AIU-OMF-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the AI Agent Steward at OmniForge. Use case: Reconciliation Agent (AIU-OMF-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

## AIU-OMF-05 Close Task Agent (Recommend)

Owner: Finance Process Owner (OMF-R04). Tracks close tasks, chases owners and proposes next steps.

### PR-OMF-021 Explain

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Close Task Agent (AIU-OMF-05). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Close Task Agent (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Close Task Agent (AIU-OMF-05). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Close Task Agent (AIU-OMF-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the Finance Process Owner at OmniForge. Use case: Close Task Agent (AIU-OMF-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OMF-06 Policy Lookup Assistant (Draft)

Owner: AI Assistant Owner (OMF-A01). Answers policy questions from approved policy documents with citations.

### PR-OMF-026 Explain

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Policy Lookup Assistant (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Policy Lookup Assistant (AIU-OMF-06). Using only the approved inputs below, draft the output for cement and aggregates plants for the plant inventory adjustments. Mark anything you are unsure of.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Policy Lookup Assistant (AIU-OMF-06). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Policy Lookup Assistant (AIU-OMF-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the AI Assistant Owner at OmniForge. Use case: Policy Lookup Assistant (AIU-OMF-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OMF-07 Automation Exception Router (Monitor)

Owner: Automation Developer (OMF-R05). Routes automation failures to the right person with the cause.

### PR-OMF-031 Explain

```
Role: you assist the Automation Developer at OmniForge. Use case: Automation Exception Router (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the Automation Developer at OmniForge. Use case: Automation Exception Router (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals entities for the freight cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the Automation Developer at OmniForge. Use case: Automation Exception Router (AIU-OMF-07). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the Automation Developer at OmniForge. Use case: Automation Exception Router (AIU-OMF-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the Automation Developer at OmniForge. Use case: Automation Exception Router (AIU-OMF-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

## AIU-OMF-08 Use Case Value Tracker (Monitor)

Owner: Head of Finance Transformation (OMF-R01). Tracks time saved and errors per use case against its target.

### PR-OMF-036 Explain

```
Role: you assist the Head of Finance Transformation at OmniForge. Use case: Use Case Value Tracker (AIU-OMF-08). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Head of Finance Transformation at OmniForge. Use case: Use Case Value Tracker (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Head of Finance Transformation at OmniForge. Use case: Use Case Value Tracker (AIU-OMF-08). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Head of Finance Transformation at OmniForge. Use case: Use Case Value Tracker (AIU-OMF-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Head of Finance Transformation at OmniForge. Use case: Use Case Value Tracker (AIU-OMF-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

## AIU-OMF-09 AI Output Evaluator (Monitor)

Owner: AI Evaluation Lead (OMF-A03). Scores a sample of AI outputs against expected answers.

### PR-OMF-041 Explain

```
Role: you assist the AI Evaluation Lead at OmniForge. Use case: AI Output Evaluator (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the AI Evaluation Lead at OmniForge. Use case: AI Output Evaluator (AIU-OMF-09). Using only the approved inputs below, draft the output for cement and aggregates plants for the plant inventory adjustments. Mark anything you are unsure of.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the AI Evaluation Lead at OmniForge. Use case: AI Output Evaluator (AIU-OMF-09). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the AI Evaluation Lead at OmniForge. Use case: AI Output Evaluator (AIU-OMF-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the AI Evaluation Lead at OmniForge. Use case: AI Output Evaluator (AIU-OMF-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

## AIU-OMF-10 Prompt Injection Tester (Monitor)

Owner: Information Security Lead (OMF-R10). Runs harmful and tricky inputs against AI uses before release.

### PR-OMF-046 Explain

```
Role: you assist the Information Security Lead at OmniForge. Use case: Prompt Injection Tester (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals entities, and list what it must never do.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Information Security Lead at OmniForge. Use case: Prompt Injection Tester (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals entities for the freight cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Information Security Lead at OmniForge. Use case: Prompt Injection Tester (AIU-OMF-10). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Information Security Lead at OmniForge. Use case: Prompt Injection Tester (AIU-OMF-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Information Security Lead at OmniForge. Use case: Prompt Injection Tester (AIU-OMF-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OMF-11 AI Value Narrator (Draft)

Owner: Chief Financial Officer (OMF-R12). Drafts a reading of use, time saved and errors, labelling scenario and measured figures.

### PR-OMF-051 Explain

```
Role: you assist the Chief Financial Officer at OmniForge. Use case: AI Value Narrator (AIU-OMF-11). Explain in plain words what this use case does for cement and aggregates plants, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Chief Financial Officer at OmniForge. Use case: AI Value Narrator (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals entities for the energy invoice postings. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Chief Financial Officer at OmniForge. Use case: AI Value Narrator (AIU-OMF-11). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Chief Financial Officer at OmniForge. Use case: AI Value Narrator (AIU-OMF-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Chief Financial Officer at OmniForge. Use case: AI Value Narrator (AIU-OMF-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OMF-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OMF-A04). Checks whether AI outputs treat some teams, suppliers or customers less fairly than others.

### PR-OMF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Team Fairness Auditor (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Team Fairness Auditor (AIU-OMF-12). Using only the approved inputs below, draft the output for cement and aggregates plants for the plant inventory adjustments. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Team Fairness Auditor (AIU-OMF-12). Check the draft below against the finance AI policy, inventory control rules and purchasing approval limits. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Team Fairness Auditor (AIU-OMF-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Team Fairness Auditor (AIU-OMF-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
