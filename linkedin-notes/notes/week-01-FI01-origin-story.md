# The Close That Looked Finished

**Finance Wednesday · Week 1 · 2027-01-06 · FI01 Origin Story · Autonomous Financial Close**

![The Close That Looked Finished](week-01-FI01-origin-story.png)

## 1. The Story
- Year-end Day 3 at OmniVerse Energy: all 412 close tasks showed green by 6 PM.
- One task, 'Post gas purchase accruals', was ticked done. No journal entry stood behind it.
- The Group Controller found it only when review showed a missing liability.

## 2. Who Is in the Room
- OmniVerse Energy: Meera, Group Controller, owns the close calendar and the sign-off.
- Tomas, entity accountant in Norway, ticked the accrual task while waiting on volumes.
- Aisha, close process lead, and the external audit senior asking to see the evidence.

## 3. The Decision
- No task can be set to done without linked evidence: an entry, a report or a job log.
- Tasks that post entries close only when the posting is found, not when ticked.
- A reviewer, not the preparer, approves each high-risk task before the next one starts.

## 4. The Smallest Useful Architecture
Plan task list → Run or post → Attach evidence → Check posting → Review and sign → Release next

Done means evidence found and reviewed, not a box ticked by hand.

## 5. Keep These Distinct
| Idea | Meaning |
|---|---|
| Task status | What the preparer says happened |
| Task evidence | What proves it: entry, report, log |
| Posted entry | A journal document in the ledger |
| Reviewed task | A second person checked the proof |

## 6. Who Owns What
| Owner | Responsibility |
|---|---|
| Controller | Owns close calendar, sign-off |
| Entity lead | Runs entity tasks, adds proof |
| Reviewer | Checks proof on risky tasks |
| Close lead | Keeps templates, dependencies |

## Works in Any System. SAP as the Example
| Capability | Any platform | SAP example |
|---|---|---|
| Close task list | Ordered tasks with owners and due dates | SAP Advanced Financial Closing task list |
| Posting check | Report confirms the entry exists | Universal Journal line items in S/4HANA |
| Review step | Second person approves before release | Task approval in Advanced Financial Closing |

## 7. Three Tabletop Tests
| Test | What happens | Expected result |
|---|---|---|
| T01 | Paper: preparer ticks accrual task with no entry posted | Task stays open, flagged: no posting found for that entity |
| T02 | Synthetic accrual posted, but no reviewer has approved | Dependent tasks stay blocked until the review is done |
| T03 | Synthetic task where reviewer is the same as preparer | Approval refused: review needs a different named person |

## 8. Key Takeaways
| Idea | Why it matters |
|---|---|
| Green is a claim | Only evidence makes it a fact |
| Proof beats ticks | Auditors ask for the entry |
| Four eyes matter | Preparer never reviews own work |

**Remember:** A close task is done when the evidence is there and someone else has checked it. Ask: What proof sits behind each task your close calendar calls done?

**Interview tip:** If asked, "How do you make a close reliable?", say done must mean evidence plus review, and give one task where a tick was not enough.

## LinkedIn post

```
Every close task was green. One liability was still missing.

• A tick on a checklist is a claim. The posted entry is the proof.
• Link evidence to every close task that posts or reconciles
• Have a second person approve high-risk tasks before release

SAP is my worked example here. The pattern works in any platform.

How does your team prove a close task is really done, not just ticked?

Stream hub link in the first comment. Fictional OmniVerse case, not tenant-tested.
```

Scope of the SAP example: SAP S/4HANA Finance, SAP Advanced Financial Closing task lists and approvals

Fictional OmniVerse Energy case. Illustrative, not tenant-tested. SAP is one example; the pattern is vendor neutral.
