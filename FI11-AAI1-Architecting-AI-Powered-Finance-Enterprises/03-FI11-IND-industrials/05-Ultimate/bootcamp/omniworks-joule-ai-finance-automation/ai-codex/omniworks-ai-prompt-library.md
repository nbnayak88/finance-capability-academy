# OmniWorks AI prompt library (FI11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Finance Question Assistant (Draft)

Owner: AI Assistant Owner (OW-A01). Answers finance questions from governed data and shows the source.

### PR-OW-001 Explain

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Finance Question Assistant (AIU-OW-01). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Finance Question Assistant (AIU-OW-01). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Finance Question Assistant (AIU-OW-01). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Finance Question Assistant (AIU-OW-01). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Finance Question Assistant (AIU-OW-01). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer outside the user's access. Answers cite sources.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OW-02 Variance Comment Drafter (Draft)

Owner: Finance User Champion (OW-R07). Drafts variance comments from figures for a person to edit.

### PR-OW-006 Explain

```
Role: you assist the Finance User Champion at OmniWorks. Use case: Variance Comment Drafter (AIU-OW-02). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Finance User Champion at OmniWorks. Use case: Variance Comment Drafter (AIU-OW-02). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Finance User Champion at OmniWorks. Use case: Variance Comment Drafter (AIU-OW-02). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Finance User Champion at OmniWorks. Use case: Variance Comment Drafter (AIU-OW-02). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Finance User Champion at OmniWorks. Use case: Variance Comment Drafter (AIU-OW-02). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish comments. A person reviews.

Human check: Finance User Champion reviews the output before any use.

## AIU-OW-03 Invoice Data Extractor (Draft)

Owner: Finance Process Owner (OW-R04). Extracts invoice fields for posting, with confidence shown.

### PR-OW-011 Explain

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-03). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-03). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the intercompany matching entries. Mark anything you are unsure of.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-03). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-03). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Invoice Data Extractor (AIU-OW-03). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an invoice. Low-confidence items go to a person.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OW-04 Reconciliation Agent (Recommend)

Owner: AI Agent Steward (OW-A02). Matches items and proposes entries for unmatched differences.

### PR-OW-016 Explain

```
Role: you assist the AI Agent Steward at OmniWorks. Use case: Reconciliation Agent (AIU-OW-04). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the AI Agent Steward at OmniWorks. Use case: Reconciliation Agent (AIU-OW-04). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the AI Agent Steward at OmniWorks. Use case: Reconciliation Agent (AIU-OW-04). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the AI Agent Steward at OmniWorks. Use case: Reconciliation Agent (AIU-OW-04). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the AI Agent Steward at OmniWorks. Use case: Reconciliation Agent (AIU-OW-04). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post an entry. A person approves each entry.

Human check: AI Agent Steward reviews the output before any use.

## AIU-OW-05 Close Task Agent (Recommend)

Owner: Finance Process Owner (OW-R04). Tracks close tasks, chases owners and proposes next steps.

### PR-OW-021 Explain

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Close Task Agent (AIU-OW-05). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Close Task Agent (AIU-OW-05). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Close Task Agent (AIU-OW-05). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Close Task Agent (AIU-OW-05). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the Finance Process Owner at OmniWorks. Use case: Close Task Agent (AIU-OW-05). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: mark a task done. Owners confirm.

Human check: Finance Process Owner reviews the output before any use.

## AIU-OW-06 Policy Lookup Assistant (Draft)

Owner: AI Assistant Owner (OW-A01). Answers policy questions from approved policy documents with citations.

### PR-OW-026 Explain

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Policy Lookup Assistant (AIU-OW-06). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Policy Lookup Assistant (AIU-OW-06). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the intercompany matching entries. Mark anything you are unsure of.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Policy Lookup Assistant (AIU-OW-06). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Policy Lookup Assistant (AIU-OW-06). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the AI Assistant Owner at OmniWorks. Use case: Policy Lookup Assistant (AIU-OW-06). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: interpret beyond the policy. Unclear cases go to the policy owner.

Human check: AI Assistant Owner reviews the output before any use.

## AIU-OW-07 Automation Exception Router (Monitor)

Owner: Automation Developer (OW-R05). Routes automation failures to the right person with the cause.

### PR-OW-031 Explain

```
Role: you assist the Automation Developer at OmniWorks. Use case: Automation Exception Router (AIU-OW-07). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the Automation Developer at OmniWorks. Use case: Automation Exception Router (AIU-OW-07). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the Automation Developer at OmniWorks. Use case: Automation Exception Router (AIU-OW-07). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the Automation Developer at OmniWorks. Use case: Automation Exception Router (AIU-OW-07). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the Automation Developer at OmniWorks. Use case: Automation Exception Router (AIU-OW-07). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rerun an automation. Alerts only.

Human check: Automation Developer reviews the output before any use.

## AIU-OW-08 Use Case Value Tracker (Monitor)

Owner: Head of Finance Transformation (OW-R01). Tracks time saved and errors per use case against its target.

### PR-OW-036 Explain

```
Role: you assist the Head of Finance Transformation at OmniWorks. Use case: Use Case Value Tracker (AIU-OW-08). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Head of Finance Transformation at OmniWorks. Use case: Use Case Value Tracker (AIU-OW-08). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Head of Finance Transformation at OmniWorks. Use case: Use Case Value Tracker (AIU-OW-08). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Head of Finance Transformation at OmniWorks. Use case: Use Case Value Tracker (AIU-OW-08). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Head of Finance Transformation at OmniWorks. Use case: Use Case Value Tracker (AIU-OW-08). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a target. Reports only.

Human check: Head of Finance Transformation reviews the output before any use.

## AIU-OW-09 AI Output Evaluator (Monitor)

Owner: AI Evaluation Lead (OW-A03). Scores a sample of AI outputs against expected answers.

### PR-OW-041 Explain

```
Role: you assist the AI Evaluation Lead at OmniWorks. Use case: AI Output Evaluator (AIU-OW-09). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the AI Evaluation Lead at OmniWorks. Use case: AI Output Evaluator (AIU-OW-09). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the intercompany matching entries. Mark anything you are unsure of.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the AI Evaluation Lead at OmniWorks. Use case: AI Output Evaluator (AIU-OW-09). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the AI Evaluation Lead at OmniWorks. Use case: AI Output Evaluator (AIU-OW-09). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the AI Evaluation Lead at OmniWorks. Use case: AI Output Evaluator (AIU-OW-09). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pass a release. The lead decides.

Human check: AI Evaluation Lead reviews the output before any use.

## AIU-OW-10 Prompt Injection Tester (Monitor)

Owner: Information Security Lead (OW-R10). Runs harmful and tricky inputs against AI uses before release.

### PR-OW-046 Explain

```
Role: you assist the Information Security Lead at OmniWorks. Use case: Prompt Injection Tester (AIU-OW-10). Explain in plain words what this use case does for field service and aftermarket entities, and list what it must never do.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Information Security Lead at OmniWorks. Use case: Prompt Injection Tester (AIU-OW-10). Using only the approved inputs below, draft the output for long-term project and contract entities for the euro and rupee reconciliation entries. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Information Security Lead at OmniWorks. Use case: Prompt Injection Tester (AIU-OW-10). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Information Security Lead at OmniWorks. Use case: Prompt Injection Tester (AIU-OW-10). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Information Security Lead at OmniWorks. Use case: Prompt Injection Tester (AIU-OW-10). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Reports only.

Human check: Information Security Lead reviews the output before any use.

## AIU-OW-11 AI Value Narrator (Draft)

Owner: Chief Financial Officer (OW-R12). Drafts a reading of use, time saved and errors, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: AI Value Narrator (AIU-OW-11). Explain in plain words what this use case does for manufacturing entities in Germany and India, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: AI Value Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for field service and aftermarket entities for the project cost accruals. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: AI Value Narrator (AIU-OW-11). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: AI Value Narrator (AIU-OW-11). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Chief Financial Officer at OmniWorks. Use case: AI Value Narrator (AIU-OW-11). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Chief Financial Officer reviews the output before any use.

## AIU-OW-12 Team Fairness Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether AI outputs treat some teams, suppliers or customers less fairly than others.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Team Fairness Auditor (AIU-OW-12). Explain in plain words what this use case does for long-term project and contract entities, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Team Fairness Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for manufacturing entities in Germany and India for the intercompany matching entries. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Team Fairness Auditor (AIU-OW-12). Check the draft below against the finance AI policy, intercompany rules and Indian data residency rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Team Fairness Auditor (AIU-OW-12). Explain this result in two short paragraphs for a finance leader. Say what is measured and what is estimated.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Team Fairness Auditor (AIU-OW-12). List the items in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
